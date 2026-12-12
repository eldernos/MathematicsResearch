# Phase 49 R-B-Lean — Adversarial review of `LambertActualDigits.lean` (Opus)

**Reviewer:** R-B-Lean-Opus (`claude-opus-5-5`), a cross-provider AI review of Lane B (Sol, Codex). **This is a cross-model AI review, not independent human peer review.**

**Targets:** [`NormalityChecker/LambertActualDigits.lean`](../../NormalityChecker/LambertActualDigits.lean) (898 lines, SHA-256 `5512405e5262bf9528c180056e34875b618163f0f547a6e61ff08b220500ed23`) and [`w1-b-lambert-actual-digits-sol.md`](w1-b-lambert-actual-digits-sol.md).

## Verdict: **Accept with minor fixes**

The module proves what Lane B's quantified target asks for. For every valid multiplier chain, the canonical binary 1-frequency of the real sum *x*(**m**) = ∑<sub>*i*≥1</sub> (2<sup>*a*<sub>*i*</sub></sup> − 1)<sup>−1</sup> converges to `lambertFreq m` as *N* → ∞ through every natural number. The actual and series spectra are equal in both directions, and all eight exported membership statements hold with no extra hypotheses. I found no Critical or Major defects. The minor findings concern integration and the scope of the documentation. None of them affects soundness. The `11` bound is correct as stated, but it is too weak quantitatively to support Lane A's separation (finding m1).

## 1. Hail replay receipts (read-only; no `lake build` was run)

All commands ran in `~/phase38-full-gate` with the Elan and Node paths prepended.

| Check | Result |
| --- | --- |
| `sha256sum NormalityChecker/LambertActualDigits.lean` on Hail | `5512405e5262bf9528c180056e34875b618163f0f547a6e61ff08b220500ed23` |
| Local `sha256sum` (Git Bash) | `5512405e…ed23`, identical. It also matches Sol's reported hash |
| Whole-word scan for `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `opaque` | 0 hits for every token, both locally and on Hail |
| Additional local scan | No `set_option`, `macro`, `elab`, `instance`, `local` or `@[simp]`. The only `decide` uses close trivial facts (`0 < 2`, `2 ≠ 1`, `1 ≤ 2`) |
| `lake build --no-build NormalityChecker.LambertActualDigits` | `All targets up-to-date (8093 jobs).`, exit 0 (oleans dated Dec 5 10:09) |
| `lake env leanchecker NormalityChecker.LambertActualDigits` | Empty output, exit 0 (5.8 s) |
| `lake env lean /tmp/audit_r_b_lean.lean` (independent audit, §2) | Exit 0. No errors |
| Cleanup | `/tmp/audit_r_b_lean.lean` was removed and its absence confirmed. Sol's `/tmp/check_lambert_actual.lean` is still on Hail. I did not touch it because it is outside my ownership |

**Axioms.** `ValidMultipliers` depends on no axioms. Each of the other 25 public declarations (5 definitions and all 20 theorems) depends only on `[propext, Classical.choice, Quot.sound]`. This matches Sol's transcript line for line.

## 2. Independent audit file (statement transparency)

Beyond `#print axioms`, the audit file restated the key statements **with every repository definition unfolded by hand**. It then closed each one with `rfl` or `exact <Sol's theorem>`. If a definition differed from its intended meaning, these steps would fail to elaborate. All of them elaborated:

- `lambertReal m = ∑' j, 1 / (2 ^ chainDenom m (j + 1) - 1)` by `rfl`. `chainDenom m 1 = 2` by `rfl`, and `chainDenom m 2 = m 1 * 2`.
- The *j* = 0 summand equals `1/3`, so the first term is neither dropped nor shifted.
- `ValidMultipliers (fun _ => 2)` holds, so the hypothesis is not vacuous.
- `lambertReal (Function.update m 0 c) = lambertReal m` for every `c`. This proves that `m 0` is ignored, so requiring `2 ≤ m 0` places no restriction.
- **Main theorem, fully unfolded:**
  ```
  Tendsto (fun N : ℕ => #{n < N | ⌊(2:ℝ)^1 * Int.fract ((2:ℝ)^n * lambertReal m)⌋₊ = 1} / N) atTop
          (𝓝 (1/2 + ∑' k, (1 - multiplicity 2 (prefixWord m (k+1) + 1)) / chainDenom m (k+2)))
  ```
  This closes by `exact tendsto_lambertReal_digitFreq hm`.
- `actualLambertSpectrum` and `LambertSpectrum` equal hand-written set-builder forms by `rfl`.
- **Pair theorem, fully unfolded:** the frequency of starts `n < N` with `⌊4 · fract(2^n x)⌋₊ = 3` (binary `11`) closes by `exact actualPairFreq_model_error hm hk N`.
- All eight exported spectrum statements re-typed by hand. `#check irrational_mem_lambertSpectrum` shows the same three hypotheses (`1/2 < y`, `y < 5/8`, `Irrational y`), with nothing hidden.

A local exact-rational sanity script also checked the floor-prefix identity and the MSB-first digit reading on 20 random chains at levels 1–5 (scratch only; not a certificate).

## 3. Item-by-item audit

### 3.1 `lambertReal` and indexing (no defect)

`chainDenom m 0 = 1` and `chainDenom m (k+1) = multiplier m k * chainDenom m k`, where `multiplier m 0 = 2`. Hence *a*<sub>1</sub> = 2 and *a*<sub>*k*+1</sub> = *m*<sub>*k*</sub>*a*<sub>*k*</sub> for *k* ≥ 1. `lambertReal m = ∑'_{j≥0} 1/(2^{a_{j+1}} − 1)` = ∑<sub>*i*≥1</sub> (2<sup>*a*<sub>*i*</sub></sup> − 1)<sup>−1</sup>. The summand at *j* = 0 is 1/3. There is no duplicated, dropped or shifted term. The index-0 auxiliary term (denominator 2<sup>1</sup> − 1 = 1) is **not** included, which is correct. These conventions agree with `LambertDivisibilitySpectrum.lean` (`chainDenom`, `prefixWord`, `freqTerm`, `lambertFreq`, all one-based, with `prefixWord m 1 = 1`). `ValidMultipliers` is definitionally the same hypothesis `∀ k, 2 ≤ m k` used by `LambertSpectrum`.

Summability is proved, not assumed. The defining `tsum` therefore equals a genuine sum. If the series were not summable, the `tsum` would silently be zero, and `lambertReal_pos_lt_one` additionally rules that out.

### 3.2 Canonical binary digits (no defect)

The module uses the repository's standard `SimpleNormalityKernel.wordAt 2 1 x n = ⌊2 · Int.fract(2^n x)⌋₊` (with `shift` from `Basic.lean`). This is the zero-based digit *n*, which is the (*n*+1)-th digit after the binary point. The private lemma `canonical_digit_eq_mod` proves that it equals `⌊2^{n+1} x⌋₊ % 2` for *x* ≥ 0. The floor convention picks the greedy expansion (no trailing 1<sup>∞</sup>). `irrational_lambertReal` is a genuine irrationality proof: from a rational *p*/*q* it constructs an integer *z* with 0 < *z* < 1 at level *i* = 2*q* + 1, using the positive tail and the bound 16/9 · 2<sup>−*a*<sub>*i*+1</sub></sup>. So no dyadic ambiguity arises, although the floor-based definition would be canonical anyway.

`lambertReal_floor_prefix` proves ⌊2<sup>*a*<sub>*i*</sub></sup> *x*⌋ = *w*<sub>*i*</sub> for every *i* ≥ 1. `actual_eq_model` then reads digit *n* < *a*<sub>*i*</sub> as bit *a*<sub>*i*</sub> − 1 − *n* of *w*<sub>*i*</sub>, an MSB-first reading of the *a*<sub>*i*</sub>-bit padded word. This is the intended orientation, and my script confirmed it numerically.

### 3.3 `tendsto_lambertReal_digitFreq` (no defect)

- **All N, not a subsequence.** The statement is `Tendsto (digitFreq 2 (lambertReal m) 1) atTop (𝓝 (lambertFreq m))` with `atTop : Filter ℕ`. The proof is an ε/3 argument. It fixes a model level *k*, then obtains `M` from `modelFreq_tendsto` (periodic-average convergence over **all** *N*, error ≤ *a*<sub>*k*</sub>/*N*) and the **uniform-in-N** bound `actualFreq_model_error`. No step restricts *N* to period lengths.
- **Uniformity.** `actualBit_model_edits_le` compares the actual digits on `range N` with the level-(*k*+*N*) model. Both agree there because *N* ≤ *a*<sub>*k*+*N*</sub>. It then telescopes back to level *k*, using `modelEdit_step_bound`: (edits in the first *N* places)/*N* ≤ 3(*i*+1)/*a*<sub>*i*+1</sub> for every *N*. The short-prefix case *N* ≤ *a*<sub>*i*+1</sub> − (*i*+1) contributes zero edits, and the remaining case uses *a*<sub>*i*+1</sub> ≤ 2*N*. This step is the crux of the all-*N* claim, and it is handled correctly.
- **Counting window.** `digitFreq` counts starts `n ∈ range N`, which are digits 1…*N* after the point, and divides by `N`. At *N* = 0, Lean's `x / 0 = 0` makes every frequency 0. The edge case cannot matter for `atTop`, and every bound used holds trivially at *N* = 0 (`modelEdit_step_bound` handles it explicitly).
- **Limit identification.** `modelMean m (k+1) = 1/2 + ∑_{j<k} freqTerm m (j+1)` (by induction from `modelMean_step`, base case `prefixWord m 1 = 1`, `a₁ = 2`, mean 1/2). This tends to `lambertFreq m = 1/2 + ∑' k, freqTerm m (k+1)`. The indices match exactly.

### 3.4 Spectrum equivalence and exports (no defect)

`actualLambertSpectrum := {f | ∃ m, ValidMultipliers m ∧ Tendsto (digitFreq 2 (lambertReal m) 1) atTop (𝓝 f)}`. It mentions only actual digits, so there is no circularity with `lambertFreq`.

- (⊆) A limit *f* together with `tendsto_lambertReal_digitFreq` gives *f* = `lambertFreq m` by `tendsto_nhds_unique` (ℝ is T2).
- (⊇) `lambertFreq m` is attained by the theorem itself.

Each of the eight exports rewrites through the equality and applies the Phase 48 theorem verbatim: `irrational_mem_lambertSpectrum`, `ten_seventeenths_mem`, `three_fifths_mem`, and the five `*_not_mem`. They add no hypotheses. The irrational export carries exactly the series theorem's three hypotheses.

### 3.5 Bonus `actualPairFreq_model_error` (correct; quantitatively weak; see m1)

**What it proves.** For every *k* ≥ 1 and every *N*,

|`wordFreq 2 2 x 3 N` − `modelPairFreq m k N`| ≤ 4 · ∑<sub>*j*≥0</sub> 3(*k*+*j*+1)/2<sup>*k*+*j*+1</sup> = 12(*k*+2)/2<sup>*k*</sup>.

- **Counting.** `wordFreq 2 2 x 3 N` counts **overlapping** starts *n* < *N* whose two digits (zero-based *n*, *n*+1) read `11` (value 3), divided by *N*. `wordFreq_eleven_eq` rewrites it as ∑<sub>*n*<*N*</sub> *u*<sub>*n*</sub>*u*<sub>*n*+1</sub> / *N* via the prefix/suffix lemmas of `ConstraintSynthesis`. The pair indexing is correct.
- **Boundary.** The last start uses digit *N*, so the proof compares *N*+1 digits. It invokes `actualBit_model_edits_le` at `N + 1` and absorbs the cost with (*N*+1) ≤ 2*N* for *N* ≥ 1, which accounts for the factor 4 = 2 · 2. The case *N* = 0 is separate. The model side is the infinite periodic sequence, so the cyclic join pair (*a*<sub>*k*</sub> − 1, *a*<sub>*k*</sub>) is a genuine model pair. There is no partial-period inconsistency, and Sol's note discloses the join.
- **Not delivered (by design).** (i) The bound uses 2<sup>*k*+*j*+1</sup> in place of *a*<sub>*k*+*j*+1</sub>, because `uniform_model_edits` weakens through `pow_le_chainDenom`. (ii) No theorem identifies lim<sub>*N*</sub> `modelPairFreq m k N` with the cyclic count *C*<sub>*k*</sub>/*a*<sub>*k*</sub>. The analogue `modelFreq_tendsto` is proved only for single bits. (iii) No `Tendsto` statement for the `11` frequency exists.

## 4. Findings

**Critical:** none. **Major:** none.

**Minor**

- **m1 (scope; the Lane A evidence boundary).** At *k* = 11, `actualPairFreq_model_error` gives 12 · 13/2048 ≈ **7.62 × 10<sup>−2</sup>**. Lane A's handoff constant is 2(*j*+2)/*a*<sub>*j*</sub> = 26/327 680 ≈ **7.93 × 10<sup>−5</sup>**, and the *x*<sub>*A*</sub>/*x*<sub>*B*</sub> gap is about 6.04 × 10<sup>−4</sup>. The Lean bound is about 960 times too weak at *j* = 11, and it also lacks the period-mean identification (§3.5 (ii)). It therefore **does not** formalize Lane A's Lemma 3 / Proposition 4 or the 163/500 separation. That separation stays **Paper proof + Finite certificate**, with only its one-frequency ingredient upgraded. *Fix:* add one sentence to Sol's note (the "`11` result" paragraph) saying this. A later upgrade would need two lemmas: a variant of `uniform_model_edits` stated with `chainDenom m (k + j + 1)` (the per-step bound `modelEdit_step_bound` already has *a*<sub>*i*+1</sub>), and a `modelPairFreq` periodic-limit lemma.
- **m2 (integration).** `NormalityChecker.lean` does not import `NormalityChecker.LambertActualDigits` (0 occurrences). The default `lake build` target, the `scripts/readme_theorems.lean` index (`import NormalityChecker`) and any whole-library leanchecker run will therefore skip the module. *Fix (orchestrator, outside Lane B's ownership):* add `public import NormalityChecker.LambertActualDigits` to the root. Then run the full build and `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` on Hail.
- **m3 (stale evidence labels downstream).** The module docstring of `LambertDivisibilitySpectrum.lean` still says the series-to-digits bridge "uses GF-432, Theorem 9 … (Paper proof)". After integration, GF-432's registry entry, that docstring and the Phase 48 notes that cite "Lean-supported paper proof" for actual-digit spectrum claims should point to this module as **Kernel-verified**. *Fix (orchestrator):* update the registry/portal. A docstring edit is optional.
- **m4 (note wording).** Sol's note says "both rational inclusions". Only 10/17 and 3/5 are exported, and Phase 48 has further families (`odd_denominator_family_mem`, `even_denominator_family_mem`) that were not transported. Suggest "the two named rational inclusions (10/17, 3/5)". The note also lacks the AGENTS.md disclaimer that cross-model review is not independent human peer review (this review supplies it).
- **m5 (hygiene).** Sol's audit scratch `/tmp/check_lambert_actual.lean` remains on Hail. Remove it at the next gate.

**Observations (no action required)**

- `@[expose] public section` exposes the definitions. The private lemmas are not part of the public API, and the exported statements do not depend on their names.
- `ValidMultipliers` is an `abbrev`, so it unfolds to the Phase 48 hypothesis. This is why the spectrum equality can use `rintro ⟨m, hm, rfl⟩` directly.
- The module docstring is terse. The note supplies the proof outline.

## 5. Evidence-label assessment

- `tendsto_lambertReal_digitFreq`, `irrational_lambertReal`, `lambertReal_floor_prefix`, `actualLambertSpectrum_eq_lambertSpectrum` and the eight spectrum exports: **Kernel-verified** (replayed on Hail as above). This upgrades the GF-432 bridge (Phase 46 §G2 Theorem 9) from Paper proof to Kernel-verified **for the binary one-frequency**.
- `actualPairFreq_model_error`: **Kernel-verified** as stated (an all-*N* perturbation bound against the level-*k* model). It does **not** support Lane A's numerical `11` separation (m1).
- Finite digit statistics in my sanity script are finite measurements only, not evidence for any limit statement.

*Cross-model AI review only. This is not independent human peer review.*
