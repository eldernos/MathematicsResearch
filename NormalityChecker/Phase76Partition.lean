module

public import NormalityChecker.Phase75Normal

@[expose] public section

open NormalityChecker

/-!
We index the stages by s = 0, 1, …, so the first stage has j = s+1 = 1. Column i represents positive
label i+1 in A, and piece i+1 in B. Inactive entries have no significance.
-/
open Phase75Bridge Phase75Cancel Phase75Normal NormalityChecker
open Filter Finset
open scoped Topology Classical ComplexConjugate
noncomputable section
namespace NormalityChecker.Phase76Partition

def width (w : ℕ → ℕ) (s : ℕ) := min (s+1) (w (s+1))

structure Picks (K : ℕ → ℕ) where
  rank : ℕ → ℕ → ℕ
  valid : ∀ s i, i < K s → rank s i ∈ choices s
  unique : ∀ s i k, i < K s → k < K s → rank s i = rank s k → i = k

variable {K : ℕ → ℕ} (P : Picks K)

def mark (s i : ℕ) := indexAt (fun t => P.rank t i) s

def col (i : ℕ) : Set ℕ := {m | ∃ s, i < K s ∧ mark P s i = m}

def pool : Set ℕ := {m | ∃ i, m ∈ col P i}

def A : ℕ → Set ℕ
  | 0 => oddTerms \ pool P
  | i+1 => col P i

def B (i : ℕ) : Set ℕ := col P i ∪ ({2*i+1} \ pool P)

def Part (D : ℕ → Set ℕ) : Prop :=
  (∀ i, D i ⊆ oddTerms) ∧ (∀ i, (D i).Infinite) ∧
  (∀ i k m, m ∈ D i → m ∈ D k → i = k) ∧ (⋃ i, D i) = oddTerms

theorem mark_odd (s i : ℕ) : mark P s i ∈ oddTerms :=
  ⟨(Nat.zero_le _).trans_lt (index_above _ _), index_odd _ _⟩

theorem mark_large (s i : ℕ) : tower (s+1) < mark P s i := by
  have h : tower (s+1) ≤ radius s := by
    induction s with
    | zero => decide
    | succ s ih => exact Nat.pow_le_pow_right (by decide) ih
  exact lt_of_lt_of_le ((show tower (s+1) ≤ 8*radius s by omega).trans_lt
    Nat.lt_two_pow_self) (index_lower _ _)

theorem mark_unit (s i : ℕ) : ¬ 3 ∣ mark P s i := by
  obtain ⟨hp,h5,_⟩ := prime_spec s
  have hp3 : ¬ 3 ∣ primeAt s := fun h =>
    (hp.eq_one_or_self_of_dvd 3 h).elim (by omega) (by omega)
  have h3 : Nat.Prime 3 := by decide
  have hd : 3 ∣ 6 * primeAt s * (primeAt s - 1) * P.rank s i :=
    dvd_mul_of_dvd_left (dvd_mul_of_dvd_left (dvd_mul_of_dvd_left (by decide) _) _) _
  intro h
  rcases h3.dvd_mul.mp h with h | h
  · exact hp3 (h3.dvd_of_dvd_pow h)
  · exact h3.not_dvd_one ((Nat.dvd_add_left hd).mp h)

theorem before {s t i k : ℕ} (hi : i < K s) (hk : k < K t) (hst : s < t) :
    mark P s i < mark P t k := by
  let f (r : ℕ) := if r = s then P.rank s i else if r = t then P.rank t k else 0
  have hf (r : ℕ) : f r ∈ choices r := by
    unfold f
    split
    · subst r
      exact P.valid _ _ hi
    split
    · subst r
      exact P.valid _ _ hk
    · exact mem_range.mpr (Nat.succ_pos _)
  simpa only [indexAt, f, ite_true, ite_eq_right hst.ne', mark] using index_strict hf hst

theorem ownership {s t i k : ℕ} (hi : i < K s) (hk : k < K t)
    (he : mark P s i = mark P t k) : s = t ∧ i = k := by
  obtain rfl : s = t := le_antisymm (le_of_not_gt fun h => (before P hk hi h).ne he.symm)
    (le_of_not_gt fun h => (before P hi hk h).ne he)
  have hp := (prime_spec s).2.1
  have hp' : 0 < primeAt s - 1 := by omega
  have hp0 : 0 < primeAt s := by omega
  unfold mark indexAt idx menu at he
  exact ⟨rfl, P.unique s i k hi hk (Nat.eq_of_mul_eq_mul_left (by positivity)
    (Nat.add_left_cancel (Nat.eq_of_mul_eq_mul_left (by positivity) he)))⟩

theorem col_odd (i : ℕ) : col P i ⊆ oddTerms := by
  rintro _ ⟨s,_,rfl⟩
  exact mark_odd P s i

theorem col_unique {m i k : ℕ} (hi : m ∈ col P i) (hk : m ∈ col P k) : i = k := by
  obtain ⟨s,hs,h⟩ := hi
  obtain ⟨t,ht,h'⟩ := hk
  exact (ownership P hs ht (h.trans h'.symm)).2

theorem col_infinite (hg : Tendsto K atTop atTop) (i : ℕ) : (col P i).Infinite := by
  intro h
  obtain ⟨m,hm⟩ := h.bddAbove
  obtain ⟨s,hs,hsm⟩ := ((hg.eventually (eventually_gt_atTop i)).and
    (eventually_ge_atTop m)).exists
  exact (not_lt_of_ge (hm (show mark P s i ∈ col P i from ⟨s,hs,rfl⟩)))
    ((hsm.trans (Nat.le_succ s)).trans_lt
      ((tower_strict.id_le _).trans_lt (mark_large P s i)))

theorem A_part (hg : Tendsto K atTop atTop) : Part (A P) := by
  have ho : ∀ i, A P i ⊆ oddTerms := by
    rintro (_|i)
    · exact Set.sdiff_subset
    · exact col_odd P i
  refine ⟨ho, ?_, ?_, Set.Subset.antisymm (Set.iUnion_subset ho) ?_⟩
  · rintro (_|i)
    · intro h
      obtain ⟨m,hm⟩ := h.bddAbove
      have h3 : 3*(2*m+1) ∈ A P 0 := by
        refine ⟨⟨by omega,(by decide : Odd (3:ℕ)).mul ⟨m,rfl⟩⟩,?_⟩
        rintro ⟨k,s,_,he⟩
        exact mark_unit P s k (he.symm ▸ dvd_mul_right 3 (2*m+1))
      have := hm h3
      omega
    · exact col_infinite P hg i
  · rintro (_|i) (_|k) m hi hk
    · rfl
    · exact (hi.2 ⟨k,hk⟩).elim
    · exact (hk.2 ⟨i,hi⟩).elim
    · exact congrArg Nat.succ (col_unique P hi hk)
  · intro m hm
    by_cases h : m ∈ pool P
    · obtain ⟨i,hi⟩ := h
      exact Set.mem_iUnion.mpr ⟨i+1,hi⟩
    · exact Set.mem_iUnion.mpr ⟨0,hm,h⟩

theorem B_part (hg : Tendsto K atTop atTop) : Part (B P) := by
  have ho : ∀ i, B P i ⊆ oddTerms := by
    rintro i m (h | ⟨h,_⟩)
    · exact col_odd P i h
    · obtain rfl : m = 2*i+1 := h
      exact ⟨by omega,i,rfl⟩
  refine ⟨ho, fun i => (col_infinite P hg i).mono Set.subset_union_left, ?_,
    Set.Subset.antisymm (Set.iUnion_subset ho) ?_⟩
  · rintro i k m (hi | ⟨hi,hi'⟩) (hk | ⟨hk,hk'⟩)
    · exact col_unique P hi hk
    · exact (hk' ⟨i,hi⟩).elim
    · exact (hi' ⟨k,hk⟩).elim
    · change m = 2*i+1 at hi
      change m = 2*k+1 at hk
      omega
  · rintro m ⟨_,i,rfl⟩
    by_cases h : 2*i+1 ∈ pool P
    · obtain ⟨k,hk⟩ := h
      exact Set.mem_iUnion.mpr ⟨k,Or.inl hk⟩
    · exact Set.mem_iUnion.mpr ⟨i,Or.inr ⟨rfl,h⟩⟩

theorem stage_cut {s i : ℕ} {x : ℝ} (h : mark P s i ∈ Icc 1 ⌊x⌋₊)
    (hx : 1 ≤ x) : s+1 < logStar x := by
  have ht : x ≤ (tower (logStar x) : ℝ) := Nat.find_spec (tower_covers x)
  have hm : (mark P s i : ℝ) ≤ x :=
    (Nat.cast_le.mpr (mem_Icc.mp h).2).trans (Nat.floor_le (by linarith))
  exact tower_strict.lt_iff_lt.mp ((mark_large P s i).trans_le
    (by exact_mod_cast hm.trans ht))

theorem col_count (i : ℕ) {x : ℝ} (hx : 1 ≤ x) :
    Phase75Bridge.count (col P i) x ≤ logStar x - 1 := by
  refine le_trans (card_le_card (t := (range (logStar x - 1)).image
    (fun s => mark P s i)) ?_) (card_image_le.trans (card_range _).le)
  intro m hm
  obtain ⟨h,s,_,rfl⟩ := mem_filter.mp hm
  have := stage_cut P h hx
  exact mem_image.mpr ⟨s,mem_range.mpr (by omega),rfl⟩

theorem B_count (i : ℕ) {x : ℝ} (hx : 1 ≤ x) :
    Phase75Bridge.count (B P i) x ≤ max 1 (logStar x) := by
  let C := (Icc 1 ⌊x⌋₊).filter (· ∈ col P i)
  have hc : C.card ≤ logStar x - 1 := col_count P i hx
  refine le_trans (card_le_card (t := insert (2*i+1) C) ?_)
    ((card_insert_le _ _).trans (by omega))
  intro m hm
  obtain ⟨h,h' | ⟨h',_⟩⟩ := mem_filter.mp hm
  · exact mem_insert_of_mem (mem_filter.mpr ⟨h,h'⟩)
  · exact mem_insert.mpr (Or.inl h')

variable {w : ℕ → ℕ}

theorem pool_count (Q : Picks (width w)) (hw : Monotone w) {x : ℝ} (hx : 1 ≤ x) :
    Phase75Bridge.count (pool Q) x ≤ logStar x * w (max 1 (logStar x)) := by
  let C := range (logStar x) ×ˢ range (w (max 1 (logStar x)))
  refine le_trans (card_le_card (t := C.image fun q => mark Q q.1 q.2) ?_)
    (card_image_le.trans (by simp [C]))
  intro m hm
  obtain ⟨h,i,s,hi,rfl⟩ := mem_filter.mp hm
  have ht := stage_cut Q h hx
  have hi' := (lt_min_iff.mp hi).2
  exact mem_image.mpr ⟨(s,i),mem_product.mpr ⟨mem_range.mpr (by dsimp; omega),
    mem_range.mpr (hi'.trans_le (hw (by omega)))⟩,rfl⟩

theorem wide (hw : Tendsto w atTop atTop) : Tendsto (width w) atTop atTop := by
  refine tendsto_atTop.2 fun n => ?_
  obtain ⟨s,hs⟩ := eventually_atTop.1 (hw.eventually (eventually_ge_atTop n))
  filter_upwards [eventually_ge_atTop (max s n)] with t ht
  exact le_min (by omega) (hs (t+1) (by omega))

theorem radius_room (s : ℕ) : 2*s + 32 ≤ radius s := by
  induction s with
  | zero => exact le_rfl
  | succ s ih =>
    have := growth (radius_ge s)
    rw [radius]
    omega

theorem menu_room (s : ℕ) : 2*(s+1) ≤ (choices s).card := by
  have hp := (prime_spec s).2.1
  have hr := radius_room s
  have h := entries_card hp (show 1 ≤ radius s by omega)
  have hl : 12 * (s+1) ≤ primeAt s ^ (2*radius s-2) := by
    calc
      _ ≤ 4 * (2*radius s-4) := by omega
      _ ≤ 2^2 * 2^(2*radius s-4) := Nat.mul_le_mul_left 4 Nat.lt_two_pow_self.le
      _ = 2^(2*radius s-2) := by rw [← pow_add, show 2+(2*radius s-4) = 2*radius s-2 by omega]
      _ ≤ _ := Nat.pow_le_pow_left (by omega) _
  unfold choices
  omega

def firstRanks (hk : ∀ s, K s ≤ s+1) : Picks K where
  rank := fun _ i => i
  valid := by
    intro s i hi
    have h := menu_room s
    have hi' := hi.trans_le (hk s)
    unfold choices entries at *
    rw [card_range] at h
    exact mem_range.mpr (by omega)
  unique := fun _ _ _ _ _ h => h

theorem sub_summable {U : Set ℕ} (hU : U ⊆ oddTerms) :
    Summable (fun m : U => term m.val) := by
  let f : U → oddTerms := fun m => ⟨m.val,hU m.property⟩
  have hf : Function.Injective f := fun _ _ h => Subtype.ext (congrArg (fun u : oddTerms => u.val) h)
  have hs := taylor.summable.comp_injective hf
  change Summable (fun m : U => term m.val) at hs
  exact hs

theorem regroup (D : ℕ → Set ℕ) (ho : ∀ i, D i ⊆ oddTerms)
    (hu : ∀ i k m, m ∈ D i → m ∈ D k → i = k) :
    HasSum (fun i => subsum (D i)) (subsum (⋃ i, D i)) := by
  let f : (Σ i, ↥(D i)) → ↥(⋃ i, D i) :=
    fun p => ⟨p.2.val, Set.mem_iUnion.mpr ⟨p.1,p.2.property⟩⟩
  have hf : Function.Bijective f := by
    constructor
    · rintro ⟨i,m,hi⟩ ⟨k,n,hk⟩ he
      obtain rfl : m = n := congrArg Subtype.val he
      obtain rfl := hu i k m hi hk
      rfl
    · rintro ⟨m,h⟩
      obtain ⟨i,hi⟩ := Set.mem_iUnion.mp h
      exact ⟨⟨i,m,hi⟩,rfl⟩
  have hh := (Equiv.ofBijective f hf).hasSum_iff.mpr
    (sub_summable (Set.iUnion_subset ho)).hasSum
  exact hh.sigma fun i => (sub_summable (ho i)).hasSum

variable {D : ℕ → Set ℕ}

theorem total (hD : Part D) : HasSum (fun i => subsum (D i)) (Real.log 2) := by
  have h := regroup D hD.1 hD.2.2.1
  rw [hD.2.2.2,show subsum oddTerms = Real.log 2 from taylor.tsum_eq] at h
  exact h

theorem pos (hD : Part D) (i : ℕ) : 0 < subsum (D i) :=
  Phase75Normal.positive (hD.1 i) (hD.2.1 i).nonempty

def flag (S : Set ℕ) (i : ℕ) : ℤ := if i ∈ S then 1 else 0

theorem union_sum (hD : Part D) (S : Set ℕ) :
    subsum (⋃ i ∈ S, D i) = ∑' i, (flag S i : ℝ) * subsum (D i) := by
  let F (i : ℕ) := if i ∈ S then D i else ∅
  have h (i : ℕ) : F i ⊆ D i := by by_cases hi : i ∈ S <;> simp [F,hi]
  have h' : (⋃ i, F i) = ⋃ i ∈ S, D i := by
    ext m
    simp [F]
  have hf := regroup F (fun i => (h i).trans (hD.1 i))
    (fun i k m hi hk => hD.2.2.1 i k m (h i hi) (h k hk))
  rw [← h',← hf.tsum_eq]
  apply tsum_congr
  intro i
  by_cases hi : i ∈ S
  · simp [F,flag,hi]
  · simp [F,flag,hi,subsum]

theorem abs_cast {a : ℤ} {L : ℕ} (ha : a.natAbs ≤ L) : |(a:ℝ)| ≤ L := by
  rw [← Int.cast_abs,← Nat.cast_natAbs]
  exact Nat.cast_le.mpr ha

def Bounded (c : ℕ → ℤ) : Prop := ∃ L : ℕ, ∀ i, (c i).natAbs ≤ L

def diff (c : ℕ → ℤ) (i : ℕ) := c (i+1) - c 0

theorem diff_bound {c : ℕ → ℤ} (hc : Bounded c) : Bounded (diff c) := by
  obtain ⟨L,hL⟩ := hc
  refine ⟨2*L,fun i => ?_⟩
  unfold diff
  have := hL (i+1)
  have := hL 0
  omega

theorem weighted {c : ℕ → ℤ} (hc : Bounded c) (hD : Part D) :
    Summable (fun i => (c i : ℝ) * subsum (D i)) := by
  obtain ⟨L,hL⟩ := hc
  refine Summable.of_norm_bounded ((total hD).summable.mul_left (L:ℝ)) ?_
  intro i
  rw [Real.norm_eq_abs,abs_mul,abs_of_pos (pos hD i)]
  exact mul_le_mul_of_nonneg_right (abs_cast (hL i)) (pos hD i).le

theorem reduce {c : ℕ → ℤ} (hc : Bounded c) (hD : Part D) :
    (∑' i, (c i : ℝ) * subsum (D i)) =
      (c 0 : ℝ) * Real.log 2 + ∑' i, (diff c i : ℝ) * subsum (D (i+1)) := by
  have h := (weighted hc hD).sub ((total hD).summable.mul_left (c 0:ℝ))
  rw [← sub_eq_iff_eq_add',← (total hD).tsum_eq,← tsum_mul_left,
    ← (weighted hc hD).tsum_sub ((total hD).summable.mul_left _),h.tsum_eq_zero_add]
  simp [diff,sub_mul]

abbrev Cell (K : ℕ → ℕ) (r : ℕ) := Σ s, Fin (K (s+r))

def loc (r : ℕ) (p : Cell K r) := mark P (p.1+r) p.2.val

theorem loc_inj (r : ℕ) : Function.Injective (loc P r) := by
  rintro ⟨s,i,hi⟩ ⟨t,k,hk⟩ he
  obtain ⟨h,h'⟩ := ownership P hi hk he
  obtain rfl := Nat.add_right_cancel h
  subst k
  rfl

def entry (c : ℕ → ℤ) (r : ℕ) (p : Cell K r) : ℝ :=
  (c p.2.val : ℝ) * term (loc P r p)

def batch (c : ℕ → ℤ) (s : ℕ) : ℝ :=
  ∑ i : Fin (K s), (c i.val : ℝ) * term (mark P s i.val)

set_option maxHeartbeats 600000 in
theorem entries_sum {c : ℕ → ℤ} (hc : Bounded c) (r : ℕ) :
    Summable (entry P c r) := by
  let f : Cell K r → oddTerms := fun p => ⟨loc P r p,mark_odd P _ _⟩
  have hf : Function.Injective f := fun _ _ h => loc_inj P r (congrArg
    (fun m : oddTerms => m.val) h)
  have ht := taylor.summable.comp_injective hf
  change Summable (fun p : Cell K r => term (loc P r p)) at ht
  obtain ⟨L,hL⟩ := hc
  refine Summable.of_norm_bounded (ht.mul_left (L:ℝ)) ?_
  intro p
  have hm : 0 < loc P r p := (mark_odd P _ _).1
  have hp : 0 ≤ term (loc P r p) := by unfold term; positivity
  rw [entry,Real.norm_eq_abs,abs_mul,abs_of_nonneg hp]
  exact mul_le_mul_of_nonneg_right (abs_cast (hL _)) hp

def reindex (p : Cell K 0) : Σ i, ↥(col P i) :=
  ⟨p.2.val,loc P 0 p,p.1,p.2.isLt,rfl⟩

theorem reindex_bij : Function.Bijective (reindex P) := by
  constructor
  · exact fun _ _ h => loc_inj P 0 (congrArg (fun p : Σ i, ↥(col P i) => p.2.val) h)
  · rintro ⟨i,m,s,hs,rfl⟩
    exact ⟨⟨s,i,hs⟩,rfl⟩

theorem by_stage {c : ℕ → ℤ} (hc : Bounded c) :
    HasSum (batch P c) (∑' i, (c i:ℝ) * subsum (col P i)) := by
  let g : (Σ i, ↥(col P i)) → ℝ := fun p => (c p.1:ℝ) * term p.2.val
  let e := Equiv.ofBijective _ (reindex_bij P)
  have hs := entries_sum P hc 0
  have hg : Summable g := e.summable_iff.mp hs
  have he : ∑' p, entry P c 0 p = ∑' p, g p := e.tsum_eq g
  rw [hg.tsum_sigma] at he
  simp only [g,tsum_mul_left] at he
  have hh : HasSum (entry P c 0) (∑' i, (c i:ℝ) * subsum (col P i)) :=
    hs.hasSum_iff.mpr he
  exact hh.sigma fun s => hasSum_fintype _

def full (x : ℝ) (c : ℕ → ℤ) : ℝ := x + ∑' i, (c i:ℝ) * subsum (col P i)

def partialValue (x : ℝ) (c : ℕ → ℤ) (r : ℕ) : ℝ :=
  x + ∑ s ∈ range r, batch P c s

theorem tail {c : ℕ → ℤ} {r : ℕ} (hc : ∀ i, (c i).natAbs ≤ radius r) (x : ℝ) :
    |full P x c - partialValue P x c r| ≤ 4 / (2:ℝ)^lower r := by
  have hb : Bounded c := ⟨_,hc⟩
  have hs := entries_sum P hb r
  have he : (∑' p, entry P c r p) = ∑' s, batch P c (s+r) := by
    rw [hs.tsum_sigma]
    exact tsum_congr fun s => tsum_fintype _
  rw [full,partialValue,add_sub_add_left_eq_sub,← (by_stage P hb).tsum_eq,
    ← (by_stage P hb).summable.sum_add_tsum_nat_add r,add_sub_cancel_left,← he,
    ← Real.norm_eq_abs]
  have hm (p : Cell K r) : lower r ≤ loc P r p :=
    (lower_strict.monotone (Nat.le_add_left r p.1)).trans (index_lower (fun t => P.rank t p.2.val) (p.1+r))
  let f (p : Cell K r) := loc P r p - lower r
  have hf : Function.Injective f := by
    intro p q heq
    apply loc_inj P r
    unfold f at heq
    have := hm p
    have := hm q
    omega
  have hg := (summable_geometric_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2)
    (by norm_num)).mul_left (2 / (2:ℝ)^lower r)
  refine (norm_tsum_le_tsum_norm hs.norm).trans ((Summable.tsum_le_tsum_of_inj
    f hf (fun _ _ => by positivity) ?_ hs.norm hg).trans ?_)
  · intro p
    have hl : radius r ≤ loc P r p := le_trans (b := lower r)
      ((show radius r ≤ 8 * radius r by omega).trans Nat.lt_two_pow_self.le) (hm p)
    have hm0 : 0 < (loc P r p : ℝ) := by exact_mod_cast (show 0 < loc P r p from
      (mark_odd P _ _).1)
    rw [entry,Real.norm_eq_abs,abs_mul,abs_of_nonneg (by unfold term; positivity :
      0 ≤ term (loc P r p))]
    calc
      _ ≤ (loc P r p : ℝ) * term (loc P r p) :=
        mul_le_mul_of_nonneg_right (abs_cast ((hc _).trans hl)) (by unfold term; positivity)
      _ = 2 / (3:ℝ)^loc P r p := by unfold term; field_simp
      _ ≤ 2 / (2:ℝ)^loc P r p := by gcongr; norm_num
      _ = _ := by
        rw [show loc P r p = lower r + f p from (Nat.add_sub_of_le (hm p)).symm,
          pow_add,div_pow]
        ring
  · rw [tsum_mul_left,tsum_geometric_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)]
    ring_nf
    exact le_rfl

/-- Only the finite coordinates strictly below next stage's width may be nonzero.
The active witness must already occur at the current stage. -/
def Grid (X : ℕ → ℝ) : Prop :=
  ∀ᶠ j in atTop, ∀ k b h i, InScope j k b h i →
    ∀ a : ℕ → ℤ, (∀ l, (a l).natAbs ≤ radius j) →
      (∀ l ≥ K (j+1), a l = 0) → (∃ l < K j, a l ≠ 0) →
    ∀ r : ℕ, 1 ≤ r → r ≤ radius j →
      ‖∑ n ∈ range (r*2^k/radius j),
        wave b h (2^k) (partialValue P (X (i-1)) a (j+2)) n‖ /
        (↑(2^k : ℕ) : ℝ) ≤ 3 / radius j

variable {X : ℕ → ℝ} {j k b h i : ℕ} {c : ℕ → ℤ}

theorem shell_bound (hm : Monotone K) (ha : InScope j k b h i)
    (hc : ∀ l, (c l).natAbs ≤ radius j) (hnz : ∃ l < K j, c l ≠ 0)
    (hg : ∀ a : ℕ → ℤ, (∀ l, (a l).natAbs ≤ radius j) →
      (∀ l ≥ K (j+1), a l = 0) → (∃ l < K j, a l ≠ 0) →
      ∀ r : ℕ, 1 ≤ r → r ≤ radius j →
      ‖∑ n ∈ range (r*2^k/radius j),
        wave b h (2^k) (partialValue P (X (i-1)) a (j+2)) n‖ /
        (↑(2^k : ℕ) : ℝ) ≤ 3 / radius j)
    (N : ℕ) (hn : N ≤ 2^k) :
    ‖∑ n ∈ range N, wave b h (2^k) (full P (X (i-1)) c) n‖ ≤
      6 / (radius j:ℝ) * (2:ℝ)^k := by
  let a (l : ℕ) := if l < K (j+1) then c l else 0
  have he : partialValue P (X (i-1)) a (j+2) = partialValue P (X (i-1)) c (j+2) := by
    unfold partialValue
    congr 1
    refine sum_congr rfl fun s hs => ?_
    unfold batch
    refine sum_congr rfl fun l _ => ?_
    have hsl := mem_range.mp hs
    simp [a,l.isLt.trans_le (hm (show s ≤ j+1 by omega))]
  obtain ⟨l,hl,hl'⟩ := hnz
  have htest := hg a (fun u => by unfold a; split; exact hc u; simp)
    (fun u hu => by simp [a,not_lt.mpr hu])
    ⟨l,hl,by simp [a,hl.trans_le (hm (Nat.le_succ j)),hl']⟩
  rw [he] at htest
  have hr := radius_ge j
  have hr0 : (0:ℝ) < radius j := by exact_mod_cast (show 0 < radius j by omega)
  have htt (n : ℕ) (hn' : n < 2^k) :
      ‖wave b h (2^k) (full P (X (i-1)) c) n -
        wave b h (2^k) (partialValue P (X (i-1)) c (j+2)) n‖ ≤ 1 / (radius j:ℝ) := by
    apply wave_change (by omega)
    have htail := tail P (r := j+2)
      (fun u => (hc u).trans (radius_strict.monotone (by omega))) (X (i-1))
    refine le_trans (mul_le_mul_of_nonneg_left htail (by positivity)) ?_
    rw [← mul_div_assoc,div_le_iff₀ (by positivity),one_mul]
    have hd : 64 * (radius j:ℝ) * h * (b:ℝ)^(2^k+n) ≤ 2^lower (j+2) := by
      exact_mod_cast phase_room ha hn'
    linarith
  refine (Phase75Gram.grid_to_shell (2^k) (radius j) (by positivity) (by omega)
    _ _ _ _ (by positivity) (by positivity) (fun n _ => (wave_norm _ _ _ _ n).le)
    htt htest N hn).trans ?_
  have hM : (radius j : ℝ) ≤ (↑(2^k : ℕ) : ℝ) := by
    have hk := ha.1.1
    exact_mod_cast (le_trans (by nlinarith : radius j ≤ k) Nat.lt_two_pow_self.le)
  have h1 := one_div_le_one_div_of_le hr0 hM
  rw [Nat.cast_pow,Nat.cast_ofNat] at h1 ⊢
  apply mul_le_mul_of_nonneg_right _ (by positivity)
  simp only [div_eq_mul_inv] at h1 ⊢
  linarith only [h1]

theorem limit (hm : Monotone K) (hk : Tendsto K atTop atTop) (hg : Grid P X)
    (hc : Bounded c) (hnz : ∃ l, c l ≠ 0) (i : ℕ) (hb : 3 ≤ b) (h3 : 3 ∣ b)
    (hh : 1 ≤ h) :
    Tendsto (fun N : ℕ =>
      (∑ n ∈ range N, E ((h:ℝ) * (b:ℝ)^n * full P (X i) c)) / (N:ℂ)) atTop (𝓝 0) := by
  apply Phase75Gram.dyadic_limit (fun n => E ((h:ℝ) * (b:ℝ)^n * full P (X i) c))
  intro ε hε
  obtain ⟨t,ht⟩ := exists_nat_gt (6 / ε)
  obtain ⟨p,hbp,hp⟩ := Nat.exists_infinite_primes (b+1)
  obtain ⟨L,hL⟩ := hc
  obtain ⟨l,hl⟩ := hnz
  obtain ⟨s,hs⟩ := eventually_atTop.1 ((hg.and (hk.eventually (eventually_gt_atTop l))).and
    (eventually_ge_atTop (t+p+h+i+1+L)))
  refine ⟨16 * radius s ^ 2, ?_⟩
  intro k hkk N hn
  obtain ⟨j,hsj,hlo,hhi⟩ := stage_cover hkk
  obtain ⟨⟨hgrid,hjl⟩,hj⟩ := hs j hsj
  have hsr := hj.trans (radius_strict.id_le j)
  have hpp : p ≤ primeAt j := Nat.le_findGreatest (by omega : p ≤ radius j) hp
  have ha : InScope j k b h (i+1) :=
    ⟨⟨hlo,hhi⟩,⟨by omega,hb,h3⟩,⟨hh,by omega⟩,by omega,by omega⟩
  have H := shell_bound P (X := X) hm ha (fun u => (hL u).trans (by omega))
    ⟨l,hjl,hl⟩ (hgrid _ _ _ _ ha) N hn
  refine H.trans (mul_le_mul_of_nonneg_right ?_ (by positivity))
  have htr : (t:ℝ) ≤ radius j := by exact_mod_cast (show t ≤ radius j by omega)
  have hr : (0:ℝ) < radius j := by exact_mod_cast (show 0 < radius j by omega)
  rw [div_le_iff₀ hr,mul_comm]
  exact (div_le_iff₀ hε).mp (ht.le.trans htr)

theorem normal (hm : Monotone K) (hk : Tendsto K atTop atTop) (hg : Grid P X)
    (hc : Bounded c) (hnz : ∃ l, c l ≠ 0) (i : ℕ) (hb : 3 ≤ b) (h3 : 3 ∣ b) :
    NormalIn b (full P (X i) c) := by
  apply normal_of_fourier (by omega)
  intro a ha
  obtain ⟨d,hd⟩ := Int.eq_nat_or_neg a
  have hpos : 1 ≤ d := by omega
  have H := limit P hm hk hg hc hnz i hb h3 hpos
  unfold NormalityChecker.mean
  simp only [phase,mul_assoc,E] at H ⊢
  rcases hd with hd | hd
  · simpa only [hd,Int.cast_natCast] using H
  · have H' := (limit P hm hk hg hc hnz i hb h3 hpos).star
    change Tendsto (fun N : ℕ =>
      conj ((∑ n ∈ range N, E ((d:ℝ) * (b:ℝ)^n * full P (X i) c)) / (N:ℂ)))
      atTop (𝓝 (conj (0:ℂ))) at H'
    simp only [map_div₀,map_sum,map_natCast,map_zero,← E_neg] at H'
    simpa only [hd,Int.cast_neg,Int.cast_natCast,neg_mul,E,mul_assoc] using H'

theorem forms (hm : Monotone K) (hk : Tendsto K atTop atTop) (hg : Grid P X)
    {x : ℝ} (hx : ∀ z : ℤ, ∃ i, X i = x + z * Real.log 2)
    (hc : Bounded c) (hnz : ∃ l, c l ≠ c 0) (hb : 3 ≤ b) (h3 : 3 ∣ b) :
    NormalIn b (x + ∑' i, (c i:ℝ) * subsum (A P i)) := by
  obtain ⟨i,hi⟩ := hx (c 0)
  obtain ⟨_|l,hl⟩ := hnz
  · exact (hl rfl).elim
  have H := normal P hm hk hg (diff_bound hc) ⟨l,sub_ne_zero.mpr hl⟩ i hb h3
  rw [reduce hc (A_part P hk),← add_assoc,← hi]
  exact H

theorem proper_unions (hm : Monotone K) (hk : Tendsto K atTop atTop) (hg : Grid P X)
    (hx : ∀ z : ℤ, ∃ i, X i = (z:ℝ) * Real.log 2)
    (S : Set ℕ) (hne : S.Nonempty) (hp : S ≠ Set.univ) (hb : 3 ≤ b) (h3 : 3 ∣ b) :
    NormalIn b (subsum (⋃ i ∈ S, A P i)) := by
  have hf : Bounded (flag S) := by
    refine ⟨1,fun i => ?_⟩
    unfold flag
    split <;> decide
  have hnz : ∃ i, flag S i ≠ flag S 0 := by
    by_cases h : 0 ∈ S
    · obtain ⟨i,hi⟩ := Set.nonempty_compl.mpr hp
      exact ⟨i,by simp [flag,h,show i ∉ S from hi]⟩
    · obtain ⟨i,hi⟩ := hne
      exact ⟨i,by simp [flag,h,hi]⟩
  rw [union_sum (A_part P hk)]
  simpa only [zero_add] using forms P hm hk hg (x := 0)
    (by simpa only [zero_add] using hx) hf hnz hb h3

theorem width_mono (hw : Monotone w) : Monotone (width w) := by
  intro s t h
  exact min_le_min (Nat.succ_le_succ h) (hw (Nat.succ_le_succ h))

theorem A_budgets (Q : Picks (width w)) (hw : Monotone w) (x : ℝ) (hx : 1 ≤ x) :
    (∀ i, Phase75Bridge.count (A Q (i+1)) x ≤ logStar x) ∧
    Phase75Bridge.count (⋃ i, A Q (i+1)) x ≤ logStar x * w (max 1 (logStar x)) := by
  have he : (⋃ i, A Q (i+1)) = pool Q := by ext m; simp [A,pool]
  rw [he]
  exact ⟨fun i => (col_count Q i hx).trans (Nat.sub_le _ _),pool_count Q hw hx⟩

def enlarge (X : ℕ → ℝ) (n : ℕ) :=
  X (Nat.unpair n).1 + ((Equiv.intEquivNat.symm (Nat.unpair n).2 : ℤ):ℝ) * Real.log 2

theorem covers (X : ℕ → ℝ) (i : ℕ) (z : ℤ) :
    ∃ n, enlarge X n = X i + z * Real.log 2 :=
  ⟨Nat.pair i (Equiv.intEquivNat z),by simp [enlarge]⟩

/-- One finite-grid selection for one enlarged countable input family is
sufficient. Neither the partition nor the estimate depends on the union. -/
theorem A_if_grid (hw : Monotone w) (ht : Tendsto w atTop atTop)
    (hz : ∃ i, X i = 0) (hgrid : ∃ Q : Picks (width w), Grid Q (enlarge X)) :
    ∃ D : ℕ → Set ℕ, Part D ∧ (∀ i, 0 < subsum (D i)) ∧
      HasSum (fun i => subsum (D i)) (Real.log 2) ∧
      (∀ x : ℝ, 1 ≤ x → (∀ i, Phase75Bridge.count (D (i+1)) x ≤ logStar x) ∧
        Phase75Bridge.count (⋃ i, D (i+1)) x ≤ logStar x * w (max 1 (logStar x))) ∧
      (∀ c : ℕ → ℤ, Bounded c → Summable (fun i => (c i:ℝ) * subsum (D i))) ∧
      (∀ c : ℕ → ℤ, Bounded c → (∃ l, c l ≠ c 0) →
        ∀ i b : ℕ, 3 ≤ b → 3 ∣ b → NormalIn b (X i + ∑' l, (c l:ℝ) * subsum (D l))) ∧
      (∀ S : Set ℕ, S.Nonempty → S ≠ Set.univ → ∀ b : ℕ, 3 ≤ b → 3 ∣ b →
        NormalIn b (subsum (⋃ i ∈ S, D i))) := by
  obtain ⟨Q,hQ⟩ := hgrid
  have hD := A_part Q (wide ht)
  obtain ⟨i,hi⟩ := hz
  refine ⟨A Q,hD,pos hD,total hD,A_budgets Q hw,fun _ hc => weighted hc hD,
    fun _ hc hn u _ hb h3 => forms Q (width_mono hw) (wide ht) hQ (covers X u) hc hn hb h3,
    fun S hne hp _ hb h3 => proper_unions Q (width_mono hw) (wide ht) hQ ?_ S hne hp hb h3⟩
  simpa only [hi,zero_add] using covers X i

theorem sparse_exists (hw : Monotone w) (ht : Tendsto w atTop atTop) :
    ∃ Q : Picks (width w), Part (A Q) ∧
      (∀ s i, i < width w s → Q.rank s i % width w s = i) ∧
      (∀ x : ℝ, 1 ≤ x → (∀ i, Phase75Bridge.count (A Q (i+1)) x ≤ logStar x) ∧
        Phase75Bridge.count (pool Q) x ≤ logStar x * w (max 1 (logStar x))) := by
  let Q : Picks (width w) := firstRanks (fun _ => min_le_left _ _)
  exact ⟨Q,A_part Q (wide ht),fun _ _ hi => Nat.mod_eq_of_lt hi,
    fun x hx => ⟨(A_budgets Q hw x hx).1,pool_count Q hw hx⟩⟩

def stair (s : ℕ) := s+1

theorem stair_top : Tendsto stair atTop atTop :=
  tendsto_atTop.2 fun m => (eventually_ge_atTop m).mono fun _ h => h.trans (Nat.le_succ _)

theorem late (s i : ℕ) : 2*s + 1 < mark P s i := by
  have h := radius_room s
  exact lt_of_lt_of_le ((show 2*s+1 ≤ 8*radius s by omega).trans_lt Nat.lt_two_pow_self)
    (index_lower (fun t => P.rank t i) s)

variable (Q : Picks stair)

theorem repaired (i : ℕ) :
    B Q i = if ∃ k < i, 2*i+1 ∈ col Q k then col Q i else insert (2*i+1) (col Q i) := by
  have he : 2*i+1 ∈ pool Q ↔ ∃ k < i, 2*i+1 ∈ col Q k := by
    constructor
    · rintro ⟨k,s,hs,he⟩
      have hl := late Q s k
      unfold stair at hs
      exact ⟨k,by omega,s,hs,he⟩
    · rintro ⟨k,_,hk⟩
      exact ⟨k,hk⟩
  simp only [← he]
  ext m
  by_cases hm : m = 2*i+1
  · subst m
    by_cases h : 2*i+1 ∈ pool Q <;> simp [B,h]
  · by_cases h : 2*i+1 ∈ pool Q <;> simp [B,h,hm]

theorem repair_rat (i : ℕ) : ∃ q : ℚ, subsum (B Q i) = subsum (col Q i) + q ∧
    (q = 0 ∨ q = 2 / (((2*i+1:ℕ):ℚ) * 3^(2*i+1))) := by
  rw [repaired]
  split
  · exact ⟨0,by simp,Or.inl rfl⟩
  · have h : 2*i+1 ∉ col Q i := by
      rintro ⟨s,hs,he⟩
      have := late Q s i
      unfold stair at hs
      omega
    let m := 2*i+1
    have ho : ({m} : Set ℕ) ⊆ oddTerms := Set.singleton_subset_iff.mpr ⟨by unfold m; omega,i,rfl⟩
    have hd : Disjoint ({m} : Set ℕ) (col Q i) := Set.disjoint_singleton_left.mpr h
    have he : subsum {m} = term m := by
      rw [← Finset.coe_singleton,subsum]
      exact (Finset.tsum_subtype {m} term).trans (sum_singleton _ _)
    refine ⟨2 / ((m:ℚ)*3^m),?_,Or.inr rfl⟩
    change subsum ({m} ∪ col Q i) = _
    have hsum : subsum ({m} ∪ col Q i) = subsum {m} + subsum (col Q i) :=
      Summable.tsum_union_of_disjoint (f := term) hd (sub_summable ho) (sub_summable (col_odd Q i))
    rw [hsum,he,add_comm]
    push_cast
    rfl

def allRanks : Picks (fun s => (choices s).card) where
  rank := fun _ i => i
  valid := by
    intro s i hi
    unfold choices entries at hi ⊢
    rw [card_range] at hi
    exact mem_range.mpr hi
  unique := fun _ _ _ _ _ h => h

theorem lt_size {s t : ℕ} (ht : t ∈ choices s) : t < (choices s).card := by
  unfold choices entries at ht ⊢
  rw [card_range]
  exact mem_range.mp ht

def remaining (s i : ℕ) : Finset ℕ := choices s \ (range i).image (Q.rank s)

theorem half_menu {s i : ℕ} (hi : i ≤ s) :
    (choices s).card ≤ 2 * (remaining Q s i).card := by
  have hsub : (range i).image (Q.rank s) ⊆ choices s := by
    intro t ht
    obtain ⟨k,hk,rfl⟩ := mem_image.mp ht
    exact Q.valid s k ((mem_range.mp hk).trans_le (hi.trans (Nat.le_succ s)))
  have hm := menu_room s
  have he := card_sdiff_add_card_eq_card hsub
  have hb := (card_image_le (s := range i) (f := Q.rank s)).trans (card_range i).le
  unfold remaining
  omega

theorem remaining_iff {s i t : ℕ} (hi : i ≤ s) :
    t ∈ remaining Q s i ↔ t ∈ choices s ∧ ∀ k < i, mark allRanks s t ∉ B Q k := by
  unfold remaining
  refine Finset.mem_sdiff.trans ?_
  refine and_congr_right fun ht => ?_
  constructor
  · intro h k hk hmem
    rcases hmem with ⟨r,hr,he⟩ | ⟨he,_⟩
    · have he' : mark allRanks r (Q.rank r k) = mark allRanks s t := he
      obtain ⟨rfl,hk'⟩ := ownership allRanks (lt_size (Q.valid r k hr)) (lt_size ht) he'
      exact h (mem_image.mpr ⟨k,mem_range.mpr hk,hk'⟩)
    · change mark allRanks s t = 2*k+1 at he
      have := late allRanks s t
      omega
  · intro h hmem
    obtain ⟨k,hk,rfl⟩ := mem_image.mp hmem
    have hki := mem_range.mp hk
    exact h k hki (Or.inl ⟨s,hki.trans_le (hi.trans (Nat.le_succ s)),rfl⟩)

theorem B_result :
    Part (B Q) ∧ (∀ i, 0 < subsum (B Q i)) ∧
    HasSum (fun i => subsum (B Q i)) (Real.log 2) ∧
    (∀ i x, 1 ≤ x → Phase75Bridge.count (B Q i) x ≤ max 1 (logStar x)) ∧
    (∀ i, ∃ q : ℚ, subsum (B Q i) = subsum (col Q i) + q ∧
      (q = 0 ∨ q = 2 / (((2*i+1:ℕ):ℚ) * 3^(2*i+1)))) := by
  have hD := B_part Q stair_top
  exact ⟨hD,pos hD,total hD,fun i _ hx => B_count Q i hx,repair_rat Q⟩

end NormalityChecker.Phase76Partition
