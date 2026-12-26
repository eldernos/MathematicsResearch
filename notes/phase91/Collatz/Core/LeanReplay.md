# Phase 91 · Lean 4 Finite Core Verification and Replay Log (`NormalityChecker.Phase91CollatzCut`)

## 1. Module Summary and Formal Scope

- **Module path:** [`NormalityChecker/Phase91CollatzCut.lean`](../../../../NormalityChecker/Phase91CollatzCut.lean)
- **Namespace:** `NormalityChecker.Phase91CollatzCut`
- **Toolchain:** `leanprover/lean4:v4.36.0` (commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, Lake `5.0.0-src+611c117`)
- **External imports:** None (pure Lean 4 core `module` with `@[expose] public section` and `set_option autoImplicit false`)
- **Exact LF SHA-256 of `NormalityChecker/Phase91CollatzCut.lean`:**
  `d34a2e7a77b4b857a9365534d3ec127eb309a2050fd01a67bf9cb5f24112531d`
- **Evidence boundary:** `Kernel-verified` covers the 26 finite integer arithmetic, prefix-bijection, reversal-equivariance, and observed-window equivalence theorems listed in §2. Compactness, Shannon slope-entropy, Azuma–Hoeffding concentration, prime-counting, and complexity deductions are `Paper proof` results in [`README.md`](README.md) and [`../Primes/README.md`](../Primes/README.md). Cross-model review is not independent human peer review.

---

## 2. Public Theorem Signatures and Kernel Axiom Audit

Every public theorem in `NormalityChecker.Phase91CollatzCut` was audited programmatically via `Lean.Util.CollectAxioms.collectAxioms` against the standard Lean 4 axiom set `{propext, Classical.choice, Quot.sound}` (`0` occurrences of `sorryAx`, `0` custom axioms, `0` warnings under `-DwarningAsError=true`):

### 2.1 Affine Cut Mechanics, Parity Agreement, Prefix Bijection, and State Bounds

1. `encodePrefix_length (c m : Int) (bs : List Bool) : (encodePrefix c m bs).1.length = bs.length`
   - **Axioms:** `[propext]`
2. `decodePrefix_length (c m : Int) (es : List Bool) : (decodePrefix c m es).length = es.length`
   - **Axioms:** `[propext]`
3. `shortcutTIter_lift (c m z : Int) (bs : List Bool) : shortcutTIter bs.length (c + m * (lowVal bs + (2 ^ bs.length : Int) * z)) = (encodePrefix c m bs).2.1 + (encodePrefix c m bs).2.2 * z`
   - **Axioms:** `[propext, Quot.sound]`
4. `encodePrefix_getElem_eq_parity (c m z : Int) (bs : List Bool) (i : Nat) (hi : i < bs.length) : (encodePrefix c m bs).1[i]'(...) = decide (shortcutTIter i (c + m * (lowVal bs + (2 ^ bs.length : Int) * z)) % 2 = 1)`
   - **Axioms:** `[propext, Quot.sound]`
5. `encodePrefix_getElem_eq_parity_zero (c m : Int) (bs : List Bool) (i : Nat) (hi : i < bs.length) : (encodePrefix c m bs).1[i]'(...) = decide (shortcutTIter i (c + m * lowVal bs) % 2 = 1)`
   - **Axioms:** `[propext, Quot.sound]`
6. `encodePrefix_slope (c m : Int) (bs : List Bool) : (encodePrefix c m bs).2.2 = m * (3 : Int) ^ (oddCount (encodePrefix c m bs).1)`
   - **Axioms:** `[propext, Quot.sound]`
7. `odd_slope_preserved (c m : Int) (bs : List Bool) (hm : m % 2 = 1) : (encodePrefix c m bs).2.2 % 2 = 1`
   - **Axioms:** `[propext, Quot.sound]`
8. `decodePrefix_encodePrefix (c m : Int) (bs : List Bool) (hm : m % 2 = 1) : decodePrefix c m (encodePrefix c m bs).1 = bs`
   - **Axioms:** `[propext, Quot.sound]`
9. `encodePrefix_decodePrefix (c m : Int) (es : List Bool) (hm : m % 2 = 1) : (encodePrefix c m (decodePrefix c m es)).1 = es`
   - **Axioms:** `[propext, Quot.sound]`
10. `cutState_bounds (c m : Int) (bs : List Bool) (hc0 : 0 ≤ c) (hcm : c < 2 * m) (hm1 : 1 ≤ m) : 0 ≤ (encodePrefix c m bs).2.1 ∧ (encodePrefix c m bs).2.1 < 2 * (encodePrefix c m bs).2.2 ∧ 1 ≤ (encodePrefix c m bs).2.2`
    - **Axioms:** `[propext, Quot.sound]`
11. `cutState_bounds_zero_one (bs : List Bool) : 0 ≤ (encodePrefix 0 1 bs).2.1 ∧ (encodePrefix 0 1 bs).2.1 < 2 * (encodePrefix 0 1 bs).2.2`
    - **Axioms:** `[propext, Quot.sound]`

### 2.2 Simultaneous Overlapping Window-Count Reversal Equivariance on `List Bool`

12. `slice_length {α : Type} (xs : List α) (i ℓ : Nat) (h : i + ℓ ≤ xs.length) : (slice xs i ℓ).length = ℓ`
    - **Axioms:** `[propext, Quot.sound]`
13. `slice_reverse {α : Type} (xs : List α) (j ℓ : Nat) (h : j + ℓ ≤ xs.length) : slice xs.reverse j ℓ = (slice xs (xs.length - ℓ - j) ℓ).reverse`
    - **Axioms:** `[propext, Quot.sound]`
14. `wordWindowCount_reverse (r u : List Bool) : wordWindowCount r.reverse u = wordWindowCount r u.reverse`
    - **Axioms:** `[propext, Quot.sound]`
15. `jointWindowCount_reverse (r w u v : List Bool) (hrw : r.length = w.length) (huv : u.length = v.length) : jointWindowCount r.reverse w.reverse u v = jointWindowCount r w u.reverse v.reverse`
    - **Axioms:** `[propext, Quot.sound]`

### 2.3 Exhaustive Word Universe, Finite Pigeonhole Equivalence, and Observed-vs-Brute-Force Discrepancy Predicates

16. `allWords_length (ℓ : Nat) : (allWords ℓ).length = 2 ^ ℓ`
    - **Axioms:** `[propext, Quot.sound]`
17. `mem_allWords_iff (ℓ : Nat) (v : List Bool) : v ∈ allWords ℓ ↔ v.length = ℓ`
    - **Axioms:** `[propext, Classical.choice, Quot.sound]`
18. `pairwise_ne_allWords (ℓ : Nat) : List.Pairwise (· ≠ ·) (allWords ℓ)`
    - **Axioms:** `[propext, Quot.sound]`
19. `mem_dedupList {α : Type} [DecidableEq α] (xs : List α) (y : α) : y ∈ dedupList xs ↔ y ∈ xs`
    - **Axioms:** `[propext]`
20. `pairwise_ne_dedupList {α : Type} [DecidableEq α] (xs : List α) : List.Pairwise (· ≠ ·) (dedupList xs)`
    - **Axioms:** `[propext]`
21. `nodup_subset_missing_iff_length_lt {α : Type} [DecidableEq α] (L A : List α) (hL : List.Pairwise (· ≠ ·) L) (hA : List.Pairwise (· ≠ ·) A) (hsub : ∀ x ∈ L, x ∈ A) : L.length ≤ A.length ∧ ((∃ y ∈ A, y ∉ L) ↔ L.length < A.length)`
    - **Axioms:** `[propext, Classical.choice, Quot.sound]`
22. `observedMarginalOk_eq_bruteForceMarginalOk (e : List Bool) (ℓ j : Nat) : observedMarginalOk e ℓ j = bruteForceMarginalOk e ℓ j`
    - **Axioms:** `[propext, Classical.choice, Quot.sound]`
23. `observedJointOk_eq_bruteForceJointOk (w e : List Bool) (ℓ j : Nat) (hwe : w.length = e.length) : observedJointOk w e ℓ j = bruteForceJointOk w e ℓ j`
    - **Axioms:** `[propext, Classical.choice, Quot.sound]`
24. `observedMarginalOk_iff_forall (e : List Bool) (ℓ j : Nat) : observedMarginalOk e ℓ j = true ↔ ∀ v : List Bool, v.length = ℓ → marginalInequality e v ℓ j = true`
    - **Axioms:** `[propext, Classical.choice, Quot.sound]`
25. `observedJointOk_iff_forall (w e : List Bool) (ℓ j : Nat) (hwe : w.length = e.length) : observedJointOk w e ℓ j = true ↔ ∀ u v : List Bool, u.length = ℓ → v.length = ℓ → jointInequality w e u v ℓ j = true`
    - **Axioms:** `[propext, Classical.choice, Quot.sound]`
26. `observedBlockPasses_eq_bruteForceBlockPasses (w e : List Bool) (j : Nat) (hwe : w.length = e.length) : observedBlockPasses w e j = bruteForceBlockPasses w e j`
    - **Axioms:** `[propext, Classical.choice, Quot.sound]`

---

## 3. Repository-Relative Replay Commands and Hail Verification Output

From the repository root on `Hail` (`Linux x86_64`, Lean `4.36.0`):

```bash
# 1. Strict warning-as-error single-file elaboration
lake env lean -DwarningAsError=true NormalityChecker/Phase91CollatzCut.lean

# 2. Lake module build and independent kernel replay via leanchecker
lake build NormalityChecker.Phase91CollatzCut
lake env leanchecker -v NormalityChecker.Phase91CollatzCut

# 3. Exact Python finite check suite (both standard and -O modes)
python3 -I -B notes/phase91/Collatz/Core/check.py > /dev/null
python3 -I -B -O notes/phase91/Collatz/Core/check.py | cmp -s - notes/phase91/Collatz/Core/expected.txt
```

### Recorded Hail Replay Summary

- `lake env lean -DwarningAsError=true NormalityChecker/Phase91CollatzCut.lean`: exited `0` (`0` errors, `0` warnings).
- `lake build NormalityChecker.Phase91CollatzCut`: `Built NormalityChecker.Phase91CollatzCut (1.5s)`, exited `0`.
- `lake env leanchecker -v NormalityChecker.Phase91CollatzCut`: `replaying NormalityChecker.Phase91CollatzCut`, exited `0`.
- `collectAxioms` audit across all 26 public theorems: exited `0`; every declaration uses a subset of `[propext, Classical.choice, Quot.sound]` with zero `sorryAx`.
- Python verification (local Python and `Python 3.14.4` on Hail, both `python -I -B` and `python -I -B -O`): exited `0`, byte-for-byte identical to [`expected.txt`](expected.txt) (`804` bytes, LF SHA-256 `2a6273dbcf55889d70f0e5631b756ef513c5297a0a1d6fbcb9b13bad24e106b5`).
