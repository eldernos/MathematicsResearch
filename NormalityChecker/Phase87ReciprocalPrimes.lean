module

public import NormalityChecker.Phase87ReciprocalPools

/-! # The aligned prime pools with a fixed number of free trailing digits -/

@[expose] public section

noncomputable section

set_option autoImplicit false

open MeasureTheory Finset

namespace NormalityChecker.Phase87Reciprocal

attribute [local instance] Pools.ordersSpace Pools.ordersSingleton

/-- The external bounded-span hypothesis. -/
def PrimeTriples : Prop :=
  ∀ L : ℕ, ∃ p q r : ℕ, L ≤ p ∧ p.Prime ∧ q.Prime ∧ r.Prime ∧
    p < q ∧ q < r ∧ r - p ≤ 398130

/-- Short primes are grouped by length. Longer primes are grouped by
their quotient upon deleting the last `d` digits. Label `d` is unused. -/
def label (b d p : ℕ) := if p < b ^ d then Nat.log b p else d + p / b ^ d

def lengthAt (b d i : ℕ) := (if i < d then i else d + Nat.log b (i - d)) + 1

theorem label_length {b d p : ℕ} (hb : 2 ≤ b) (hp : p.Prime) :
    lengthAt b d (label b d p) = Phase78PrimeBlocks.blockLen b p := by
  unfold lengthAt label Phase78PrimeBlocks.blockLen
  split_ifs with h h' h''
  · rfl
  · exact (h' (Nat.log_lt_of_lt_pow hp.ne_zero h)).elim
  · exact (h''.not_ge (Nat.le_add_right _ _)).elim
  · have hlog := Nat.log_mono_right (b := b) (not_lt.mp h)
    rw [Nat.log_pow hb] at hlog
    rw [Nat.add_sub_cancel_left, Nat.log_div_base_pow]
    omega

/-- Label order preserves the prime order between pools. -/
theorem label_mono {b d p q : ℕ} (hp : p.Prime) (hpq : p ≤ q) :
    label b d p ≤ label b d q := by
  unfold label
  split_ifs with h h' h''
  · exact Nat.log_mono_right hpq
  · exact (Nat.log_lt_of_lt_pow hp.ne_zero h).le.trans (Nat.le_add_right _ _)
  · exact (h (hpq.trans_lt h'')).elim
  · exact Nat.add_le_add_left (Nat.div_le_div_right hpq) _

/-- An explicit finite enumeration bound, also for the short length classes. -/
def primesAt (b d i : ℕ) : Finset ℕ :=
  {p ∈ range ((i + 1) * b ^ d) | p.Prime ∧ label b d p = i}

theorem mem_primesAt {b d p i : ℕ} (hb : 2 ≤ b) :
    p ∈ primesAt b d i ↔ p.Prime ∧ label b d p = i := by
  simp only [primesAt, mem_filter, mem_range]
  refine ⟨And.right, fun h => ⟨?_, h⟩⟩
  rw [← h.2, ← Nat.div_lt_iff_lt_mul (by positivity)]
  unfold label
  split_ifs with hp
  · rw [Nat.div_eq_of_lt hp]; omega
  · omega

def start (n k : ℕ → ℕ) (i : ℕ) := ∑ j ∈ range i, k j * n j

theorem slot_injective (n k : ℕ → ℕ) (hk : ∀ i, 0 < k i) :
    Function.Injective (fun ij : Σ i, Fin (n i) => start n k ij.1 + k ij.1 * ij.2.val) := by
  have sep (i j : ℕ) (h : i < j) (u : Fin (n i)) :
      start n k i + k i * u.val < start n k j := by
    have h₁ : start n k (i + 1) ≤ start n k j :=
      sum_le_sum_of_subset_of_nonneg (range_mono h) (by intros; omega)
    apply lt_of_lt_of_le _ h₁
    unfold start
    rw [sum_range_succ]
    exact Nat.add_lt_add_left (Nat.mul_lt_mul_of_pos_left u.isLt (hk i)) _
  rintro ⟨i, u⟩ ⟨j, v⟩ he
  dsimp only at he
  rcases lt_trichotomy i j with h | rfl | h
  · have := sep i j h u; omega
  · have hv := Nat.eq_of_mul_eq_mul_left (hk i) (Nat.add_left_cancel he)
    exact congrArg (Sigma.mk i) (Fin.ext hv)
  · have := sep j i h v; omega

/-- The actual aligned pools in increasing label order, with offsets obtained
by adding the lengths of all earlier slots. Empty pools contribute zero. -/
def primePools {b : ℕ} (hb : 2 ≤ b) (d : ℕ) : Pools b where
  n i := (primesAt b d i).card
  k := lengthAt b d
  S := start (fun i => (primesAt b d i).card) (lengthAt b d)
  p i := (primesAt b d i).orderEmbOfFin rfl
  base := hb
  len _ := Nat.succ_pos _
  lower i j := by
    obtain ⟨hp, he⟩ := (mem_primesAt hb).mp ((primesAt b d i).orderEmbOfFin_mem rfl j)
    have hl := label_length (d := d) hb hp
    rw [he] at hl
    rw [hl]
    exact Nat.pow_log_le_self b hp.ne_zero
  distinct i := ((primesAt b d i).orderEmbOfFin rfl).injective
  slots := slot_injective _ _ (fun _ => Nat.succ_pos _)

theorem primePools_range {b d i : ℕ} (hb : 2 ≤ b) :
    Set.range ((primePools hb d).p i) = {p | p.Prime ∧ label b d p = i} := by
  change Set.range ((primesAt b d i).orderEmbOfFin rfl) = _
  rw [range_orderEmbOfFin]
  ext p
  exact mem_primesAt hb

/-- Atomlessness and almost-sure transcendence for every qualifying width. -/
theorem aligned_primes {b d : ℕ} (hb : 2 ≤ b) (hw : 398130 < b ^ d)
    (gap : PrimeTriples) :
    NoAtoms (primePools hb d).law ∧
    (∀ᵐ ω ∂poolLaw (primePools hb d).Orders,
      Transcendental ℚ (total (primePools hb d).contribution ω)) := by
  refine (primePools hb d).aligned (N := b ^ d) hw (fun q => d + q)
    (fun _ _ h => Nat.add_lt_add_left h _) ?_ gap
  intro p h hp
  change p ∈ Set.range ((primePools hb d).p (d + p / b ^ d))
  rw [primePools_range]
  exact ⟨hp, by simp [label, not_lt.mpr h]⟩

/-- Six free decimal digits suffice, conditional only on the prime triples. -/
theorem decimal_six (gap : PrimeTriples) :
    NoAtoms (primePools (b := 10) (by decide) 6).law ∧
    (∀ᵐ ω ∂poolLaw (primePools (b := 10) (by decide) 6).Orders,
      Transcendental ℚ (total (primePools (b := 10) (by decide) 6).contribution ω)) :=
  aligned_primes (b := 10) (d := 6) (by decide) (by decide) gap

end NormalityChecker.Phase87Reciprocal
