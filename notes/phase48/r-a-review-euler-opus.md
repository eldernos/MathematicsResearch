# R-A adversarial review: exact binary coverage for `eulerCubeSum 2`

Phase 48, Review R-A (Claude Opus 5.5). Targets:

- `NormalityChecker/EulerCubeCoverage.lean` (Sol, Wave 2 Lean; SHA-256 `5ddded7200c7cb614a4e5dff929d7c25321c0aff020d2a585d3280e7825aa87d`)
- `notes/phase48/w1-a-euler-exact-audit-sonnet.md` (Sonnet, W1-A)
- `scripts/phase48_a_euler_exact_sonnet.py` (Sonnet, W1-A)

This is a cross-provider AI review. It is not independent human peer review.

## Verdict

**Accept with minor fixes.**

- **Lean file: Accept.** The kernel statements are correct and non-vacuous, and every edge case I attacked holds. I found no Critical or Major defect. The minor items below cover documentation and process only, and none of them changes a kernel statement.
- **Sonnet note: Accept with minor fixes.** All the mathematics checks out, including all five repairs. Its evidence labels and declaration names went stale when the Lean proof landed, and one "independent" check is less independent than the note claims. It needs a short addendum (repairs N1–N4).
- **Sonnet script: Accept.** It produces byte-identical stdout under `python` and `python -O`. The AST has no floats, no true division and no `assert`, and all 1082 checks pass.

Severity counts: Critical 0, Major 0, Minor 7 (L1–L3, N1–N4), plus nits.

## 1. What the new kernel theorems actually say

I printed the elaborated statements and definitions on Hail with `#print`/`#check` and read them directly:

```
wordCode x J L            = (⌊2 ^ J * x⌋ % 2 ^ L).toNat
CoversAllWords N L        = ∀ w < 2 ^ L, ∃ J, L ≤ J ∧ J ≤ N ∧ wordCode (eulerCubeSum 2) J L = w
typeA L r                 = ∃ n, n % 2 = 1 ∧ L - 1 ≤ n ∧ 2 * n / 2 ^ (n - (L - 1)) = 2 ^ r
exactCoverageThreshold L  = if 6 ≤ L ∧ typeA L 2 then triNum (2^L - 18) - 2 else triNum (2^L - 10) - 2
exactHardWord L           = if 6 ≤ L ∧ typeA L 2 then 2^(L-1) - 9 else 2^(L-1) - 5
wordAt b L x n            = ⌊b ^ L * Int.fract (b ^ n * x)⌋₊
eulerCube2_coverage_exact : ∀ N L, 5 ≤ L → (CoversAllWords N L ↔ exactCoverageThreshold L ≤ N)
```

**Indexing (attack 1).** By `eulerCube2_mem_Ico` (line 276), 0 < *x* < 1/8. So ⌊2^*J* *x*⌋ is exactly the integer formed by binary digits 1, …, *J*, and `wordCode x J L` is the word in digits *J* − *L* + 1, …, *J* (1-based end position *J*). The guard `L ≤ J` (line 319) keeps every window inside digits 1, …, *J*. Without it, a window with *J* < *L* would pick up leading integer-part zeros as fake digits, and the guard rules that out. `J ≤ N` means "within the first *N* digits." `wordAt 2 L x n` reads digits *n* + 1, …, *n* + *L* (0-based start), and `wordCode_eq_wordAt` (line 259) identifies `wordCode x (n+L) L` with it. `coversAllWords_iff_wordAt` (line 322) maps *J* ↦ *n* = *J* − *L*, which is a correct bijection between {*L* ≤ *J* ≤ *N*} and {*n* + *L* ≤ *N*}. **No off-by-one.** My independent brute force (§4.2) uses 1-based end positions and gives exactly the kernel thresholds.

**Forward direction (`eulerCube2_coverage_exact`, lines 1366–1370).** If *N* < threshold, every occurrence has *j* ≤ *N* ≤ threshold − 1, so `eulerCube2_exact_missing_word` applies. Truncated subtraction cannot bite here: the threshold is at least 251 for *L* ≥ 5, so threshold − 1 is a genuine predecessor.

**Backward direction (lines 1371–1379).** If `6 ≤ L ∧ typeA L 2`, then `no_typeA_five_to_seven` forces *L* ≥ 8 and `eulerCube2_coverage_upper_of_typeA` applies. Otherwise the Phase 47 theorem `eulerCube2_coverage_upper` applies. Both are followed by `coverage_mono`.

**Edge case *L* = 5 (lines 1352–1359).** The guard `6 ≤ 5` is false, so the threshold is `triNum 22 - 2 = 251` and the word is 16 − 5 = 11. The omission proof uses `very_small_omit_verified 5`, whose range is `Fin (smallWidthThreshold 5)`. `smallWidthThreshold 5` falls through to `| L => triNum (2^L-10) - 2 = 251`, so it covers exactly *j* ≤ 250 = threshold − 1. `wordCode_from_end` needs *j* ≤ `triNum 22` = 253, which holds. There is no range typo.

**Non-vacuity of `eulerCube2_exact_missing_word` (attack 2).** The word bound `exactHardWord L < 2 ^ L` is proved explicitly. The omission range {*L* ≤ *j* ≤ threshold − 1} is non-empty: threshold − 1 ≥ 250 > *L* at *L* = 5, and it grows like 2^(2*L*−1) after that. With the upper bound, the hard word's first occurrence is exactly at the threshold (§4.2 confirms this numerically for *L* ≤ 13).

**Type-A branch (lines 1336–1344).** `eulerCube2_typeA_exclusion` gives ¬`typeA L 3`. Then `eulerCube2_hardWord_first` with *r* = 3 puts the first occurrence of `hardWord L 3` = 2^(*L*−1) − 9 at `triNum (2·hardWord L 3) - 2` = `triNum (2^L-18) - 2`. The `hw` rewrite 2^(*L*−1) − 2^3 − 1 = 2^(*L*−1) − 9 is correct.

**Non-type-A branch (lines 1345–1351).** This uses *r* = 2: `hardWord L 2` = 2^(*L*−1) − 5 with threshold `triNum (2^L-10) - 2`. It is correct.

## 2. Audit of the new upper bound at type-A widths

`coverage_upper_with_cut` (lines 547–654) generalizes the Phase 47 proof from cut 5 to cut ∈ {5, 9}, with deadline `triNum (2^L - 2·cut) - 2`. I checked each branch by hand at cut = 9, with *M* = 2^*L* = 16*P*:

| Range of *v* | Route | Fit / deadline check |
|---|---|---|
| 2*v* < *L* + 2 | `padded_block`, even block 2*i*, offset *g* + 2 | `2i+1+19 ≤ 2^L` (line 435; strengthened from `+11`) |
| 2*t* + 1 < *L* + 2, with *t* = *M* − 1 − *v* | odd block 2*i* + 1 | same lemma |
| *v* + 9 ≤ 8*P* | `int(2v, 2)`, `Or.inr ⟨2v ≤ M-18, h=2⟩` | ends at most `triNum(M-18)-2` via monotonicity (line 577, generalized from `n = M-10`) |
| *v* ≥ 8*P* + 9 | `int(2t+1, 2)`; 2*t* + 1 ≤ *M* − 19 | `coverage_block_margin` |
| *v* even, central | `int(v, 1)` | *v* ≤ 8*P* + 8, so *v* + 19 ≤ *M* |
| *v* ≡ 1 (mod 4), central | `int(t/2, 0)`; *t* ≡ 2 (mod 4), so block *t*/2 is odd and its code is −(*t* + 1) = *v* − *M* | covers *d* ∈ {−7, −3, 1, 5} uniformly, which is Sonnet's repair 2 |
| *v* = 8*P* − 5 | needs cut = 9 (`omega` on line 618); seam supplied by `hseam` | in `eulerCube2_coverage_upper_of_typeA`: witness *n* ≤ 2*L* − 2 (`typeA_two_witness_bound`), so the end `triNum(n-1)+L-1 ≤ triNum n ≤ triNum(M-18)-2` |
| *v* = 8*P* − 1 | seam (2*L* + 1, *L* − 1) | unchanged from Phase 47 |
| *v* = 8*P* + 3 | `seam_suffix_ones L 2`, *Q* = 2^(*L*−4) | — |
| *v* = 8*P* + 7 | `seam_suffix_ones L 3`, *Q* = 2^(*L*−5); needs cut = 9 | `seam_suffix_ones` requires *L* ≥ 8 |

`hcases` (line 614) is exhaustive. After excluding the even residues and *v* ≡ 1 (mod 4), the central window (8*P* − cut, 8*P* + cut) contains only *v* ≡ 3 (mod 4), namely {8*P* − 5, 8*P* − 1, 8*P* + 3, 8*P* + 7}. Two of these occur only when cut = 9, and both cases derive that fact before using it. When cut = 5, `hseam` is discharged by `(by omega)` from the false premise 5 = 9 (line 659), which is a legitimate use of the hypothesis's shape. The Phase 47 public statement `eulerCube2_full_coverage_upper` is unchanged.

`seam_suffix_ones` (lines 497–543): block *Q* = 2^*k* is even, so its low *L* − *s* bits of 2*Q* = 2^(*k*+1) are a 1 followed by *L* − *s* − 1 zeros. Block *Q* + 1 is odd and starts with *s* ones when 2(*Q* + 1) + 1 ≤ 2^(*Q*+1−*s*). The resulting word is 2^*s*·2*Q* + (2^*s* − 1) = 2^(*L*−1) + 2^*s* − 1, which is 8*P* + 3 for *s* = 2 and 8*P* + 7 for *s* = 3. **The *d* = 7 seam sits at *n* = 2^(*L*−5) + 1.** It needs *k* = *L* − 5 ≥ 3, that is *L* ≥ 8. At *L* = 8, *Q* = 8 and 19 ≤ 2^6. At *L* = 7, *Q* = 4 and 11 > 2^2 fails, as both Sonnet and the script record.

`padded_block` `hcap` (lines 456–469). At *L* = 8: *t* ≤ 4 and *P* = 8, so the left side is at most 98, and the chain through 2(*L* + 3)(*L* + 1) + 19 = 217 ≤ 256 is valid but loose. At *L* ≥ 9: *t* + 1 ≤ *a* + 2 ≤ 2*a* ≤ *P* by `four_mul_le_pow`, so 2(*t* + 1)*P* + 18 ≤ 2*P*² + 18 ≤ 4*P*² ≤ 2^*L*. This is sound.

`no_typeA_five_to_seven` (lines 1242–1245). It now covers *L* = 5 through `typeA_two_witness_bound` (which needs *L* ≥ 5) and a finite `interval_cases`. I checked the bound by hand: with *a* = *n* − (*L* − 1), 4·2^*a* ≤ 2*n*. If *n* > 2*L* − 2, then *a* ≥ *L* ≥ 5, so 4*a* ≤ 2^*a* and 16*a* ≤ 2(*a* + *L* − 1). That forces 14*a* ≤ 2*L* − 2 < 2*a*, a contradiction.

`exactCoverageTypeADecidable` (lines 1300–1311). The bounded search over `Fin (2*L - 1)` (that is, *n* ≤ 2*L* − 2) is equivalent to `6 ≤ L ∧ typeA L 2` by `typeA_two_witness_bound`. `#eval` gives the type-A widths below 41 as `[8, 15, 17, 30, 32, 34, 36]`, which matches the note and the script. `example : typeA 8 2 := ⟨9, by decide, by decide, by decide⟩` and `example : exactCoverageThreshold 17 = 8587640983 := by decide +kernel` both check on Hail.

**Controls (`eulerCube2_exact_controls`, line 1389).** I recomputed them directly from `typeA L 2` and `triNum`:

| *L* | type-A witness | threshold | hard word |
|---|---|---|---|
| 5 | none (guard `6 ≤ L` false; also *n* = 5 gives 10/2 = 5) | *T*₂₂ − 2 = 253 − 2 = **251** | 16 − 5 = **11** |
| 8 | *n* = 9: 18/2² = 4 | *T*₂₃₈ − 2 = 28441 − 2 = **28439** | 128 − 9 = **119** |
| 10 | none (*n* = 9, 11, 13 give 18, 5, 1; *n* ≥ 15 gives 0) | *T*₁₀₁₄ − 2 = 514605 − 2 = **514603** | 512 − 5 = **507** |
| 15 | *n* = 17: 34/2³ = 4 | *T*₃₂₇₅₀ − 2 = 536297625 − 2 = **536297623** | 16384 − 9 = **16375** |

All four agree with the kernel statement and with the brute-force first-occurrence data (§4.2, for *L* ≤ 13).

**Phase 47 statements unchanged.** I extracted every non-private declaration header from `HEAD:NormalityChecker/EulerCubeCoverage.lean` and from the working file. All 32 Phase 47 public declarations are present with **identical statements**: the 24 theorems plus 8 definitions (`wordCode`, `blockCoeff`, `cubeTail`, `CoversAllWords`, `hardWord`, `typeA`, `smallWidthThreshold`, `eulerCubeCoverage`). There are 9 additions: `eulerCube2_coverage_upper_of_typeA`, `no_typeA_five_to_seven`, `exactCoverageTypeADecidable`, `exactCoverageThreshold`, `exactHardWord`, `eulerCube2_exact_missing_word`, `eulerCube2_coverage_exact`, `eulerCube2_coverage_exact_iff_wordAt` and `eulerCube2_exact_controls`. `no_typeA_five_to_seven` replaces the private `no_typeA_six_seven`. Private changes (`padded_block` +11 → +19, the new helpers) cannot affect downstream code. `NormalityChecker.lean` (line 193) and `Audit.lean` are the only importers.

## 3. Hygiene and kernel replay (attack 3)

| Check | Result |
|---|---|
| Local SHA-256 | `5ddded7200c7cb614a4e5dff929d7c25321c0aff020d2a585d3280e7825aa87d` |
| Hail SHA-256 (`~/phase38-full-gate/NormalityChecker/EulerCubeCoverage.lean`) | `5ddded7200c7cb614a4e5dff929d7c25321c0aff020d2a585d3280e7825aa87d` (match) |
| Grep for `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `opaque` (local and Hail) | none |
| `noncomputable` | only `wordCode`, `cubeTail`, `cubeTerm` (real-valued, legitimate) and `eulerCubeCoverage` (`Nat.findGreatest` over an undecidable predicate, legitimate). The new definitions are **computable**, which is better than the note's `noncomputable` + `Classical` blueprint (note line 243). |
| `classical` | lines 135, 143, 1280, 1285 (Phase 47, inside proofs or noncomputable defs only). The new `if 6 ≤ L ∧ typeA L 2` uses the explicit instance, so there is no classical/decidable instance mismatch: `split_ifs` and `ite_eq_left`/`ite_eq_right` all elaborate against the same instance. |
| `decide +kernel` sites | lines 696, 936, 1151, 1230, 1239, 1394 (kernel reduction, not `native_decide`) |
| `lake build NormalityChecker.EulerCubeCoverage` on Hail | up to date: the trace matches the current source, nothing rebuilt, no replayed warnings. `lake build NormalityChecker` completes (8882 jobs). |
| `lake env leanchecker NormalityChecker.EulerCubeCoverage` on Hail | **exit 0** (11.7 s). Negative control: a bogus module name gives exit 1, so the run did check this module. |
| `#print axioms` (all 9 new declarations, plus `eulerCube2_full_coverage_upper`, `eulerCube2_coverage_upper`, `eulerCube2_coverage_rate`) | `[propext, Classical.choice, Quot.sound]` only. The temporary file was created with `mktemp /tmp/ra_axioms_XXXXXX.lean` and deleted; `ls` confirms it is gone. |

The Hail working tree is at commit `38ea4f8` with only this file modified. Local `HEAD` is `9a27be2`, which adds a receipt on top. The Lean file is byte-identical in both places.

## 4. Sonnet's note and script (attack 4)

### 4.1 The five repairs

| Repair | Verdict |
|---|---|
| 1. Central window *d* ∈ [−8, 8] and regular cuts at ±9 | Correct. Implemented as `cut = 9` (lines 595, 599). |
| 2. *d* ∈ {−7, 5} via the *h* = 0 odd block *n* = *M*/4 ∓ 3 | Correct. *n* = *M*/4 − (*d* + 1)/2. With *M*/4 even and (*d* + 1)/2 ∈ {−3, 3} odd, *n* is odd. The Phase 47 *h* = 2 routes end in blocks *M* − 14 and *M* − 11, both beyond *M* − 18. Lean covers all *d* ≡ 1 (mod 4) at once (`hvone`, line 608). |
| 3. *d* = 7 seam at *n* = 2^(*L*−5) + 1, first valid at *L* = 8 | Correct (see §2). |
| 4. Type-A witness *n* ≤ 2*L* − 2, giving the seam deadline | Correct. This is `typeA_two_witness_bound`, which needs only *L* ≥ 5. |
| 5. U_A holds for all type-A *L* ≥ 8, with no separate *L* = 8 or 15 certificate | Correct. That is exactly the hypothesis of `eulerCube2_coverage_upper_of_typeA`. |

The note's inequality 2(*L* + 3)(*L* + 1) + 19 ≤ 2^*L* holds from *L* = 8 on (217 ≤ 256) and fails at *L* = 7 (179 > 128). Its claim that 4(*L* + 4)(2*L* + 3) < 2^*L* − 19 starts at *L* = 11 (*L* = 10: 1288 > 1005) is also right.

**Epistemic labeling (§1, lines 27–35).** The note separates "kernel-verified for *S* = `eulerCubeSum 2`" from "*E*₂³ = *S* by Jacobi (External input)". The q-series check through *q*^600 is labeled a finite sanity check, which is correct. The Lean module docstring (lines 9–13) makes the same split. `cube_series` (line 141) is the kernel link between `eulerCubeSum 2` and the explicit triangular series, so the kernel object is the right series no matter how `eulerCubeSum` is packaged upstream.

### 4.2 Script replay and independent re-check

- `python scripts/phase48_a_euler_exact_sonnet.py`: exit 0, `checks run: 1082`, `ALL CHECKS PASSED`, about 21.6 s.
- `python -O …`: exit 0, about 20.0 s. Stdout is **byte-identical**: SHA-256 `1641dd06627177731465bccfc61df7b409fdf3466b117cad26b0d26e55478c7c` for both runs.
- AST walk: 0 float constants, 0 `ast.Div` (true division), 0 `/=`, 0 `assert`, 0 `float()`/`round()`/`complex()` calls, 0 `**`. The only import is `sys`.

**Independent brute force (this review).** I wrote a separate script that never uses the block formula. It computes *S* only from alternating-series brackets: with *K* terms, *S* lies between the partial sums *S*_*K* and *S*_(*K*+1), scaled exactly by 2^(*T*_(*K*+1)). It keeps only the binary digits common to both endpoints. Then it finds the first occurrence of every word with a vectorized sliding window. I used *K* = 4200 (8,822,099 certain digits) and *K* = 8250 (34,035,374 certain digits).

| *L* | type A | brute-force *N*_min | `exactCoverageThreshold` | unique word at *N*_min − 1 |
|---|---|---|---|---|
| 5 | no | 251 | 251 | 11 |
| 6 | no | 1483 | 1483 | 27 |
| 7 | no | 7019 | 7019 | 59 |
| 8 | yes | 28439 | 28439 | 119 |
| 9 | no | 126251 | 126251 | 251 |
| 10 | no | 514603 | 514603 | 507 |
| 11 | no | 2077739 | 2077739 | 1019 |
| 12 | no | 8349739 | 8349739 | 2043 |
| 13 | no | 33476651 | 33476651 | 4091 |

Exactly one word first occurs at *N*_min in every row, and it equals `exactHardWord L`. This is a **Finite certificate** only. It independently corroborates the kernel theorem's values, including the *L* = 8 type-A case, but it is not part of the proof.

## 5. Findings

### Critical

None.

### Major

None.

### Minor

**L1. Out-of-range values of the new definitions are undocumented** (`NormalityChecker/EulerCubeCoverage.lean:1313–1319`). The docstrings say "for widths `L ≥ 5`", but nothing warns that values below 5 are not meaningful. The `#eval` output on Hail gives `exactCoverageThreshold 4 = 19` and `exactHardWord 4 = 3`, while the true threshold is `smallWidthThreshold 4 = 43` with last word 11. For *L* ≤ 3, truncated subtraction gives 0. Someone writing the registry or README could quote `exactCoverageThreshold L` without the hypothesis. *Required repair (docstring only):* add a sentence such as "Values for `L < 5` carry no meaning; use `smallWidthThreshold` there (for example `exactCoverageThreshold 4 = 19` while the true threshold is `43`)." *Optional:* define the threshold as `smallWidthThreshold L` for `L ≤ 4` so the function is exact for every `L ≥ 1`.

**L2. The `exactHardWord` docstring claims more than any single theorem states** (`:1317`). "A word code whose first occurrence is at the exact coverage threshold" follows from `eulerCube2_coverage_exact` (at *N* = threshold) together with `eulerCube2_exact_missing_word`, but no theorem says it directly. *Required repair:* reword to "the word code still absent from the first `exactCoverageThreshold L - 1` digits (see `eulerCube2_exact_missing_word`)", or add a one-line corollary `∃ J, J = exactCoverageThreshold L ∧ wordCode (eulerCubeSum 2) J L = exactHardWord L` (optional).

**L3. `Audit.lean` lacks the 9 new public declarations** (`Audit.lean:4–28` lists only the 24 Phase 47 theorems). *Required repair:* append `#print axioms` lines for `eulerCube2_coverage_upper_of_typeA`, `no_typeA_five_to_seven`, `eulerCube2_exact_missing_word`, `eulerCube2_coverage_exact`, `eulerCube2_coverage_exact_iff_wordAt` and `eulerCube2_exact_controls` (and optionally the definitions and the instance). Then refresh the theorem index and portal on Hail as `AGENTS.md` requires. I checked the axioms by hand (§3), but the release gate should record them.

**N1. The note's evidence labels are stale now that the Lean proof is built** (note lines 20, 21, 53, 110, 302). The note labels Prop. U_A as "Paper proof" and recommends "Lean-supported paper proof" for the registry clause (line 302). That clause is now **Kernel-verified** (`eulerCube2_coverage_upper_of_typeA`, `eulerCube2_coverage_exact`) for `eulerCubeSum 2`; for *E*₂³ it is Kernel-verified plus External input (Jacobi). Lines 21, 53, 110, 252, 267 and 276 cite `no_typeA_six_seven`, which no longer exists. The public name is now `no_typeA_five_to_seven` and it covers *L* = 5 in the kernel, so the "finite" half of line 21 is obsolete. *Required repair:* add a dated "Status after Wave 2" addendum that gives the final declaration names and labels and supersedes §0 rows 3–4 and §9. Leave the body unchanged as the historical lane record.

**N2. "Independent" brute force is not independent of the block formula** (note line 144; script lines 197–213, 240). The brute force scans `formula_digit_string`, which is generated from the block formula, the same input the structured engine uses. The block formula is checked against exact brackets only for digits 1–3000 (script line 128). So the check is independent of the engine's windowing logic, not of the digit formula. The digit formula is kernel-proved (`floor_block_end`, line 178), so nothing is wrong, but the wording overstates. *Required repair:* reword to "independent of the window engine; digits from the kernel-proved block formula". This review's bracket-only scan (§4.2, about 34M digits, *L* ≤ 13) supplies the stronger independent check if the note wants to cite it.

**N3. Finite range checks are stated as "exactly for all *L*"** (note line 88; script lines 510–516). "Holds exactly for *L* ≥ 11" and "exactly for *L* ≥ 8" are verified only for 4 ≤ *L* < 80. The tail follows trivially (polynomial against 2^*L*, plus induction), and Lean proves what it needs at *L* = 8 and through `four_mul_le_pow` for *L* ≥ 9. *Required repair:* add "(checked for *L* < 80; for larger *L* by monotonicity of the ratio)".

**N4. Minor numeric drift in the replay summary** (note line 169). It says "about 15 s"; I measured about 20–22 s on this host. *Repair:* say "about 15–25 s, host-dependent" (nit-level).

### Nits (optional)

- `:1300`: a global `instance` keyed on the conjunction `6 ≤ L ∧ typeA L 2` is unusual and exported (`@[expose] public section`). A total `instance : Decidable (typeA L 2)` (type A for *r* = 2 is false for every *L* ≤ 7, and the witness bound holds for *L* ≥ 5) would be more reusable. The current instance is correct.
- `:1333`: `j ≤ exactCoverageThreshold L - 1` reads more clearly as `j < exactCoverageThreshold L`. They are equivalent because the threshold is positive.
- `:496`: "The seams at offsets 3 and 7" means central offsets *d* = +3 and +7 (*v* = 2^(*L*−1) + *d*), not seam lengths, which are 2 and 3. Clarify.
- `:9–13`: the module docstring dropped Phase 47's "(not formalized here, as in `EulerPentagonal`)". Consider restoring it so the external input stays visibly unformalized.

## 6. Required repairs (summary)

1. **L1:** add a docstring warning about values for `L < 5` to `exactCoverageThreshold` and `exactHardWord`.
2. **L2:** reword the `exactHardWord` docstring, or add the first-occurrence corollary.
3. **L3:** add `#print axioms` entries to `Audit.lean` for the new public theorems; run `lake build`, `Audit.lean`, `leanchecker` and the `readme_theorems.lean` index refresh on Hail; update GF-442 in the registry to "Kernel-verified (for `eulerCubeSum 2`); *E*₂³ via Jacobi (External input)".
4. **N1–N3:** add a "Status after Wave 2" addendum to `w1-a-euler-exact-audit-sonnet.md` with the final names and labels, reword the brute-force independence claim, and qualify the finite-range "exactly for all *L*" statements.

None of these repairs changes a kernel statement. L1 and L2 touch docstrings only, so `lake build` remains a formality.

## 7. Reproduction

- Hail (`~/phase38-full-gate`, `PATH=$HOME/.elan/bin:$PATH`): `sha256sum NormalityChecker/EulerCubeCoverage.lean`; `lake build NormalityChecker.EulerCubeCoverage`; `lake env leanchecker NormalityChecker.EulerCubeCoverage`; `#print axioms` and `#print` through a `mktemp` file that is then deleted.
- Local: `python scripts/phase48_a_euler_exact_sonnet.py` and `python -O …`, with stdout compared using `cmp` and SHA-256; an AST walk for floats, `Div` and `Assert`.
- Independent bracket-only brute force (core logic, numpy):

```python
acc = 1                                   # acc = sum_{k<=m} (-1)^k (2k+1) 2^(T_m - T_k)
for k in range(1, K + 1):
    acc = (acc << k) + (2*k + 1) * (1 if k % 2 == 0 else -1)
a = acc << (K + 1); b = a + (2*(K+1) + 1) * (1 if (K+1) % 2 == 0 else -1)
D = (K + 1) * (K + 2) // 2                # S lies between a/2^D and b/2^D
# certain digits = common prefix of the D-bit expansions of a and b;
# first occurrences via sliding_window_view(bits, L) @ weights, np.unique(return_index=True)
```

**Process disclosure.** The brief said to run no git commands. Before I applied that instruction, I ran read-only git commands: `git diff --stat`, `git diff` and `git show HEAD:…` locally to compare against the Phase 47 statements, and `git log`/`git status` on Hail. None of them modified the repository, the index or any ref. The only file this review writes is `notes/phase48/r-a-review-euler-opus.md`.

Cross-provider AI review is not independent human peer review.
