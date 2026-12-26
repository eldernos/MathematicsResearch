module

public import Mathlib.Analysis.SpecificLimits.Normed
public import Mathlib.Tactic

@[expose] public section

/-! The binary profile as a minimax of real series. No asymptotic input. -/
noncomputable section
namespace NormalityChecker.Phase90Profile

open Set

def c (t y : ℝ) := min y (1-y) - min t (max (2*y-1) 0) + t*y
def K (u z : ℝ) := min u z - u*z

theorem c_bounds {t y : ℝ} (ht : t ∈ Icc (0 : ℝ) 1) (hy : y ∈ Icc (0 : ℝ) 1) :
    c t y ∈ Icc (0 : ℝ) 1 := by
  obtain ⟨ht, ht'⟩ := ht
  obtain ⟨hy, hy'⟩ := hy
  unfold c
  rw [mem_Icc]
  rcases le_total y (1-y) with h|h
  · rw [min_eq_left h, max_eq_right (by linarith : 2*y-1 ≤ 0), min_eq_right ht]
    constructor <;> nlinarith
  · rw [min_eq_right h, max_eq_left (by linarith : 0 ≤ 2*y-1)]
    constructor
    · nlinarith [min_le_left t (2*y-1)]
    · nlinarith [le_min ht (show 0 ≤ 2*y-1 by linarith)]

theorem K_bounds {u z : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) (hz : z ∈ Icc (0 : ℝ) 1) :
    K u z ∈ Icc (0 : ℝ) (1/4) := by
  obtain ⟨hu, hu'⟩ := hu
  obtain ⟨hz, hz'⟩ := hz
  unfold K
  rw [mem_Icc]
  rcases le_total u z with h|h
  · rw [min_eq_left h]
    constructor <;> nlinarith [sq_nonneg (u-1/2)]
  · rw [min_eq_right h]
    constructor <;> nlinarith [sq_nonneg (z-1/2)]

def cost (t z : ℝ) (i : ℕ) :=
  c t (Int.fract (2^i*z)) - K (Int.fract (2^i*t)) z

def term (t z : ℝ) (i : ℕ) := cost t z i / 2^i
def partialSum (t z : ℝ) (n : ℕ) := ∑ i ∈ Finset.range n, term t z i
def A (t z : ℝ) := ∑' i, term t z i
def H (t z : ℝ) := A t z / (1+t)
def profile (t : ℝ) := ⨆ z : Icc (0 : ℝ) 1, H t z
def M := ⨅ t : Icc (0 : ℝ) 1, profile t

private theorem unitFract (x : ℝ) : Int.fract x ∈ Icc (0 : ℝ) 1 :=
  ⟨Int.fract_nonneg _, (Int.fract_lt_one _).le⟩

private theorem cost_bounds {t z : ℝ} (ht : t ∈ Icc (0 : ℝ) 1) (hz : z ∈ Icc (0 : ℝ) 1)
    (i : ℕ) : -1/4 ≤ cost t z i ∧ cost t z i ≤ 1 := by
  obtain ⟨a,b⟩ := c_bounds ht (unitFract (2^i*z))
  obtain ⟨e,f⟩ := K_bounds (unitFract (2^i*t)) hz
  unfold cost
  constructor <;> linarith

private theorem geo (a : ℝ) (n : ℕ) :
    HasSum (fun i : ℕ => a / 2^(i+n)) (2*a / 2^n) := by
  convert (hasSum_geometric_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2)
    (by norm_num)).mul_left (a / 2^n) using 1
  · ext i
    rw [pow_add, div_pow, one_pow]
    ring
  · ring

theorem remainder {t z : ℝ} (ht : t ∈ Icc (0 : ℝ) 1) (hz : z ∈ Icc (0 : ℝ) 1)
    (n : ℕ) : -(1/2^(n+1)) ≤ A t z - partialSum t z n ∧
      A t z - partialSum t z n ≤ 2/2^n := by
  have hs : Summable (term t z) := by
    apply Summable.of_norm_bounded (g := fun i : ℕ => (1:ℝ)/2^(i+0)) (geo 1 0).summable
    intro i
    rw [term, Real.norm_eq_abs, abs_div, abs_of_pos (by positivity : (0:ℝ) < 2^i)]
    obtain ⟨a,b⟩ := cost_bounds ht hz i
    exact div_le_div_of_nonneg_right (abs_le.mpr ⟨by linarith, b⟩) (by positivity)
  unfold A partialSum
  rw [← hs.sum_add_tsum_nat_add n, add_sub_cancel_left]
  have tail := ((summable_nat_add_iff n).mpr hs).hasSum
  constructor
  · rw [show -((1:ℝ)/2^(n+1)) = 2*(-1/4)/2^n by rw [pow_succ]; ring]
    exact hasSum_le (fun i => div_le_div_of_nonneg_right
      (cost_bounds ht hz (i+n)).1 (by positivity)) (geo (-1/4) n) tail
  · rw [show (2:ℝ)/2^n = 2*1/2^n by ring]
    exact hasSum_le (fun i => div_le_div_of_nonneg_right
      (cost_bounds ht hz (i+n)).2 (by positivity)) tail (geo 1 n)

abbrev UnitI := Icc (0:ℝ) 1

private theorem Hbounds (t z : UnitI) : -1 ≤ H t z ∧ H t z ≤ 2 := by
  have h := remainder t.property z.property 0
  simp [partialSum] at h
  have ht := t.property.1
  unfold H
  rw [le_div_iff₀ (by linarith : 0 < 1 + t.val), div_le_iff₀ (by linarith : 0 < 1 + t.val)]
  constructor <;> linarith

private theorem witness (t z : UnitI) : H t z ≤ profile t :=
  le_ciSup (f := fun w : UnitI => H t w) ⟨2, by
    rintro _ ⟨w,rfl⟩
    exact (Hbounds t w).2⟩ z

/-- A finite binary covering. Adjacent closed leaves share their boundary. -/
inductive Cover (P : ℝ → ℝ → Prop) : ℝ → ℝ → Prop
  | leaf {a b} : P a b → Cover P a b
  | fork {a b} : Cover P a ((a+b)/2) → Cover P ((a+b)/2) b → Cover P a b

theorem Cover.all {P : ℝ → ℝ → Prop} {a b : ℝ} (tree : Cover P a b)
    {Q : ℝ → Prop} (ok : ∀ a b, P a b → ∀ x ∈ Icc a b, Q x) :
    ∀ x ∈ Icc a b, Q x := by
  induction tree with
  | leaf h => exact ok _ _ h
  | @fork a b _ _ l r =>
    rintro x ⟨hx,hy⟩
    rcases le_total x ((a+b)/2) with h|h
    · exact l x ⟨hx,h⟩
    · exact r x ⟨h,hy⟩

theorem lower_cover {l m : ℝ} (gap : l < m)
    (tree : Cover (fun a b => ∃ z : UnitI, ∃ n : ℕ, ∀ t ∈ Icc a b,
      m*(1+t) ≤ partialSum t z n - 1/2^(n+1)) 0 1) : l < M := by
  apply gap.trans_le
  apply le_ciInf
  intro t
  refine tree.all (Q := fun x => x ∈ UnitI → m ≤ profile x) ?_ t t.property t.property
  rintro a b ⟨z,n,h⟩ x hx hu
  apply le_trans _ (witness ⟨x,hu⟩ z)
  change m ≤ A x z / (1+x)
  rw [le_div_iff₀ (by linarith [hu.1] : 0 < 1+x)]
  linarith [(remainder hu z.property n).1, h x hx]

theorem upper_cover {h m : ℝ} (t : UnitI) (gap : m < h)
    (tree : Cover (fun a b => ∃ n : ℕ, ∀ z ∈ Icc a b,
      partialSum t z n + 2/2^n ≤ m*(1+t.val)) 0 1) : M < h := by
  apply lt_of_le_of_lt _ gap
  have bd : BddBelow (Set.range fun s : UnitI => profile s) := by
    refine ⟨-1, ?_⟩
    rintro _ ⟨s,rfl⟩
    exact (Hbounds s t).1.trans (witness s t)
  apply le_trans (ciInf_le bd t)
  apply ciSup_le
  intro z
  refine tree.all (Q := fun x => x ∈ UnitI → H t x ≤ m) ?_ z z.property z.property
  rintro a b ⟨n,hb⟩ x hx hu
  unfold H
  rw [div_le_iff₀ (by linarith [t.property.1] : 0 < 1+t.val)]
  linarith [(remainder t.property hu n).2, hb x hx]

private theorem two_terms (t : ℝ) (ht : t ∈ UnitI) :
    K (Int.fract t) (1/2) + K (Int.fract (2*t)) (1/2)/2 ≤ 1/4 := by
  obtain ⟨ht,ht'⟩ := ht
  rcases ht'.eq_or_lt with h|h
  · rw [h]; norm_num [K]
  rw [Int.fract_eq_self.mpr ⟨ht,h⟩]
  rcases lt_or_ge t (1/2) with e|e
  · rw [Int.fract_eq_self.mpr (show 0 ≤ 2*t ∧ 2*t < 1 by constructor <;> linarith)]
    unfold K
    linarith [min_le_left t (1/2), min_le_right (2*t) (1/2)]
  have a : Int.fract (2*t) = 2*t-1 := by
    rw [← Int.fract_eq_self.mpr (show 0 ≤ 2*t-1 ∧ 2*t-1 < 1 by constructor <;> linarith)]
    simp
  rw [a]
  unfold K
  linarith [min_le_right t (1/2), min_le_left (2*t-1) (1/2)]

private theorem half_bound (t : ℝ) (ht : t ∈ UnitI) :
    1/5*(1+t) ≤ partialSum t (1/2) 2 - 1/2^(2+1) := by
  have k := two_terms t ht
  have h := (K_bounds (unitFract (2*t)) (show (1/2:ℝ) ∈ UnitI by constructor <;> norm_num)).2
  have e : Int.fract t ≤ t := by
    rcases ht.2.eq_or_lt with h|h
    · rw [h]; norm_num
    · exact (Int.fract_eq_self.mpr ⟨ht.1,h⟩).le
  have f : K (Int.fract t) (1/2) ≤ t/2 := by
    unfold K
    linarith [min_le_left (Int.fract t) (1/2)]
  norm_num [partialSum, Finset.sum_range_succ, term, cost, c,
    Int.fract_eq_self.mpr (show (0:ℝ) ≤ 1/2 ∧ (1:ℝ)/2 < 1 by norm_num),
    min_eq_right ht.1]
  linarith

theorem lower : 199/1000 < M := by
  apply lower_cover (m := 1/5) (by norm_num)
  exact .leaf ⟨⟨1/2, by constructor <;> norm_num⟩, 2, half_bound⟩

def pos (j d r : ℕ) : ℕ :=
  let y := j*r%d
  let u := 165*r%512
  512 * min (y+r) (d-y) + 165*(y+r) + u*(j+1)
def neg (j d r : ℕ) : ℕ :=
  let y := j*r%d
  let u := 165*r%512
  min (165*d) (512*(2*y-d)) + min (u*d) (512*j)

def acc (f : ℕ → ℕ → ℕ → ℕ) (j d : ℕ) : ℕ → ℕ
  | 0 => 0
  | n+1 => 2 * (acc f j d n + f j d (2^n))

def good (j k : ℕ) : Bool :=
  let d := 2^k
  decide (3000*(acc pos j d k + 1024*d) < 3000*acc neg j d k + 999*677*d*d)
def check (j k : ℕ) : ℕ → Bool
  | 0 => good j k
  | n+1 => good j k || (check (2*j) (k+1) n && check (2*j+1) (k+1) n)

set_option maxHeartbeats 8000000 in
set_option maxRecDepth 10000 in
theorem arithmetic : check 0 0 16 = true := by decide +kernel
private theorem shift (x : ℝ) (j d r : ℕ) (hd : 0 < d) :
    Int.fract (r*x) = Int.fract (((↑(j*r%d) : ℝ) + r*(d*x-j))/d) := by
  have he : (↑(j*r%d) : ℝ) + d*↑(j*r/d) = j*(r:ℝ) := by
    exact_mod_cast Nat.mod_add_div (j*r) d
  rw [← Int.fract_natCast_add (j*r/d) (((↑(j*r%d) : ℝ) + r*(d*x-j))/d)]
  congr 1
  field_simp
  linarith

theorem cell_range {j d r : ℕ} (hd : 0 < d) (hr : r ∣ d)
    {x : ℝ} (hx : d*x ∈ Icc (j:ℝ) (j+1)) :
    ∃ y : ℝ, c (165/512) (Int.fract (r*x)) = c (165/512) y ∧
      ↑(j*r%d) ≤ d*y ∧ d*y ≤ ↑(j*r%d) + (r:ℝ) := by
  have h : j*r%d + r ≤ d := by
    obtain ⟨s,rfl⟩ := hr
    rw [mul_comm r s, Nat.mul_mod_mul_right, ← Nat.succ_mul]
    exact Nat.mul_le_mul_right r (Nat.mod_lt j (Nat.pos_of_mul_pos_left hd))
  let y : ℝ := (↑(j*r%d) + r*(d*x-j))/d
  have dy : d*y = (↑(j*r%d) : ℝ) + r*(d*x-j) := by unfold y; field_simp
  have hr0 : (0:ℝ) ≤ r := Nat.cast_nonneg _
  have hy : (↑(j*r%d) : ℝ) ≤ d*y ∧ d*y ≤ ↑(j*r%d) + (r:ℝ) := by
    rw [dy]
    constructor <;> nlinarith [hx.1,hx.2]
  refine ⟨y, ?_, hy⟩
  have y0 : 0 ≤ y := nonneg_of_mul_nonneg_right
    (le_trans (Nat.cast_nonneg _) hy.1) (by positivity)
  have y1 : y ≤ 1 := by
    apply le_of_mul_le_mul_left _ (show (0:ℝ) < d by positivity)
    rw [mul_one]
    exact hy.2.trans (by exact_mod_cast h)
  rw [shift x j d r hd]
  change c _ (Int.fract y) = c _ y
  rcases y1.eq_or_lt with h|h
  · rw [h]; norm_num [c]
  · rw [Int.fract_eq_self.mpr ⟨y0,h⟩]

private theorem fixed (r : ℕ) :
    512 * Int.fract ((r:ℝ)*(165/512)) = ↑(165*r%512) := by
  rw [shift (165/512) 165 512 r (by decide)]
  have h : (↑(165*r%512) : ℝ) < 512 := by exact_mod_cast Nat.mod_lt (165*r) (by decide : 0 < 512)
  norm_num
  rw [Int.fract_eq_self.mpr ⟨by positivity, by linarith⟩]
  ring

private theorem scaled (j d r : ℕ) (hd : 0 < d) (hr : r ∣ d)
    {z : ℝ} (hz : d*z ∈ Icc (j:ℝ) (j+1)) :
    512*d*(c (165/512) (Int.fract (r*z)) - K (Int.fract (r*(165/512))) z) +
      (neg j d r : ℝ) ≤ pos j d r := by
  obtain ⟨y,eq,h1,h2⟩ := cell_range hd hr hz
  rw [eq]
  let a : ℝ := ↑(j*r%d)
  let u : ℝ := Int.fract (r*(165/512))
  have m1 : d * min y (1-y) ≤ min (a+r) (d-a) := by
    apply le_min
    · exact (mul_le_mul_of_nonneg_left (min_le_left y (1-y)) (Nat.cast_nonneg d)).trans h2
    · dsimp [a]
      linarith [mul_le_mul_of_nonneg_left (min_le_right y (1-y)) (Nat.cast_nonneg d)]
  have m2 : min (165*(d:ℝ)) (512*max (2*a-d) 0) ≤
      512*d * min (165/512) (max (2*y-1) 0) := by
    rw [mul_min_of_nonneg _ _ (by positivity : (0:ℝ) ≤ 512*d)]
    apply min_le_min
    · exact le_of_eq (by ring)
    rw [mul_assoc, mul_max_of_nonneg _ _ (Nat.cast_nonneg d), mul_zero]
    apply mul_le_mul_of_nonneg_left _ (by norm_num)
    exact max_le_max (by dsimp [a]; linarith) le_rfl
  have m3 : min (512*u*d) (512*(j:ℝ)) ≤ 512*d * min u z := by
    rw [mul_min_of_nonneg _ _ (by positivity : (0:ℝ) ≤ 512*d)]
    apply min_le_min
    · exact le_of_eq (by ring)
    linarith [hz.1]
  have m4 := mul_le_mul_of_nonneg_left hz.2 (unitFract ((r:ℝ)*(165/512))).1
  have cast : (↑(2*(j*r%d)-d : ℕ) : ℝ) = max (2*a-d) 0 := by
    dsimp [a]
    rcases le_total d (2*(j*r%d)) with h|h
    · rw [Nat.cast_sub h, max_eq_left (by exact sub_nonneg.mpr (by exact_mod_cast h))]
      push_cast
      rfl
    · rw [Nat.sub_eq_zero_of_le h, Nat.cast_zero, max_eq_right (sub_nonpos.mpr (by exact_mod_cast h))]
  unfold neg pos
  dsimp only
  rw [Nat.cast_add, Nat.cast_min, Nat.cast_mul, Nat.cast_mul, cast,
    Nat.cast_min, Nat.cast_mul, Nat.cast_mul, ← fixed r]
  push_cast [Nat.cast_sub (Nat.mod_lt (j*r) hd).le]
  rw [← fixed r]
  dsimp [a]
  unfold c K
  dsimp [a,u] at m1 m2 m3
  linarith only [m1,m2,m3,m4,h2]


private theorem prefix_bound {j k : ℕ} {z : ℝ} (hz : 2^k*z ∈ Icc (j:ℝ) (j+1))
    (n : ℕ) (hn : n ≤ k) :
    512 * 2^k * 2^n * partialSum (165/512) z n + (acc neg j (2^k) n : ℝ) ≤
      acc pos j (2^k) n := by
  induction n with
  | zero => simp [partialSum, acc]
  | succ n ih =>
    have h := scaled j (2^k) (2^n) (by positivity) (pow_dvd_pow 2 (by omega : n ≤ k))
      (z := z) (by push_cast; exact hz)
    rw [Nat.cast_pow, Nat.cast_ofNat, Nat.cast_pow, Nat.cast_ofNat] at h
    have e : partialSum (165/512) z (n+1) = partialSum (165/512) z n +
        cost (165/512) z n / 2^n := Finset.sum_range_succ _ _
    rw [e, pow_succ, acc, acc]
    push_cast
    have aux : (512:ℝ)*2^k*(2^n*2)*(cost (165/512) z n / 2^n) =
        2*512*2^k*cost (165/512) z n := by field_simp
    unfold cost at *
    linarith only [aux, h, ih (by omega)]

private theorem certified {j k : ℕ} (h : good j k = true) {z : ℝ}
    (hz : 2^k*z ∈ Icc (j:ℝ) (j+1)) :
    partialSum (165/512) z k + 2/2^k ≤ 999/3000*(1+165/512) := by
  unfold good at h
  dsimp only at h
  rw [decide_eq_true_eq] at h
  have ha : (3000:ℝ)*(acc pos j (2^k) k + 1024*2^k) <
      3000*acc neg j (2^k) k + 999*677*2^k*2^k := by exact_mod_cast h
  apply le_of_mul_le_mul_left _ (by positivity : (0:ℝ) < 2^k*2^k)
  have e : (2:ℝ)^k*2^k*(2/2^k) = 2*2^k := by field_simp
  linarith only [prefix_bound hz k le_rfl, ha, e]

private theorem tree_sound {j k n : ℕ} (h : check j k n = true) :
    Cover (fun a b => ∃ m : ℕ, ∀ z ∈ Icc a b,
      partialSum (165/512) z m + 2/2^m ≤ 999/3000*(1+165/512))
      (j/2^k) ((j+1)/2^k) := by
  induction n generalizing j k
  all_goals
    by_cases g : good j k = true
    · refine .leaf ⟨k, ?_⟩
      rintro z ⟨a,b⟩
      apply certified g
      rw [mul_comm]
      exact ⟨(div_le_iff₀ (by positivity)).mp a, (le_div_iff₀ (by positivity)).mp b⟩
    simp [check,g] at h
  rename_i n ih
  have l := ih h.1
  have r := ih h.2
  push_cast at l r
  rw [pow_succ, show 2*(j:ℝ)/(2^k*2) = j/2^k by ring,
    show (2*(j:ℝ)+1)/(2^k*2) = (j/2^k + (j+1)/2^k)/2 by ring] at l
  rw [pow_succ, show (2*(j:ℝ)+1)/(2^k*2) = (j/2^k + (j+1)/2^k)/2 by ring,
    show (2*(j:ℝ)+1+1)/(2^k*2) = (j+1)/2^k by ring] at r
  exact .fork l r

theorem upper : M < 1/3 := by
  apply upper_cover ⟨165/512, by constructor <;> norm_num⟩
    (show (999:ℝ)/3000 < 1/3 by norm_num)
  simpa using tree_sound arithmetic

theorem enclosure : 199/1000 < M ∧ M < 1/3 := ⟨lower, upper⟩

end NormalityChecker.Phase90Profile
