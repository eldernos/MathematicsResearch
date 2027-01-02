module

public import NormalityChecker.Phase103FlagClosure
public import NormalityChecker.Phase104Noise

/-! Terminal grid proportions and the cost of noise leakage relative to the
binomial tail at the forcing threshold. -/

@[expose] public section
noncomputable section
open Finset NormalityChecker.Phase103
open scoped Classical
namespace NormalityChecker.Phase104

/- The interior indices 1 through m - 2 are certain. The possible indices
are contained in 0 through m together with the last grid point. -/
private theorem label_count {l m : ℕ} (hm : m ≤ 2^l) (P : Grid l → Prop)
    (lo : ∀ x, certain m x → P x) (hi : ∀ x, P x → possible m x) :
    m ≤ (univ.filter P).card + 2 ∧ (univ.filter P).card ≤ m + 2 := by
  have hinj : Set.InjOn (Fin.val : Grid l → ℕ) ↑(univ.filter P) :=
    fun _ _ _ _ h => Fin.ext h
  rw [← card_image_of_injOn hinj]
  constructor
  · have hs : Ico 1 (m-1) ⊆ (univ.filter P).image Fin.val := by
      intro i h
      obtain ⟨h₁, h₂⟩ := mem_Ico.mp h
      refine mem_image.mpr ⟨⟨i, by omega⟩, mem_filter.mpr ⟨mem_univ _, lo _ ?_⟩, rfl⟩
      change 0 < i ∧ i + 1 < m
      omega
    have hc := card_le_card hs
    rw [Nat.card_Ico] at hc
    omega
  · refine (card_le_card (t := insert (2^l-1) (range (m+1))) ?_).trans ?_
    · intro i h
      obtain ⟨x, hx, rfl⟩ := mem_image.mp h
      have hp := hi x (mem_filter.mp hx).2
      simp only [mem_insert, mem_range]
      unfold possible at hp
      omega
    · exact (card_insert_le ..).trans (by simp)

private theorem terminal_label_rate {N : ℕ} (hN : 0 < N) {v θ : ℝ}
    (hv : 0 ≤ v) (hv' : v ≤ 1) (hr : represents N v θ)
    (P : Grid (terminal N) → Prop)
    (lo : ∀ x, certain (cut v θ (terminal N)) x → P x)
    (hi : ∀ x, P x → possible (cut v θ (terminal N)) x) :
    |radius (terminal N) * ((univ.filter P).card : ℝ) - v| ≤ 8 / (N:ℝ)^10 := by
  let l := terminal N
  have hθ : 0 ≤ θ := le_trans (by positivity) hr.1.le
  have ht : θ * 2^l ≤ 1 := by
    apply (le_div_iff₀ (by positivity : 0 < (2:ℝ)^l)).mp
    exact hr.2.1.le.trans (sub_le_self _ (by positivity))
  obtain ⟨h₁, h₂⟩ := label_count (cut_consistent hv' hθ l).1 P lo hi
  have hl : (cut v θ l : ℝ) ≤ (univ.filter P).card + (2:ℝ) := by exact_mod_cast h₁
  have hu : ((univ.filter P).card : ℝ) ≤ cut v θ l + (2:ℝ) := by exact_mod_cast h₂
  have hc : (v-θ) * 2^l ≤ (cut v θ l : ℝ) := Nat.le_ceil _
  have hd : (N:ℝ)^10 ≤ 2^l := by
    exact_mod_cast (Nat.le_pow_clog (by decide : 1 < 2) (N^10))
  refine le_trans (b := 8 / (2:ℝ)^l) ?_ (by gcongr)
  change |radius l * ((univ.filter P).card : ℝ) - v| ≤ _
  rw [radius, abs_le]
  constructor
  · field_simp
    linarith only [ht, hl, hc]
  · field_simp
    linarith only [hu, cut_upper hv hθ l]

variable {n : ℕ} {v θ : ℝ}

private theorem certain_possible {l m : ℕ} (x : Grid l) (h : certain m x) :
    possible m x := Or.inl (by unfold certain at h; omega)

theorem terminal_certain_rate (hn : 100 ≤ n) (hv : 5/16 ≤ v) (hv' : v ≤ 1/3)
    (hr : represents (n+2) v θ) :
    let l := terminal (n+2)
    |radius l * ((univ.filter fun x : Grid l => certain (cut v θ l) x).card : ℝ) - v| ≤
      8 / ((n:ℝ)+2)^10 := by
  let l := terminal (n+2)
  simpa only [Nat.cast_add, Nat.cast_ofNat] using
    terminal_label_rate (by omega) (by linarith) (by linarith) hr
      (fun x : Grid l => certain (cut v θ l) x) (fun _ => id) certain_possible

theorem terminal_possible_rate (hn : 100 ≤ n) (hv : 5/16 ≤ v) (hv' : v ≤ 1/3)
    (hr : represents (n+2) v θ) :
    let l := terminal (n+2)
    |radius l * ((univ.filter fun x : Grid l => possible (cut v θ l) x).card : ℝ) - v| ≤
      8 / ((n:ℝ)+2)^10 := by
  let l := terminal (n+2)
  simpa only [Nat.cast_add, Nat.cast_ofNat] using
    terminal_label_rate (by omega) (by linarith) (by linarith) hr
      (fun x : Grid l => possible (cut v θ l) x) certain_possible (fun _ => id)

theorem binMass_terminal_certain (hn : 100 ≤ n) (hv : 5/16 ≤ v) (hv' : v ≤ 1/3)
    (hr : represents (n+2) v θ) :
    let l := terminal (n+2)
    let q := radius l * ((univ.filter fun x : Grid l => certain (cut v θ l) x).card : ℝ)
    Real.exp (-(32 / ((n:ℝ)+2)^9)) * binMass n (forcing n v) v ≤ binMass n (forcing n v) q ∧
      binMass n (forcing n v) q ≤ Real.exp (32 / ((n:ℝ)+2)^9) * binMass n (forcing n v) v :=
  binMass_terminal_comparison n (forcing n v) hv hv' (terminal_certain_rate hn hv hv' hr)

theorem binMass_terminal_possible (hn : 100 ≤ n) (hv : 5/16 ≤ v) (hv' : v ≤ 1/3)
    (hr : represents (n+2) v θ) :
    let l := terminal (n+2)
    let q := radius l * ((univ.filter fun x : Grid l => possible (cut v θ l) x).card : ℝ)
    Real.exp (-(32 / ((n:ℝ)+2)^9)) * binMass n (forcing n v) v ≤ binMass n (forcing n v) q ∧
      binMass n (forcing n v) q ≤ Real.exp (32 / ((n:ℝ)+2)^9) * binMass n (forcing n v) v :=
  binMass_terminal_comparison n (forcing n v) hv hv' (terminal_possible_rate hn hv hv' hr)

/-- The all-hit outcome belongs to the forcing tail. -/
theorem pow_le_forcing_binMass (hn : 100 ≤ n) (hv : 5/16 ≤ v) (hv' : v ≤ 1/3) :
    v^n ≤ binMass n (forcing n v) v := by
  have hn' : (100:ℝ) ≤ n := by exact_mod_cast hn
  have hv₀ : 0 ≤ v := by linarith
  have hv₁ : 0 ≤ 1-v := by linarith
  have hf : forcing n v ≤ n := by
    unfold forcing
    apply (Nat.floor_lt (by positivity)).mpr
    nlinarith
  have h := single_le_sum (f := fun j => (n.choose j : ℝ) * v^j * (1-v)^(n-j))
    (fun _ _ => by positivity) (mem_Icc.mpr ⟨hf, le_rfl⟩)
  simpa only [Nat.choose_self, Nat.cast_one, one_mul, Nat.sub_self, pow_zero, mul_one,
    binMass] using h

/-- Even after a union bound over all N sites the leakage is smaller than
the squared forcing tail by a factor of at least N^10. -/
theorem noise_leakage_le_forcing_binMass_sq (hn : 100 ≤ n) (hv : 5/16 ≤ v) (hv' : v ≤ 1/3) :
    let N := n+2
    (N:ℝ) * (3 * (noiseM N : ℝ) * (1 / (N:ℝ)^(4*N))) ≤
      (binMass n (forcing n v) v)^2 / (N:ℝ)^10 := by
  let N := n+2
  have hN : (102:ℝ) ≤ N := by exact_mod_cast (show 102 ≤ N by omega)
  have hpos : (0:ℝ) < N := by linarith
  have hvN : 1 / (N:ℝ) ≤ v := by
    rw [div_le_iff₀ hpos]
    nlinarith
  have htail : 1 / (N:ℝ)^n ≤ binMass n (forcing n v) v := by
    simpa only [div_pow, one_pow] using
      (pow_le_pow_left₀ (by positivity) hvN n).trans (pow_le_forcing_binMass hn hv hv')
  refine le_trans (b := (1 / (N:ℝ)^n)^2 / (N:ℝ)^10) ?_ (by gcongr)
  change (N:ℝ) * (3 * (noiseM N : ℝ) * (1 / (N:ℝ)^(4*N))) ≤ _
  rw [noiseM, Nat.cast_pow, div_pow, one_pow, div_div, ← pow_mul,
    ← mul_div_assoc, ← mul_div_assoc, div_le_div_iff₀ (by positivity) (by positivity), one_mul]
  calc
    _ = 3 * (N:ℝ)^(1 + 14 + (n*2 + 10)) := by rw [pow_add, pow_add, pow_add, pow_one]; ring
    _ ≤ (N:ℝ)^(1 + 14 + (n*2 + 10) + 1) := by
      rw [pow_succ']
      exact mul_le_mul_of_nonneg_right (by linarith) (by positivity)
    _ ≤ (N:ℝ)^(4*N) := pow_le_pow_right₀ (by linarith) (by omega)

end NormalityChecker.Phase104
end
