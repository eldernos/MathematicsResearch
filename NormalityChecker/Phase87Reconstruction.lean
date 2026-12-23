module

public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Data.Finset.Max
public import Mathlib.Data.Finset.Powerset

/-!
# Boolean moments and the cost of reconstruction

Vertices are finite sets of atoms. A moment sums the weights above a set of
required bits. Projecting to a smallest nonvanishing moment proves the support
bound and, for a minimum family, gives coordinates on its support.
-/

@[expose] public section
set_option autoImplicit false

namespace NormalityChecker.Phase87Reconstruction

open Finset

variable {α A : Type*} [DecidableEq α] [AddCommGroup A]
  {s : Finset (Finset α)} {w : Finset α → A} {t u v : Finset α} {d : ℕ}

/-- Squarefree moment indexed by the set of required atoms. -/
def moment (s : Finset (Finset α)) (w : Finset α → A) (u : Finset α) : A :=
  ∑ x ∈ s with u ⊆ x, w x

/-- Apply the alternating sign without requiring a ring of coefficients. -/
def alternate : ℕ → A → A
  | 0, a => a
  | n + 1, a => -alternate n a

private theorem alternate_ne_zero {a : A} (h : a ≠ 0) (n : ℕ) :
    alternate n a ≠ 0 := by
  induction n <;> simp_all [alternate]

private theorem alternate_zero (n : ℕ) : alternate n (0 : A) = 0 := by
  induction n <;> simp_all [alternate]

private def face (s : Finset (Finset α)) (w : Finset α → A) (u v : Finset α) : A :=
  ∑ x ∈ s with u ⊆ x ∧ Disjoint v x, w x

private theorem split_face (s : Finset (Finset α)) (w : Finset α → A)
    (u v : Finset α) (i : α) :
    face s w (insert i u) v + face s w u (insert i v) = face s w u v := by
  have h := sum_filter_add_sum_filter_not
    (s.filter fun x => u ⊆ x ∧ Disjoint v x) (fun x => i ∈ x) w
  simp only [filter_filter] at h
  simpa only [face, insert_subset_iff, disjoint_insert_left, and_assoc, and_left_comm,
    and_comm] using h

private theorem face_formula (hd : Disjoint u v)
    (hz : ∀ r : Finset α, r ⊂ (u ∪ v) → moment s w r = 0) :
    face s w u v = alternate v.card (moment s w (u ∪ v)) := by
  induction v using Finset.induction_on generalizing u with
  | empty => simp [face, moment, alternate]
  | @insert i v hi ih =>
    have h := disjoint_insert_right.mp hd
    rw [union_insert] at hz ⊢
    have hlt : u ∪ v ⊂ insert i (u ∪ v) := ssubset_insert (by simp [hi, h.1])
    have hzero : face s w u v = 0 := by
      rw [ih h.2 (fun r hr => hz r (ssubset_trans hr hlt)), hz _ hlt]
      exact alternate_zero _
    have hstep := split_face s w u v i
    rw [hzero, ih (disjoint_insert_left.mpr ⟨hi, h.2⟩) (by rwa [insert_union]),
      insert_union] at hstep
    rw [card_insert_of_notMem hi, alternate]
    exact eq_neg_of_add_eq_zero_left (add_comm _ _ |>.trans hstep)

/-- Every fiber above a minimum-degree nonzero moment has alternating mass. -/
theorem fiber_sum (hu : u ⊆ t)
    (hz : ∀ r : Finset α, r ⊂ t → moment s w r = 0) :
    (∑ x ∈ s with x ∩ t = u, w x) = alternate (t.card - u.card) (moment s w t) := by
  have h : s.filter (fun x => x ∩ t = u) =
      s.filter (fun x => u ⊆ x ∧ Disjoint (t \ u) x) := by
    ext x
    simp only [mem_filter, disjoint_left, mem_sdiff, subset_iff, Finset.ext_iff, mem_inter]
    grind
  have he : u ∪ (t \ u) = t := by ext; grind
  have hf := face_formula (s := s) (w := w) (u := u) (v := t \ u)
    (by simp [disjoint_left]; grind) (by rwa [he])
  rw [he, card_sdiff_of_subset hu] at hf
  rw [h]
  exact hf

private theorem projection (hn : moment s w t ≠ 0)
    (hz : ∀ r : Finset α, r.card < t.card → moment s w r = 0) :
    s.image (fun x => x ∩ t) = t.powerset := by
  ext u
  rw [mem_powerset, mem_image]
  constructor
  · rintro ⟨x, _, rfl⟩
    exact inter_subset_right
  · intro hu
    by_contra h
    have he : s.filter (fun x => x ∩ t = u) = ∅ := by
      ext x
      simp
      grind
    have hf := fiber_sum hu (fun r hr => hz r (card_lt_card hr))
    rw [he, sum_empty] at hf
    exact alternate_ne_zero hn _ hf.symm

private theorem witness (hs : s.Nonempty) (hw : ∀ x ∈ s, w x ≠ 0) :
    ∃ t : Finset α, moment s w t ≠ 0 ∧
      ∀ r : Finset α, r.card < t.card → moment s w r = 0 := by
  classical
  obtain ⟨x, hx, hmax⟩ := s.exists_max_image Finset.card hs
  have hmx : moment s w x ≠ 0 := by
    have he : s.filter (fun y => x ⊆ y) = {x} := by
      ext y
      rw [mem_filter, mem_singleton]
      exact ⟨fun ⟨hy, hxy⟩ => (eq_of_subset_of_card_le hxy (hmax y hy)).symm,
        by rintro rfl; exact ⟨hx, Subset.rfl⟩⟩
    rw [moment, he, sum_singleton]
    exact hw x hx
  let p (n : ℕ) := ∃ t : Finset α, t.card = n ∧ moment s w t ≠ 0
  have hp : ∃ n, p n := ⟨_, x, rfl, hmx⟩
  obtain ⟨t, ht, hn⟩ := Nat.find_spec hp
  refine ⟨t, hn, fun r hr => ?_⟩
  rw [ht] at hr
  by_contra h
  exact Nat.find_min hp hr ⟨r, rfl, h⟩

private theorem projected_bound (hn : moment s w t ≠ 0)
    (hz : ∀ r : Finset α, r.card < t.card → moment s w r = 0) :
    2 ^ t.card ≤ s.card := by
  rw [← card_powerset, ← projection hn hz]
  exact card_image_le

/-- A nonzero signed measure annihilating degrees zero through d has support
at least 2^(d+1). The finset may also contain zero-weight vertices. -/
theorem support_bound (hn : ∃ x ∈ s, w x ≠ 0)
    (hz : ∀ r : Finset α, r.card ≤ d → moment s w r = 0) :
    2 ^ (d + 1) ≤ s.card := by
  classical
  let a := s.filter (fun x => w x ≠ 0)
  obtain ⟨x, hx, hw⟩ := hn
  have ha : a.Nonempty := ⟨x, mem_filter.mpr ⟨hx, hw⟩⟩
  obtain ⟨t, ht, hmin⟩ := witness (w := w) ha (fun y hy => (mem_filter.mp hy).2)
  have hdeg : d + 1 ≤ t.card := by
    by_contra! h
    apply ht
    rw [← hz t (by omega)]
    simp only [moment, a, filter_filter]
    apply sum_subset
    · intro y hy
      exact mem_filter.mpr ⟨(mem_filter.mp hy).1, (mem_filter.mp hy).2.2⟩
    · intro y hy hny
      by_contra hwy
      exact hny (mem_filter.mpr ⟨(mem_filter.mp hy).1, hwy, (mem_filter.mp hy).2⟩)
  exact (Nat.pow_le_pow_right (by decide) hdeg).trans
    ((projected_bound ht hmin).trans (card_filter_le _ _))

/-- The nonempty moments up to degree d all reproduce the same target mass c. -/
def Recovers (t : Finset α) (s : Finset (Finset α)) (w : Finset α → A) (c : A) (d : ℕ) : Prop :=
  ∀ r : Finset α, r ⊆ t → r.Nonempty → r.card ≤ d → moment s w r = c

variable {c : A}

/-- Insert the target with weight -c and balance at the empty vertex. -/
def balanced (w : Finset α → A) (s : Finset (Finset α)) (t : Finset α) (c : A)
    (x : Finset α) : A :=
  if x = ∅ then c - ∑ y ∈ s, w y else if x = t then -c else w x

/-- Each query uses some but not all atoms. A finset counts merged queries once. -/
def ProperQueries (t : Finset α) (s : Finset (Finset α)) : Prop :=
  ∀ x ∈ s, x.Nonempty ∧ x ⊂ t

omit [DecidableEq α] in
private theorem endpoints (hp : ProperQueries t s) :
    ∅ ∉ s ∧ t ∉ s := by
  exact ⟨fun h => not_nonempty_empty (hp _ h).1, fun h => (hp _ h).2.2 Subset.rfl⟩

private theorem balance_moments (ht : t.Nonempty) (hp : ProperQueries t s)
    (hr : Recovers t s w c d) (r : Finset α) (hd : r.card ≤ d) :
    moment (insert ∅ (insert t s)) (balanced w s t c) r = 0 := by
  have he := endpoints hp
  have hq : ∀ x ∈ s, balanced w s t c x = w x := by
    intro x hx
    simp [balanced, (hp x hx).1.ne_empty, ne_of_ssubset (hp x hx).2]
  have hsum : moment s (balanced w s t c) r = moment s w r :=
    sum_congr rfl (fun x hx => hq x (mem_filter.mp hx).1)
  unfold moment at hsum ⊢
  rw [sum_filter, sum_insert (by simp [he.1, Ne.symm ht.ne_empty]),
    sum_insert he.2, ← sum_filter, hsum]
  by_cases h : r = ∅
  · subst r
    simp [balanced, ht.ne_empty]
  · have hne := nonempty_iff_ne_empty.mpr h
    by_cases hrt : r ⊆ t
    · have hs := hr r hrt hne hd
      unfold moment at hs
      simp [h, hrt, balanced, ht.ne_empty, hs]
    · have hnil : s.filter (fun x => r ⊆ x) = ∅ := by
        ext x
        simp only [mem_filter, notMem_empty, iff_false]
        exact fun ⟨hx, hsub⟩ => hrt (hsub.trans (hp x hx).2.1)
      simp [h, hrt, hnil]

/-- Recovery needs at least 2^(d+1) - 2 distinct proper queries. -/
theorem recovery_bound (ht : t.Nonempty) (hp : ProperQueries t s)
    (hc : c ≠ 0) (hr : Recovers t s w c d) :
    2 ^ (d + 1) ≤ s.card + 2 := by
  have hb := support_bound (s := insert ∅ (insert t s)) (w := balanced w s t c)
    ⟨t, by simp, by simp [balanced, ht.ne_empty, hc]⟩ (balance_moments ht hp hr)
  rw [card_insert_of_notMem (by simp [(endpoints hp).1, Ne.symm ht.ne_empty]),
    card_insert_of_notMem (endpoints hp).2] at hb
  exact hb

/-- Testing the full atom set rules out recovery with too few atoms. -/
theorem recovery_degree_lt (ht : t.Nonempty) (hp : ProperQueries t s)
    (hc : c ≠ 0) (hr : Recovers t s w c d) : d < t.card := by
  by_contra! h
  have he : s.filter (fun x => t ⊆ x) = ∅ := by
    ext x
    simp only [mem_filter, notMem_empty, iff_false]
    exact fun ⟨hx, hsub⟩ => (hp x hx).2.2 hsub
  apply hc
  rw [← hr t Subset.rfl ht h, moment, he, sum_empty]

private theorem bijective_projection (hn : moment s w u ≠ 0)
    (hz : ∀ r : Finset α, r.card < u.card → moment s w r = 0)
    (he : s.card = 2 ^ u.card) : Set.InjOn (fun x => x ∩ u) (s : Set (Finset α)) := by
  apply card_image_iff.mp
  rw [projection hn hz, card_powerset, he]

private theorem weights (hn : moment s w u ≠ 0)
    (hz : ∀ r : Finset α, r.card < u.card → moment s w r = 0)
    (he : s.card = 2 ^ u.card) {x : Finset α} (hx : x ∈ s) :
    w x = alternate (u.card - (x ∩ u).card) (moment s w u) := by
  have hf := fiber_sum (u := x ∩ u) inter_subset_right (fun r hr => hz r (card_lt_card hr))
  rw [sum_eq_single_of_mem (s := s.filter (fun y => y ∩ u = x ∩ u)) x
    (mem_filter.mpr ⟨hx, rfl⟩)] at hf
  · exact hf
  · intro y hy hne
    obtain ⟨hy, hyx⟩ := mem_filter.mp hy
    exact False.elim (hne (bijective_projection hn hz he hy hx hyx))

/-- Every varying bit can replace some pivot. Otherwise the slice where the
bit is on would have alternating mass over the entire projection, impossible
since this slice contains at least one but misses at least one fiber. -/
private theorem exchange (hn : moment s w u ≠ 0)
    (hz : ∀ r : Finset α, r.card < u.card → moment s w r = 0)
    (he : s.card = 2 ^ u.card) {i : α} {x y : Finset α}
    (hx : x ∈ s) (hix : i ∈ x) (hy : y ∈ s) (hiy : i ∉ y) :
    ∃ j ∈ u, moment s w (insert i (u.erase j)) ≠ 0 := by
  by_contra! h
  let a := s.filter (fun x => i ∈ x)
  have hm (r : Finset α) : moment a w r = moment s w (insert i r) := by
    simp only [moment, a, filter_filter, insert_subset_iff]
  have hv : ∀ r : Finset α, r ⊂ u → moment a w r = 0 := by
    intro r hr
    rw [hm]
    obtain ⟨j, hj, hjr⟩ := (ssubset_iff_of_subset hr.1).mp hr
    have hsub : r ⊆ u.erase j := subset_erase.mpr ⟨hr.1, hjr⟩
    by_cases hEq : r = u.erase j
    · rw [hEq, h j hj]
    apply hz
    have hlt := card_lt_card ((ssubset_iff_subset_ne).mpr ⟨hsub, hEq⟩)
    rw [card_erase_of_mem hj] at hlt
    have hle := card_insert_le i r
    omega
  have inj := bijective_projection hn hz he
  have hmiss : a.filter (fun z => z ∩ u = y ∩ u) = ∅ := by
    ext z
    simp only [mem_filter, a, notMem_empty, iff_false]
    rintro ⟨⟨hzs, hiz⟩, hzy⟩
    exact hiy ((inj hzs hy hzy : z = y) ▸ hiz)
  have hf := fiber_sum (u := y ∩ u) inter_subset_right hv
  rw [hmiss, sum_empty] at hf
  have ha : moment a w u = 0 := by
    by_contra hne
    exact alternate_ne_zero hne _ hf.symm
  have hhit : a.filter (fun z => z ∩ u = x ∩ u) = {x} := by
    ext z
    simp only [mem_filter, a, mem_singleton]
    exact ⟨fun h => inj h.1.1 hx h.2, by rintro rfl; exact ⟨⟨hx, hix⟩, rfl⟩⟩
  have hf' := fiber_sum (u := x ∩ u) inter_subset_right hv
  rw [hhit, sum_singleton, ha, alternate_zero, weights hn hz he hx] at hf'
  exact alternate_ne_zero hn _ hf'

private theorem signed_weight (hn : moment s w u ≠ 0)
    (hz : ∀ r : Finset α, r.card < u.card → moment s w r = 0)
    (he : s.card = 2 ^ u.card) {x : Finset α} (hx : x ∈ s) :
    w x = alternate (u \ x).card (moment s w u) := by
  have hd : u \ x = u \ (x ∩ u) := by ext; grind
  rw [hd, card_sdiff_of_subset inter_subset_right]
  exact weights hn hz he hx

private theorem alternate_inj {a b : A} (n : ℕ) :
    alternate n a = alternate n b ↔ a = b := by
  induction n <;> simp_all [alternate]

private theorem swap_sign [IsAddTorsionFree A] {a b : A} (ha : a ≠ 0)
    {i j : α} {x r : Finset α} (hi : i ∉ r) (hj : j ∉ r)
    (h : alternate (insert i r \ x).card a = alternate (insert j r \ x).card b) :
    (i ∈ x ↔ j ∈ x) ↔ a = b := by
  have hbit (k : α) (hk : k ∉ r) (c : A) :
      alternate (insert k r \ x).card c =
        if k ∈ x then alternate (r \ x).card c else -alternate (r \ x).card c := by
    split
    · have hd : insert k r \ x = r \ x := by ext; grind
      rw [hd]
    · have hd : insert k r \ x = insert k (r \ x) := by ext; grind
      rw [hd, card_insert_of_notMem (by simp [hk]), alternate]
  rw [hbit i hi, hbit j hj] at h
  have hne := alternate_ne_zero ha (r \ x).card
  by_cases hix : i ∈ x <;> by_cases hjx : j ∈ x <;>
    simp only [hix, hjx, not_true_eq_false, iff_self, true_iff,
      false_iff, ↓reduceIte, neg_inj, alternate_inj] at h ⊢
  · exact h
  · rintro rfl
    exact hne (neg_eq_self.mp h.symm)
  · rintro rfl
    exact hne (neg_eq_self.mp h)
  · exact h

private theorem copies [IsAddTorsionFree A] (hn : moment s w u ≠ 0)
    (hz : ∀ r : Finset α, r.card < u.card → moment s w r = 0)
    (he : s.card = 2 ^ u.card) (i : α) (hon : ∃ x ∈ s, i ∈ x) (hoff : ∃ y ∈ s, i ∉ y) :
    ∃ j ∈ u, (∀ z ∈ s, i ∈ z ↔ j ∈ z) ∨ (∀ z ∈ s, i ∈ z ↔ j ∉ z) := by
  by_cases hiu : i ∈ u
  · exact ⟨i, hiu, Or.inl (fun _ _ => Iff.rfl)⟩
  obtain ⟨x, hx, hix⟩ := hon
  obtain ⟨y, hy, hiy⟩ := hoff
  obtain ⟨j, hj, hjn⟩ := exchange hn hz he hx hix hy hiy
  have hier : i ∉ u.erase j := fun h => hiu (mem_of_mem_erase h)
  have hcard : (insert i (u.erase j)).card = u.card := by
    rw [card_insert_of_notMem hier, ← card_insert_of_notMem (notMem_erase j u), insert_erase hj]
  have hs (z : Finset α) (hzs : z ∈ s) :
      alternate (insert i (u.erase j) \ z).card (moment s w (insert i (u.erase j))) =
      alternate (insert j (u.erase j) \ z).card (moment s w u) := by
    rw [insert_erase hj, ← signed_weight hn hz he hzs]
    exact (signed_weight hjn (by rwa [hcard]) (by rwa [hcard]) hzs).symm
  refine ⟨j, hj, ?_⟩
  have hbit (z : Finset α) (hzs : z ∈ s) := swap_sign hjn hier (notMem_erase j u) (hs z hzs)
  by_cases heq : moment s w (insert i (u.erase j)) = moment s w u
  · exact Or.inl (fun z hzs => (hbit z hzs).mpr heq)
  · right
    intro z hzs
    have hne := mt (hbit z hzs).mp heq
    grind

/-- Every minimum support is an alternating cube. Each nonconstant bit
is a pivot, a copy of one, or its complement. -/
theorem support_equality [IsAddTorsionFree A] (hw : ∃ x ∈ s, w x ≠ 0)
    (hz : ∀ r : Finset α, r.card ≤ d → moment s w r = 0)
    (he : s.card = 2 ^ (d + 1)) :
    ∃ u : Finset α, u.card = d + 1 ∧ moment s w u ≠ 0 ∧
      s.image (fun x => x ∩ u) = u.powerset ∧
      Set.InjOn (fun x => x ∩ u) (s : Set (Finset α)) ∧
      (∀ i : α, (∃ x ∈ s, i ∈ x) → (∃ y ∈ s, i ∉ y) →
        ∃ j ∈ u, (∀ z ∈ s, i ∈ z ↔ j ∈ z) ∨ (∀ z ∈ s, i ∈ z ↔ j ∉ z)) ∧
      ∀ x ∈ s, w x = alternate (u \ x).card (moment s w u) := by
  have hex : ∃ u : Finset α, u.card ≤ d + 1 ∧ moment s w u ≠ 0 := by
    by_contra! h
    have hle := support_bound hw h
    rw [he] at hle
    exact (Nat.pow_lt_pow_right (by decide : 1 < 2) (Nat.lt_succ_self (d + 1))).not_ge hle
  obtain ⟨u, hle, hn⟩ := hex
  have hdeg : u.card = d + 1 := by
    have h := mt (hz u) hn
    omega
  have hmin : ∀ r : Finset α, r.card < u.card → moment s w r = 0 :=
    fun r hr => hz r (by omega)
  rw [← hdeg] at he
  exact ⟨u, hdeg, hn, projection hn hmin, bijective_projection hn hmin he,
    copies hn hmin he, fun _ hx => signed_weight hn hmin he hx⟩

/-- Equality with both endpoints forces a complete Boolean cube on a set of
pivots. Every atom copies one pivot and every weight has the alternating sign. -/
theorem endpoint_equality [IsAddTorsionFree A]
    (ht : t ∈ s) (h0 : ∅ ∈ s) (hs : ∀ x ∈ s, x ⊆ t) (hw : w t ≠ 0)
    (hz : ∀ r : Finset α, r.card ≤ d → moment s w r = 0)
    (he : s.card = 2 ^ (d + 1)) :
    ∃ u ⊆ t, u.card = d + 1 ∧ s.image (fun x => x ∩ u) = u.powerset ∧
      Set.InjOn (fun x => x ∩ u) (s : Set (Finset α)) ∧
      (∀ i ∈ t, ∃ j ∈ u, ∀ x ∈ s, i ∈ x ↔ j ∈ x) ∧
      ∀ x ∈ s, w x = alternate (u \ x).card (w t) := by
  obtain ⟨u, hdeg, hn, hproj, hinj, hcopy, hweight⟩ :=
    support_equality ⟨t, ht, hw⟩ hz he
  have hu : u ⊆ t := by
    by_contra h
    have hemp : s.filter (fun x => u ⊆ x) = ∅ := by
      ext x
      simp only [mem_filter, notMem_empty, iff_false]
      exact fun ⟨hx, hux⟩ => h (hux.trans (hs x hx))
    exact hn (by rw [moment, hemp, sum_empty])
  have htop := hweight t ht
  rw [sdiff_eq_empty_iff_subset.mpr hu, card_empty, alternate] at htop
  refine ⟨u, hu, hdeg, hproj, hinj, ?_, by rwa [htop]⟩
  intro i hi
  obtain ⟨j, hj, h | h⟩ := hcopy i ⟨t, ht, hi⟩ ⟨∅, h0, notMem_empty i⟩
  · exact ⟨j, hj, h⟩
  · exact False.elim ((h t ht).mp hi (hu hj))

/-- In a minimum recovery, the queries and both endpoints project bijectively
onto a cube. Atoms are grouped by copied pivot, with inclusion–exclusion
coefficients fixed by the target mass. -/
theorem recovery_equality [IsAddTorsionFree A] (ht : t.Nonempty) (hp : ProperQueries t s)
    (hc : c ≠ 0) (hr : Recovers t s w c d) (he : s.card + 2 = 2 ^ (d + 1)) :
    ∃ u ⊆ t, u.card = d + 1 ∧
      (insert ∅ (insert t s)).image (fun x => x ∩ u) = u.powerset ∧
      Set.InjOn (fun x => x ∩ u) (↑(insert ∅ (insert t s)) : Set (Finset α)) ∧
      (∀ i ∈ t, ∃ j ∈ u, ∀ x ∈ s, i ∈ x ↔ j ∈ x) ∧
      ∀ x ∈ s, w x = alternate ((u \ x).card + 1) c := by
  have hs : ∀ x ∈ insert ∅ (insert t s), x ⊆ t := by
    intro x hx
    simp only [mem_insert] at hx
    rcases hx with rfl | rfl | hx
    · exact empty_subset _
    · exact Subset.rfl
    · exact (hp x hx).2.1
  have hcard : (insert ∅ (insert t s)).card = 2 ^ (d + 1) := by
    rw [card_insert_of_notMem (by simp [(endpoints hp).1, Ne.symm ht.ne_empty]),
      card_insert_of_notMem (endpoints hp).2]
    exact he
  have hw : balanced w s t c t = -c := by simp [balanced, ht.ne_empty]
  obtain ⟨u, hu, hdeg, hproj, hinj, hcopy, hweight⟩ :=
    endpoint_equality (t := t) (by simp) (by simp) hs (by rw [hw]; exact neg_ne_zero.mpr hc)
      (balance_moments ht hp hr) hcard
  refine ⟨u, hu, hdeg, hproj, hinj, ?_, ?_⟩
  · intro i hi
    obtain ⟨j, hj, h⟩ := hcopy i hi
    exact ⟨j, hj, fun x hx => h x (by simp [hx])⟩
  · intro x hx
    have h := hweight x (by simp [hx])
    rw [hw] at h
    have hsign (n : ℕ) : alternate n (-c) = alternate (n + 1) c := by
      induction n with
      | zero => rfl
      | succ n ih => exact congrArg Neg.neg ih
    rw [hsign] at h
    simpa [balanced, (hp x hx).1.ne_empty, ne_of_ssubset (hp x hx).2] using h

private theorem cube_cancel (c : A) (hv : v ⊂ u) :
    (∑ y ∈ u.powerset with v ⊆ y, alternate ((u \ y).card + 1) c) = 0 := by
  obtain ⟨j, hju, hjv⟩ := (ssubset_iff_of_subset hv.1).mp hv
  let b := u.powerset.filter (fun y => v ⊆ y)
  let g := fun y => alternate ((u \ y).card + 1) c
  change ∑ y ∈ b, g y = 0
  rw [← sum_filter_add_sum_filter_not b (fun y => j ∈ y)]
  suffices (∑ y ∈ b with j ∈ y, g y) = ∑ y ∈ b with j ∉ y, -g y by
    rw [this, sum_neg_distrib, neg_add_cancel]
  apply sum_bij (fun y _ => y.erase j)
  · intro y hy
    simp only [b, mem_filter, mem_powerset] at hy ⊢
    exact ⟨⟨(erase_subset _ _).trans hy.1.1, subset_erase.mpr ⟨hy.1.2, hjv⟩⟩, notMem_erase _ _⟩
  · intro y hy z hz h
    simpa only [insert_erase (mem_filter.mp hy).2, insert_erase (mem_filter.mp hz).2]
      using congrArg (insert j) h
  · intro y hy
    simp only [b, mem_filter, mem_powerset] at hy
    refine ⟨insert j y, ?_, erase_insert hy.2⟩
    simp only [b, mem_filter, mem_powerset]
    exact ⟨⟨insert_subset_iff.mpr ⟨hju, hy.1.1⟩, hy.1.2.trans (subset_insert _ _)⟩,
      mem_insert_self _ _⟩
  · intro y hy
    have hjy := (mem_filter.mp hy).2
    have hdiff : u \ y.erase j = insert j (u \ y) := by ext; grind
    simp only [g, hdiff, card_insert_of_notMem (by simp [hjy] : j ∉ u \ y)]
    simp only [alternate, neg_neg]

/-- Conversely, the complete grouped cube with these coefficients attains
the bound. The cancellation direction works in any additive commutative group. -/
theorem inclusion_exclusion (ht : t.Nonempty) (hp : ProperQueries t s)
    (hu : u ⊆ t) (hdeg : u.card = d + 1)
    (hproj : (insert ∅ (insert t s)).image (fun x => x ∩ u) = u.powerset)
    (hinj : Set.InjOn (fun x => x ∩ u) (↑(insert ∅ (insert t s)) : Set (Finset α)))
    (hcopy : ∀ i ∈ t, ∃ j ∈ u, ∀ x ∈ s, i ∈ x ↔ j ∈ x)
    (hw : ∀ x ∈ s, w x = alternate ((u \ x).card + 1) c) :
    Recovers t s w c d ∧ s.card + 2 = 2 ^ (d + 1) := by
  constructor
  · intro r hrt hr hrd
    have hchoice : ∀ i : α, ∃ j : α, i ∈ t → j ∈ u ∧ ∀ x ∈ s, i ∈ x ↔ j ∈ x := by
      intro i
      by_cases hi : i ∈ t
      · obtain ⟨j, hj, h⟩ := hcopy i hi
        exact ⟨j, fun _ => ⟨hj, h⟩⟩
      · exact ⟨i, fun h => (hi h).elim⟩
    obtain ⟨f, hf⟩ := Classical.axiomOfChoice hchoice
    have hv : r.image f ⊂ u := by
      refine Finset.ssubset_iff_subset_ne.mpr ⟨?_, ?_⟩
      · intro j hj
        obtain ⟨i, hi, rfl⟩ := mem_image.mp hj
        exact (hf i (hrt hi)).1
      · have hle : (r.image f).card ≤ r.card := card_image_le
        exact fun h => by rw [h] at hle; omega
    have hne : (r.image f).Nonempty := hr.image f
    have hzero := cube_cancel c hv
    rw [← hproj, sum_filter, sum_image hinj,
      sum_insert (by simp [(endpoints hp).1, Ne.symm ht.ne_empty]),
      sum_insert (endpoints hp).2] at hzero
    have hsum : (∑ x ∈ s, if r.image f ⊆ x ∩ u then
        alternate ((u \ (x ∩ u)).card + 1) c else 0) = moment s w r := by
      rw [moment, sum_filter]
      apply sum_congr rfl
      intro x hx
      have iffsub : r.image f ⊆ x ∩ u ↔ r ⊆ x := by
        constructor
        · intro h i hi
          exact ((hf i (hrt hi)).2 x hx).mpr (mem_inter.mp (h (mem_image_of_mem f hi))).1
        · intro h j hj
          obtain ⟨i, hi, rfl⟩ := mem_image.mp hj
          exact mem_inter.mpr ⟨((hf i (hrt hi)).2 x hx).mp (h hi), (hf i (hrt hi)).1⟩
      have heq : u \ (x ∩ u) = u \ x := by ext; grind
      simp only [iffsub, heq, hw x hx]
    rw [hsum, inter_eq_right.mpr hu] at hzero
    have hz : -c + moment s w r = 0 := by simpa [hne.ne_empty, hv.1, alternate] using hzero
    exact (neg_add_eq_zero.mp hz).symm
  · have h := card_image_of_injOn hinj
    rw [hproj, card_powerset, hdeg,
      card_insert_of_notMem (by simp [(endpoints hp).1, Ne.symm ht.ne_empty]),
      card_insert_of_notMem (endpoints hp).2] at h
    exact h.symm

/-- For every sufficiently large atom set there is a minimum recovery.
Put all surplus atoms in the group of one distinguished pivot. -/
theorem recovery_exists (c : A) (hd : d < t.card) :
    ∃ (s : Finset (Finset α)) (w : Finset α → A),
      ProperQueries t s ∧ Recovers t s w c d ∧ s.card + 2 = 2 ^ (d + 1) := by
  obtain ⟨u, hu, hdeg⟩ := exists_subset_card_eq (show d + 1 ≤ t.card from hd)
  obtain ⟨k, hk⟩ := card_pos.mp (show 0 < u.card by omega)
  let lift := fun y : Finset α => if k ∈ y then y ∪ (t \ u) else y
  have hl (y : Finset α) (hy : y ⊆ u) : lift y ∩ u = y := by
    ext i
    unfold lift
    split <;> grind
  let b := u.powerset.image lift
  let s := (b.erase ∅).erase t
  have hs : ∀ x ∈ s, x ∈ b := fun _ hx => mem_of_mem_erase (mem_of_mem_erase hx)
  have hb : insert ∅ (insert t s) = b := by
    have ht : t ∈ b := by
      refine mem_image.mpr ⟨u, mem_powerset.mpr Subset.rfl, ?_⟩
      simp only [lift, ite_eq_left hk]
      ext; grind
    have h0 : ∅ ∈ b := mem_image.mpr ⟨∅, mem_powerset.mpr (empty_subset _), by simp [lift]⟩
    ext x
    simp only [s, mem_insert, mem_erase]
    grind
  have hp : ProperQueries t s := by
    intro x hx
    have hne := (mem_erase.mp (mem_of_mem_erase hx)).1
    refine ⟨nonempty_iff_ne_empty.mpr hne,
      Finset.ssubset_iff_subset_ne.mpr ⟨?_, (mem_erase.mp hx).1⟩⟩
    obtain ⟨y, hy, rfl⟩ := mem_image.mp (hs x hx)
    have hyu := mem_powerset.mp hy
    unfold lift
    split <;> grind
  refine ⟨s, fun x => alternate ((u \ x).card + 1) c, hp, ?_⟩
  apply inclusion_exclusion ⟨k, hu hk⟩ hp hu hdeg _ _ _ (fun _ _ => rfl)
  · rw [hb]
    ext x
    simp only [b, mem_image, mem_powerset]
    constructor
    · rintro ⟨_, ⟨y, hy, rfl⟩, rfl⟩
      exact inter_subset_right
    · intro hx
      exact ⟨lift x, ⟨x, hx, rfl⟩, hl x hx⟩
  · rw [hb]
    intro x hx y hy hxy
    obtain ⟨a, ha, rfl⟩ := mem_image.mp hx
    obtain ⟨z, hz, rfl⟩ := mem_image.mp hy
    change lift a ∩ u = lift z ∩ u at hxy
    rw [hl a (mem_powerset.mp ha), hl z (mem_powerset.mp hz)] at hxy
    exact congrArg lift hxy
  · intro i hi
    by_cases hiu : i ∈ u
    · exact ⟨i, hiu, fun _ _ => Iff.rfl⟩
    refine ⟨k, hk, fun x hx => ?_⟩
    obtain ⟨y, hy, rfl⟩ := mem_image.mp (hs x hx)
    have hyu := mem_powerset.mp hy
    unfold lift
    split <;> grind

end NormalityChecker.Phase87Reconstruction
