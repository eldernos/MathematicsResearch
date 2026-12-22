# Bin module audit

Hail, Lean 4.36.0. The [replay script](replay.sh) exited successfully
on the nine source blobs in commit
`7d8b93a846db1b4971132586c6882c56ce922562`. Each reported hash matches
the corresponding Git blob. This replay covers these modules on the
built Phase 85 dependencies. The [proof and scope](README.md) describe
the algorithm and the distinction from the LS-44 stream.

```text
NormalityChecker/Phase86DetTree
68a6b746a6b820a4918418a922976c3299d6f3aa
NormalityChecker/Phase86DetBin
801c68ea7674cfa0574924ebd3334cf02b87b9ea
NormalityChecker/Phase86DetEnergy
0825e768647d5a5de1cd06ae543ad466fa7dea11
NormalityChecker/Phase86DetGrid
e8bd24dfe85db94b4006076da6d6959badce43e5
NormalityChecker/Phase86DetMesh
843dd8e7c658fd8586bc5d6ae4379cd2aa1437ec
NormalityChecker/Phase86DetMean
3e9a375a802517e31ffdf1fc604558ecfa50d180
NormalityChecker/Phase86DetFourier
448b063602d7678492b68a1828a0eeb6165c9acb
NormalityChecker/Phase86DetNormal
f391c3e945a2b7bc8c5c4e910ceb67f8250a1415
NormalityChecker/Phase86DetControls
7d767abd3780b5e3fc6dacad2fa9c7064f69450d
Checked 44 declarations in NormalityChecker.Phase86DetTree.
Checked 64 declarations in NormalityChecker.Phase86DetBin.
Checked 22 declarations in NormalityChecker.Phase86DetEnergy.
Checked 23 declarations in NormalityChecker.Phase86DetGrid.
Checked 24 declarations in NormalityChecker.Phase86DetMesh.
Checked 22 declarations in NormalityChecker.Phase86DetMean.
Checked 17 declarations in NormalityChecker.Phase86DetFourier.
Checked 21 declarations in NormalityChecker.Phase86DetNormal.
Checked 11 declarations in NormalityChecker.Phase86DetControls.
Total 248
NormalityChecker.Phase86Det.selected_energy {r : ℕ} (hw : 1 < NormalityChecker.Phase85Deterministic.width r)
  (past : ℕ → ℕ) (t : Tests r) :
  score r past t (choose r past) ^ 2 ≤
    ↑(count r) * (↑(Fintype.card (Tests r)) * (16 * ↑(NormalityChecker.Phase85Deterministic.K r)) ^ 2)
'NormalityChecker.Phase86Det.selected_energy' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase86Det.grid_total {r b j i : ℕ} (h : 20 ≤ NormalityChecker.Phase85Deterministic.K r) (hb : 2 ≤ b)
  (hb' : b ≤ NormalityChecker.Phase85Deterministic.K r) (hj : j ≤ 6 * NormalityChecker.Phase85Deterministic.K r)
  (hi : i < NormalityChecker.Phase85Deterministic.K r) {H : ℕ} (hH : H ≤ NormalityChecker.Phase85Deterministic.K r)
  {c : ℕ → ℤ} (hc : NormalityChecker.Phase85Patterns.bounded H c) :
  |↑(total r b (j * stride r) c (state r) i (choose r (state r)))| * ↑(NormalityChecker.Phase85Deterministic.K r) ^ 2 ≤
    3 ^ r
'NormalityChecker.Phase86Det.grid_total' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase86Det.mean_bound (B : NormalityChecker.Phase85Mesh.Mesh) (hb : 2 ≤ B.b) {H r : ℕ} {c : ℕ → ℤ}
  (hc : NormalityChecker.Phase85Patterns.bounded H c) (hw : 2 ≤ NormalityChecker.Phase85Deterministic.width r)
  (hv : ∃ i j, c ↑i ≠ c ↑j) (n : ℕ) (past : ℕ → ℕ) (x : NormalityChecker.Phase86Det.Path (P r)) :
  ‖cavg fun a => actual r B.b n c past (Function.update x (pivot r (clock B.b n)) a)‖ ≤ majorant B H r n
'NormalityChecker.Phase86Det.mean_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase86Det.all_prefixes (B : NormalityChecker.Phase85Mesh.Mesh) (hb : 2 ≤ B.b) {r M H : ℕ}
  (hr : 20 ≤ NormalityChecker.Phase85Deterministic.K r) (hb' : B.b ≤ NormalityChecker.Phase85Deterministic.K r)
  (hH : H ≤ NormalityChecker.Phase85Deterministic.K r) {c : ℕ → ℤ} (hc : NormalityChecker.Phase85Patterns.bounded H c)
  (hv : ∃ i j, c ↑i ≠ c ↑j) (hM : M ≤ 6 * 3 ^ r) :
  ‖∑ n ∈ starts r B.b M, actual r B.b n c (state r) (choose r (state r))‖ ≤
    ∑ n ∈ B.starts r, majorant B H r n + (3 + 20 * Real.pi) / ↑(NormalityChecker.Phase85Deterministic.K r) * 3 ^ r
'NormalityChecker.Phase86Det.all_prefixes' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase86Det.prefix_small (B : NormalityChecker.Phase85Mesh.Mesh) (hb : 2 ≤ B.b) {H : ℕ} {c : ℕ → ℤ}
  (hc : NormalityChecker.Phase85Patterns.bounded H c) (hv : ∃ i j, c i ≠ c j) (h : ℤ) (hh : h ≠ 0) :
  NormalityChecker.Phase85Deterministic.PrefixSmall B labels c h
'NormalityChecker.Phase86Det.prefix_small' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase86Det.normal_patterns (b : ℕ) (hb : 2 ≤ b) {H : ℕ} {c : ℕ → ℤ}
  (hc : NormalityChecker.Phase85Patterns.bounded H c) (hv : ∃ i j, c i ≠ c j) :
  NormalityChecker.NormalIn b (NormalityChecker.Phase85Deterministic.value labels c)
'NormalityChecker.Phase86Det.normal_patterns' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase86Det.normal_label (b : ℕ) (hb : 2 ≤ b) (i : ℕ) :
  NormalityChecker.NormalIn b
    (NormalityChecker.Phase85Deterministic.value labels (NormalityChecker.Phase85Patterns.singleLabel i))
'NormalityChecker.Phase86Det.normal_label' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase86Det.normal_zero :
  NormalityChecker.NormalIn 3
    (NormalityChecker.Phase85Deterministic.value labels (NormalityChecker.Phase85Patterns.singleLabel 0))
'NormalityChecker.Phase86Det.normal_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase86Det.infinite_label (i : ℕ) : {m | m % 2 = 1 ∧ labels m = i}.Infinite
'NormalityChecker.Phase86Det.infinite_label' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase86Det.normal_union (b : ℕ) (hb : 2 ≤ b) (S : Set ℕ) (hs : S.Nonempty) (ht : Sᶜ.Nonempty) :
  NormalityChecker.NormalIn b (NormalityChecker.Phase85Deterministic.value labels (S.indicator fun x => 1))
'NormalityChecker.Phase86Det.normal_union' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase86Det.constant_control (r b M : ℕ) (z : ℤ) (past : ℕ → ℕ) (i : ℕ)
  (x : NormalityChecker.Phase86Det.Path (P r)) : total r b M (fun x => z) past i x = 0
'NormalityChecker.Phase86Det.constant_control' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase86Det.constant_projection (B : NormalityChecker.Phase85Mesh.Mesh) (z h : ℤ) (r n : ℕ)
  (l l' : ℕ → ℕ) :
  NormalityChecker.Phase85Deterministic.projection B l (fun x => z) h r n =
    NormalityChecker.Phase85Deterministic.projection B l' (fun x => z) h r n
'NormalityChecker.Phase86Det.constant_projection' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase86Det.tiny_tree :
  (forecast 2 tiny 2 fun x => 0) = 0 ∧
    (forecast 2 tiny 1 fun x => 0) = 1 / 4 ∧
      (forecast 2 tiny 1 fun x => 1) = -1 / 4 ∧
        descend 2 Finset.univ (fun x => tiny) 2 (fun x => 0) 0 = 0 ∧
          descend 2 Finset.univ (fun x => tiny) 2 (fun x => 0) 1 = 1 ∧ (tiny fun x => 0) = 1 / 2 ∧ (tiny fun x => 1) = 0
'NormalityChecker.Phase86Det.tiny_tree' depends on axioms: [propext, Classical.choice, Quot.sound]
NormalityChecker.Phase86Det.clock_controls :
  clock 3 27 = 27 ∧
    clock 9 7 = 14 ∧
      clock 2 4 = 2 ∧
        bin 1 (-1 / 3) = 2 ∧
          bin 1 (-1) = 0 ∧
            NormalityChecker.Phase85Deterministic.width 215 = 1 ∧
              NormalityChecker.Phase85Deterministic.width 216 = 2 ∧
                3 ^ 216 % NormalityChecker.Phase85Deterministic.width 216 = 1
'NormalityChecker.Phase86Det.clock_controls' depends on axioms: [propext, Classical.choice, Quot.sound]
(0, 0, 0, 2)
[0, 1]
replaying NormalityChecker.Phase86DetTree
replaying NormalityChecker.Phase86DetBin
replaying NormalityChecker.Phase86DetEnergy
replaying NormalityChecker.Phase86DetGrid
replaying NormalityChecker.Phase86DetMesh
replaying NormalityChecker.Phase86DetMean
replaying NormalityChecker.Phase86DetFourier
replaying NormalityChecker.Phase86DetNormal
replaying NormalityChecker.Phase86DetControls
Bin audit passed
```

The [width-two executable test](permutations.lean.txt) also ran on
Hail with fatal warnings. It supplies artificial scores for two
permutation choices.

```text
2
[0, 1]
[7, 1, 0, 0]
```
