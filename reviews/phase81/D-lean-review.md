# Phase 81 · Wave 3 · Independent Cross-Provider Lean Type-to-Claim Review of `NormalityChecker/Phase81JointTails.lean`

**Reviewed revision.** Commit `3c815962e39f69041002c4feac4202549b1940e5` (`NormalityChecker/Phase81JointTails.lean`, 184 lines, LF blob SHA-256 `d099fc2e7854c203d07b8c30cba01796e01dca334213d069e810d3ffe2bed2af`). Verified `git rev-parse HEAD` matched `3c815962e39f69041002c4feac4202549b1940e5` before any edit.

**Verdict.** **PASS** — all four public declarations match their mathematical claims in [notes/phase81/Joint/README.md](../../notes/phase81/Joint/README.md), [reviews/phase81/D-review.md](D-review.md) §4, and [NormalityChecker/DigitRecurrenceConsolidation.lean](../../NormalityChecker/DigitRecurrenceConsolidation.lean) with no vacuous hypotheses, sign errors, or normalization mismatches; the module compiles cleanly on Hail under `lake env lean -DwarningAsError=true` with zero warnings and zero `sorry`; every public declaration depends solely on `[propext, Classical.choice, Quot.sound]`; and `NormalityGeneral` is the unique valid build unit.

**Method and disclaimer.** Independent cross-provider AI review auditing every public declaration in `NormalityChecker/Phase81JointTails.lean` against `notes/phase81/Joint/README.md`, `reviews/phase81/D-review.md` §4, `NormalityChecker/DigitRecurrenceConsolidation.lean`, `NormalityChecker/SimpleNormalityKernel.lean`, and `docs/data/lean-units.toml`, paired with an independent Hail compile and external-import `#print axioms` check. **Cross-model review is not independent human peer review.** Nothing in this review changes any benchmark status or the status of EOP-01.

---

## 1. Declaration Audit Table

Namespace: `NormalityChecker.Phase81JointTails` (`module`, `@[expose] public section`, `set_option autoImplicit false`). All 10 internal helpers (`phase`, `cos_phase_eq_shift`, `cos_phase_succ`, `word_bounds`, `cos_close_to_zero`, `outer_cos_lower`, `middle_cos_lower`, `loss_le`, `loss_nonpos`, `mode_one_bound`) are `private`.

| Public declaration | Lines | Claim / reference | Type-to-claim match | Vacuous / sign / norm check | Axioms | Verdict |
|---|---|---|---|---|---|---|
| `finite_projection_of_scaled_constant` | L26–36 | D1 rank-loss finite-torsion lemma (`README.md` L39, L192–196; `D-review.md` §4 L122, L125) | Exact match (`{ι : Type*}` binder adopted per `D-review.md` §4) | Clean: `0 < q` necessary; handles `s = ∅` and nonempty `s`; `q • p x` is `ℕ`-smul on `AddCircle (1 : ℝ)` | `[propext, Classical.choice, Quot.sound]` | **PASS** |
| `ternary_loss_telescope` | L39–46 | D2 tripling-loss telescope (`README.md` L122, L129, L132, L198–202; `D-review.md` §4 L123) | Strict strengthening: proves the exact algebraic identity `5 * ∑ V + V 0 - V N = ∑ (6 * V i - V (i + 1))` rather than only the inequality form | Clean: unconditional over all `V : ℕ → ℝ` and `N : ℕ`; endpoint signs `V 0 - V N` on LHS match `+ V N - V 0` on RHS | `[propext, Classical.choice, Quot.sound]` | **PASS** |
| `ternary_outer_mode_one` | L141–154 | D2 positive real mode-1 bound (`README.md` L118–132, L204–208; `D-review.md` §4 L124–125; `DigitRecurrenceConsolidation.lean` L825) | Exact match, with redundant `hN : 0 < N` removed per `D-review.md` §4 | Clean: `N * ternaryOuterPairRate x N = otherWordCount 3 2 x N = D_+(N)` for `N > 0`; at `N = 0`, `0 ≤ 2` holds; `W_+(N) = N - ∑ cos(2π 3^i x)` | `[propext, Classical.choice, Quot.sound]` | **PASS** |
| `ternary_middle_mode_one` | L157–182 | D2 negative real mode-1 bound (`README.md` L118–132, L210; `D-review.md` §4 L124–125; `DigitRecurrenceConsolidation.lean` L828) | Exact match (`+ ∑ cos` and `ternaryMiddlePairRate`), with redundant `hN : 0 < N` removed | Clean: `N * ternaryMiddlePairRate x N = #{i < N : wordAt 3 2 x i ≠ 4} = D_-(N)` for `N > 0`; at `N = 0`, `ternaryMiddlePairRate x 0 = 1` gives `0 ≤ 2`; `W_-(N) = N + ∑ cos(2π 3^i x)` | `[propext, Classical.choice, Quot.sound]` | **PASS** |

---

## 2. Detailed Type-to-Claim Findings

1. **`finite_projection_of_scaled_constant` (L26–36).**
   - Type: `∀ {ι : Type*} (p : ι → AddCircle (1 : ℝ)) (s : Set ι) (q : ℕ), 0 < q → ∀ (c : AddCircle (1 : ℝ)), (∀ x ∈ s, q • p x = c) → (p '' s).Finite`.
   - Matches the D1 rank-loss obstruction in `notes/phase81/Joint/README.md` L39 and the Wave 3 interface in L192–196, adopting `D-review.md` §4's binder rename `{ι : Type*}`.
   - The hypothesis `hq : 0 < q` is strictly necessary (otherwise `0 • p x = 0` holds for any map `p`, including maps with infinite image). Shifting by `p x₀` maps `p '' s` into a translate of `AddCircle.finite_torsion (1 : ℝ) hq`. No hidden vacuity or normalization issue.

2. **`ternary_loss_telescope` (L39–46).**
   - Type: `∀ (V : ℕ → ℝ) (N : ℕ), 5 * ∑ i ∈ Finset.range N, V i + V 0 - V N = ∑ i ∈ Finset.range N, (6 * V i - V (i + 1))`.
   - `notes/phase81/Joint/README.md` L198–202 proposed an inequality interface taking `D : ℕ → ℝ` and a pointwise bound `6 * V i - V (i + 1) ≤ (5 + 3 * Real.sqrt 3) * D i`. Formalizing the exact algebraic identity (as noted in `D-review.md` §4 L123) is strictly stronger and cleaner: summing any pointwise upper bound over `range N` and rewriting with `ternary_loss_telescope` immediately recovers the inequality form, with no sign hypothesis on `V`.
   - Endpoint signs check: at `N = 0`, `0 + V 0 - V 0 = 0`; at `N = 1`, `5 V 0 + V 0 - V 1 = 6 V 0 - V 1`. Moving `V 0 - V N` to the right gives `+ V N - V 0`, matching `5 W ≤ (5 + 3√3) D + V_v - V_u` in `README.md` L122.

3. **`ternary_outer_mode_one` (L141–154).**
   - Type: `∀ (x : ℝ) (N : ℕ), 5 * (↑N - ∑ i ∈ Finset.range N, Real.cos (2 * Real.pi * 3 ^ i * x)) ≤ (5 + 3 * √3) * ↑N * ternaryOuterPairRate x N + 2`.
   - **Definition & normalization check against `DigitRecurrenceConsolidation.lean` and `SimpleNormalityKernel.lean`:**
     - `ternaryOuterPairRate x N` is `otherWordFreq 3 2 x N = (otherWordCount 3 2 x N : ℝ) / (N : ℝ)` (`DigitRecurrenceConsolidation.lean` L825; `SimpleNormalityKernel.lean` L81–87).
     - `otherWordCount 3 2 x N` counts `n ∈ range N` with `wordAt 3 2 x n ≠ 0 ∧ wordAt 3 2 x n ≠ 8` (since `3^2 - 1 = 8`), i.e., greedy ternary pairs at positions `(n+1, n+2)` outside `{00, 22}`, including the lookahead digit at position `N+1`. This matches `D_+(N)` in `README.md` L112.
     - For `N > 0`, `N * ternaryOuterPairRate x N = otherWordCount 3 2 x N` via `mul_div_cancel₀`.
     - For `N = 0` (enabled by dropping the redundant `hN : 0 < N` per `D-review.md` §4 L125), both sides reduce cleanly to `0 ≤ 2`.
   - **Sign & algebra check:** `c_i = cos(2π 3^i x) = cos(2π shift 3 x i)` satisfies `c_{i+1} = 4 c_i^3 - 3 c_i`, `V_i = 1 - c_i ∈ [0, 2]`, so `V_N - V_0 = c_0 - c_N ≤ 2`, and `∑_{i<N} V_i = N - ∑_{i<N} cos(2π 3^i x)`. On `wordAt 3 2 x i ∈ {0, 8}`, `shift 3 x i` lies within `1/9` of `0` mod `1`, giving `c_i ≥ 3/4` (`cos_close_to_zero` via `pi < 3.15` and `1 - θ^2/2 ≤ cos θ`) and `6 V_i - V_{i+1} = 5 - 9 c_i + 4 c_i^3 ≤ 0`. Globally for `c ≤ 1`, `5 - 9 c + 4 c^3 ≤ 5 + 3√3` (`loss_le`).

4. **`ternary_middle_mode_one` (L157–182).**
   - Type: `∀ (x : ℝ) (N : ℕ), 5 * (↑N + ∑ i ∈ Finset.range N, Real.cos (2 * Real.pi * 3 ^ i * x)) ≤ (5 + 3 * √3) * ↑N * ternaryMiddlePairRate x N + 2`.
   - **Definition & normalization check:**
     - `ternaryMiddlePairRate x N = 1 - wordFreq 3 2 x 4 N` (`DigitRecurrenceConsolidation.lean` L828). Since `4 = 3·1 + 1`, `wordAt 3 2 x i = 4` encodes the ternary pair `11`.
     - For `N > 0`, `N * ternaryMiddlePairRate x N = N - wordCount 3 2 x 4 N = #{i < N : wordAt 3 2 x i ≠ 4} = D_-(N)`.
     - For `N = 0`, `wordFreq 3 2 x 4 0 = 0 / 0 = 0`, so `ternaryMiddlePairRate x 0 = 1`, `(5 + 3√3) * 0 * 1 + 2 = 2`, and `0 ≤ 2` holds without degeneracy.
   - **Sign & algebra check:** Setting `c_i = -cos(2π 3^i x)`, oddness of `T_3` preserves `c_{i+1} = 4 c_i^3 - 3 c_i`, `∑_{i<N} (1 - c_i) = N + ∑_{i<N} cos(2π 3^i x)`, and on `wordAt 3 2 x i = 4`, `shift 3 x i ∈ [4/9, 5/9)` implies `|1/2 - shift 3 x i| ≤ 1/18 ≤ 1/9`, hence `-cos(2π shift 3 x i) = cos(2π(1/2 - shift 3 x i)) ≥ 3/4`.

---

## 3. Build Unit Check

- **Imports of `NormalityChecker/Phase81JointTails.lean`:**
  - `NormalityChecker.DigitRecurrenceConsolidation` (assigned to `NormalityGeneral` in `docs/data/lean-units.toml` L130)
  - Mathlib only (`Mathlib.Analysis.Real.Pi.Bounds`, `Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds`, `Mathlib.Topology.Instances.AddCircle.Defs`).
- **Unit assignment:** **`NormalityGeneral`** is the unique valid build unit in `docs/data/lean-units.toml`. `NormalityGeneral` (`families = ["GF", "SY", "OP"]`, `imports = ["NormalityCore"]`) owns `DigitRecurrenceConsolidation` and the other Phase 65/79/80 joint-tail modules, and no other unit (including `NormalitySupplement`, whose `imports` list excludes `NormalityGeneral`) can import `DigitRecurrenceConsolidation` without altering the unit DAG.
- **Wiring note:** As expected in Wave 3, `Phase81JointTails` is not yet listed in `docs/data/lean-units.toml`, `NormalityGeneral.lean`, or `Audit.lean`; Wave 4 owns wiring and running `python3 scripts/lean_units.py sync` / `check`.

---

## 4. Hail Independent Verification Receipt

Executed on Hail via `ssh -o BatchMode=yes hail` (Linux `7.0.0-43-generic x86_64`, no WSL) in a private temporary directory `mktemp -d /tmp/p81d_lean_rev.XXXXXX` with `trap 'rm -rf "$D"' EXIT`. `~/phase80-hail` was used read-only as the prebuilt Lake environment and `~/wave3b-timing` was not touched. Finished `2026-12-21 04:10:47 UTC`.

The committed LF blob was streamed via `git -c core.autocrlf=false show 3c815962e39f69041002c4feac4202549b1940e5:NormalityChecker/Phase81JointTails.lean`.

| Check | Command / detail | Result |
|---|---|---|
| Blob SHA-256 | `sha256sum "$D/NormalityChecker/Phase81JointTails.lean"` | `d099fc2e7854c203d07b8c30cba01796e01dca334213d069e810d3ffe2bed2af` |
| Toolchain | `lake env lean --version` | `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)` |
| Direct compile | `lake env lean -DwarningAsError=true "$D/NormalityChecker/Phase81JointTails.lean"` | exit `0`, empty stdout/stderr (0 warnings, 0 errors, 0 `sorry`) |
| `.olean` compile | `lake env lean -DwarningAsError=true -R "$D" -o "$D/NormalityChecker/Phase81JointTails.olean" "$D/NormalityChecker/Phase81JointTails.lean"` | exit `0`, empty stdout/stderr |
| External import + `#print axioms` | `lake env sh -c 'LEAN_PATH="$1:$LEAN_PATH" lean -DwarningAsError=true "$2"' _ "$D" "$D/CheckAxioms.lean"` (with read-only symlinks to `~/phase80-hail/.lake/build/lib/lean/NormalityChecker/*` in `$D/NormalityChecker/`) | exit `0`, 0 warnings |
| Temp cleanup | `ls -d /tmp/p81d_lean_rev.*` post-exit | `NO_LEFTOVER_TMP` |

Verbatim `#print axioms` output from `CheckAxioms.lean`:

```text
'NormalityChecker.Phase81JointTails.finite_projection_of_scaled_constant' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase81JointTails.ternary_loss_telescope' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase81JointTails.ternary_outer_mode_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase81JointTails.ternary_middle_mode_one' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Cross-model review is not independent human peer review.
