# R4 adversarial review: `NormalityChecker/EulerCubeCoverage.lean`

Phase 47, reviewer R4 (Claude Sonnet 5.5), reviewing the Lean 4 formalization written by Codex/Sol. Base commit `8842c2b`, branch `research/phase-47-cross-radix-digit-laws`. The file under review has 1366 lines, md5 `f29f01293e7b9dfb048bf780704d3136`. The copy on Hail (`~/phase38-full-gate`) has the same md5. Hail's checkout is at `375876f`, the parent of `8842c2b`, with this file synced in.

**Cross-provider AI review is not independent human peer review.** This note is one model's audit of another model's formalization. It adds no human refereeing, and no result should be relabeled on the strength of it alone.

## Verdict: **Accept with minor fixes**

I found no soundness defect, no vacuous or shifted definition, and no quantifier error in any of the 21 public theorems. All five fixes below touch only docstrings, exported bridge lemmas and evidence labels. The Lean proofs need no change. M1–M3 should be done before the registry or README cite the file as "Kernel-verified" for the binary-digit statements.

## 0. What I checked

| Check | Result |
|---|---|
| Local grep for `sorry`, `admit`, `axiom `, `native_decide`, `unsafe`, `implemented_by`, `opaque` | none |
| Hail grep (exact command from the brief) | none |
| `#print axioms` on 14 headline declarations (Hail, `lake env lean` on a temp file in `/tmp`) | each depends only on `propext`, `Classical.choice`, `Quot.sound`. In particular there is no `Lean.ofReduceBool`, so `decide +kernel` adds nothing to the trusted base. |
| Hail build artifacts for `NormalityChecker.EulerCubeCoverage` (`.olean`, `.ilean`) | present |
| Independent numerics from the **product** `∏(1-2^{-m})³` (not Jacobi's series), 8600 binary digits | first 31 digits are `0000011000101010011001110001000`, exactly the block-formula digits. Exact thresholds for L=1..7 are 6, 8, 24, 43, 251, 1483, 7019, with last-covered words 1, 2, 7, 11, 11, 27, 59. All agree with `smallWidthThreshold` and `smallWidthLast`. |
| Window-code identity `⌊2^{T_n−h}X⌋ mod 2^L = ⌊A_n/2^h⌋ mod 2^L`, for 2≤n<120, 0≤h≤n−2, L=min(6,n−h) (scratch Python, not in repo) | 0 mismatches |
| Type-A lengths for r=2, L∈[6,79], computed directly from the Lean `typeA` formula (scratch Python, not in repo) | {8, 15, 17, 30, 32, 34, 36, 61, 63, …, 75}. This matches Lane C and W2-C-Gen §5. The r=2 and r=3 sets are disjoint on [6,300), consistent with `eulerCube2_typeA_exclusion`. |

The `#print axioms` run was a deviation from the listed read-only grep. It wrote one file under `/tmp` on Hail, which I deleted afterwards. Nothing in the repository or the Hail gate tree was modified.

## 1. Faithfulness of definitions

### `wordCode x J L` (line 21): faithful

`wordCode x J L = (⌊2^J x⌋ % 2^L).toNat`.

- Since `2^L > 0`, `Int.emod` is non-negative, so `toNat` loses nothing. This is proved in `wordCode_slice` (line 728 onward) via `Int.toNat_of_nonneg`.
- For real `x`, `⌊2^J x⌋ = 2^J⌊x⌋ + ⌊2^J·fract x⌋`. When `J ≥ L` the integer part drops out mod `2^L`. So `wordCode x J L` is the big-endian word `d_{J−L+1}…d_J` of the binary expansion of `fract x`. Positivity of `x` is not needed for this.
- For `x = eulerCubeSum 2 ∈ (0,1/8)` the digits are the ordinary greedy ones, because `d_i = ⌊2^i x⌋ mod 2` for `x ∈ [0,1)`.
- It agrees with the project's own `SimpleNormalityKernel.wordAt`. With `shift b x n = Int.fract(b^n x)` (`Basic.lean:15`), one has `⌊2^L·fract(2^n x)⌋ = ⌊2^{n+L}x⌋ − 2^L⌊2^n x⌋ = wordCode x (n+L) L`. The start offset `n` corresponds to `J = n + L`.
- The index convention is 1-based, as the docstring on line 20 says. `eulerCube2_digit_one` (line 255) pins it down: digit 1 is `0`, and `⌊2X⌋ = 0` because `X < 1/8`.
- `eulerCubeSum 2 = coeffSeries 2 jacobiCubeCoeff` is the tsum of `(-1)^k(2k+1)/2^{T_k}`. This is the Jacobi side only; see M3. Summability is actually proved (`cubeTerm_summable`, line 48, used in `cube_series` and `cube_split`), so the junk-value `tsum = 0` cannot occur.

### `CoversAllWords N L` (lines 286–287): faithful, and not vacuous

`∀ w < 2^L, ∃ J, L ≤ J ∧ J ≤ N ∧ wordCode (eulerCubeSum 2) J L = w`.

- `L ≤ J` puts the window start `J−L+1 ≥ 1`. `J ≤ N` puts the window end inside `d_1…d_N`. So the whole word lies in the first N fractional digits.
- It is false for `L > N`, because the witness for `w = 0` needs `L ≤ J ≤ N`. This is formalized as `coverage_width_le` (line 1063). So it is not vacuous.
- It is true at `L = 0`, with the witness `J = 0` (`coverage_zero`, line 1067). The docstring at line 1152 says "including length zero".
- Monotonicity in `N` and downward closure in `L` are proved (`coverage_mono`, `coverage_of_le_width`, lines 1049 and 1055).

### `eulerCubeCoverage N` (lines 1153–1155) and `eulerCube2_covers_iff` (line 1158): faithful

- `Nat.findGreatest (CoversAllWords N) N` is the largest `L ≤ N` with full coverage. Because `Covers N L → L ≤ N`, it is the largest `L` overall.
- `eulerCube2_covers_iff : ∀ N L, CoversAllWords N L ↔ L ≤ eulerCubeCoverage N` gives the exact characterization. It uses downward closure, the `L ≤ N` bound and `L = 0` as the base case.
- The classical decidability instance is harmless, since `Decidable` is a subsingleton.

### `typeA L r` (line 818): faithful

The definition is `∃ n, n % 2 = 1 ∧ L − 1 ≤ n ∧ 2n / 2^{n−(L−1)} = 2^r`.

- Put `m = n−(L−1) ≥ 0`. Then `⌊2n/2^m⌋ = 2^r` holds iff `2^{m+r} ≤ 2n < (2^r+1)·2^m`. This says `bin(2n)` has length `ℓ_n = m+r+1` and begins `1 0^r`.
- Then `n − ℓ_n = L−2−r`, which is the leading-run length in the paper's formulation. Conversely, the paper's conditions force `n ≥ L−1`.
- The natural-subtraction guard `L − 1 ≤ n` is therefore necessary and sufficient.
- The Lean `typeA` has no `n ≥ 7` side condition, unlike the paper. This is harmless: `eulerCube2_typeA_iff_seam` (line 899) proves that for `L ≥ 6` and `r ∈ {2,3}`, `typeA L r` holds iff a window equal to `hardWord L r` occurs across a block boundary. The proof handles `n ≤ 5` explicitly through `hardWord_not_early` (line 821) and the `¬6 ≤ n` branch of `eulerCube2_hardWord_seam`. So the definition is anchored to the actual digits and cannot silently differ from the paper definition.
- `hardWord L r = 2^{L−1} − 2^r − 1` (line 607). The word `0 1^{L−2−r} 0 1^r` has value `(2^{L−2−r}−1)2^{r+1} + 2^r − 1 = 2^{L−1} − 2^r − 1`. ✓ Natural subtraction is safe for `L ≥ 6`, and all theorems assume it.

## 2. Findings

### Critical

None.

### Major (additive fixes; no proof is wrong)

**M1. No exported bridge from `wordCode` and `CoversAllWords` to the project's word notion or to the digit expansion (lines 21, 286, 1153).**
- The bridge is true and I verified it by hand, but it is not a theorem. A reader must take on trust that `CoversAllWords N L` means "every length-L binary word occurs inside the first N binary digits of `E_2³`".
- `0 < eulerCubeSum 2 < 1` is also not exported. The upper bound is derived only inside the proof of `eulerCube2_digit_one` (lines 255–264), where `⌊8X⌋ = 0` falls out of `floor_block_end 2`.
- *Fix.* Add `eulerCube2_mem_Ico : 0 < eulerCubeSum 2 ∧ eulerCubeSum 2 < 1/8` and `wordCode_eq_wordAt : wordCode x (n+L) L = SimpleNormalityKernel.wordAt 2 L x n` (for all real `x`). Optionally add `CoversAllWords N L ↔ ∀ w < 2^L, ∃ n, n+L ≤ N ∧ wordAt 2 L X n = w`.

**M2. Scope: several paper claims in the same family are not in Lean.** None of the following is a Lean theorem, so none may be labeled `Kernel-verified`.
- The oscillation limits `limsup(U−½log₂N) = +1/2` and `liminf = −1/2`. Lean proves only the one-sided inequalities `−1/2 < U − ½log₂N` and `U − ½log₂N ≤ 1/2 + 18/√N` for `N ≥ 251` (`eulerCube2_coverage_sharp_bounds`, line 1247). That gives `limsup ≤ 1/2` and `liminf ≥ −1/2`, not attainment.
- The headline "within 1/2" is not what `eulerCube2_coverage_bounds` (line 1313) states. That theorem has constant 4 and holds for all `N`.
- Exact `N_min(L) = T_{2^L−10} − 2` for each non-type-A `L ≥ 8` is derivable from the file (`eulerCube2_coverage_lower_of_not_typeA`, line 997, plus `eulerCube2_coverage_upper`, line 594). It is not stated as a single theorem. Equality of `N_min` with the lower endpoint `T_{2^L−18}−2` at `L = 8, 15, 17` is not proved.
- The list of seam-exceptional lengths, the type-A density (1/8 to 1/5), the radix-b and stride/phase results of W2-C-Gen, and the ternary constants 9/32 and 81/200 are not formalized. The Lean is binary, stride 1, phase 0 only.

**M3. Evidence-label scope for `E_2³` versus `eulerCubeSum 2`.**
- The identity `∏(1−2^{-m})³ = Σ(−1)^k(2k+1)2^{−T_k}` is nowhere in Lean. This matches `EulerPentagonal.lean` lines 14–15 and 353–354, and the header of this file (lines 8–9).
- Consequently all 21 theorems are **Kernel-verified** statements about `eulerCubeSum 2`, the Jacobi series. About the number `E_2³` they are **Lean-supported paper proof**, with Jacobi's identity (DLMF 20.5) as a named **External input**.
- The theorem names `eulerCube2_*` and the docstrings of the headline theorems do not repeat this caveat. The registry, README and theorem index should state the split explicitly.
- Numerically the two sides agree: my product-based digits match the Jacobi-series digits through 8600 places. That is a finite measurement, not a proof of the identity.

### Minor

**m1. Lines 266–267.** The docstring says "the unique triangular block containing `J`". The theorem asserts only `∃ n, 2 ≤ n ∧ T_{n−1} < J ≤ T_n ∧ …`. Uniqueness follows from `triNum_strictMono` but is not stated. Either reword or add a uniqueness clause.

**m2. "Sharp" wording (lines 593, 1164, 1247).**
- `eulerCube2_coverage_threshold` is a sandwich with endpoints `T_{2^L−18}−2` and `T_{2^L−10}−2`, a gap of a factor about 1 + O(2^{−L}) in `n`. It is not an equality.
- Exactness of the upper end holds only for non-type-A widths (and for `L = 5,6,7` via `exact_small`).
- Prefer "explicit" or "triangular sandwich" in the docstrings. The name `..._sharp_bounds` overstates what is formalized; see M2 on attainment.

**m3. Lines 995–996.** The docstring for `eulerCube2_coverage_lower_of_not_typeA` is hard to parse. A clearer statement: "if `¬typeA L 2` then coverage fails at `N = T_{2^L−10}−3`, so `N_min(L) = T_{2^L−10}−2`."

**m4. Lines 1316–1320.** At `N = 0` the bound `eulerCube2_coverage_bounds` relies on Lean's total convention `Real.logb 2 0 = 0`. This is harmless, since `U(0) = 0` and the inequalities hold either way, but state it in the docstring. The informative range is `N ≥ 1`.

**m5. Lines 1073–1078.** `smallWidthThreshold` returns `T_{2^L−10}−2` for the default case, which is a junk value at `L = 0` and at `L ≥ 8`. Use is guarded by `1 ≤ L ≤ 7` in `exact_small`. Make the intended range part of the docstring, or mark the definition `private`.

**m6. Line 818.** The docstring on `typeA` should say that it matches the paper's type-A notion only for `L ≥ 6` and `r ∈ {2,3}`, as certified by `eulerCube2_typeA_iff_seam`.

**m7. Lines 583–584 and 1101–1102.** The theorems `small_cover_verified`, `very_small_cover_verified` and `very_small_omit_verified` raise `maxHeartbeats` to 4000000 and `maxRecDepth` to 8192, and use `decide +kernel`. This is sound (see the axiom check) but the heavy kernel evaluations should be noted in the evidence line. The witness tables `smallCoverEnds` are untrusted data: only the kernel-checked predicate matters. My independent product-based scan reproduces the extreme witnesses, and the maximum witness for L=1..7 equals the threshold.

**m8. Hail checkout.** The gate directory is at `375876f`, not `8842c2b`. The two commits differ only by a receipt, and the file hashes match, so there is no effect on this file. Record the commit or hash in the verification receipt.

## 3. Exact quantifiers of the headline kernel-verified declarations

Here `X = eulerCubeSum 2 = Σ_{k≥0}(−1)^k(2k+1)/2^{T_k}`, `T_n = n(n+1)/2`, `W(J,L) = ⌊2^J X⌋ mod 2^L`, and `Cov(N,L)` is `∀ w<2^L, ∃ J, L ≤ J ≤ N, W(J,L) = w`.

| Declaration | Exact statement (all variables natural numbers unless noted) |
|---|---|
| `eulerCube2_covers_iff` (l. 1158) | ∀ N L, Cov(N,L) ↔ L ≤ eulerCubeCoverage N. The latter is the largest L ≤ N with Cov(N,L), and 0 if none. |
| `eulerCube2_coverage_exact_small` (l. 1123) | ∀ N, ∀ L ∈ [1,7], Cov(N,L) ↔ θ(L) ≤ N, with θ = 6, 8, 24, 43, 251, 1483, 7019. |
| `eulerCube2_coverage_upper` (l. 594) | ∀ L ≥ 5, Cov(T_{2^L−10} − 2, L). |
| `eulerCube2_full_coverage_upper` (l. 431) | ∀ L ≥ 8, the same statement (the paper-proof range). |
| `eulerCube2_coverage_lower` (l. 1025) | ∀ L ≥ 5, ¬Cov(T_{2^L−18} − 3, L). |
| `eulerCube2_coverage_threshold` (l. 1165) | ∀ N, ∀ L ≥ 5: [Cov(N,L) → T_{2^L−18} − 2 ≤ N] ∧ [T_{2^L−10} − 2 ≤ N → Cov(N,L)]. |
| `eulerCube2_coverage_lower_of_not_typeA` (l. 997) | ∀ L ≥ 6, ¬typeA L 2 → ¬Cov(T_{2^L−10} − 3, L). |
| `eulerCube2_typeA_exclusion` (l. 925) | ∀ L ≥ 6, ¬typeA L 2 ∨ ¬typeA L 3. |
| `eulerCube2_typeA_iff_seam` (l. 899) | ∀ L ≥ 6, ∀ r ∈ {2,3}: typeA L r ↔ ∃ n s, 0<s ≤ n, s<L, L ≤ T_{n−1}+s, W(T_{n−1}+s, L) = 2^{L−1} − 2^r − 1. |
| `eulerCube2_hardWord_first` (l. 958) | ∀ L ≥ 6, ∀ r ∈ {2,3}, ¬typeA L r → with v = 2^{L−1} − 2^r − 1 and J = T_{2v} − 2: L ≤ J, W(J,L) = v, and ∀ j ≥ L, W(j,L) = v → J ≤ j. |
| `eulerCube2_coverage_log2_bracket` (l. 1194) | ∀ N ≥ 251, with m = max{k ≤ N+2 : T_k ≤ N+2}: ⌊log₂(m+10)⌋ ≤ eulerCubeCoverage N ≤ ⌊log₂(m+18)⌋. |
| `eulerCube2_coverage_sharp_bounds` (l. 1247) | ∀ N ≥ 251 (real inequalities): ½log₂N − ½ < U(N) ≤ ½log₂N + ½ + 18/√N. |
| `eulerCube2_coverage_bounds` (l. 1313) | ∀ N (including 0, with logb 2 0 = 0): ½log₂N − 4 < U(N) ≤ ½log₂N + 4. |
| `eulerCube2_coverage_bounded_error` (l. 1346) | ∀ N: abs(U(N) − ½log₂N) ≤ 4. |
| `eulerCube2_coverage_rate` (l. 1352) | U(N)/log₂N → 1/2 as N → ∞. |

The remaining public declarations are supporting lemmas and are consistent with their docstrings (except m1). They are `eulerCube2_tail_bound`, `eulerCube2_window_code`, `eulerCube2_digit_one`, `eulerCube2_digit`, `eulerCube2_hardWord_interior`, `eulerCube2_hardWord_seam`.

Quantifier edge cases I checked:
- Natural-number subtraction is safe wherever it appears. For `L ≥ 5`, `2^L − 18 ≥ 14` and `T_n − 2` is applied to `T_n ≥ 105`. `hardWord` needs `L ≥ 6`, which every statement assumes. `typeA` guards `L − 1 ≤ n`.
- In `eulerCube2_window_code` the hypothesis `h + L ≤ n` means the window lies in block `n`, namely `T_{n−1} < T_n − h − L + 1`.
- In `eulerCube2_hardWord_interior`, `n ≤ 2^L` is a real hypothesis. The proof's odd case relies on `i ≤ 2^{L−1}` to rule out odd hits, and the even case shows `g = 0`.
- In `eulerCube2_coverage_log2_bracket`, the search bound `N + 2` in `findGreatest` is sufficient since `T_k ≥ k`. The proof of `hm` (line 1201) shows `T_k ≤ N+2 ↔ k ≤ m`.
- In `eulerCube2_coverage_sharp_bounds` the constant 18 is not optimal: `(88/5)/(√2·ln 2) ≈ 17.96 < 18` (line 1300). The margin is razor thin but proved with the stated numerical constants `1.414` and `0.693`.

## 4. Scope separation (summary)

| Claim | Evidence label |
|---|---|
| All 21 theorems, as statements about `eulerCubeSum 2` | **Kernel-verified** (axioms `propext`, `Classical.choice`, `Quot.sound` only) |
| The same statements read as statements about the digits of `E_2³ = ∏(1−2^{-m})³` | **Lean-supported paper proof**, with Jacobi's identity (DLMF 20.5) as **External input**, not formalized, as in `EulerPentagonal.lean` |
| Exact values 6, 8, 24, 43, 251, 1483, 7019 for `eulerCubeSum 2` | Kernel-verified. The finite tables are inside `decide +kernel`, and my independent product-based scan agrees (a finite measurement, not a proof). |
| ±1/2 oscillation limits, seam-exceptional list, type-A density, radix b, stride and phase | Not in Lean. **Paper proof** (W1-C, W2-C-Gen) and **Finite certificate** only. |

Cross-provider AI review is not independent human peer review.
