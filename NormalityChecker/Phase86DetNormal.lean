module

public import NormalityChecker.Phase86DetFourier

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase86Det
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns

open Phase83ShellAssembly
open scoped Classical

variable (B : Mesh)

theorem small_stride {r : ℕ} (h : 20 ≤ K r) :
    (stride r : ℝ) ≤ 2*(3 : ℝ)^r / K r := by
  have hk := kpos r
  have h1 : K r ≤ 3^r := by
    have h2 := large h
    have h3 : r < 3^r := Nat.lt_pow_self (by decide)
    nlinarith [Nat.mul_le_mul_right (K r ^ 2) h]
  have ht : stride r * K r ≤ 2 * 3^r := by
    unfold stride
    rw [Nat.succ_mul]
    have := Nat.div_mul_le_self (3^r) (K r)
    omega
  rw [le_div_iff₀ (by positivity)]
  exact_mod_cast ht

theorem all_prefixes (hb : 2 ≤ B.b) {r M H : ℕ} (hr : 20 ≤ K r) (hb' : B.b ≤ K r)
    (hH : H ≤ K r) {c : ℕ → ℤ} (hc : bounded H c)
    (hv : ∃ i j : Fin (width r), c i.val ≠ c j.val)
    (hM : M ≤ 6*3^r) :
    ‖∑ n ∈ starts r B.b M, actual r B.b n c (state r) (choose r (state r))‖ ≤
      (∑ n ∈ B.starts r, majorant B H r n) +
        ((3 + 20*Real.pi) / K r) * (3 : ℝ)^r := by
  let j := M / stride r
  let S := starts r B.b (j*stride r)
  let f := fun n => actual r B.b n c (state r) (choose r (state r))
  let g := fun n => reconstructed r B.b n c (state r) (choose r (state r))
  have hsub : S ⊆ B.starts r := fun n hn => ((starts_iff B hb _ _ n).mp hn).2.1
  have hmajor : ∑ n ∈ S, majorant B H r n ≤ ∑ n ∈ B.starts r, majorant B H r n := by
    apply sum_le_sum_of_subset_of_nonneg hsub
    intro n _ _
    exact (norm_nonneg _).trans (mean_bound B hb hc (by unfold width; omega) hv n
      (state r) (choose r (state r)))
  have hN : (1 : ℝ) ≤ 3 ^ r := one_le_pow₀ (by norm_num)
  have hcard : (S.card : ℝ) ≤ 5 * (3 : ℝ) ^ r :=
    (Nat.cast_le.mpr (card_le_card hsub)).trans ((card_shellStarts_le B.ha hN).trans (by linarith))
  have hdiff : ‖∑ n ∈ S, (f n - g n)‖ ≤
      (∑ n ∈ B.starts r, majorant B H r n) + (5*3^r)*(4*Real.pi / K r) := by
    refine (norm_sum_le _ _).trans ((sum_le_sum fun n _ =>
      residual B hb hc (by unfold width; omega) hv n (state r) (choose r (state r))).trans ?_)
    rw [sum_add_distrib, sum_const, nsmul_eq_mul]
    exact add_le_add hmajor (mul_le_mul_of_nonneg_right hcard (by positivity))
  have hsyn : ‖∑ n ∈ S, g n‖ ≤ (3 : ℝ)^r / K r :=
    synthesis hr hb hb' (grid_index hM) hH hc
  have ht := norm_add_le (∑ n ∈ S, (f n - g n)) (∑ n ∈ S, g n)
  rw [sum_sub_distrib, sub_add_cancel] at ht
  rw [sum_sub_distrib] at hdiff
  exact (grid_tail r B.b M f (fun n => (norm_phase _).le)).trans
    ((add_le_add (ht.trans (add_le_add hdiff hsyn)) (small_stride hr)).trans_eq (by ring))

theorem trunc_eq (hb : 2 ≤ B.b) {r n : ℕ} (hn : retained B r n) (c : ℕ → ℤ) (h : ℤ) :
    projection B labels c h r n =
      actual r B.b n (fun i => h*c i) (state r) (choose r (state r)) := by
  have he : cut r B.b n = upper B r n := by rw [cut, clock_eq B hb]; rfl
  have hp : upper B r n < 3^(r+1) := by
    have := hn.2
    unfold remainderStart at this
    rw [pow3_succ]
    omega
  rw [projection, actual_eq, he, mul_left_comm]
  congr 2
  unfold through
  rw [mul_sum]
  refine sum_congr rfl fun m hm => ?_
  have hlt : m < 3^(r+1) := lt_of_le_of_lt (Nat.le_of_lt_succ (mem_range.mp hm)) hp
  unfold oddTerm
  rw [stable hlt, state]
  simp [mul_assoc]

theorem prefix_small (hb : 2 ≤ B.b) {H : ℕ} {c : ℕ → ℤ} (hc : bounded H c)
    (hv : ∃ i j, c i ≠ c j) (h : ℤ) (hh : h ≠ 0) :
    PrefixSmall B labels c h := by
  intro ε hε
  obtain ⟨i,j,hij⟩ := hv
  have ht : Tendsto (fun r : ℕ => (3 + 20*Real.pi) / K r) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp K_tendsto)
  filter_upwards [K_tendsto.eventually_ge_atTop 20, K_tendsto.eventually_ge_atTop B.b,
    K_tendsto.eventually_ge_atTop (h.natAbs * H), wlim.eventually_ge_atTop (i+1),
    wlim.eventually_ge_atTop (j+1), majorant_small B (h.natAbs * H) (half_pos hε),
    ht.eventually (gt_mem_nhds (half_pos hε))] with r hr hb' hH hi hj ha hd M hm
  have hM := (mem_Icc.mp hm).2
  have hM' : M ≤ 6*3^r := by
    apply hM.trans
    rw [B.start_le, Mesh.tick, Nat.le_floor_iff (by have := B.pos; positivity)]
    push_cast
    rw [pow_succ]
    nlinarith [mul_le_mul_of_nonneg_right B.ha (by positivity : (0 : ℝ) ≤ 3^r)]
  have he : (Ico (B.start r) M).filter (retained B r) = starts r B.b M := by
    ext n
    rw [starts_iff B hb, mem_filter, mem_Ico, Mesh.starts, shellStarts_eq, mem_Ico]
    change (B.start r ≤ n ∧ n < M) ∧ _ ↔ n < M ∧ (B.start r ≤ n ∧ n < B.start (r+1)) ∧ _
    grind
  rw [he]
  have hs : (∑ n ∈ starts r B.b M, projection B labels c h r n) =
      ∑ n ∈ starts r B.b M, actual r B.b n (fun l => h*c l) (state r) (choose r (state r)) :=
    sum_congr rfl fun n hn => trunc_eq B hb ((starts_iff B hb r M n).mp hn).2.2 c h
  rw [hs]
  have hv' : ∃ a b : Fin (width r), h*c a.val ≠ h*c b.val :=
    ⟨⟨i,hi⟩, ⟨j,hj⟩, fun heq => hij (mul_left_cancel₀ hh heq)⟩
  refine (all_prefixes B hb hr hb' hH (bounded_mul hc h) hv' hM').trans ?_
  exact (add_le_add ha (mul_le_mul_of_nonneg_right hd.le (by positivity))).trans_eq (by ring)

theorem normal_patterns (b : ℕ) (hb : 2 ≤ b) {H : ℕ} {c : ℕ → ℤ} (hc : bounded H c)
    (hv : ∃ i j, c i ≠ c j) : NormalIn b (value labels c) :=
  Phase85Deterministic.normal_of_truncated (radix b hb) labels hb hc
    (prefix_small (radix b hb) hb hc hv)

theorem normal_label (b : ℕ) (hb : 2 ≤ b) (i : ℕ) :
    NormalIn b (value labels (singleLabel i)) := by
  apply normal_patterns b hb (H := 1)
  · intro j
    unfold singleLabel
    split <;> norm_num
  · exact ⟨i, i+1, by simp [singleLabel]⟩

theorem normal_zero : NormalIn 3 (value labels (singleLabel 0)) :=
  normal_label 3 (by decide) 0

theorem infinite_label (i : ℕ) : Set.Infinite {m | m % 2 = 1 ∧ labels m = i} := by
  intro h
  obtain ⟨M,hM⟩ := h.bddAbove
  obtain ⟨r, hr, hi, hm⟩ := ((K_tendsto.eventually_ge_atTop 20).and
    ((wlim.eventually_ge_atTop (i+1)).and (eventually_ge_atTop M))).exists
  let x := choose r (state r)
  let t := x 0 ⟨i,hi⟩
  have hrN : r < 3^r := Nat.lt_pow_self (by decide)
  have hw : width r ≤ r := by
    have := large hr
    have he : width r ≤ K r := Nat.div_le_self _ _
    nlinarith [Nat.mul_le_mul_right (K r^2) hr]
  have hj : 0 < count r := Nat.div_pos (by omega) (wpos r)
  have hl : place r 0 t.val < 3^(r+1) := by
    rw [pow3_succ]
    have := t.isLt
    simp only [place, first, mul_zero]
    omega
  have he : labels (place r 0 t.val) = i := by
    rw [stable hl, state, view_place _ _ _ hj]
    change ((x 0).symm (x 0 ⟨i,hi⟩)).val = i
    simp
  have ho : place r 0 t.val % 2 = 1 := by
    have := odd_pow3 r
    unfold place first
    omega
  have hle : place r 0 t.val ≤ M := hM ⟨ho,he⟩
  unfold place first at hle
  omega

end NormalityChecker.Phase86Det
