module

public import NormalityChecker.ComplementaryRadixBounds
import all NormalityChecker.ClassicalDigitObstructions
import all NormalityChecker.ComplementaryRadixBounds
import all NormalityChecker.GlobalArithmeticBounds
import Mathlib.Analysis.Real.Pi.Irrational

/-! # Phase 54 arithmetic certificates

The A16 quadratic certificate uses exact integer mesh checks. The radix
results use canonical greedy digits with zero-based shifts.
-/

@[expose] public section

noncomputable section

namespace NormalityChecker.Phase54ArithmeticCertificates

open Filter Finset SimpleNormalityKernel ClassicalDigitBounds GlobalArithmeticBounds
open ClassicalDigitObstructions ComplementaryRadixBounds
open scoped Topology

/-! ## The A16 quadratic certificate -/

-- Coefficients emitted by `scripts/phase54_w2_ex_q_astra.py --lean`.

private def lean16Row : Fin 16 → QuadraticRow
  | 0 => ⟨[(8, 639), (16, 230), (24, 79), (32, 24), (40, 14)], [(8, 12, 1147)],
      [(6, 7, 1114), (10, 17, 967), (19, 19, 5), (19, 18, 84), (20, 17, 49), (21, 18, 28), (28, 36, 4), (29, 36,
        41), (39, 38, 15), (39, 37, 2), (46, 57, 1)],
      180286, 360675, 486923⟩ -- 3
  | 1 => ⟨[(8, 16), (16, 446), (24, 145), (32, 40), (40, 4)], [(8, 8, 825)],
      [(6, 6, 642), (7, 6, 32), (12, 20, 445), (12, 19, 51), (13, 21, 18), (19, 19, 215), (19, 18, 78), (27, 34,
        71), (28, 36, 22), (35, 35, 14), (36, 36, 5)],
      119775, 788842, 348709⟩ -- 2
  | 2 => ⟨[(8, 245), (16, 166), (24, 189), (32, 63), (40, 13), (48, 1)], [(8, 4, 341), (16, 12, 860)],
      [(5, 5, 538), (13, 21, 652), (14, 22, 55), (18, 17, 51), (18, 16, 583), (26, 35, 96), (29, 35, 51), (36,
        35, 32), (44, 51, 4)],
      185535, 886610, 435124⟩ -- 1,3
  | 3 => ⟨[(8, 403), (16, 118), (24, 161), (32, 77), (40, 18), (48, 2)], [(16, 8, 261), (24, 12, 329)],
      [(4, 4, 372), (10, 19, 191), (14, 21, 281), (21, 21, 300), (21, 20, 55), (26, 33, 299), (35, 35, 51), (44,
        52, 7), (44, 51, 2)],
      190820, 404931, 364048⟩ -- 1,2,3
  | 4 => ⟨[(8, 288), (24, 17), (32, 130), (40, 25), (48, 3)], [(8, 4, 146), (16, 8, 632), (24, 8, 265)],
      [(4, 4, 339), (9, 19, 154), (10, 19, 89), (15, 22, 529), (21, 20, 303), (28, 35, 176), (35, 35, 16), (35,
        34, 58), (43, 51, 5), (44, 52, 7)],
      173870, 538416, 325331⟩ -- 1,2,2
  | 5 => ⟨[(8, 250), (32, 99), (40, 46), (48, 3)], [(8, 4, 187), (16, 8, 1071), (24, 4, 231)],
      [(4, 4, 420), (9, 19, 51), (10, 19, 134), (15, 22, 893), (20, 19, 370), (28, 35, 30), (28, 34, 77), (29,
        35, 51), (37, 36, 62), (38, 38, 3), (44, 52, 15)],
      220737, 715402, 405328⟩ -- 1,2,1
  | 6 => ⟨[(8, 623), (16, 83), (32, 64), (40, 54), (48, 5)], [(8, 4, 91), (16, 8, 590), (24, 0, 473)],
      [(5, 5, 536), (10, 19, 299), (14, 22, 290), (14, 21, 194), (20, 20, 443), (26, 35, 182), (26, 34, 128),
        (37, 35, 44), (38, 37, 21), (44, 52, 7), (44, 51, 12)],
      177884, 956091, 442722⟩ -- 1,2,0
  | 7 => ⟨[(8, 409), (24, 146), (32, 104), (40, 21), (48, 4)], [(8, 4, 201), (16, 4, 334), (24, 12, 684)],
      [(4, 4, 364), (5, 5, 140), (10, 19, 265), (11, 19, 94), (14, 20, 192), (21, 21, 79), (22, 22, 479), (26,
        33, 440), (35, 35, 67), (45, 51, 11)],
      230719, 798424, 459945⟩ -- 1,1,3
  | 8 => ⟨[(8, 543), (24, 249), (32, 53), (40, 50), (48, 4)], [(8, 4, 25), (16, 4, 240), (24, 8, 196), (32, 12, 331)],
      [(4, 4, 509), (10, 19, 254), (12, 20, 160), (14, 21, 51), (22, 21, 148), (22, 20, 260), (29, 36, 324),
        (34, 33, 171), (35, 35, 44), (43, 51, 26)],
      259440, 580001, 469187⟩ -- 1,1,2,3
  | 9 => ⟨[(8, 211), (40, 80), (48, 6)], [(8, 4, 305), (16, 4, 185), (24, 8, 389), (32, 8, 243)],
      [(3, 3, 610), (10, 19, 361), (14, 21, 80), (22, 20, 247), (23, 21, 118), (29, 35, 149), (30, 37, 108),
        (36, 35, 117), (37, 37, 8), (43, 51, 18), (43, 50, 20)],
      421109, 662049, 590080⟩ -- 1,1,2,2
  | 10 => ⟨[(8, 492), (40, 70), (48, 8)], [(8, 4, 179), (16, 4, 164), (24, 8, 778), (32, 4, 172)],
      [(4, 4, 546), (10, 19, 412), (12, 20, 82), (22, 20, 86), (23, 22, 538), (23, 21, 57), (28, 35, 264), (33,
        36, 22), (36, 34, 38), (37, 35, 62), (44, 51, 29)],
      275299, 849630, 489520⟩ -- 1,1,2,1
  | 11 => ⟨[(8, 335), (40, 25), (48, 4)], [(8, 4, 211), (16, 4, 179), (24, 8, 485), (32, 0, 498)],
      [(4, 4, 484), (10, 19, 121), (11, 19, 283), (22, 21, 325), (22, 20, 75), (28, 36, 274), (28, 35, 31), (33,
        34, 187), (33, 33, 184), (44, 51, 14)],
      245045, 934275, 456108⟩ -- 1,1,2,0
  | 12 => ⟨[(8, 474), (32, 68), (40, 25), (48, 3)], [(8, 4, 102), (16, 4, 225), (24, 4, 147)],
      [(3, 3, 318), (4, 4, 207), (10, 19, 431), (13, 20, 27), (18, 19, 70), (19, 19, 98), (23, 21, 62), (28, 34,
        71), (29, 35, 21), (36, 35, 38), (37, 36, 5), (44, 51, 11)],
      315980, 552515, 486699⟩ -- 1,1,1
  | 13 => ⟨[(8, 447), (32, 42), (40, 24), (48, 3)], [(8, 4, 138), (16, 4, 264), (24, 0, 542)],
      [(4, 4, 449), (10, 19, 393), (13, 20, 55), (14, 20, 43), (20, 21, 120), (20, 20, 145), (25, 35, 178), (25,
        34, 247), (36, 34, 28), (37, 35, 8), (44, 51, 4), (44, 50, 7)],
      221660, 618158, 412631⟩ -- 1,1,0
  | 14 => ⟨[(8, 566), (24, 95), (32, 68), (40, 26), (48, 4)], [(8, 4, 251), (16, 0, 1035)],
      [(4, 4, 227), (5, 5, 411), (10, 19, 32), (11, 20, 501), (12, 20, 128), (17, 18, 841), (28, 34, 71), (29,
        35, 20), (36, 34, 24), (37, 34, 20), (45, 50, 11)],
      244584, 924354, 521083⟩ -- 1,0
  | 15 => ⟨[(8, 523), (16, 169), (24, 127), (32, 42), (40, 19), (48, 3)], [(8, 0, 1223)],
      [(4, 5, 66), (4, 4, 729), (9, 18, 1401), (20, 20, 163), (27, 33, 14), (28, 34, 69), (37, 36, 15), (38, 37,
        6), (38, 36, 8), (46, 54, 6)],
      372039, 711863, 670269⟩ -- 0
  | ⟨n + 16, h⟩ => False.elim (by omega)

private def a16Index (q₁ q₂ q₃ q₄ : Fin 4) : Fin 16 :=
  if q₁ = 0 then 15 else if q₁ = 2 then 1 else if q₁ = 3 then 0 else
    if q₂ = 0 then 14 else if q₂ = 3 then 2 else
    if q₂ = 2 then
      if q₃ = 0 then 6 else if q₃ = 1 then 5 else if q₃ = 2 then 4 else 3
    else if q₃ = 0 then 13 else if q₃ = 1 then 12 else if q₃ = 3 then 7 else
      if q₄ = 0 then 11 else if q₄ = 1 then 10 else if q₄ = 2 then 9 else 8

private def quadrantFrequency (k : Fin 4) : ℤ := 8 * ((k.val + 1 : ℕ) : ℤ)

private theorem a16_sector_check (q : Fin 4 → Fin 4) :
    ∀ w ∈ (lean16Row (a16Index (q 0) (q 1) (q 2) (q 3))).sector,
      0 ≤ w.2.2 ∧ ∃ k : Fin 4, w.1 = quadrantFrequency k ∧ w.2.1 = 4 * (q k).val := by
  have h : ∀ q₁ q₂ q₃ q₄ : Fin 4,
      ∀ w ∈ (lean16Row (a16Index q₁ q₂ q₃ q₄)).sector,
        0 ≤ w.2.2 ∧ ∃ k : Fin 4, w.1 = quadrantFrequency k ∧
          w.2.1 = 4 * ((![q₁, q₂, q₃, q₄] : Fin 4 → Fin 4) k).val := by
    decide +kernel
  have hq : (![q 0, q 1, q 2, q 3] : Fin 4 → Fin 4) = q := by
    funext k
    fin_cases k <;> rfl
  simpa only [hq] using h (q 0) (q 1) (q 2) (q 3)

-- Cache the integer right-hand sides of the mesh inequalities.
private def a16MeshBounds : Fin 16 → ℤ × ℤ × ℤ
  | 0 => (179358407647048950, 359973938029329223, 1499298938029329223)
  | 1 => (118861438881774902, 788216037211975097, 1499374037211975097)
  | 2 => (184090643126449584, 885361289370848999, 1498751289370848999)
  | 3 => (189391788302581787, 403722362652410888, 1498791362652410888)
  | 4 => (172392901732528686, 537028974466801147, 1498612974466801147)
  | 5 => (219000877990829467, 713679877142890014, 1498277877142890014)
  | 6 => (176053766711975097, 954339199495236816, 1498248199495236816)
  | 7 => (228658380818801879, 796441008982654418, 1498017008982654418)
  | 8 => (257205842450897216, 577933216252171630, 1497932216252171630)
  | 9 => (419237519695205688, 660084518319551391, 1498035518319551391)
  | 10 => (273033609977737426, 847224569605808715, 1497594569605808715)
  | 11 => (242609665937957763, 931490474031922607, 1497215474031922607)
  | 12 => (315116771386672973, 551777889010681762, 1499262889010681762)
  | 13 => (220249058616455078, 616702395907626953, 1498544395907626953)
  | 14 => (243124099854187011, 923021941429299316, 1498667941429299316)
  | 15 => (371000249664947509, 711084736405762939, 1499221736405762939)
  | ⟨n + 16, h⟩ => False.elim (by omega)

private theorem a16_mesh_bounds (j : Fin 16) :
    let r := lean16Row j
    let (d, u, v) := a16MeshBounds j
    d ≤ trigRound ((r.a : ℚ) - meshError r.difference) ∧
      u ≤ trigRound ((r.upper : ℚ) - meshError r.residual) ∧
      v ≤ trigRound ((1500000 : ℚ) - meshError r.negResidual) := by
  fin_cases j <;> decide +kernel

private theorem meshTest_of_integer_chunks (ws : List WaveTerm) (L : ℕ) (A B : ℤ)
    (hB : B ≤ trigRound ((A : ℚ) - meshError ws))
    (hc : ∀ b : Fin (L * 16 + 1), ∀ t : Fin 16,
      meshSampleSum ws (min (16 * b.val + t.val) (L * 256 + 1)) ≤ B) :
    meshTest ws L A := by
  apply meshTest_of_chunks
  intro b t
  exact (hc b t).trans hB

set_option maxRecDepth 4096 in
set_option maxHeartbeats 0 in
private theorem a16_difference_checks (j : Fin 16) :
    meshTest (lean16Row j).difference 1 (lean16Row j).a := by
  apply meshTest_of_integer_chunks _ _ _ _ (a16_mesh_bounds j).1
  intro b
  fin_cases j <;> fin_cases b <;> decide +kernel

set_option maxRecDepth 4096 in
set_option maxHeartbeats 0 in
private theorem a16_residual_checks (j : Fin 16) :
    meshTest (lean16Row j).residual 2 (lean16Row j).upper := by
  apply meshTest_of_integer_chunks _ _ _ _ (a16_mesh_bounds j).2.1
  intro b
  fin_cases j <;> fin_cases b <;> decide +kernel

set_option maxRecDepth 4096 in
set_option maxHeartbeats 0 in
private theorem a16_neg_residual_checks (j : Fin 16) :
    meshTest (lean16Row j).negResidual 2 1500000 := by
  apply meshTest_of_integer_chunks _ _ _ _ (a16_mesh_bounds j).2.2
  intro b
  fin_cases j <;> fin_cases b <;> decide +kernel

private theorem a16_slack : ∀ j : Fin 16,
    let r := lean16Row j
    1118609 * r.a + 118609 * (r.capTotal + r.upper) + 100000000 < 1000000 * r.integralLower ∧
      2 * r.capTotal + r.upper + 1500000 ≤ 4 * (r.a + r.capTotal + r.upper) := by
  decide

private theorem a16_lower_checks : ∀ j : Fin 16, (lean16Row j).integralLower ≤
    compactLowerSum (lean16Row j) ∧
    ∀ w ∈ (lean16Row j).lower, 0 < w.1 ∧ w.1 ≤ 48 ∧ 0 ≤ w.2.2 ∧
      2 / 10000 ≤ quadratureWaveApprox w.1 w.2.1 := by
  decide +kernel

private theorem a16_cap_check : ∀ j : Fin 16, ∀ t ∈ (lean16Row j).caps,
    (∃ k : Fin 6, t.1 = 8 * ((k.val + 1 : ℕ) : ℤ)) ∧ 0 ≤ t.2 := by decide

private theorem a16_constants_positive : ∀ j : Fin 16,
    0 ≤ (lean16Row j).a ∧ 0 ≤ (lean16Row j).upper ∧ 0 ≤ (lean16Row j).capTotal := by decide

private theorem a16_column_contradiction {ι : Type*} (s : Finset ι) (w x : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hx : ∀ i ∈ s, 0 ≤ x i ∧ x i ≤ 1) (e : ℝ) (he : 0 ≤ e)
    (hsmall : (∑ i ∈ s, w i) ^ 2 + 4 * e ≤ (1118609 : ℝ) / 1000000)
    (hcap : ∀ k : Fin 6, ‖compactColumn s w x (8 * ((k.val + 1 : ℕ) : ℤ))‖ ≤
      (∑ i ∈ s, w i) ^ 2 - 1 + 2 * e + 1 / 1000000)
    (hres : ∀ j : Fin 16, let r := lean16Row j
      atomicPairTest s w (fun i j => x i + x j) (meshWaveSum r.residual) ≤
        -(r.integralLower : ℝ) + (r.upper : ℝ) * ((∑ i ∈ s, w i) ^ 2 - 1) +
          ((r.upper : ℝ) + 1500000) * e + 1) : False := by
  let Z := compactColumn s w x
  let q (k : Fin 4) := compactQuadrant (Z (quadrantFrequency k))
  let j := a16Index (q 0) (q 1) (q 2) (q 3)
  let r := lean16Row j
  let M := (∑ i ∈ s, w i) ^ 2
  let C := (r.caps.map fun (f, w) => (1000 * (w : ℝ)) * ‖Z f‖).sum
  let P := (r.sector.map fun (f, _, w) => (1000 * (w : ℝ)) * ‖Z f‖).sum
  let L := (r.lower.map fun (f, _, w) => (1000 * (w : ℝ)) * ‖Z f‖).sum
  have hdif : L - C - P ≤ (r.a : ℝ) * M := by
    have hb (a b : ι) (ha : a ∈ s) (hb : b ∈ s) : meshWaveSum r.difference (x a - x b) ≤ (r.a : ℝ) := by
      by_cases hh : 0 ≤ x a - x b
      · exact meshTest_upper (L := 1) (a16_difference_checks j) hh
          (by norm_num; linarith [(hx a ha).2, (hx b hb).1])
      · rw [← compactDifference_even]
        exact meshTest_upper (L := 1) (a16_difference_checks j) (by linarith)
          (by norm_num; linarith [(hx b hb).2, (hx a ha).1])
    have htest : atomicPairTest s w (fun i j => x i - x j) (meshWaveSum r.difference) ≤
        atomicPairTest s w (fun i j => x i - x j) (fun _ => (r.a : ℝ)) := by
      unfold atomicPairTest
      exact sum_le_sum fun a ha => sum_le_sum fun b hb' =>
        mul_le_mul_of_nonneg_left (hb a b ha hb') (mul_nonneg (hw a ha) (hw b hb'))
    rw [atomicPairTest_const, atomicPairTest_meshWaveSum] at htest
    simp only [QuadraticRow.difference, List.map_append, List.map_map, List.sum_append,
      Function.comp_def, Int.cast_mul, Int.cast_ofNat, Int.cast_neg, compactDifference_pair] at htest
    have hneg (xs : List (ℤ × ℤ)) :
        (xs.map fun (f, w) => (-1000 : ℝ) * (w : ℝ) * ‖Z f‖).sum =
          -(xs.map fun (f, w) => (1000 : ℝ) * (w : ℝ) * ‖Z f‖).sum := by
      induction xs with
      | nil => simp
      | cons a as ih => simp only [List.map_cons, List.sum_cons, ih]; ring
    have hn (xs : List WaveTerm) :
        (xs.map fun (f, _, w) => (-1000 : ℝ) * (w : ℝ) * ‖Z f‖).sum =
          -(xs.map fun (f, _, w) => (1000 : ℝ) * (w : ℝ) * ‖Z f‖).sum := by
      induction xs with
      | nil => simp
      | cons a as ih => simp only [List.map_cons, List.sum_cons, ih]; ring
    change (r.caps.map (fun (f, w) => (-1000 : ℝ) * w * ‖Z f‖)).sum +
      (r.sector.map (fun (f, _, w) => (-1000 : ℝ) * w * ‖Z f‖)).sum +
      (r.lower.map (fun (f, _, w) => (1000 : ℝ) * w * ‖Z f‖)).sum ≤ (r.a : ℝ) * M at htest
    rw [hneg, hn] at htest
    linarith only [show -C + -P + L ≤ (r.a : ℝ) * M from htest]
  have hC : C ≤ (r.capTotal : ℝ) * (M - 1 + 2 * e + 1 / 1000000) := by
    have hh := list_sum_mul_le r.caps
      (fun (f, w) => 1000 * (w : ℝ) * ‖Z f‖)
      (fun (_, w) => 1000 * (w : ℝ) * (M - 1 + 2 * e + 1 / 1000000)) (by
        rintro ⟨f, w⟩ hz
        obtain ⟨⟨k, rfl⟩, hp⟩ := a16_cap_check j _ hz
        exact mul_le_mul_of_nonneg_left (hcap k) (by positivity))
    rw [list_sum_mul_right] at hh
    have hcast : (r.capTotal : ℝ) = (r.caps.map fun p => 1000 * (p.2 : ℝ)).sum := by
      unfold QuadraticRow.capTotal
      induction r.caps with
      | nil => simp
      | cons p ps ih => simp only [List.map_cons, List.sum_cons, Int.cast_add, Int.cast_mul, Int.cast_ofNat, ih]
    rw [hcast]
    exact hh
  have hP : P ≤ (r.sector.map fun (f, h, w) => (1415 * (w : ℝ)) * compactProject h (Z f)).sum := by
    apply list_sum_mul_le
    rintro ⟨f, h, w⟩ hz
    obtain ⟨hw, k, rfl, rfl⟩ := a16_sector_check q _ hz
    have h := mul_le_mul_of_nonneg_left (compactQuadrant_projection (Z (quadrantFrequency k)))
      (show 0 ≤ 1000 * (w : ℝ) by positivity)
    linarith only [h]
  have hL : (r.lower.map fun (f, h, w) => (1000 * (w : ℝ)) * compactProject h (Z f)).sum ≤ L := by
    apply list_sum_mul_le
    rintro ⟨f, h, w⟩ hz
    have hw := ((a16_lower_checks j).2 _ hz).2.2.1
    exact mul_le_mul_of_nonneg_left (compactProject_le_norm h (Z f)) (by positivity)
  have hSum : P - L ≤ atomicPairTest s w (fun i j => x i + x j) (meshWaveSum r.residual) := by
    rw [atomicPairTest_meshWaveSum]
    simp only [QuadraticRow.residual, List.map_append, List.map_map, List.sum_append,
      Function.comp_def, Int.cast_mul, Int.cast_ofNat, Int.cast_neg, compactProjection_pair]
    have hneg (xs : List WaveTerm) :
        (xs.map fun (f, h, w) => (-1000 : ℝ) * (w : ℝ) * compactProject h (Z f)).sum =
          -(xs.map fun (f, h, w) => (1000 : ℝ) * (w : ℝ) * compactProject h (Z f)).sum := by
      induction xs with
      | nil => simp
      | cons a as ih => simp only [List.map_cons, List.sum_cons, ih]; ring
    change P - L ≤ _ + (r.lower.map fun (f, h, w) =>
      (-1000 : ℝ) * (w : ℝ) * compactProject h (Z f)).sum
    rw [hneg]
    linarith only [hP, hL]
  have hR := hres j
  have hnum := a16_slack j
  have h₁ : 1118609 * (r.a : ℝ) + 118609 * ((r.capTotal : ℝ) + (r.upper : ℝ)) + 100000000 <
      1000000 * (r.integralLower : ℝ) := by exact_mod_cast hnum.1
  have h₂ : 2 * (r.capTotal : ℝ) + (r.upper : ℝ) + 1500000 ≤
      4 * ((r.a : ℝ) + (r.capTotal : ℝ) + (r.upper : ℝ)) := by exact_mod_cast hnum.2
  have h₃ : (r.capTotal : ℝ) ≤ 1000000 := by
    have hs : ∀ j : Fin 16, (lean16Row j).capTotal ≤ 1000000 := by decide
    exact_mod_cast hs j
  have hp := a16_constants_positive j
  have hpos : 0 ≤ (r.a : ℝ) + (r.capTotal : ℝ) + (r.upper : ℝ) := by
    have h₀ : 0 ≤ (r.a : ℝ) := by exact_mod_cast hp.1
    have h₁ : 0 ≤ (r.capTotal : ℝ) := by exact_mod_cast hp.2.2
    have h₂ : 0 ≤ (r.upper : ℝ) := by exact_mod_cast hp.2.1
    linarith
  have hsmall' := mul_le_mul_of_nonneg_left hsmall hpos
  have h₂' := mul_le_mul_of_nonneg_right h₂ he
  change _ ≤ -(r.integralLower : ℝ) + (r.upper : ℝ) * (M - 1) +
    ((r.upper : ℝ) + 1500000) * e + 1 at hR
  change ((r.a : ℝ) + (r.capTotal : ℝ) + (r.upper : ℝ)) * (M + 4 * e) ≤ _ at hsmall'
  linarith only [hdif, hC, hSum, hR, h₁, h₂', h₃, hsmall']

private theorem a16_sector_integral_zero (j : Fin 16) (w : WaveTerm) (hw : w ∈ (lean16Row j).sector) :
    (∫ t in (0 : ℝ)..1, quadratureWave w.1 w.2.1 t) = 0 := by
  have hp : ∀ j : Fin 16, ∀ w ∈ (lean16Row j).sector, ∃ k : Fin 4, w.1 = quadrantFrequency k := by decide
  have ht (t : ℝ) : quadratureWave w.1 w.2.1 t =
      (compactRotate w.2.1 * atomPhase ((w.1 : ℝ) / 4) t).re := by
    unfold compactRotate atomPhase quadratureWave
    rw [← Complex.exp_add, ← Complex.exp_ofReal_mul_I_re]
    congr 2
    push_cast
    ring
  simp only [ht]
  obtain ⟨k, hk⟩ := hp j w hw
  rw [hk, show ((quadrantFrequency k : ℤ) : ℝ) / 4 = ((2 * (k.val + 1) : ℕ) : ℝ) by
    unfold quadrantFrequency
    push_cast
    ring]
  exact compactEven_integral_zero (k.val + 1) (by omega) _

private theorem a16_integral_lower (j : Fin 16) :
    (lean16Row j).integralLower ≤ -(∫ t in (0 : ℝ)..1, meshWaveSum (lean16Row j).residual t) := by
  let r := lean16Row j
  let I (w : WaveTerm) := ∫ t in (0 : ℝ)..1, quadratureWave w.1 w.2.1 t
  have hlow : (compactLowerSum r : ℝ) ≤ (r.lower.map fun w => 1000 * (w.2.2 : ℝ) * I w).sum := by
    have hcast : (compactLowerSum r : ℝ) =
        (r.lower.map fun w => 1000 * (w.2.2 : ℝ) * ((quadratureWaveApprox w.1 w.2.1 : ℝ) - 2 / 10000)).sum := by
      unfold compactLowerSum
      induction r.lower with
      | nil => simp
      | cons p ps ih =>
        simp only [List.map_cons, List.sum_cons, Rat.cast_add, Rat.cast_mul, Rat.cast_ofNat,
          Rat.cast_intCast, Rat.cast_sub, Rat.cast_div, ih]
    rw [hcast]
    apply list_sum_mul_le
    intro w hw
    obtain ⟨hf, _, hpos, _⟩ := (a16_lower_checks j).2 w hw
    have h := (abs_le.mp (quadratureWaveApprox_spec w.1 w.2.1 hf)).1
    exact mul_le_mul_of_nonneg_left (by dsimp [I]; linarith only [h]) (by positivity)
  have hc : (r.integralLower : ℝ) ≤ (compactLowerSum r : ℝ) := by exact_mod_cast (a16_lower_checks j).1
  have hsect : (r.sector.map fun w => 1415 * (w.2.2 : ℝ) * I w).sum = 0 := by
    apply List.sum_eq_zero
    intro a ha
    obtain ⟨w, hw, rfl⟩ := List.mem_map.mp ha
    rw [show I w = 0 from a16_sector_integral_zero j w hw, mul_zero]
  have hneg : (r.lower.map fun w => (-1000 : ℝ) * (w.2.2 : ℝ) * I w).sum =
      -(r.lower.map fun w => 1000 * (w.2.2 : ℝ) * I w).sum := by
    induction r.lower with
    | nil => simp
    | cons a l ih => simp only [List.map_cons, List.sum_cons, ih]; ring
  rw [compactWaveSum_integral, QuadraticRow.residual]
  simp only [List.map_append, List.map_map, List.sum_append, Function.comp_def,
    Int.cast_mul, Int.cast_ofNat, Int.cast_neg]
  change (r.integralLower : ℝ) ≤ -((r.sector.map fun w => 1415 * (w.2.2 : ℝ) * I w).sum +
    (r.lower.map fun w => (-1000 : ℝ) * (w.2.2 : ℝ) * I w).sum)
  rw [hsect, hneg, zero_add, neg_neg]
  exact hc.trans hlow

/-- The A16 quadratic dual excludes squared mass at most `1118609/1000000`
for any nonnegative atomic measure on `[0, 1]` whose convolution dominates uniform
interval measure up to `10⁻⁶` on `10⁹`-bounded, `10⁹`-Lipschitz continuous tests. -/
theorem atomic_approx_dominating_1118609 {ι : Type*} (s : Finset ι) (w x : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hx : ∀ i ∈ s, 0 ≤ x i ∧ x i ≤ 1)
    (hDom : ∀ f : ℝ → ℝ, Continuous f → (∀ t, 0 ≤ f t) → (∀ t, f t ≤ 10 ^ 9) →
      (∀ t u, |f t - f u| ≤ 10 ^ 9 * |t - u|) →
      (∫ t in (0 : ℝ)..1, f t) ≤ atomicPairTest s w (fun i j => x i + x j) f + 1 / 1000000) :
    (1118609 : ℝ) / 1000000 < (∑ i ∈ s, w i) ^ 2 := by
  by_contra! hh
  apply a16_column_contradiction s w x hw hx 0 (by norm_num)
    (by simpa only [mul_zero, add_zero] using hh)
  · intro k
    let Z := compactColumn s w x (8 * ((k.val + 1 : ℕ) : ℤ))
    obtain ⟨u, hu, hproj⟩ := unit_fourier_projection Z
    have h := hDom (compactProjectionTest u (k.val + 1)) (compactProjectionTest_continuous _ _)
      (fun t => (compactProjectionTest_bounds hu _ t).1)
      (fun t => (compactProjectionTest_bounds hu _ t).2.trans (by norm_num))
      (fun t u => (compactProjectionTest_lipschitz hu (by omega) t u).trans
        (mul_le_mul_of_nonneg_right (by norm_num) (abs_nonneg _)))
    rw [compactProjectionTest_integral _ _ (by omega), compactProjectionTest_pair, show
      compactColumn s w x (8 * ((k.val + 1 : ℕ) : ℤ)) = Z from rfl, hproj] at h
    linarith
  · intro j
    let r := lean16Row j
    let V := meshWaveSum r.residual
    let f := fun t => (r.upper : ℝ) - V (clampTwo t)
    let g := fun t => (r.upper : ℝ) - V t
    have hclip : Continuous clampTwo := by unfold clampTwo; fun_prop
    have hf : Continuous f := continuous_const.sub ((compactWaveSum_continuous _).comp hclip)
    have hreg : ∀ j : Fin 16, 0 ≤ waveLipschitz (lean16Row j).residual ∧
        waveLipschitz (lean16Row j).residual ≤ 10 ^ 9 ∧ (lean16Row j).upper ≤ 1000000 := by decide
    have hB₀ : (0 : ℝ) ≤ waveLipschitz r.residual := by exact_mod_cast (hreg j).1
    have hB₁ : (waveLipschitz r.residual : ℝ) ≤ 10 ^ 9 := by exact_mod_cast (hreg j).2.1
    have hB₂ : (r.upper : ℝ) ≤ 1000000 := by exact_mod_cast (hreg j).2.2
    have h := hDom f hf (fun t => sub_nonneg.mpr (meshTest_upper (a16_residual_checks j)
      (clampTwo_spec t).1 (by simpa using (clampTwo_spec t).2.1))) (fun t => by
        have hn := meshTest_upper (a16_neg_residual_checks j) (clampTwo_spec t).1
          (show clampTwo t ≤ (2 : ℕ) by simpa using (clampTwo_spec t).2.1)
        rw [compactNegResidual] at hn
        dsimp [f, V]
        norm_num at hn ⊢
        linarith only [hn, hB₂]) (fun t u => by
          have hw := waveLipschitz_bound r.residual (clampTwo t) (clampTwo u)
          have hz := mul_le_mul hB₁ (clampTwo_lipschitz t u) (abs_nonneg _) (by positivity : (0 : ℝ) ≤ 10 ^ 9)
          dsimp [f]
          rw [show (r.upper : ℝ) - V (clampTwo t) - ((r.upper : ℝ) - V (clampTwo u)) =
            -(V (clampTwo t) - V (clampTwo u)) by ring, abs_neg]
          exact hw.trans hz)
    have he (t : ℝ) (ht : 0 ≤ t) (ht' : t ≤ 2) : f t = g t := by
      dsimp [f, g]
      rw [(clampTwo_spec t).2.2 ht ht']
    have hinter : (∫ t in (0 : ℝ)..1, f t) = ∫ t in (0 : ℝ)..1, g t := by
      apply intervalIntegral.integral_congr
      intro t ht
      rw [Set.uIcc_of_le zero_le_one] at ht
      exact he t ht.1 (ht.2.trans (by norm_num))
    have hpair : atomicPairTest s w (fun i j => x i + x j) f =
        atomicPairTest s w (fun i j => x i + x j) g := by
      unfold atomicPairTest
      apply sum_congr rfl
      intro i hi
      apply sum_congr rfl
      intro k hk
      rw [he _ (add_nonneg (hx i hi).1 (hx k hk).1) (by linarith [(hx i hi).2, (hx k hk).2])]
    rw [hinter, hpair] at h
    have hc := (compactWaveSum_continuous r.residual).intervalIntegrable (μ := MeasureTheory.volume) (0 : ℝ) 1
    unfold g at h
    rw [intervalIntegral.integral_sub (continuous_const.intervalIntegrable 0 1) hc,
      intervalIntegral.integral_const, atomicPairTest_sub, atomicPairTest_const] at h
    simp only [sub_zero, one_smul] at h
    have hI := a16_integral_lower j
    change (r.integralLower : ℝ) ≤ -(∫ t in (0 : ℝ)..1, V t) at hI
    change atomicPairTest s w (fun i j => x i + x j) V ≤ _
    linarith only [h, hI]

/-- Quantitative finite transfer from interval convolution bounds to the strengthened bit-count threshold. -/
theorem binaryOnes_eventually_strict_1118609_of_interval {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i) {κ : ℝ} (hκ : 0 < κ)
    (hinterval : ∀ ε > 0, ∃ D P : ℝ, 0 ≤ D ∧ 0 ≤ P ∧ ∀ N u v : ℕ, u ≤ v → v ≤ N →
      κ * ((v : ℝ) - u) ≤ (binaryPairs a v : ℝ) - binaryPairs a u +
        ε * N + D * (binaryOnes a N : ℝ) + P) :
    ∀ᶠ N : ℕ in atTop,
      Real.sqrt ((1118609 : ℝ) / 1000000 * κ) < (binaryOnes a N : ℝ) / Real.sqrt N := by
  let ρ := Real.sqrt ((1118609 : ℝ) / 1000000 * κ)
  let τ := Real.sqrt κ
  have hτ : 0 < τ := Real.sqrt_pos.mpr hκ
  have hτ₂ : τ ^ 2 = κ := Real.sq_sqrt hκ.le
  have hρ : 0 ≤ ρ := Real.sqrt_nonneg _
  have hρ₂ : ρ ^ 2 = (1118609 : ℝ) / 1000000 * κ := Real.sq_sqrt (by positivity)
  have hlarge := binarySumTest_eventually_lower ha₀ ha hκ.le hinterval hρ
    (show (0 : ℝ) ≤ 10 ^ 9 by norm_num) (show (0 : ℝ) ≤ 10 ^ 9 by norm_num)
    (show 0 < κ / 1000000 by positivity)
  filter_upwards [hlarge] with N hN
  obtain ⟨hN, htest⟩ := hN
  by_contra! hsmall
  let s := range (N + 1)
  let w (i : ℕ) := binaryAtomWeight a N i / τ
  let x := binaryAtomLocation N
  have hw (i : ℕ) : 0 ≤ w i := div_nonneg
    (div_nonneg (by exact_mod_cast ha i) (Real.sqrt_nonneg _)) hτ.le
  have hx (i : ℕ) (hi : i ∈ s) : 0 ≤ x i ∧ x i ≤ 1 := by
    have hi' : (i : ℝ) ≤ N := by
      exact_mod_cast (show i ≤ N by have := mem_range.mp hi; omega)
    have hp : (0 : ℝ) < N := by exact_mod_cast hN
    exact ⟨div_nonneg (by positivity) hp.le, (div_le_one hp).mpr hi'⟩
  have hscaled (f : ℝ → ℝ) : atomicPairTest s w (fun i j => x i + x j) f = binarySumTest a N f / κ := by
    unfold binarySumTest atomicPairTest
    dsimp only [w, s, x]
    rw [Finset.sum_div]
    apply sum_congr rfl
    intro i _
    rw [Finset.sum_div]
    apply sum_congr rfl
    intro j _
    rw [div_mul_div_comm, ← pow_two, hτ₂, div_mul_eq_mul_div]
  have hex := atomic_approx_dominating_1118609 s w x (fun i _ => hw i) hx (by
    intro f hc hf hb hl
    have hh := htest hsmall f hc hf hb hl
    rw [hscaled]
    rw [show binarySumTest a N f / κ + 1 / 1000000 =
      (binarySumTest a N f + κ / 1000000) / κ by field_simp]
    apply (le_div_iff₀ hκ).mpr
    linarith only [hh])
  have hm : (∑ i ∈ s, w i) = ((binaryOnes a N : ℝ) / Real.sqrt N) / τ := by
    simp only [w, s, ← sum_div, binary_atom_mass a ha₀ N]
  have hmass : (∑ i ∈ s, w i) ≤ ρ / τ := by
    rw [hm]
    exact div_le_div_of_nonneg_right hsmall hτ.le
  have hsq := (sq_le_sq₀ (sum_nonneg (fun i _ => hw i)) (div_nonneg hρ hτ.le)).mpr hmass
  rw [div_pow, hρ₂, hτ₂, mul_div_cancel_right₀ _ hκ.ne'] at hsq
  exact (not_le_of_gt hex) hsq

private theorem a16_midpoint_residual_le (N : ℕ) (hN : 7 ≤ N) (j : Fin 16) :
    midpointTest N (meshWaveSum (lean16Row j).residual) ≤ -((lean16Row j).integralLower : ℝ) := by
  let r := lean16Row j
  have hlow : (compactLowerSum r : ℝ) ≤
      (r.lower.map fun w => 1000 * (w.2.2 : ℝ) * midpointTest N (quadratureWave w.1 w.2.1)).sum := by
    have hcast : (compactLowerSum r : ℝ) =
        (r.lower.map fun w => (1000 : ℝ) * (w.2.2 : ℝ) *
          ((quadratureWaveApprox w.1 w.2.1 : ℝ) - 2 / 10000)).sum := by
      unfold compactLowerSum
      induction r.lower with
      | nil => simp
      | cons p ps ih => simp only [List.map_cons, List.sum_cons, Rat.cast_add, Rat.cast_mul,
          Rat.cast_ofNat, Rat.cast_intCast, Rat.cast_sub, Rat.cast_div, ih]
    rw [hcast]
    apply list_sum_mul_le
    intro w hw
    obtain ⟨hf, hf', hn, hq⟩ := (a16_lower_checks j).2 w hw
    obtain ⟨c, hc, hc', he⟩ := midpoint_wave_compare N hN hf hf' w.2.1
    have hap := (abs_le.mp (quadratureWaveApprox_spec w.1 w.2.1 hf)).1
    have hq' : (2 : ℝ) / 10000 ≤ quadratureWaveApprox w.1 w.2.1 := by
      have hcast := Rat.cast_mono (K := ℝ) hq
      push_cast at hcast
      exact hcast
    have hpos : 0 ≤ midpointTest N (quadratureWave w.1 w.2.1) :=
      nonneg_of_mul_nonneg_right (by linarith only [hap, hq', he]) hc
    have hle := mul_le_mul_of_nonneg_right hc' hpos
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    linarith only [hap, he, hle]
  have hsect : (r.sector.map fun w => 1415 * (w.2.2 : ℝ) *
      midpointTest N (quadratureWave w.1 w.2.1)).sum = 0 := by
    have hp : ∀ j : Fin 16, ∀ w ∈ (lean16Row j).sector, 0 < w.1 ∧ w.1 ≤ 48 := by decide
    apply List.sum_eq_zero
    intro v hv
    obtain ⟨w, hw, rfl⟩ := List.mem_map.mp hv
    obtain ⟨c, hc, _, h⟩ := midpoint_wave_compare N hN (hp j w hw).1 (hp j w hw).2 w.2.1
    rw [a16_sector_integral_zero j w hw] at h
    rw [(mul_eq_zero.mp h.symm).resolve_left hc.ne', mul_zero]
  have hneg (l : List WaveTerm) :
      (l.map fun w => (-1000 : ℝ) * (w.2.2 : ℝ) * midpointTest N (quadratureWave w.1 w.2.1)).sum =
      -(l.map fun w => 1000 * (w.2.2 : ℝ) * midpointTest N (quadratureWave w.1 w.2.1)).sum := by
    induction l with
    | nil => simp
    | cons a l ih => simp only [List.map_cons, List.sum_cons, ih]; ring
  have hc : (r.integralLower : ℝ) ≤ (compactLowerSum r : ℝ) := by exact_mod_cast (a16_lower_checks j).1
  rw [midpointTest_meshWaveSum, QuadraticRow.residual]
  simp only [List.map_append, List.map_map, List.sum_append, Function.comp_def,
    Int.cast_mul, Int.cast_ofNat, Int.cast_neg]
  change (r.sector.map fun w => 1415 * (w.2.2 : ℝ) * midpointTest N (quadratureWave w.1 w.2.1)).sum +
    (r.lower.map fun w => (-1000 : ℝ) * (w.2.2 : ℝ) * midpointTest N (quadratureWave w.1 w.2.1)).sum ≤ _
  rw [hsect, hneg, zero_add]
  linarith only [hc, hlow]

/-- The A16 dual handles the exact midpoint grid with an added positive error measure. -/
theorem atomic_midpoint_dominating_1118609 {ι η : Type*}
    (s : Finset ι) (w x : ι → ℝ) (err : Finset η) (v y : η → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hx : ∀ i ∈ s, 0 ≤ x i ∧ x i ≤ 1)
    (hv : ∀ i ∈ err, 0 ≤ v i) (hy : ∀ i ∈ err, 0 ≤ y i ∧ y i ≤ 2)
    (N : ℕ) (hN : 7 ≤ N)
    (hdom : ∀ f : ℝ → ℝ, (∀ t, 0 ≤ t → t ≤ 2 → 0 ≤ f t) →
      midpointTest N f ≤ atomicPairTest s w (fun i j => x i + x j) f + ∑ i ∈ err, v i * f (y i)) :
    (1118609 : ℝ) / 1000000 < (∑ i ∈ s, w i) ^ 2 + 4 * ∑ i ∈ err, v i := by
  by_contra! hh
  let e := ∑ i ∈ err, v i
  have he : 0 ≤ e := sum_nonneg hv
  apply a16_column_contradiction s w x hw hx e he hh
  · intro k
    let Z := compactColumn s w x (8 * ((k.val + 1 : ℕ) : ℤ))
    obtain ⟨u, hu, hproj⟩ := unit_fourier_projection Z
    let f := compactProjectionTest u (k.val + 1)
    have hf := hdom f (fun t _ _ => (compactProjectionTest_bounds hu _ t).1)
    have herr : (∑ i ∈ err, v i * f (y i)) ≤ 2 * e := by
      rw [mul_sum]
      exact sum_le_sum fun i hi => by
        simpa only [mul_comm (v i) 2] using
          mul_le_mul_of_nonneg_left (compactProjectionTest_bounds hu _ (y i)).2 (hv i hi)
    dsimp only [f] at hf
    rw [midpoint_projectionTest N hN _ (by omega : 0 < k.val + 1) (by omega : k.val + 1 ≤ 6),
      compactProjectionTest_pair, show compactColumn s w x (8 * ((k.val + 1 : ℕ) : ℤ)) = Z from rfl,
      hproj] at hf
    linarith only [hf, herr]
  · intro j
    let r := lean16Row j
    let V := meshWaveSum r.residual
    let f := fun t => (r.upper : ℝ) - V t
    have hf := hdom f (fun t ht ht' => sub_nonneg.mpr
      (meshTest_upper (L := 2) (a16_residual_checks j) ht (by exact_mod_cast ht')))
    have herr : (∑ i ∈ err, v i * f (y i)) ≤ ((r.upper : ℝ) + 1500000) * e := by
      rw [mul_sum]
      apply sum_le_sum
      intro i hi
      have h := meshTest_upper (L := 2) (a16_neg_residual_checks j) (hy i hi).1
        (by exact_mod_cast (hy i hi).2)
      rw [compactNegResidual] at h
      have hb : f (y i) ≤ (r.upper : ℝ) + 1500000 := by
        dsimp [f, V]
        norm_num at h
        linarith only [h]
      simpa only [mul_comm (v i) ((r.upper : ℝ) + 1500000)] using
        mul_le_mul_of_nonneg_left hb (hv i hi)
    have hmid := a16_midpoint_residual_le N hN j
    dsimp only [f] at hf
    rw [midpointTest_sub, midpointTest_const _ (by omega), atomicPairTest_sub, atomicPairTest_const] at hf
    change atomicPairTest s w (fun i j => x i + x j) V ≤ _
    linarith only [hf, hmid, herr]

/-- An unrestricted finite additive two-basis satisfies the explicit `500000/1118609` bound. -/
theorem finite_additive_two_basis_1118609 (A : Finset ℕ) (n : ℕ)
    (hcover : ∀ m ≤ n, ∃ a ∈ A, ∃ b ∈ A, a + b = m) :
    ((n + 1 : ℕ) : ℝ) < (500000 : ℝ) / 1118609 * ((A.card : ℝ) ^ 2 + 4 * (A.card : ℝ)) := by
  let N := n + 1
  let S := A.filter fun a => a < N
  let X (a : ℕ) : ℝ := ((a : ℝ) + 1 / 4) / N
  let q := Real.sqrt (2 * (N : ℝ))
  have hN : (0 : ℝ) < N := by dsimp [N]; positivity
  have hq : 0 < q := Real.sqrt_pos.mpr (by positivity)
  have hq₂ : q ^ 2 = 2 * (N : ℝ) := Real.sq_sqrt (by positivity)
  have hS (a : ℕ) (ha : a ∈ S) : a < N := (mem_filter.mp ha).2
  have hcv (j : ℕ) (hj : j < N) : ∃ a ∈ S, ∃ b ∈ S, a + b = j := by
    obtain ⟨a, ha, b, hb, h⟩ := hcover j (by dsimp [N] at hj; omega)
    exact ⟨a, mem_filter.mpr ⟨ha, by omega⟩, b, mem_filter.mpr ⟨hb, by omega⟩, h⟩
  have hX (a : ℕ) (ha : a ∈ S) : 0 ≤ X a ∧ X a ≤ 1 := by
    have haR : (a : ℝ) + 1 ≤ N := by exact_mod_cast Nat.succ_le_of_lt (hS a ha)
    exact ⟨by dsimp [X]; positivity, (div_le_one hN).mpr (by linarith)⟩
  have hmid (a b : ℕ) : X a + X b = gridMidpoint N (a + b) := by
    unfold X gridMidpoint
    push_cast
    ring
  have hM : (∑ _ ∈ S, (1 : ℝ) / q) ^ 2 = (S.card : ℝ) ^ 2 / (2 * (N : ℝ)) := by
    rw [sum_const, nsmul_eq_mul, mul_one_div, div_pow, hq₂]
  have hE : (∑ _ ∈ S, (1 : ℝ) / (2 * (N : ℝ))) = (S.card : ℝ) / (2 * (N : ℝ)) := by
    rw [sum_const, nsmul_eq_mul, mul_one_div]
  have ht (f : ℝ → ℝ) :
      atomicPairTest S (fun _ => 1 / q) (fun a b => X a + X b) f =
        (∑ a ∈ S, ∑ b ∈ S, f (gridMidpoint N (a + b))) / (2 * (N : ℝ)) := by
    have hq₂' : (1 / q) * (1 / q) = 1 / (2 * (N : ℝ)) := by rw [← pow_two, div_pow, one_pow, hq₂]
    simp only [atomicPairTest, hmid, hq₂', div_mul_eq_mul_div, one_mul, sum_div]
  have hdom (f : ℝ → ℝ) (hf : ∀ t, 0 ≤ t → t ≤ 2 → 0 ≤ f t) :
      midpointTest N f ≤ atomicPairTest S (fun _ => 1 / q) (fun a b => X a + X b) f +
        ∑ i ∈ S, (1 / (2 * (N : ℝ))) * f (X i + X i) := by
    have hb := basis_weighted_pairs S N hS hcv f hf
    rw [ht]
    simp only [hmid, div_mul_eq_mul_div, one_mul, ← sum_div]
    rw [← add_div]
    unfold midpointTest
    rw [div_le_div_iff₀ hN (by positivity)]
    nlinarith only [mul_le_mul_of_nonneg_right hb hN.le]
  have hcnt : (N : ℝ) ≤ ((S.card : ℝ) ^ 2 + S.card) / 2 := by
    have h := hdom (fun _ => 1) (by intros; norm_num)
    rw [midpointTest_const _ (by dsimp [N]; omega), atomicPairTest_const, one_mul, hM] at h
    simp only [mul_one, hE, ← add_div] at h
    have hh := (le_div_iff₀ (by positivity : (0 : ℝ) < 2 * (N : ℝ))).mp h
    linarith only [hh]
  have hc : (N : ℝ) < (500000 : ℝ) / 1118609 * ((S.card : ℝ) ^ 2 + 4 * (S.card : ℝ)) := by
    by_cases hlarge : 7 ≤ N
    · have hh := atomic_midpoint_dominating_1118609 S (fun _ => 1 / q) X S
        (fun _ => 1 / (2 * (N : ℝ))) (fun a => X a + X a)
        (fun _ _ => by positivity) hX (fun _ _ => by positivity)
        (fun a ha => ⟨add_nonneg (hX a ha).1 (hX a ha).1, by linarith [(hX a ha).2]⟩) N hlarge hdom
      rw [hM, hE, ← mul_div_assoc, ← add_div] at hh
      have hh' := (lt_div_iff₀ (by positivity : (0 : ℝ) < 2 * (N : ℝ))).mp hh
      linarith only [hh']
    · have hNR : (N : ℝ) ≤ 6 := by exact_mod_cast (show N ≤ 6 by omega)
      by_cases hs : 3 ≤ S.card
      · have hsR : (3 : ℝ) ≤ S.card := by exact_mod_cast hs
        nlinarith only [hNR, hsR, sq_nonneg ((S.card : ℝ) - 3)]
      · have hs' : S.card = 0 ∨ S.card = 1 ∨ S.card = 2 := by omega
        rcases hs' with hs' | hs' | hs'
        · norm_num [hs'] at hcnt
        · have hB : N ≤ 1 := by simpa [hs'] using hcnt
          exact (show (N : ℝ) ≤ 1 by exact_mod_cast hB).trans_lt (by norm_num [hs'])
        · have hB : (N : ℝ) ≤ 3 := by rw [hs'] at hcnt; norm_num at hcnt; exact_mod_cast hcnt
          exact hB.trans_lt (by norm_num [hs'])
  have hcard : S.card ≤ A.card := card_le_card (filter_subset _ _)
  have hR : (S.card : ℝ) ≤ A.card := by exact_mod_cast hcard
  have hR₂ : (S.card : ℝ) ^ 2 ≤ (A.card : ℝ) ^ 2 := by gcongr
  exact hc.trans_le (by linarith only [hR, hR₂])

theorem finite_additive_two_basis_1118609_coefficient :
    (500000 : ℝ) / 1118609 < (447 : ℝ) / 1000 := by norm_num

/-! ## Quaternary recurrent digits -/

private def base4Digit (x : ℝ) (n : ℕ) : Fin 4 :=
  ⟨wordAt 4 1 x n, by simpa using wordAt_lt (by decide : 1 ≤ 4) 1 x n⟩

/-- A digit recurs if it occurs at an arbitrarily late zero-based shift. -/
def Base4DigitRecurrent (x : ℝ) (d : Fin 4) : Prop :=
  ∀ N : ℕ, ∃ n ≥ N, wordAt 4 1 x n = d.val

/-- Three distinct canonical quaternary digits recur in the expansion of `x`. -/
def HasThreeBase4RecurrentDigits (x : ℝ) : Prop :=
  ∃ a b c : Fin 4, a ≠ b ∧ a ≠ c ∧ b ≠ c ∧
    Base4DigitRecurrent x a ∧ Base4DigitRecurrent x b ∧ Base4DigitRecurrent x c

private def base4Alphabet (a : Fin 6) : List (Fin 4) :=
  (![ [0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3] ] : Fin 6 → List (Fin 4)) a

private theorem coverTwoBase4Digits (p : Fin 4 → Prop)
    (h : ¬ ∃ a b c : Fin 4, a ≠ b ∧ a ≠ c ∧ b ≠ c ∧ p a ∧ p b ∧ p c) :
    ∃ a : Fin 6, ∀ d, p d → d ∈ base4Alphabet a := by
  classical
  have hb : ∀ b₀ b₁ b₂ b₃ : Bool, let b : Fin 4 → Bool := ![b₀, b₁, b₂, b₃]
      (¬ ∃ a c d : Fin 4, a ≠ c ∧ a ≠ d ∧ c ≠ d ∧ b a ∧ b c ∧ b d) →
        ∃ a : Fin 6, ∀ d : Fin 4, b d → d ∈ base4Alphabet a := by decide +kernel
  let b (d : Fin 4) := decide (p d)
  have he : (![b 0, b 1, b 2, b 3] : Fin 4 → Bool) = b := by
    funext i
    fin_cases i <;> rfl
  have hd := hb (b 0) (b 1) (b 2) (b 3)
  dsimp only at hd
  rw [he] at hd
  simpa only [b, decide_eq_true_eq] using hd (by simpa only [b, decide_eq_true_eq] using h)

private theorem base4_eventually_in_alphabet {x : ℝ} (h : ¬ HasThreeBase4RecurrentDigits x) :
    ∃ a : Fin 6, ∀ᶠ n : ℕ in atTop, base4Digit x n ∈ base4Alphabet a := by
  classical
  obtain ⟨a, ha⟩ := coverTwoBase4Digits (Base4DigitRecurrent x) h
  refine ⟨a, ?_⟩
  have hd (d : Fin 4) : ∀ᶠ n : ℕ in atTop,
      Base4DigitRecurrent x d ∨ base4Digit x n ≠ d := by
    by_cases hr : Base4DigitRecurrent x d
    · exact .of_forall fun _ => Or.inl hr
    · unfold Base4DigitRecurrent at hr
      push Not at hr
      obtain ⟨N, hN⟩ := hr
      refine eventually_atTop.mpr ⟨N, fun n hn => Or.inr fun he => hN n hn ?_⟩
      exact congrArg Fin.val he
  filter_upwards [eventually_all.mpr hd] with n hn
  exact ha _ ((hn _).resolve_right (not_not_intro rfl))

-- Edges record the next carry and the input digit. The output digit is fixed
-- by this data and the current carry.
private def base4CarryEdges (a b : Fin 6) (h : Fin 9) : List (Fin 9 × Fin 4) :=
  (base4Alphabet a).flatMap fun d => (base4Alphabet b).filterMap fun e =>
    let k : ℤ := 4 * (h.val : ℤ) + (e.val : ℤ) - 9 * (d.val : ℤ)
    if hk : 0 ≤ k ∧ k < 9 then some (⟨k.toNat, by omega⟩, d) else none

private def base4Reach (a b : Fin 6) : ℕ → Fin 9 → List (Fin 9)
  | 0, h => [h]
  | n + 1, h => (h :: (base4CarryEdges a b h).flatMap (fun e => base4Reach a b n e.1)).eraseDups

-- Rank is the size of the reachable set after nine steps with shorter paths included.
private def base4CarryRank (a b : Fin 6) (h : Fin 9) : ℕ := (base4Reach a b 9 h).length

private def base4LevelEdge (a b : Fin 6) (h : Fin 9) : Option (Fin 9 × Fin 4) :=
  (base4CarryEdges a b h).find? fun e => base4CarryRank a b e.1 == base4CarryRank a b h

set_option maxRecDepth 4096 in
set_option maxHeartbeats 0 in
private theorem base4_carry_certificate (a b : Fin 6) (h : Fin 9) :
    ∀ e ∈ base4CarryEdges a b h,
      base4CarryRank a b e.1 ≤ base4CarryRank a b h ∧
      (base4CarryRank a b e.1 = base4CarryRank a b h → base4LevelEdge a b h = some e) := by
  fin_cases a <;> fin_cases b <;> fin_cases h <;> decide +kernel

private def base4Carry (x : ℝ) (n : ℕ) : Fin 9 :=
  ⟨⌊9 * shift 4 x n⌋₊, (Nat.floor_lt (mul_nonneg (by norm_num) (shift_bounds 4 x n).1)).mpr
    (by norm_num; linarith [(shift_bounds 4 x n).2])⟩

private theorem base4_shift_step (x : ℝ) (n : ℕ) :
    shift 4 x (n + 1) = 4 * shift 4 x n - (base4Digit x n).val := by
  rw [shift_step, Int.fract]
  have h := (Int.natCast_floor_eq_floor (mul_nonneg (by norm_num : (0 : ℝ) ≤ 4) (shift_bounds 4 x n).1))
  norm_num [base4Digit, wordAt, ← h]

private theorem base4_carry_relation (x : ℝ) (n : ℕ) :
    9 * shift 4 x n = (base4Carry x n).val + shift 4 (9 * x) n := by
  have h : 9 * shift 4 x n =
      (4 : ℝ) ^ n * (9 * x) - ((9 * ⌊(4 : ℝ) ^ n * x⌋ : ℤ) : ℝ) := by
    simp only [shift, Int.fract, Nat.cast_ofNat, Int.cast_mul, Int.cast_ofNat]
    ring
  have hf : Int.fract (9 * shift 4 x n) = shift 4 (9 * x) n := by
    rw [h, Int.fract_sub_intCast]
    rfl
  have hn := Int.natCast_floor_eq_floor (mul_nonneg (by norm_num : (0 : ℝ) ≤ 9) (shift_bounds 4 x n).1)
  rw [Int.fract, ← hn] at hf
  change _ - ((base4Carry x n).val : ℝ) = _ at hf
  linarith

private theorem base4_carry_step (x : ℝ) (n : ℕ) :
    ((base4Carry x (n + 1)).val : ℤ) =
      4 * (base4Carry x n).val + (base4Digit (9 * x) n).val - 9 * (base4Digit x n).val := by
  have hc := base4_carry_relation x n
  have hn := base4_carry_relation x (n + 1)
  rw [base4_shift_step, base4_shift_step] at hn
  have h : ((base4Carry x (n + 1)).val : ℝ) =
      4 * (base4Carry x n).val + (base4Digit (9 * x) n).val - 9 * (base4Digit x n).val := by
    linarith only [hc, hn]
  exact_mod_cast h

private theorem base4_actual_edge (x : ℝ) (n : ℕ) (a b : Fin 6)
    (hd : base4Digit x n ∈ base4Alphabet a) (he : base4Digit (9 * x) n ∈ base4Alphabet b) :
    (base4Carry x (n + 1), base4Digit x n) ∈ base4CarryEdges a b (base4Carry x n) := by
  apply List.mem_flatMap.mpr
  refine ⟨_, hd, List.mem_filterMap.mpr ⟨_, he, ?_⟩⟩
  have hn := base4_carry_step x n
  have hh : ((base4Carry x (n + 1)).val : ℤ) < 9 := by exact_mod_cast (base4Carry x (n + 1)).isLt
  simp only [← hn, Int.natCast_nonneg, true_and, hh, dite_true, Int.toNat_natCast]

private theorem irrational_precludes_equal_shifts {x : ℝ} (hx : Irrational x) {i j : ℕ}
    (hne : i ≠ j) (h : shift 4 x i = shift 4 x j) : False := by
  let a : ℤ := ⌊(4 : ℝ) ^ i * x⌋ - ⌊(4 : ℝ) ^ j * x⌋
  let b : ℤ := 4 ^ i - 4 ^ j
  have hb : (b : ℝ) ≠ 0 := by
    dsimp [b]
    push_cast
    exact sub_ne_zero.mpr (fun he => hne ((pow_right_strictMono₀ (by norm_num : (1 : ℝ) < 4)).injective he))
  have he : x = (a : ℝ) / (b : ℝ) := by
    apply (eq_div_iff hb).mpr
    dsimp [a, b]
    push_cast
    unfold shift Int.fract at h
    linear_combination h
  exact (irrational_iff_ne_rational x).mp hx a b (by exact_mod_cast hb) he

/-- For each irrational real input, one of the two indicated quaternary expansions has
three distinct recurrent digits. -/
theorem base4_three_recurrent_or_nine_mul (x : ℝ) (hx : Irrational x) :
    HasThreeBase4RecurrentDigits x ∨ HasThreeBase4RecurrentDigits (9 * x) := by
  classical
  by_contra! h
  obtain ⟨a, ha⟩ := base4_eventually_in_alphabet h.1
  obtain ⟨b, hb⟩ := base4_eventually_in_alphabet h.2
  obtain ⟨N, hN⟩ := eventually_atTop.mp (ha.and hb)
  let r (n : ℕ) := base4CarryRank a b (base4Carry x n)
  have he (n : ℕ) (hn : N ≤ n) := base4_carry_certificate a b (base4Carry x n) _
    (base4_actual_edge x n a b (hN n hn).1 (hN n hn).2)
  have hmin : ∃ m, ∃ n ≥ N, r n = m := ⟨r N, N, le_rfl, rfl⟩
  obtain ⟨M, hM, hMr⟩ := Nat.find_spec hmin
  have hstable (n : ℕ) (hn : M ≤ n) : r n = Nat.find hmin := by
    apply le_antisymm _ (Nat.find_min' hmin ⟨n, hM.trans hn, rfl⟩)
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hn
    induction k with
    | zero => simpa only [add_zero] using hMr.le
    | succ k ih =>
      exact (he (M + k) (by omega)).1.trans (ih (by omega))
  have hstep (i j : ℕ) (hi : M ≤ i) (hj : M ≤ j) (hij : base4Carry x i = base4Carry x j) :
      base4Carry x (i + 1) = base4Carry x (j + 1) ∧ base4Digit x i = base4Digit x j := by
    have h₁ := (he i (hM.trans hi)).2 ((hstable _ (by omega)).trans (hstable i hi).symm)
    have h₂ := (he j (hM.trans hj)).2 ((hstable _ (by omega)).trans (hstable j hj).symm)
    rw [hij, h₂] at h₁
    exact ⟨congrArg Prod.fst (Option.some.inj h₁.symm), congrArg Prod.snd (Option.some.inj h₁.symm)⟩
  obtain ⟨i, j, hij, hcarry⟩ := Fintype.exists_ne_map_eq_of_card_lt
    (fun k : Fin 10 => base4Carry x (M + k.val)) (by simp)
  let I := M + i.val
  let J := M + j.val
  have hsync (k : ℕ) : base4Carry x (I + k) = base4Carry x (J + k) := by
    induction k with
    | zero => simpa [I, J] using hcarry
    | succ k ih => exact (hstep _ _ (by dsimp [I]; omega) (by dsimp [J]; omega) ih).1
  have hdiff (k : ℕ) :
      shift 4 x (I + k) - shift 4 x (J + k) =
        4 ^ k * (shift 4 x I - shift 4 x J) := by
    induction k with
    | zero => simp
    | succ k ih =>
      obtain ⟨_, hd⟩ := hstep (I + k) (J + k) (by dsimp [I]; omega) (by dsimp [J]; omega) (hsync k)
      rw [← Nat.add_assoc, ← Nat.add_assoc, base4_shift_step, base4_shift_step, hd, pow_succ]
      linear_combination 4 * ih
  have hshift : shift 4 x I = shift 4 x J := by
    by_contra hne
    let δ := |shift 4 x I - shift 4 x J|
    have hδ : 0 < δ := abs_pos.mpr (sub_ne_zero.mpr hne)
    obtain ⟨k, hk⟩ := pow_unbounded_of_one_lt (1 / δ) (by norm_num : (1 : ℝ) < 4)
    have hk' : 1 < (4 : ℝ) ^ k * δ := (div_lt_iff₀ hδ).mp hk
    have hh : |shift 4 x (I + k) - shift 4 x (J + k)| < 1 := by
      apply abs_lt.mpr
      have h₁ := shift_bounds 4 x (I + k)
      have h₂ := shift_bounds 4 x (J + k)
      constructor <;> linarith [h₁.1, h₁.2, h₂.1, h₂.2]
    rw [hdiff, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (4 : ℝ) ^ k)] at hh
    exact (not_lt_of_gt hk') hh
  exact irrational_precludes_equal_shifts hx (by
    intro h
    exact hij (Fin.ext (by dsimp [I, J] at h; omega))) hshift

/-- The Padé irrationality argument supplies an unconditional input for Euler's number. -/
theorem base4_three_recurrent_e_or_nine_mul :
    HasThreeBase4RecurrentDigits (Real.exp 1) ∨ HasThreeBase4RecurrentDigits (9 * Real.exp 1) := by
  apply base4_three_recurrent_or_nine_mul
  rw [irrational_iff_ne_rational]
  intro a b hb he
  have hq : 0 < b.natAbs := Int.natAbs_pos.mpr hb
  have hbR : (b : ℝ) ≠ 0 := by exact_mod_cast hb
  have hm := (eq_div_iff hbR).mp he
  rcases Int.natAbs_eq b with hs | hs
  · apply euler_mul_ne_integer hq a
    have hc : (b.natAbs : ℤ) = b := by omega
    rw [show (b.natAbs : ℝ) = (b : ℝ) by
      simpa only [Int.cast_natCast] using congrArg (fun z : ℤ => (z : ℝ)) hc]
    linarith only [hm, mul_comm (Real.exp 1) (b : ℝ)]
  · apply euler_mul_ne_integer hq (-a)
    have hc : (b.natAbs : ℤ) = -b := by omega
    rw [show (b.natAbs : ℝ) = -(b : ℝ) by
      simpa only [Int.cast_natCast, Int.cast_neg] using congrArg (fun z : ℤ => (z : ℝ)) hc]
    push_cast
    linarith only [hm, mul_comm (Real.exp 1) (b : ℝ)]

theorem base4_three_recurrent_pi_or_nine_mul :
    HasThreeBase4RecurrentDigits Real.pi ∨ HasThreeBase4RecurrentDigits (9 * Real.pi) :=
  base4_three_recurrent_or_nine_mul Real.pi irrational_pi

theorem base4_three_recurrent_sqrt_two_or_nine_mul :
    HasThreeBase4RecurrentDigits (Real.sqrt 2) ∨ HasThreeBase4RecurrentDigits (9 * Real.sqrt 2) :=
  base4_three_recurrent_or_nine_mul _ irrational_sqrt_two

theorem base4_three_recurrent_golden_ratio_or_nine_mul :
    HasThreeBase4RecurrentDigits goldenRatio ∨ HasThreeBase4RecurrentDigits (9 * goldenRatio) := by
  apply base4_three_recurrent_or_nine_mul
  have h₅ : Irrational (Real.sqrt 5) := (show Nat.Prime 5 by decide).irrational_sqrt
  simpa [goldenRatio] using (h₅.ratCast_add (1 : ℚ)).div_ratCast (q := 2) (by norm_num)

/-! ## The upper-side ternary Euler floor -/

local notation "D" => padeDenominator

private theorem ternary_odd_coordinate_mod_four (n j : ℕ) {a b : ℤ}
    (ha : Odd a) (hb : Odd b)
    (hq : 2 * (3 : ℤ) ^ n = a * D (j + 1) + b * D j) :
    (-1 : ℤ) ^ j * a * b ≡ 1 [ZMOD 4] := by
  let s := (-1 : ℤ) ^ j
  let d : ℤ := D j
  have hd : Odd d := by
    obtain ⟨r, hr⟩ := padeDenominator_odd j
    exact ⟨r, by dsimp [d]; exact_mod_cast hr⟩
  have hmod : (s * a + b) * d ≡ 2 * (3 : ℤ) ^ n [ZMOD 4] := by
    have h := ((den_ratio_mod_eight j).of_dvd (by decide : (4 : ℤ) ∣ 8)).mul_left a
    have h' := h.add (Int.ModEq.refl (b * d))
    rw [← hq] at h'
    convert h'.symm using 1
    dsimp [s]
    ring
  have hr : 2 * (3 : ℤ) ^ n ≡ 2 [ZMOD 4] := by
    obtain ⟨t, ht⟩ := (show Odd (3 : ℤ) by decide).pow (n := n)
    change (2 * (3 : ℤ) ^ n) % 4 = 2 % 4
    rw [ht]
    omega
  have hsd : Odd (s * a) := ((show Odd (-1 : ℤ) by decide).pow (n := j)).mul ha
  have hcert : ∀ a b d : Fin 4, a.val % 2 = 1 → b.val % 2 = 1 → d.val % 2 = 1 →
      (a.val + b.val) * d.val % 4 = 2 → a.val * b.val % 4 = 1 := by decide
  let A : Fin 4 := ⟨((s * a) % 4).toNat, by omega⟩
  let B : Fin 4 := ⟨(b % 4).toNat, by omega⟩
  let C : Fin 4 := ⟨(d % 4).toNat, by omega⟩
  have hA : (A.val : ℤ) = (s * a) % 4 := by dsimp [A]; omega
  have hB : (B.val : ℤ) = b % 4 := by dsimp [B]; omega
  have hC : (C.val : ℤ) = d % 4 := by dsimp [C]; omega
  have hAB : ((A.val + B.val : ℕ) : ℤ) % 4 = (s * a + b) % 4 := by
    rw [Nat.cast_add, hA, hB, ← Int.add_emod]
  have hABC : (((A.val + B.val) * C.val : ℕ) : ℤ) % 4 = 2 := by
    rw [Nat.cast_mul, Int.mul_emod, hAB, hC, Int.emod_emod, ← Int.mul_emod]
    exact hmod.trans hr
  have hc := hcert A B C (by have := Int.odd_iff.mp hsd; omega)
    (by have := Int.odd_iff.mp hb; omega) (by have := Int.odd_iff.mp hd; omega)
    (by exact_mod_cast hABC)
  change (s * a * b) % 4 = 1
  rw [Int.mul_emod (s * a) b, ← hA, ← hB, ← Nat.cast_mul]
  exact_mod_cast hc

/-- For sufficiently late powers of three, every integer above the scaled Euler
value has positive scaled error exceeding `7 / 2 - ε`. -/
theorem euler_ternary_upper_floor_seven_halves {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, ∀ p : ℤ, (3 : ℝ) ^ n * Real.exp 1 < p →
      (7 : ℝ) / 2 - ε < (3 : ℝ) ^ n * ((p : ℝ) - (3 : ℝ) ^ n * Real.exp 1) := by
  let η := min ε (1 / 4)
  have hη : 0 < η := lt_min hε (by norm_num)
  obtain ⟨C, hC⟩ := exists_nat_gt ((1024 : ℝ) / η)
  obtain ⟨Q, hQ⟩ := euler_smooth23_floor_five_halves 1 (by decide)
    (show (0 : ℝ) < 1 / 4 by norm_num)
  let J := C + 1
  refine eventually_atTop.mpr ⟨max (max 7 Q) (D (J + 1)), ?_⟩
  intro n hn p hp
  let q : ℕ := 3 ^ n
  have hq : n ≤ q := (Nat.lt_pow_self (a := 3) (n := n) (by decide)).le
  have hq₇ : 7 ≤ q := by omega
  have hqD : D (J + 1) ≤ q := by omega
  have hqQ : Q ≤ q := by omega
  have hqpos : (0 : ℝ) < q := by dsimp [q]; positivity
  have hcast : (q : ℝ) = (3 : ℝ) ^ n := by dsimp [q]; norm_num
  rw [← hcast] at hp ⊢
  by_contra! hsmall
  have hsign : (q : ℝ) * Real.exp 1 - p < 0 := sub_neg.mpr hp
  have hsmall' : (q : ℝ) * |(q : ℝ) * Real.exp 1 - (p : ℝ)| ≤ 4 := by
    rw [abs_of_neg hsign, neg_sub]
    linarith
  obtain ⟨j, a, b, hj, _, _, hpar, _, _, hcoord, herr⟩ :=
    pade_general_half_integer (U := 4) (by norm_num) hq₇ (by dsimp [J]; omega) hqD
      (fun i hi => by
        have hi' : (1 : ℕ) < i := by
          have hCp : 0 < (1024 : ℝ) / η := by positivity
          have hCpos : (0 : ℝ) < C := hCp.trans hC
          have hCn : 0 < C := by exact_mod_cast hCpos
          dsimp [J] at hi
          omega
        simpa only [pow_zero, mul_one, one_mul] using
          smooth_padé_nonzero (s := 1) (u := 0) (v := n) hi' (by decide) p) hsmall'
  have hnear : distInt ((q : ℝ) * Real.exp 1) ≤ |(q : ℝ) * Real.exp 1 - (p : ℝ)| :=
    near_iff_distInt_le.mp ⟨p, le_rfl⟩
  have hlarge := hQ 0 n (by simpa only [pow_zero, mul_one, one_mul] using hqQ)
  have hdist : (9 : ℝ) / 4 < (q : ℝ) * distInt ((q : ℝ) * Real.exp 1) := by
    simpa only [pow_zero, mul_one, one_mul, ← hcast, show (5 : ℝ) / 2 - 1 / 4 = 9 / 4 by norm_num] using hlarge
  have habs := hdist.trans_le (mul_le_mul_of_nonneg_left hnear hqpos.le)
  rw [abs_of_neg hsign, neg_sub] at habs
  have hCJ : (C : ℝ) ≤ (j : ℝ) + 1 := by exact_mod_cast (show C ≤ j + 1 by dsimp [J] at hj; omega)
  have hη' : 64 * (4 : ℝ) ^ 2 / ((j : ℝ) + 1) < η := by
    have hb := (div_lt_iff₀ hη).mp hC
    apply (div_lt_iff₀ (by positivity)).mpr
    norm_num
    rw [mul_comm η]
    exact hb.trans_le (mul_le_mul_of_nonneg_right hCJ hη.le)
  let z : ℤ := (-1 : ℤ) ^ j * a * b
  have hclose : |(q : ℝ) * ((q : ℝ) * Real.exp 1 - p) - (z : ℝ) / 2| < η := by
    simpa only [z, Int.cast_mul, Int.cast_pow, Int.cast_neg, Int.cast_one] using herr.trans hη'
  have hz₁ : (-7 : ℝ) < z := by linarith [(abs_lt.mp hclose).2, min_le_left ε (1 / 4)]
  have hz₂ : (z : ℝ) < -4 := by linarith [(abs_lt.mp hclose).1, min_le_right ε (1 / 4)]
  have hz₁' : -7 < z := by exact_mod_cast hz₁
  have hz₂' : z < -4 := by exact_mod_cast hz₂
  by_cases hao : Odd a
  · have hbo : Odd b := Int.odd_iff.mpr (hpar ▸ Int.odd_iff.mp hao)
    have hm := ternary_odd_coordinate_mod_four n j hao hbo (by exact_mod_cast hcoord)
    change z % 4 = 1 at hm
    omega
  · have hae : Even a := Int.even_iff.mpr (by have := Int.odd_iff.not.mp hao; omega)
    have hbe : Even b := Int.even_iff.mpr (hpar ▸ Int.even_iff.mp hae)
    obtain ⟨u, hu⟩ := hae
    obtain ⟨v, hv⟩ := hbe
    have hm : z % 4 = 0 := Int.emod_eq_zero_of_dvd
      ⟨(-1 : ℤ) ^ j * u * v, by dsimp [z]; rw [hu, hv]; ring⟩
    omega

/-- A ternary run of twos beginning at position `n + 1` eventually has length at most `n - 2`. -/
theorem euler_ternary_two_run_le_sub_two :
    ∀ᶠ n : ℕ in atTop, ∀ H : ℕ,
      (∀ i < H, wordAt 3 1 (Real.exp 1) (n + i) = 2) → H ≤ n - 2 := by
  filter_upwards [euler_ternary_upper_floor_seven_halves (show (0 : ℝ) < 1 / 4 by norm_num),
    eventually_ge_atTop (2 : ℕ)] with n hn h₂ H hH
  by_contra! h
  let L := n - 1
  have hL : L ≤ H := by dsimp [L]; omega
  let t := shift 3 (Real.exp 1) n
  let B : ℝ := 3 ^ L
  let u : ℝ := 3 ^ n * Real.exp 1
  let W := wordAt 3 L (Real.exp 1) n
  have ht := shift_bounds 3 (Real.exp 1) n
  change 0 ≤ t ∧ t < 1 at ht
  have hW : (W : ℝ) ≤ B * t := Nat.floor_le (mul_nonneg (by dsimp [B]; positivity) ht.1)
  have hword := constant_ternary_word (Real.exp 1) n L 2 (fun i hi => hH i (hi.trans_le hL))
  have hEq : (2 : ℝ) * W + 2 = 2 * B := by
    dsimp [B]
    exact_mod_cast hword
  have hB : (3 : ℝ) ^ n = 3 * B := by
    have he : n = L + 1 := by dsimp [L]; omega
    conv_lhs => rw [he, pow_succ, mul_comm]
  have hu : u < (⌊u⌋ + 1 : ℤ) := by push_cast; exact Int.lt_floor_add_one _
  have hs := hn (⌊u⌋ + 1) hu
  have ht' : t = u - (⌊u⌋ : ℝ) := rfl
  have hgap : (((⌊u⌋ + 1 : ℤ) : ℝ) - u) = 1 - t := by rw [ht']; push_cast; ring
  change (7 : ℝ) / 2 - 1 / 4 < (3 : ℝ) ^ n * (((⌊u⌋ + 1 : ℤ) : ℝ) - u) at hs
  rw [hB, hgap] at hs
  nlinarith only [hs, hW, hEq]

/-- The signed floor also bounds the distance to the nearest integer whenever
the upper integer is nearest. -/
theorem euler_ternary_round_up_dist_floor_seven_halves {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, 1 / 2 ≤ shift 3 (Real.exp 1) n →
      (7 : ℝ) / 2 - ε < (3 : ℝ) ^ n * distInt ((3 : ℝ) ^ n * Real.exp 1) := by
  filter_upwards [euler_ternary_upper_floor_seven_halves hε] with n hn ht
  let u := (3 : ℝ) ^ n * Real.exp 1
  have hs := hn (⌊u⌋ + 1) (by push_cast; exact Int.lt_floor_add_one _)
  change (1 : ℝ) / 2 ≤ Int.fract u at ht
  change (7 : ℝ) / 2 - ε < (3 : ℝ) ^ n * distInt u
  rw [distInt, min_eq_right (by linarith only [ht]), Int.fract]
  push_cast at hs
  convert hs using 1
  ring

/-! ## Non-vacuity -/

private def witnessLocations (N i : ℕ) : ℝ :=
  if i = N then 0 else gridMidpoint N i

private theorem witnessLocations_mem {N i : ℕ} (hN : 0 < N) (hi : i ∈ range (N + 1)) :
    0 ≤ witnessLocations N i ∧ witnessLocations N i ≤ 1 := by
  unfold witnessLocations
  split
  · exact ⟨le_rfl, zero_le_one⟩
  · rename_i hne
    have h : (i : ℝ) + 1 ≤ N := by exact_mod_cast (show i + 1 ≤ N by have := mem_range.mp hi; omega)
    have hN' : (0 : ℝ) < N := by exact_mod_cast hN
    exact ⟨by unfold gridMidpoint; positivity, (div_le_one hN').mpr (by linarith only [h])⟩

private theorem witness_midpoint_domination {N : ℕ} (hN : 0 < N) (f : ℝ → ℝ)
    (hf : ∀ t, 0 ≤ t → t ≤ 2 → 0 ≤ f t) :
    midpointTest N f ≤ atomicPairTest (range (N + 1)) (fun _ => 1)
      (fun i j => witnessLocations N i + witnessLocations N j) f := by
  let S := range (N + 1)
  let X := witnessLocations N
  have hN' : (0 : ℝ) < N := by exact_mod_cast hN
  have hsum (i : ℕ) (hi : i ∈ S) (j : ℕ) (hj : j ∈ S) : 0 ≤ f (X i + X j) :=
    hf _ (add_nonneg (witnessLocations_mem hN hi).1 (witnessLocations_mem hN hj).1)
      (by linarith [(witnessLocations_mem hN hi).2, (witnessLocations_mem hN hj).2])
  have hNmem : N ∈ S := mem_range.mpr (Nat.lt_succ_self _)
  have hsub : range N ⊆ S := range_mono (Nat.le_succ _)
  have he (i : ℕ) (hi : i ∈ range N) : X N + X i = gridMidpoint N i := by
    simp [X, witnessLocations, (mem_range.mp hi).ne]
  have hpos : 0 ≤ ∑ i ∈ range N, f (gridMidpoint N i) :=
    sum_nonneg fun i hi => by rw [← he i hi]; exact hsum N hNmem i (hsub hi)
  unfold midpointTest atomicPairTest
  simp only [one_mul]
  calc
    _ ≤ ∑ i ∈ range N, f (gridMidpoint N i) := div_le_self hpos (by exact_mod_cast hN)
    _ = ∑ i ∈ range N, f (X N + X i) := sum_congr rfl fun i hi => congrArg f (he i hi).symm
    _ ≤ ∑ i ∈ S, f (X N + X i) := sum_le_sum_of_subset_of_nonneg hsub fun i hi _ => hsum N hNmem i hi
    _ ≤ _ := single_le_sum (fun i hi => sum_nonneg (hsum i hi)) hNmem

private theorem witness_interval_approximation {N : ℕ} (hN : 0 < N)
    (f : ℝ → ℝ) (hc : Continuous f) (hl : ∀ t u, |f t - f u| ≤ 10 ^ 9 * |t - u|) :
    (∫ t in (0 : ℝ)..1, f t) ≤ midpointTest N f + (10 : ℝ) ^ 9 / N := by
  have hN' : (0 : ℝ) < N := by exact_mod_cast hN
  let a (i : ℕ) : ℝ := (i : ℝ) / N
  let E : ℝ := (10 : ℝ) ^ 9 / N
  have hpart := intervalIntegral.sum_integral_adjacent_intervals (μ := MeasureTheory.volume) (a := a) (n := N)
    (fun i _ => hc.intervalIntegrable (a i) (a (i + 1)))
  have ha₀ : a 0 = 0 := by simp [a]
  have ha₁ : a N = 1 := div_self hN'.ne'
  rw [ha₀, ha₁] at hpart
  rw [← hpart]
  calc
    _ ≤ ∑ i ∈ range N, (f (gridMidpoint N i) + E) / N := by
      apply sum_le_sum
      intro i _
      let m := gridMidpoint N i
      have ha : a i ≤ a (i + 1) := by simp [a, div_le_div_iff_of_pos_right hN']
      have hlen : a (i + 1) - a i = 1 / (N : ℝ) := by simp [a, ← sub_div]
      have hmid₀ : a i ≤ m := by
        dsimp [m, gridMidpoint, a]
        gcongr
        linarith
      have hmid₁ : m ≤ a (i + 1) := by
        dsimp [m, gridMidpoint, a]
        push_cast
        gcongr
        linarith
      have h := intervalIntegral.integral_mono_on (μ := MeasureTheory.volume) ha (hc.intervalIntegrable _ _)
        ((continuous_const (y := f m + E)).intervalIntegrable _ _) (fun t ht => by
          have hh : |t - m| ≤ 1 / (N : ℝ) := abs_le.mpr
            ⟨by linarith only [ht.1, hmid₁, hlen], by linarith only [ht.2, hmid₀, hlen]⟩
          have h₁ := (le_abs_self (f t - f m)).trans (hl t m)
          have h₂ := mul_le_mul_of_nonneg_left hh (by positivity : (0 : ℝ) ≤ 10 ^ 9)
          rw [mul_one_div] at h₂
          exact sub_le_iff_le_add'.mp (h₁.trans h₂))
      simpa only [intervalIntegral.integral_const, hlen, smul_eq_mul, one_div, inv_mul_eq_div] using h
    _ = _ := by
      rw [← sum_div, sum_add_distrib, sum_const, card_range, nsmul_eq_mul, add_div,
        mul_div_cancel_left₀ _ hN'.ne']
      rfl

example :
    ∃ (s : Finset ℕ) (w x : ℕ → ℝ), s.Nonempty ∧ (∀ i ∈ s, 0 ≤ w i) ∧
      (∀ i ∈ s, 0 ≤ x i ∧ x i ≤ 1) ∧
      (∀ f : ℝ → ℝ, Continuous f → (∀ t, 0 ≤ f t) → (∀ t, f t ≤ 10 ^ 9) →
        (∀ t u, |f t - f u| ≤ 10 ^ 9 * |t - u|) →
        (∫ t in (0 : ℝ)..1, f t) ≤ atomicPairTest s w (fun i j => x i + x j) f + 1 / 1000000) := by
  let N : ℕ := 10 ^ 15
  have hN : 0 < N := by dsimp [N]; positivity
  refine ⟨range (N + 1), fun _ => 1, witnessLocations N, ⟨0, by simp⟩, by simp,
    fun _ => witnessLocations_mem hN, ?_⟩
  intro f hc hf _ hl
  have ha := witness_interval_approximation hN f hc hl
  have hm := witness_midpoint_domination hN f (fun t _ _ => hf t)
  have he : (10 : ℝ) ^ 9 / (N : ℝ) = 1 / 1000000 := by norm_num [N]
  rw [he] at ha
  exact ha.trans (add_le_add_left hm _)

example :
    (1118609 : ℝ) / 1000000 <
      (∑ _ ∈ range 8, (1 : ℝ)) ^ 2 + 4 * ∑ _ ∈ (∅ : Finset ℕ), (0 : ℝ) :=
  atomic_midpoint_dominating_1118609 (range 8) (fun _ => 1) (witnessLocations 7)
    (∅ : Finset ℕ) (fun _ => 0) (fun _ => 0) (by simp)
    (fun _ => witnessLocations_mem (by decide)) (by simp) (by simp) 7 (by decide)
    (fun f hf => by simpa using witness_midpoint_domination (N := 7) (by decide) f hf)

example :
    ((6 + 1 : ℕ) : ℝ) <
      (500000 : ℝ) / 1118609 * (((range 7).card : ℝ) ^ 2 + 4 * ((range 7).card : ℝ)) :=
  finite_additive_two_basis_1118609 (range 7) 6
    (fun m hm => ⟨0, by simp, m, mem_range.mpr (by omega), zero_add _⟩)

private def witnessBinaryCoefficients : ℕ → ℤ
  | 0 => 0
  | _ + 1 => 1

example :
    ∀ᶠ N : ℕ in atTop, Real.sqrt ((1118609 : ℝ) / 1000000 * 1) <
      (binaryOnes witnessBinaryCoefficients N : ℝ) / Real.sqrt N := by
  apply binaryOnes_eventually_strict_1118609_of_interval (a := witnessBinaryCoefficients) (κ := 1) rfl
    (by intro i; cases i <;> simp [witnessBinaryCoefficients]) (by norm_num)
  intro ε hε
  refine ⟨1, 0, by norm_num, le_rfl, ?_⟩
  intro N u v huv hvN
  have ho : binaryOnes witnessBinaryCoefficients N = N := by
    simp [binaryOnes, witnessBinaryCoefficients]
  have hw (i : ℕ) : 0 ≤ witnessBinaryCoefficients i := by
    cases i <;> simp [witnessBinaryCoefficients]
  have hnonneg (k : ℕ) : 0 ≤ squareCoefficient witnessBinaryCoefficients k := by
    unfold squareCoefficient
    exact sum_nonneg fun (i, j) _ => mul_nonneg (hw i) (hw j)
  have hp : binaryPairs witnessBinaryCoefficients u ≤ binaryPairs witnessBinaryCoefficients v := by
    unfold binaryPairs
    exact sum_le_sum_of_subset_of_nonneg (range_mono huv) fun k _ _ => hnonneg (k + 1)
  have hp' : (binaryPairs witnessBinaryCoefficients u : ℝ) ≤ binaryPairs witnessBinaryCoefficients v := by exact_mod_cast hp
  have hv' : (v : ℝ) ≤ N := by exact_mod_cast hvN
  push_cast [ho]
  linarith only [hp', hv', mul_nonneg hε.le (by positivity : (0 : ℝ) ≤ N),
    (by positivity : (0 : ℝ) ≤ u)]

example : HasThreeBase4RecurrentDigits (Real.sqrt 2) ∨ HasThreeBase4RecurrentDigits (9 * Real.sqrt 2) :=
  base4_three_recurrent_or_nine_mul _ irrational_sqrt_two

example (n : ℕ) :
    ∃ p : ℤ, (3 : ℝ) ^ n * Real.exp 1 < p :=
  ⟨⌊(3 : ℝ) ^ n * Real.exp 1⌋ + 1, by push_cast; exact Int.lt_floor_add_one _⟩

private theorem witness_exp_one_floor : ⌊Real.exp 1⌋ = (2 : ℤ) := by
  rw [Int.floor_eq_iff]
  constructor <;> norm_num <;>
    linarith only [Real.exp_one_gt_d9, Real.exp_one_lt_d9]

example : (1 : ℝ) / 2 ≤ shift 3 (Real.exp 1) 0 := by
  norm_num [shift, Int.fract, witness_exp_one_floor]
  linarith only [Real.exp_one_gt_d9]

example : ∀ i < 1, wordAt 3 1 (Real.exp 1) (0 + i) = 2 := by
  intro i hi
  have h : i = 0 := by omega
  subst i
  have hl := Real.exp_one_gt_d9
  have hu := Real.exp_one_lt_d9
  have hf : (0 : ℝ) ≤ 3 * (Real.exp 1 - 2) := by linarith
  norm_num [wordAt, shift, Int.fract, witness_exp_one_floor]
  exact (Nat.floor_eq_iff hf).mpr (by norm_num; constructor <;> linarith)

end NormalityChecker.Phase54ArithmeticCertificates
