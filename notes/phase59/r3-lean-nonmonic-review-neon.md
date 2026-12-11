# Phase 59 R3-Lean-NonMonic-Neon — Cross-Provider Read-Only Hail Lean Audit

- **Auditor:** Phase 59 R3-Lean-NonMonic-Neon (cross-provider read-only Hail Lean audit)
- **Workspace & revisions inspected:**
  - Local Windows workspace (`C:\Users\chaos\MathematicsResearch`), branch `research/phase-59-classical-digit-distribution`, HEAD `2a5b64e0506d4ee2f386bba8f797b2d068c5f722`
  - Remote Linux Hail (`~/phase38-full-gate`), branch `phase58-final`, HEAD `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2` (zero modified tracked files; untracked `NormalityChecker/Phase59NonMonicQuadratic.lean` and `NormalityChecker/Phase59AbcRadicals.lean`)
  - Hail Lean toolchain: `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`
- **Audited files:**
  - [NormalityChecker/Phase59NonMonicQuadratic.lean](../../NormalityChecker/Phase59NonMonicQuadratic.lean) (`851` lines, `44,217` bytes)
  - [notes/phase59/w3-lean-nonmonic-sol.md](w3-lean-nonmonic-sol.md) (`260` lines)
  - Source blueprint: [notes/phase59/w1-d-quad-nonmonic-sol.md](w1-d-quad-nonmonic-sol.md)
  - Cross-checked against [notes/phase59/w1-f-lit-audit-sonnet.md](w1-f-lit-audit-sonnet.md), [notes/phase59/r1-d-quad-nonmonic-review-neon.md](r1-d-quad-nonmonic-review-neon.md), and upstream Lean modules (`SimpleNormalityKernel`, `ConvergenceDynamics`, `DigitMassTransfer`, `Phase57QuadraticFamily`, `Phase58AllRadixQuadratic`, `Phase58SaturationEndpoint`)
- **Provenance caveat:** This report is a cross-provider AI audit. **Cross-provider AI review is not independent human peer review**, and it does not alter any repository evidence label or benchmark status (`BC-01`–`BC-50`).

---

## Verdict

**Accept with minor fixes** *(Lean module `NormalityChecker/Phase59NonMonicQuadratic.lean`: **Accept** with zero code changes needed; receipt `notes/phase59/w3-lean-nonmonic-sol.md`: one Minor citation-hygiene qualification on line 24).*

`NormalityChecker/Phase59NonMonicQuadratic.lean` passes every Hail verification gate cleanly: byte-for-byte SHA-256 parity (`61f18630d84967ad2e00b05f723d1014285b405373f5cef26d09b310d4217f6d`), zero forbidden tokens, zero `RidoutDyadic` / `SaturationEndpoint` hypothesis leaks across 39 transitive repository dependencies, clean rebuild from deleted `.olean`/`.ilean`/`.c` artifacts in **4.68 s** (0 warnings, 0 errors), clean `leanchecker` pass in **5.90 s**, exact `[propext, Classical.choice, Quot.sound]` across all **53 / 53** public declarations (2.88 s) and all **121 / 121** compiled module constants (`AXIOM_DECLS_IN_MODULE=0`), faithful alignment with genuine repository digit-count definitions and Track D1, and full non-vacuity across all 11 concrete witnesses and general wrappers.

---

## Classified Findings

### Critical
None.

### Major
None.

### Minor
1. **Unqualified citation of Rivoal (2008) published Corollary numbering and page range in receipt (`w3-lean-nonmonic-sol.md`, line 24).**
   - *Location:* [notes/phase59/w3-lean-nonmonic-sol.md](w3-lean-nonmonic-sol.md#L24) (*"the published Corollary 2(i) gives a square-root loss ... [Rivoal (2008), pp. 97–98]"*).
   - *Issue:* While this mirrors the summary table in [w1-f-lit-audit-sonnet.md](w1-f-lit-audit-sonnet.md#L22), §4.3 ([L211–L219](w1-f-lit-audit-sonnet.md#L211-L219), [L243](w1-f-lit-audit-sonnet.md#L243)), §6 ([L293](w1-f-lit-audit-sonnet.md#L293)), and §7 ([L311](w1-f-lit-audit-sonnet.md#L311), [L315](w1-f-lit-audit-sonnet.md#L315)) of `w1-f-lit-audit-sonnet.md` record that **only the author preprint** (`binreal.pdf`, Theorem 1(ii) p. 3 / proof p. 6 and Corollary 1(i) p. 3) was verified from primary text, and explicitly flag confirming the published Corollary numbering (`Cor. 2` vs. preprint `Cor. 1`) and printed page numbers (`pp. 97–98` in *J. Aust. Math. Soc.* 85 (2008)) as **`Open — requires human library check`**.
   - *Suggested fix:* In [w3-lean-nonmonic-sol.md](w3-lean-nonmonic-sol.md#L24), cite Rivoal's preprint Theorem 1(ii) and Corollary 1(i) (cited as Corollary 2 in Dubickas; published numbering/pages `pp. 97–98` pending human library check per `w1-f-lit-audit-sonnet.md` §4.3/§6). No Lean file changes are needed.

### Nits
1. **Scope of the peer-review caveat in `w3-lean-nonmonic-sol.md` (line 24).**
   - *Location:* [notes/phase59/w3-lean-nonmonic-sol.md](w3-lean-nonmonic-sol.md#L24) (*"The Wave I review was cross-model, with independent human peer review still outstanding."*).
   - *Suggestion:* Broaden to cover Wave III as well (e.g., *"Cross-model AI reviews are not independent human peer review, which remains outstanding"*).
2. **Optional helper `minMulWeight_pos` in `Phase59NonMonicQuadratic.lean`.**
   - *Location:* [NormalityChecker/Phase59NonMonicQuadratic.lean](../../NormalityChecker/Phase59NonMonicQuadratic.lean#L608-L621).
   - *Observation:* Not needed by any current theorem (positivity of `minMulWeight b a` for `2 ≤ b, 0 < a` follows in two lines from `minMulWeight_attained` and `mulWeight_pos`), noted only if a future module needs `0 < minMulWeight b a` directly without unpacking `minMulWeight_attained`.

---

## 1. SHA-256 Parity, Token Scan & Transitive Dependency Audit

| Check | Local (Windows) | Hail (`~/phase38-full-gate`) | Status |
|---|---|---|---|
| Target file bytes | `44,217` bytes (`851` lines) | `44,217` bytes | **Match** |
| Target file SHA-256 | `61f18630d84967ad2e00b05f723d1014285b405373f5cef26d09b310d4217f6d` | `61f18630d84967ad2e00b05f723d1014285b405373f5cef26d09b310d4217f6d` | **Exact match** (matches receipt L34) |
| Forbidden tokens (`sorry`, `admit`, `axiom`, `native_decide`, `ofReduceBool`, `implemented_by`, `unsafe`) | `0` word / `0` substring hits | — (identical file) | **Pass (0)** |
| Extra hygiene tokens (`partial`, `extern`, `csimp`, `RidoutDyadic`) | `0` word / `0` substring hits | — (identical file) | **Pass (0)** |
| `SaturationEndpoint` occurrences | `0` word hits; `2` substring hits only on L4 (`public import NormalityChecker.Phase58SaturationEndpoint`) & L24 (`open ... Phase58SaturationEndpoint`) | — (identical file) | **Pass (0 hypothesis leaks)** |
| Transitive `NormalityChecker.*` imports | — | `39` transitive repository dependencies (`40` modules incl. self); `0` `Ridout*` modules | **Pass** (matches receipt L3) |
| Declaration counts | `41` public theorems, `12` public defs, `22` private theorems, `0` private defs (`53` public) | `PUBLIC_TOPLEVEL_CONSTS=53`, `TOTAL_MODULE_CONSTS=121`, `AXIOM_DECLS_IN_MODULE=0` | **Exact match** (matches receipt L3, L32) |

---

## 2. Independent Hail Clean Build, `leanchecker` & Axiom Audit

Following the read-only Hail protocol (`export PATH="$HOME/.elan/bin:$PATH"`, `cd ~/phase38-full-gate`), ONLY `Phase59NonMonicQuadratic`'s three specified build artifacts were deleted before rebuilding:
- `.lake/build/lib/lean/NormalityChecker/Phase59NonMonicQuadratic.olean`
- `.lake/build/lib/lean/NormalityChecker/Phase59NonMonicQuadratic.ilean`
- `.lake/build/ir/NormalityChecker/Phase59NonMonicQuadratic.c`

| Step | Command | Exit Code | Wall Time | Output / Verification Result |
|---|---|---:|---:|---|
| 1. Clean module build | `lake build NormalityChecker.Phase59NonMonicQuadratic` | `0` | **4.68 s** | `Built NormalityChecker.Phase59NonMonicQuadratic (2.8s)`, `7,671` jobs, **0 warnings, 0 errors**, empty stderr (only replayed upstream `info:` messages from `ClassicalDigitObstructions` and `Phase56Quadratic2320`) |
| 2. Independent kernel check | `lake env leanchecker NormalityChecker.Phase59NonMonicQuadratic` | `0` | **5.90 s** | Empty stdout, empty stderr |
| 3. Public `#print axioms` audit | `lake env lean --stdin` on all **53** public declarations | `0` | **2.88 s** | **53 / 53** exact `[propext, Classical.choice, Quot.sound]`, empty stderr |
| 4. Environment `collectAxioms` audit | `Lean.collectAxioms` over all **121** constants in `mdata.constNames` | `0` | — | `TOTAL_MODULE_CONSTS=121`, `AXIOM_DECLS_IN_MODULE=0`, `PUBLIC_TOPLEVEL_CONSTS=53`, `CONSTS_WITH_DISALLOWED_AXIOMS=0` |
| 5. Non-vacuity instantiation probes | `lake env lean --stdin` instantiating negative-`z`, localized, and `minWeight` theorems | `0` | — | `"ALL_NONVACUITY_PROBES_PASSED"`, empty stderr |

---

## 3. Mathematical Faithfulness & Non-Vacuity Audit

### 3.1 Genuine digit definitions and arbitrary-real multiplication bound (`nonzeroCount_mul_le_weight`)
- **Repository definitions reused faithfully:** `nonzeroCount` and `nonmaxCount` are `Phase57QuadraticFamily.nonzeroCount`/`nonmaxCount` (built on `SimpleNormalityKernel.wordAt b 1 x n = ⌊b · Int.fract (b^n x)⌋₊`), `wordCount` is `SimpleNormalityKernel.wordCount`, and integer digit weight `w_b` is `DigitMassTransfer.nonzeroDigits`.
- **Arbitrary real `z` (including negative integer parts & terminating rationals):** `nonzeroCount_mul_le_weight` ([L189–L195](../../NormalityChecker/Phase59NonMonicQuadratic.lean#L189-L195)) carries **no** positivity or irrationality assumptions on `z : ℝ`. Internally, `prefixValue_cast` uses `ConvergenceDynamics.wordAt_eq_prefix_sub` (`(prefixValue b z n : ℤ) = ⌊b^n z⌋ - b^n ⌊z⌋`), and `prefixValue_mul` ([L140–L167](../../NormalityChecker/Phase59NonMonicQuadratic.lean#L140-L167)) eliminates the signed integer-part difference `b^n * (m * ⌊z⌋ - ⌊m * z⌋)` via `Int.add_mul_emod_self_left` before applying `nonzeroDigits_mod_pow_le`, `nonzeroDigits_add_le`, and `nonzeroDigits_mul_base`. Independently instantiated on Hail at `z = -(1/3 : ℝ)`, `b = 10`, `m = 3`, `n = 4`.
- **Definitions `mulWeight` & `carryWeight`:** Match $W_b(m) = \max_{1 \le d < b} w_b(md)$ and $L_b(m) = \max_{0 \le j < m} w_b(j)$ identically; `mulWeight_binary` confirms `mulWeight 2 m = nonzeroDigits 2 m`, `mulWeight_one` confirms `mulWeight b 1 = 1` (`2 ≤ b`), `carryWeight_one` confirms `carryWeight b 1 = 0`, and `mulWeight_le_clog` confirms `mulWeight b m ≤ Nat.clog b m + 1`.

### 3.2 Common-cut paired transfer, localized zero-loss, general divisor-$W_b(m)$, and `minMulWeight`
- **Single-prefix carry payment (`paidPrefix_pair`, `paidScaling`):** For `a ∣ m * b ^ t₀`, `paidScaling` ([L282–L311](../../NormalityChecker/Phase59NonMonicQuadratic.lean#L282-L311)) recovers `Irrational x'` from `x' = (s/a : ℚ) - x`, chooses a **single** `t ≥ t₀` (via `nonzeroCount_eventually_gt` applied to both `x` and `-x'`) preserving `a ∣ m * b ^ t`, and invokes `paidPrefix_pair` with the **same** `v = m * b ^ t` and `+ 1` margin in both orientations (`nonzeroCount b (v * x) n + 1 ≤ mulWeight b m * nonzeroCount b x (n + t)` and `nonmaxCount b (v * x') n + 1 ≤ mulWeight b m * nonmaxCount b x' (n + t)`).
- **All-radix `23/20` eventual & `2√(K_b^+/π)` frequent bounds:**
  - `nonmonic_allRadix_eventually_23_20_weight` ([L403–L415](../../NormalityChecker/Phase59NonMonicQuadratic.lean#L403-L415)) transfers `Phase58AllRadixQuadratic.monic_allRadix_eventually_23_20` via `threshold_shift_lt_one` (`radixThreshold b (n + t) - radixThreshold b n < 1`) and `pairedEventual_of_shift t` to `pairedExceeds b x x' (fun n => radixThreshold b n / mulWeight b m) N`.
  - `nonmonic_allRadix_frequently_weight` ([L437–L456](../../NormalityChecker/Phase59NonMonicQuadratic.lean#L437-L456)) handles **all** real `c < 2 * sqrt (radixK b / π) / mulWeight b m` (including `c ≤ 0`, cleanly handled via `C := w * max c 0` in `sqrt_threshold_slack`) and uses `nonmaxCount_eq_nonzeroCount_conjugate` on the scaled monic pair so both orientations share the **same** unbounded cuts `N = n + t`.
- **Binary common-cut paired `N^{1/10}/w_2(m)` overshoot (`nonmonic_binary_exact_overshoot_weight`):**
  - Uses projection `.1` of the unconditional `Phase58SaturationEndpoint.monic_quadratic_exact_overshoot` (conjunction **inside** `∃ᶠ N in atTop`), rewrites via `nonzeroCount_binary_eq_wordCount` (`nonzeroCount 2 x N = wordCount 2 1 x 1 N`) and `nonmaxCount_binary_eq_wordCount` (`nonmaxCount 2 x N = wordCount 2 1 x 0 N`), intersects with `threshold_shift_lt_one 2 t`, and shifts by `n ↦ n + t`.
  - Explicitly divides **both** `leadingConstant * √N` and `overshootConstant * N^{1/10}` (`binaryThreshold N`) by `mulWeight 2 m = w_2(m)` at the **same** cuts `N`.
- **Localized zero-loss (`a ∣ b ^ t₀`) & `minMulWeight`:**
  - `localized_nonmonic_allRadix_eventually_23_20`, `localized_nonmonic_allRadix_frequently`, and `localized_nonmonic_binary_exact_overshoot` ([L504–L532](../../NormalityChecker/Phase59NonMonicQuadratic.lean#L504-L532)) cleanly specialize `m = 1` (`mulWeight_one hb`) to recover divisor `1` (full unattenuated thresholds).
  - `minMulWeight b a := sInf {w | ∃ m, 0 < m ∧ a ∣ m ∧ mulWeight b m = w}` is attained (`minMulWeight_attained`, via `m = a` nonemptiness), invariant under radix powers (`mulWeight_mul_pow`, `minMulWeight_le_admissible`), strictly positive for `2 ≤ b, 0 < a`, and drives `irreducible_nonmonic_allRadix_minWeight` and `irreducible_nonmonic_binary_exact_overshoot_minWeight` ([L622–L642](../../NormalityChecker/Phase59NonMonicQuadratic.lean#L622-L642)).
  - Independently instantiated on Hail for `2X^2 - 1` (all three `localized_nonmonic_*` theorems) and `11X^2 - 2` (`minMulWeight 2 11 ≤ 2` and both `irreducible_nonmonic_*_minWeight` theorems).

### 3.3 Concrete irreducible witnesses (all 11 non-vacuous)
Every one of the 11 concrete theorems ([L745–L850](../../NormalityChecker/Phase59NonMonicQuadratic.lean#L745-L850)) is a closed zero-hypothesis statement discharging irreducibility over `ℚ` (via `irreducible_quadratic_of_discriminant` + `not_square_between`), distinct root ordering, both root equations (`discriminant_roots`), divisibility, and exact `mulWeight` (kernel-reduced via `decide`, zero `native_decide`):
- **6 localized zero-loss witnesses (divisor `1`):** `two_x_sq_sub_one_binary` ($2X^2-1$, $b=2$, roots $\pm\sqrt2/2$, both `PairedRadixBounds 2 1` and `PairedBinaryOvershoot 1`), `two_x_sq_sub_one_quaternary` ($2X^2-1$, $b=4$), `three_x_sq_sub_two_ternary` ($3X^2-2$, $b=3$), `five_x_sq_sub_two_base_five` ($5X^2-2$, $b=5$), `five_x_sq_sub_two_decimal` ($5X^2-2$, $b=10$), `ten_x_sq_sub_three_decimal` ($10X^2-3$, $b=10$).
- **5 binary divisor-2 witnesses:** `three_x_sq_sub_two_binary` ($3X^2-2, m=3$), `five_x_sq_sub_two_binary` ($5X^2-2, m=5$), `eleven_x_sq_sub_two_binary` ($11X^2-2, m=33$, kernel-proving `mulWeight 2 33 = 2 ∧ mulWeight 2 11 = 3 ∧ 11 ∣ 33`), `thirteen_x_sq_sub_two_binary` ($13X^2-2, m=65$, kernel-proving `mulWeight 2 65 = 2 ∧ mulWeight 2 13 = 3 ∧ 13 ∣ 65`), and `negative_trace_nonmonic_binary` ($3X^2+9X+2, m=3, d=57$, kernel-proving both roots strictly negative: `quadraticLowerRoot 3 (-9) 57 < quadraticUpperRoot 3 (-9) 57 < 0`).

### 3.4 Receipt accuracy (`notes/phase59/w3-lean-nonmonic-sol.md`)
- All **53** public signatures in the collapsible `<details>` block match [NormalityChecker/Phase59NonMonicQuadratic.lean](../../NormalityChecker/Phase59NonMonicQuadratic.lean) character-for-character.
- All git revisions, Hail toolchain details, build/checker/axiom timings, artifact counts, transitive module counts, and SHA-256 digests match independent replay.
- Scope honesty is properly maintained: global priority is marked **Open**, the full binary leading coefficient for arbitrary odd-leading quadratics is marked **Open**, the 435-leaf liminf strengthening is clearly labeled **Paper proof**, and Rivoal's binary prior art (including the class-S crossover at leads `7` and `15`) is explicitly noted (subject only to Minor #1 above regarding published vs. preprint locators).
