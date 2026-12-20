module

public import NormalityChecker.Basic
public import NormalityChecker.Phase78PrimeBlocks

/-!
# Phase 79 · Package C · Finite estimates for transfer to discarded tails

Finite parts of §§2–4 of `notes/phase79/Tails/README.md`. Orbit indices start at zero,
while uncovered places start at one. No assertion about a limiting law is made here.
-/

@[expose] public section

set_option autoImplicit false

open Finset

namespace NormalityChecker.Phase79TailsTransfer

open Phase78PrimeBlocks

/-! ## Theorem 2.1, Step 3 -/

/-- Changes of membership, including the comparison of the last index with `N`. -/
def boundaryCount (A : ℕ → Prop) [DecidablePred A] (N : ℕ) : ℕ :=
  ((range N).filter fun n => ¬ (A n ↔ A (n + 1))).card

/-- The restricted sum of increments costs one bound per transition and two endpoints.
Both endpoints are needed even for constant selection, when `f 0 = -M` and `f N = M`. -/
theorem boundary_telescope (A : ℕ → Prop) [DecidablePred A] (f : ℕ → ℝ)
    {M : ℝ} (hM : 0 ≤ M) (hf : ∀ n, |f n| ≤ M) (N : ℕ) :
    |∑ n ∈ (range N).filter A, (f (n + 1) - f n)| ≤ M * (boundaryCount A N + 2) := by
  let g := fun n => if A n then f n else 0
  let d := fun n => (if A n then f (n + 1) else 0) - g (n + 1)
  have hg (n) : |g n| ≤ M := by
    by_cases h : A n <;> simp [g, h, hM, hf]
  have hd (n) : |d n| ≤ if ¬ (A n ↔ A (n + 1)) then M else 0 := by
    by_cases h : A n <;> by_cases h' : A (n + 1) <;> simp [d, g, h, h', hf]
  have hsum : ∑ n ∈ (range N).filter A, (f (n + 1) - f n) =
      g N - g 0 + ∑ n ∈ range N, d n := by
    rw [sum_filter, ← sum_range_sub g, ← sum_add_distrib]
    apply sum_congr rfl
    intro n _
    by_cases h : A n <;> simp [d, g, h]
  rw [hsum]
  calc
    _ ≤ |g N - g 0| + |∑ n ∈ range N, d n| := abs_add_le _ _
    _ ≤ (M + M) + ∑ n ∈ range N, (if ¬ (A n ↔ A (n + 1)) then M else 0) :=
      add_le_add ((abs_sub _ _).trans (add_le_add (hg _) (hg _)))
        ((abs_sum_le_sum_abs _ _).trans (sum_le_sum fun n _ => hd n))
    _ = _ := by rw [← sum_filter, sum_const, nsmul_eq_mul]; unfold boundaryCount; ring

/-! ## Lemma 3.1(1) -/

/-- Complete uncovered windows of length `2*m+1` inside the prefix, with covered sites `U`. -/
def runStarts (N m : ℕ) (U : Finset ℕ) : Finset ℕ :=
  (Ico 1 (N + 1)).filter fun i => Ico i (i + (2 * m + 1)) ⊆ Ico 1 (N + 1) \ U

/-- The center is in the prefix. Its right margin is tested against global coverage `C`. -/
def trimmedCenters (N m : ℕ) (C : ℕ → Prop) [DecidablePred C] : Finset ℕ :=
  (Ico 1 (N + 1)).filter fun j =>
    m < j ∧ ((Ico (j - m) (j + m + 1)).filter C) = ∅

/-- Translation by `m` reaches exactly the centers whose right margin fits in the prefix. -/
theorem runStarts_image (N m : ℕ) (C : ℕ → Prop) [DecidablePred C] :
    (runStarts N m ((Ico 1 (N + 1)).filter C)).image (fun i => i + m) =
      (trimmedCenters N m C).filter (fun j => j + m ≤ N) := by
  ext j
  simp only [runStarts, trimmedCenters, mem_image, mem_filter, mem_Ico, subset_iff, mem_sdiff,
    filter_eq_empty_iff]
  constructor
  · rintro ⟨i, ⟨hi, hwin⟩, rfl⟩
    have hend := (hwin (x := i + 2 * m) (by omega)).1
    refine ⟨⟨by omega, by omega, fun t ht => ?_⟩, by omega⟩
    obtain ⟨ht', hC⟩ := hwin (x := t) (by omega)
    exact fun hc => hC ⟨ht', hc⟩
  · rintro ⟨⟨hj, hm, hC⟩, hend⟩
    refine ⟨j - m, ⟨by omega, ?_⟩, by omega⟩
    intro t ht
    exact ⟨by omega, fun h => @hC t (by omega) h.2⟩

/-- The bounds in (3.1), together with the at most `m` extra centers at the right edge.
Only the covered part of the prefix must be represented by the `R` intervals. -/
theorem trimmedCenters_card (N m R : ℕ) (C : ℕ → Prop) [DecidablePred C]
    (lo hi : Fin R → ℕ) (hU : (Ico 1 (N + 1)).filter C =
      univ.biUnion (fun t => Icc (lo t) (hi t))) :
    let U := (Ico 1 (N + 1)).filter C
    let H := runStarts N m U
    let G := trimmedCenters N m C
    N - U.card - 2 * m * (R + 1) ≤ H.card ∧ H.card ≤ G.card ∧
      G.card ≤ N - U.card ∧ G.card ≤ H.card + m := by
  intro U H G
  have hrun : N ≤ H.card + U.card + 2 * m * (R + 1) := by
    simpa only [H, runStarts, Nat.add_sub_cancel] using
      uncovered_zero_run_card_ge N (2 * m + 1) R (by omega) lo hi U hU
  have hcard : (G.filter (fun j => j + m ≤ N)).card = H.card := by
    rw [show G = trimmedCenters N m C from rfl, ← runStarts_image,
      card_image_of_injective _ (fun _ _ h => Nat.add_right_cancel h)]
  have hsub : G ⊆ (Ico 1 (N + 1)).filter (fun j => ¬ C j) := by
    intro j hj
    simp only [G, trimmedCenters, mem_filter, filter_eq_empty_iff] at hj
    obtain ⟨hj', _, hC⟩ := hj
    exact mem_filter.mpr ⟨hj', @hC j (mem_Ico.mpr (by omega))⟩
  have hedge : G.filter (fun j => ¬ j + m ≤ N) ⊆ Ico (N + 1 - m) (N + 1) := by
    intro j hj
    obtain ⟨hj', h⟩ := mem_filter.mp hj
    simp only [G, trimmedCenters, mem_filter, mem_Ico] at hj'
    exact mem_Ico.mpr (by omega)
  have htotal : U.card + ((Ico 1 (N + 1)).filter (fun j => ¬ C j)).card = N := by
    simpa [U] using card_filter_add_card_filter_not (s := Ico 1 (N + 1)) C
  have htail := card_le_card hedge
  rw [Nat.card_Ico] at htail
  have hsplit := card_filter_add_card_filter_not (s := G) (fun j => j + m ≤ N)
  have hupper := card_le_card hsub
  omega

/-! ## Theorem 3.2(1) -/

/-- Subtraction and addition stay in the same representatives in `[0,1)`, even if
`u = 0` or `v = 1`. An empty inner interval makes both implications vacuous. -/
theorem fract_coupling {P R u v ε : ℝ} (hu : 0 ≤ u) (hv : v ≤ 1)
    (h : Int.fract (P - R) < ε) :
    (Int.fract P ∈ Set.Ico (u + ε) (v - ε) → Int.fract R ∈ Set.Ico u v) ∧
    (Int.fract R ∈ Set.Ico (u + ε) (v - ε) → Int.fract P ∈ Set.Ico u v) := by
  have hη := Int.fract_nonneg (P - R)
  constructor
  · rintro ⟨h₁, h₂⟩
    have he : Int.fract P - Int.fract (P - R) = Int.fract R := by
      calc
        _ = Int.fract (Int.fract P - Int.fract (P - R)) :=
          (Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩).symm
        _ = _ := by rw [Int.fract_fract_sub_fract, sub_sub_cancel P R]
    rw [← he]
    exact ⟨by linarith, by linarith⟩
  · rintro ⟨h₁, h₂⟩
    have he : Int.fract R + Int.fract (P - R) = Int.fract P := by
      calc
        _ = Int.fract (Int.fract R + Int.fract (P - R)) :=
          (Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩).symm
        _ = _ := by rw [Int.fract_fract_add_fract, add_sub_cancel R P]
    rw [← he]
    exact ⟨by linarith, by linarith⟩

/-- Equations (3.5a) and (3.5b) for any selected subset of a prefix. -/
theorem prefix_coupling (b N : ℕ) (S : Finset ℕ) (hS : S ⊆ range N)
    {P R u v ε : ℝ} (hu : 0 ≤ u) (hv : v ≤ 1) (h : ∀ n ∈ S, shift b (P - R) n < ε) :
    (S.filter fun n => shift b P n ∈ Set.Ico (u + ε) (v - ε)).card ≤
      ((range N).filter fun n => shift b R n ∈ Set.Ico u v).card ∧
    (S.filter fun n => shift b R n ∈ Set.Ico (u + ε) (v - ε)).card ≤
      ((range N).filter fun n => shift b P n ∈ Set.Ico u v).card := by
  have hc (n) (hn : n ∈ S) := fract_coupling hu hv (show
      Int.fract ((b : ℝ) ^ n * P - (b : ℝ) ^ n * R) < ε by
    rw [← mul_sub]
    exact h n hn)
  constructor
  · apply card_le_card
    intro n hn
    obtain ⟨hs, hx⟩ := mem_filter.mp hn
    exact mem_filter.mpr ⟨hS hs, (hc n hs).1 hx⟩
  · apply card_le_card
    intro n hn
    obtain ⟨hs, hx⟩ := mem_filter.mp hn
    exact mem_filter.mpr ⟨hS hs, (hc n hs).2 hx⟩

/-! ## §4.2 · Finite shortened binary blocks -/

/-- Keep the first `l` bits of the Phase 78 binary block, with their original place values.
The exceptional prime 2 has zero block even if a positive length is specified. -/
def shortBlock (p l : ℕ) : ℚ :=
  ((blockVal 2 p / 2 ^ (blockLen 2 p - l) : ℕ) : ℚ) /
    2 ^ (p + (blockLen 2 p - 1 + l))

/-- Equation (4.3). Inactive primes and 2 contribute the whole summand. -/
def shortTail (p l : ℕ) : ℚ :=
  if p = 2 ∨ l = 0 then 1 / ((p : ℚ) * 2 ^ p) else
    ((2 ^ (blockLen 2 p - 1 + l) % p : ℕ) : ℚ) /
      ((p : ℚ) * 2 ^ (p + (blockLen 2 p - 1 + l)))

/-- At full length this is exactly the term used in `discarded_tail_partial_sum_eq`. -/
theorem shortBlock_full (p : ℕ) :
    shortBlock p (blockLen 2 p) = (blockVal 2 p : ℚ) / 2 ^ (p + 2 * blockLen 2 p - 1) := by
  have hk : 1 ≤ blockLen 2 p := Nat.succ_pos _
  simp only [shortBlock, Nat.sub_self, pow_zero, Nat.div_one]
  rw [show p + (blockLen 2 p - 1 + blockLen 2 p) = p + 2 * blockLen 2 p - 1 by omega]

/-- For odd primes dropping low bits agrees with the floor in (4.1). -/
theorem shortBlock_eq {p l : ℕ} (hp : p.Prime) (hne : p ≠ 2) (hl : l ≤ blockLen 2 p) :
    shortBlock p l = ((2 ^ (blockLen 2 p - 1 + l) / p : ℕ) : ℚ) /
      2 ^ (p + (blockLen 2 p - 1 + l)) := by
  have hk : 1 ≤ blockLen 2 p := Nat.succ_pos _
  have hlt : 2 ^ (blockLen 2 p - 1) < p := by
    apply lt_of_le_of_ne (Nat.pow_log_le_self 2 hp.ne_zero)
    intro he
    have hd := hp.dvd_of_dvd_pow (show p ∣ 2 ^ Nat.log 2 p by rw [he])
    exact ((Nat.dvd_prime Nat.prime_two).mp hd).elim hp.ne_one hne
  have hq : 2 ^ (2 * blockLen 2 p - 1) / p < 2 ^ blockLen 2 p := by
    rw [Nat.div_lt_iff_lt_mul hp.pos,
      show 2 * blockLen 2 p - 1 = blockLen 2 p + (blockLen 2 p - 1) by omega, pow_add]
    exact Nat.mul_lt_mul_of_pos_left hlt (by positivity)
  unfold shortBlock blockVal
  rw [Nat.mod_eq_of_lt hq, Nat.div_div_eq_div_mul,
    show 2 * blockLen 2 p - 1 = (blockLen 2 p - 1 + l) + (blockLen 2 p - l) by omega,
    pow_add, Nat.mul_div_mul_right _ _ (by positivity)]

private theorem short_term_eq {p l : ℕ} (hp : p.Prime) (hl : l ≤ blockLen 2 p) :
    1 / ((p : ℚ) * 2 ^ p) = shortBlock p l + shortTail p l := by
  unfold shortTail
  split
  · rename_i h
    suffices shortBlock p l = 0 by rw [this, zero_add]
    rcases h with rfl | rfl
    · simp [shortBlock, show blockVal 2 2 = 0 by decide]
    · have hval : blockVal 2 p < 2 ^ blockLen 2 p := Nat.mod_lt _ (by positivity)
      simp [shortBlock, Nat.div_eq_of_lt hval]
  · rename_i h
    rw [shortBlock_eq hp (fun e => h (.inl e)) hl, pow_add 2 p]
    let X : ℕ := 2 ^ (blockLen 2 p - 1 + l)
    have hdiv : (p : ℚ) * ((X / p : ℕ) : ℚ) + ((X % p : ℕ) : ℚ) =
        2 ^ (blockLen 2 p - 1 + l) := by
      unfold X
      exact_mod_cast Nat.div_add_mod (2 ^ (blockLen 2 p - 1 + l)) p
    have hp0 : (0 : ℚ) < p := by exact_mod_cast hp.pos
    field_simp
    exact hdiv.symm

/-- Finite decomposition (4.3) for arbitrary retained lengths, including zero. -/
theorem shortened_partial_sum_eq (S : Finset ℕ) (ℓ : ℕ → ℕ)
    (hp : ∀ p ∈ S, Nat.Prime p) (hl : ∀ p ∈ S, ℓ p ≤ blockLen 2 p) :
    ∑ p ∈ S, 1 / ((p : ℚ) * 2 ^ p) =
      (∑ p ∈ S, shortBlock p (ℓ p)) + ∑ p ∈ S, shortTail p (ℓ p) := by
  rw [← sum_add_distrib]
  exact sum_congr rfl fun p h => short_term_eq (hp p h) (hl p h)

/-- The exact lost value in (4.4), including the case where no bit was retained. -/
theorem shortBlock_loss {p l : ℕ} (hl : l ≤ blockLen 2 p) :
    shortBlock p (blockLen 2 p) - shortBlock p l =
      ((blockVal 2 p % 2 ^ (blockLen 2 p - l) : ℕ) : ℚ) / 2 ^ (p + 2 * blockLen 2 p - 1) := by
  have hk : 1 ≤ blockLen 2 p := Nat.succ_pos _
  have hdiv : (2 : ℚ) ^ (blockLen 2 p - l) *
        ((blockVal 2 p / 2 ^ (blockLen 2 p - l) : ℕ) : ℚ) +
      ((blockVal 2 p % 2 ^ (blockLen 2 p - l) : ℕ) : ℚ) = blockVal 2 p := by
    exact_mod_cast Nat.div_add_mod (blockVal 2 p) (2 ^ (blockLen 2 p - l))
  rw [shortBlock_full, shortBlock,
    show p + 2 * blockLen 2 p - 1 = p + (blockLen 2 p - 1 + l) + (blockLen 2 p - l) by omega,
    pow_add _ (p + (blockLen 2 p - 1 + l))]
  field_simp
  linarith

private theorem shortBlock_loss_nonneg {p l : ℕ} (hl : l ≤ blockLen 2 p) :
    0 ≤ shortBlock p (blockLen 2 p) - shortBlock p l := by
  rw [shortBlock_loss hl]
  positivity

/-- Finite (4.4). The extra tail is exactly the value removed from the blocks. -/
theorem shortened_difference (S : Finset ℕ) (ℓ : ℕ → ℕ)
    (hp : ∀ p ∈ S, Nat.Prime p) (hl : ∀ p ∈ S, ℓ p ≤ blockLen 2 p) :
    (∑ p ∈ S, shortBlock p (blockLen 2 p)) - (∑ p ∈ S, shortBlock p (ℓ p)) =
      (∑ p ∈ S, shortTail p (ℓ p)) - (∑ p ∈ S, shortTail p (blockLen 2 p)) ∧
    0 ≤ (∑ p ∈ S, shortBlock p (blockLen 2 p)) - (∑ p ∈ S, shortBlock p (ℓ p)) := by
  constructor
  · linarith only [shortened_partial_sum_eq S ℓ hp hl,
      shortened_partial_sum_eq S (blockLen 2) hp (fun _ _ => le_rfl)]
  · rw [← sum_sub_distrib]
    exact sum_nonneg fun p h => shortBlock_loss_nonneg (hl p h)

/-- At 5 the full numerator is 6 at place 10. Retaining at most one bit leaves at most 4. -/
theorem shortBlock_five {l : ℕ} (hl : l ≤ 1) :
    1 / 512 ≤ shortBlock 5 (blockLen 2 5) - shortBlock 5 l := by
  interval_cases l <;> norm_num [shortBlock, show blockLen 2 5 = 3 by decide,
    show blockVal 2 5 = 6 by decide]

/-- The witness at 5 forces a strictly larger remainder on every prefix containing it. -/
theorem shortened_difference_ge (S : Finset ℕ) (ℓ : ℕ → ℕ)
    (hp : ∀ p ∈ S, Nat.Prime p) (hl : ∀ p ∈ S, ℓ p ≤ blockLen 2 p)
    (h5 : 5 ∈ S) (hℓ : ℓ 5 ≤ 1) :
    1 / 512 ≤ (∑ p ∈ S, shortTail p (ℓ p)) - (∑ p ∈ S, shortTail p (blockLen 2 p)) := by
  rw [← (shortened_difference S ℓ hp hl).1, ← sum_sub_distrib]
  exact (shortBlock_five hℓ).trans (single_le_sum
    (f := fun p => shortBlock p (blockLen 2 p) - shortBlock p (ℓ p))
    (fun p h => shortBlock_loss_nonneg (hl p h)) h5)

end NormalityChecker.Phase79TailsTransfer
