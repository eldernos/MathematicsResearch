module

public import NormalityChecker.Phase87ReciprocalFinite
public import NormalityChecker.Phase87ReciprocalMass

/-! # Uniform permutations of consecutive reciprocal slots -/

@[expose] public section

noncomputable section

set_option autoImplicit false

open MeasureTheory Finset

namespace NormalityChecker.Phase87Reciprocal

/-- Each pool has a common length, a starting digit offset, and distinct
denominators at least as large as the numerator. Only the starting positions
of the individual slots need be distinct for the convergence argument. -/
structure Pools (b : ℕ) where
  n : ℕ → ℕ
  k : ℕ → ℕ
  S : ℕ → ℕ
  p : ∀ i, Fin (n i) → ℕ
  base : 2 ≤ b
  len : ∀ i, 0 < k i
  lower : ∀ i j, b ^ (k i - 1) ≤ p i j
  distinct : ∀ i, Function.Injective (p i)
  slots : Function.Injective (fun ij : Σ i, Fin (n i) => S ij.1 + k ij.1 * ij.2.val)

namespace Pools

variable {b : ℕ} (P : Pools b)

abbrev Orders (i : ℕ) := Equiv.Perm (Fin (P.n i))

local instance ordersSpace (i : ℕ) : MeasurableSpace (P.Orders i) := ⊤
local instance ordersSingleton (i : ℕ) : MeasurableSingletonClass (P.Orders i) :=
  ⟨fun _ => trivial⟩

/-- One summand of the actual unrounded series. -/
def term (i : ℕ) (π : P.Orders i) (j : Fin (P.n i)) : ℝ :=
  ((b : ℝ) ^ (P.S i + P.k i * j.val))⁻¹ *
    ((b : ℝ) ^ (P.k i - 1) / P.p i (π j))

def contribution (i : ℕ) (π : P.Orders i) : ℝ := ∑ j, P.term i π j

/-- The law on the line before taking fractional parts. -/
def law := (poolLaw P.Orders).map (total P.contribution)

theorem summable (ω : ∀ i, P.Orders i) :
    Summable fun i => P.contribution i (ω i) := by
  have hb := P.base
  have hb' : 1 < (b : ℝ) := by exact_mod_cast (show 1 < b by omega)
  have h := (summable_geometric_of_lt_one (by positivity) (inv_lt_one_of_one_lt₀ hb')).comp_injective
    P.slots
  have ht : Summable (fun ij : Σ i, Fin (P.n i) => P.term ij.1 (ω ij.1) ij.2) := by
    apply h.of_norm_bounded
    rintro ⟨i, j⟩
    have hlow : (b : ℝ) ^ (P.k i - 1) ≤ P.p i (ω i j) := by exact_mod_cast P.lower i (ω i j)
    have hpos : 0 < (P.p i (ω i j) : ℝ) := lt_of_lt_of_le (by positivity) hlow
    simp only [term, Function.comp_apply, Real.norm_eq_abs, inv_pow]
    rw [abs_of_nonneg (by positivity)]
    exact mul_le_of_le_one_right (by positivity) ((div_le_one hpos).mpr hlow)
  simpa [contribution, tsum_fintype] using ht.sigma

private def flip (i : ℕ) : Equiv.Perm (P.Orders i) :=
  if h : 2 ≤ P.n i then
    Equiv.mulRight (Equiv.swap (⟨0, by omega⟩ : Fin (P.n i)) ⟨1, h⟩)
  else Equiv.refl _

private theorem flip_changes (i : ℕ) (hi : 2 ≤ P.n i) (π : P.Orders i) :
    P.contribution i (P.flip i π) ≠ P.contribution i π := by
  let u : Fin (P.n i) := ⟨0, by omega⟩
  let v : Fin (P.n i) := ⟨1, hi⟩
  have huv : u ≠ v := by simp [u, v]
  let R := (univ.erase u).erase v
  have hv : v ∈ univ.erase u := mem_erase.mpr ⟨huv.symm, mem_univ _⟩
  have split (σ : P.Orders i) :
      P.contribution i σ = pair b (P.S i) (P.k i) (P.p i (σ u)) (P.p i (σ v)) +
        ∑ j ∈ R, P.term i σ j := by
    unfold contribution
    rw [← add_sum_erase _ _ (mem_univ u), ← add_sum_erase _ _ hv, ← add_assoc]
    simp [R, pair, term, u, v]
  have rest : ∑ j ∈ R, P.term i (P.flip i π) j = ∑ j ∈ R, P.term i π j := by
    apply sum_congr rfl
    intro j hj
    obtain ⟨hjv, hju⟩ := mem_erase.mp hj
    have hj' := (mem_erase.mp hju).1
    have he : P.flip i π j = π j := by
      rw [show P.flip i π = π * Equiv.swap u v by simp [flip, hi, u, v, Equiv.mulRight]]
      rw [Equiv.Perm.mul_apply, Equiv.swap_apply_of_ne_of_ne hj' hjv]
    simp [term, he]
  rw [split, split, rest, ne_eq, add_left_inj,
    show P.flip i π = π * Equiv.swap u v by simp [flip, hi, u, v, Equiv.mulRight],
    Equiv.Perm.mul_apply, Equiv.Perm.mul_apply, Equiv.swap_apply_left, Equiv.swap_apply_right]
  have hb := P.base
  have hp (j : Fin (P.n i)) : 0 < (P.p i (π j) : ℝ) := by
    exact_mod_cast lt_of_lt_of_le (by positivity) (P.lower i (π j))
  have hne : (P.p i (π u) : ℝ) ≠ P.p i (π v) := by
    exact_mod_cast (P.distinct i).ne (π.injective.ne huv)
  rcases lt_or_gt_of_ne hne with h | h
  · exact (swap_gain hb (P.len i) (hp u) h (S := P.S i)).2.ne
  · exact (swap_gain hb (P.len i) (hp v) h (S := P.S i)).2.ne'

private theorem many (hi : {i | 2 ≤ P.n i}.Infinite) :
    {i | ∀ π, P.contribution i (P.flip i π) ≠ P.contribution i π}.Infinite :=
  hi.mono fun i h => P.flip_changes i h

/-- Exact criterion for independent uniform within-pool permutations. -/
theorem noAtoms_iff : NoAtoms P.law ↔ {i | 2 ≤ P.n i}.Infinite := by
  constructor
  · intro h hf
    apply (finite_support P.contribution hf.toFinset ?_).2 h
    intro i hi π σ
    have hn : P.n i ≤ 1 := by
      simp only [Set.Finite.mem_toFinset, Set.mem_ofPred_eq] at hi
      omega
    have he : π = σ := by
      ext j
      have h₁ := (π j).isLt
      have h₂ := (σ j).isLt
      omega
    rw [he]
  · exact fun h => noAtoms_of_infinite P.contribution P.summable P.flip (P.many h)

/-- With infinitely many nonsingleton pools, almost every sum is transcendental. -/
theorem transcendental (hi : {i | 2 ≤ P.n i}.Infinite) :
    ∀ᵐ ω ∂poolLaw P.Orders, Transcendental ℚ (total P.contribution ω) :=
  ae_transcendental P.contribution P.summable P.flip (P.many hi)

/-- The aligned pool with quotient `m` is indexed by `idx m` for all
sufficiently late primes. This allows an arbitrary finite initial segment. -/
theorem aligned {d N : ℕ} (hw : 398130 < b ^ d)
    (idx : ℕ → ℕ) (hidx : StrictMono idx)
    (cover : ∀ p : ℕ, N ≤ p → p.Prime → ∃ j, P.p (idx (p / b ^ d)) j = p)
    (gap : ∀ L : ℕ, ∃ p q r : ℕ, L ≤ p ∧ p.Prime ∧ q.Prime ∧ r.Prime ∧
      p < q ∧ q < r ∧ r - p ≤ 398130) :
    NoAtoms P.law ∧ (∀ᵐ ω ∂poolLaw P.Orders, Transcendental ℚ (total P.contribution ω)) := by
  suffices hi : {i | 2 ≤ P.n i}.Infinite from ⟨P.noAtoms_iff.mpr hi, P.transcendental hi⟩
  apply Set.infinite_of_forall_exists_gt
  intro M
  obtain ⟨p, q, h, hp, hq, hpq, he, _⟩ := late_prime_pairs P.base hw gap (M + N + 1)
  have hN : N ≤ p := by have := Nat.div_le_self p (b ^ d); omega
  obtain ⟨u, hu⟩ := cover p hN hp
  have hq' := cover q (by omega) hq
  rw [← he] at hq'
  obtain ⟨v, hv⟩ := hq'
  have huv : u ≠ v := by rintro rfl; omega
  refine ⟨idx (p / b ^ d), ?_, lt_of_lt_of_le (by omega : M < p / b ^ d) (hidx.id_le _)⟩
  change 2 ≤ P.n _
  omega

end Pools

end NormalityChecker.Phase87Reciprocal
