# Phase 64 Addendum §1: closing the Phase 59 rational *abc* premise

Team A1 (Claude Opus 5.5), December 12, 2026. Worktree base `eb07a77d`. No benchmark status, registry entry or shared Lean file was changed.

## Verdict

**The composition succeeds.** OpenAI's `OAI.NumberTheory.ABC.abc.variants.lt_constant_mul` at openai/math `0a7d702ba75db81ba09de7600adeefcd637588c1` proves `Phase59C1.RationalABC` in Lean 4.34.1. All 13 conditional Phase 59 theorems then hold without their premise. The Phase 59 module compiles under 4.34.1 without a single change. Each of the 28 audited declarations depends only on `propext`, `Classical.choice` and `Quot.sound`, never on `sorryAx`. `leanchecker` replays the composition, the Phase 59 module and `OAI.NumberTheory.ABC.Main`. It also replays 506 of the 507 closure modules. On Hail the replay of `OAI.NumberTheory.ABC.Polar` was killed when it ran out of memory (see *Unresolved*).

**Label for every discharged corollary: `External input`.** The mathematical content comes from OpenAI's proof of *abc*. Their `formalization.yaml` (line 2308) records `review: status: unchecked`. [Andrew Sutherland's independent checks](https://math.mit.edu/~drew/abc/) report that ClassicalABC, EffectiveABC and SharpHigherABC pass every check. MinimalFourTermException fails two comparator checks, and it is not used here. Those checks cover the *abc* challenge statements only and are **not** extrapolated to the curve-period or Vojta assertions. This composition reruns the Lean kernel, not human peer review. Cross-model review is not independent human peer review.

## 1. The 19 public theorems of `Phase59AbcRadicals.lean`

The source is the git blob at `eb07a77d`, SHA-256 `e76b5a15cb99c23406294c72ceaaba02e4e8ae421cb53523bafd2b9d916053ce`, the hash recorded in GF-519.

**13 conditional on `habc : Phase59C1.RationalABC`**

| Line | Theorem | Restated without premise in `Phase64.AbcComposition` |
|---|---|---|
| 191 | `abc_radical_power_bounds` | `radical_power_bounds` |
| 395 | `abc_quadratic_radical_tendsto` | `quadratic_radical_tendsto` |
| 524 | `abc_sqrt_radical_power_bounds` | `sqrt_radical_power_bounds` |
| 540 | `abc_sqrt_radical_tendsto` | `sqrt_radical_tendsto` |
| 554 | `abc_shifted_sqrt_radical_tendsto` | `shifted_sqrt_radical_tendsto` |
| 683 | `abc_phi_radical_tendsto` | `phi_radical_tendsto` |
| 772 | `abc_sqrt_no_large_square_divisors` | `sqrt_no_large_square_divisors` |
| 793 | `abc_sqrt_two_radical_tendsto` | `sqrt_two_radical_tendsto` |
| 799 | `abc_sqrt_five_radical_tendsto` | `sqrt_five_radical_tendsto` |
| 805 | `abc_sqrt_eight_radical_tendsto` | `sqrt_eight_radical_tendsto` |
| 811 | `abc_sqrt_twelve_radical_tendsto` | `sqrt_twelve_radical_tendsto` |
| 817 | `abc_decimal_sqrt_radical_tendsto` | `decimal_sqrt_radical_tendsto` |
| 824 | `abc_decimal_phi_radical_tendsto` | `decimal_phi_radical_tendsto` |

**6 unconditional:** `sqrtPrefix_floor` (438), `signedNorm_ne_zero` (446), `sqrt_floor_norm_pos` (478), `shifted_sqrt_norm_ne_zero` (548), `phiPrefix_floor` (622) and `phiCut_signed_values` (663). These need no premise and are not restated.

Each restated theorem is the original term applied to `rationalABC`. Its statement is copied verbatim minus `habc`, so Lean checks that the premise-free type matches.

## 2. The external theorem and its definitions

The source is `lean/OAI/NumberTheory/ABC/Main.lean` (SHA-256 `0a3ea620…c25926b`) with its radical in `ABC/Basic.lean` (SHA-256 `a5954693…ed80e`). The toolchain is `leanprover/lean4:v4.34.1` and the Mathlib pin is `d13f23b723b8a846827a245b89c10fc7d3f11612`.

```lean
def radical (n : ℕ) : ℕ := n.primeFactors.prod id

theorem abc.variants.lt_constant_mul (ε : ℝ) (hε : 0 < ε) : ∃ K,
    ∀ (a b c : ℕ), 0 < a → 0 < b → 0 < c → ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
    c < K * (radical <| a * b * c : ℝ)^(1 + ε)
```

This statement agrees with the challenge file `ComparatorChallenges/ClassicalABC.lean`. `ClassicalABC.json` names this declaration and permits exactly the three standard axioms. `Phase59C1.rad` is `n.primeFactors.prod id` as well. The two definitions agree syntactically, and `rad_eq_radical : Phase59C1.rad = OAI.NumberTheory.ABC.radical` is proved by `rfl`.

## 3. The bridge (all kernel-checked)

- **Multiplier.** `K` carries no sign in the external statement. The bridge uses `K' = max 1 K > 0`.
- **Positivity.** `0 < a` and `0 < b` give `0 < a + b`. The bridge substitutes `c = a + b`.
- **Coprimality.** `pairwise_coprime_triple` derives pairwise coprimality of the set `{a, b, a + b}` from `Nat.Coprime a b`. It uses `Nat.coprime_self_add_right` and `Nat.coprime_add_self_right` and checks all nine ordered pairs. Diagonal pairs are excluded by `x ≠ y`, which covers `a = b = 1`, where the set is `{1, 2}`. `pairwise_coprime_one_one` instantiates that case.
- **Radicals.** `rad_eq_radical` holds by `rfl`. `rad_eq_prod_primeFactors` writes the common value as ∏ over `n.primeFactors`. `rad_seventy_two` evaluates both at the nonsquarefree argument 72 = 2³·3² and gets 6.
- **Monotonicity and weakening.** `bound_mono` turns `c < K·R` into `c ≤ K'·R` for `K ≤ K'` and `0 ≤ R`.
- **Result.** `rationalABC : Phase59C1.RationalABC`. The cross-check `rationalABC_iff_conjecture` shows the local premise is equivalent to OpenAI's own `OAI.NumberTheory.ABC.Conjecture`, which orders the hypotheses differently and takes an explicit `0 < c` (reconstructed in the reverse implication from `0 < a`, `0 < b`, and `a + b = c`). It yields `conjecture`.

## 4. Separate instantiations

- **Nonsquarefree radicand *d* = 18 = 2·3², composite base 6.** `not_isSquare_eighteen` gives the nonsquare hypothesis. The following then hold at *b* = 6, *d* = 18:
  - `sqrt_eighteen_base_six_radical_tendsto`: log rad(*P*)/log *q* → 1 and log rad(*D*)/log *q* → 1.
  - `shifted_sqrt_eighteen_base_six_radical_tendsto`: the same limits for the shifted cut *P* − 3 and its signed norm.
  - `sqrt_eighteen_base_six_no_large_square_divisors`: eventually no *s*² divides *P* or |*D*| once *s* ≥ *q*<sup>1/10</sup>.
- **Golden ratio in the composite base 4.** `phi_base_four_radical_tendsto` gives exponent one for |2⌊*q*φ⌋ − *q*| and for the norm *q*² + *pq* − *p*².
- **Existing specializations.** The restated corollaries already cover base 10 and *d* ∈ {2, 5, 8, 12}.

These are limits as *m* → ∞ for each fixed base *b* ≥ 2. They bound repeated prime factors but say nothing about which digits occur.

## 5. Build and replay on Hail

The isolated directory `/tmp/p64-abc-comp` was used, with no write to `~/phase38-full-gate` or any sealed directory. The prebuilt Mathlib was read in place from `~/p60-ext-replay/krisman/.lake/packages` (Mathlib `d13f23b7`; batteries, aesop, Qq and the other six packages at the same pins as OpenAI's manifest). After the run, `git status` there showed only the pre-existing untracked `Phase60KrismanAudit.lean`.

| Step | Result |
|---|---|
| Sparse checkout of `lean/` at `0a7d702b` | 2.5 GB, under one minute |
| Import closure of `OAI.NumberTheory.ABC.Main` | 507 repository modules (104,499 lines), Mathlib only. OpenAI's other 34 Lake requirements and their 4.34.1 compatibility patches are not needed |
| Compile the closure from source (`make -j14`, `lean -DautoImplicit=false`) | 291–293 s wall in two runs, exit 0. No module log mentions `sorry`. The slowest module is `Transcendence.Arith.Place.Approx` at 35 s |
| `Phase59AbcRadicals.lean` under 4.34.1, `-DwarningAsError=true` | 5–14 s, exit 0, **no port diff**. The LF blob `e76b5a15…` and a CRLF copy both compile |
| `Phase64AbcComposition.lean` (SHA-256 `3ce4dcce…0a0853`), `-DwarningAsError=true` | 4–11 s, exit 0. Olean SHA-256 `ca27cf4d…0f78406`, identical across the CRLF and LF Phase 59 inputs |
| `#print axioms`, 28 declarations including `lt_constant_mul` itself | All within `[propext, Classical.choice, Quot.sound]`. `pairwise_coprime_triple` and `pairwise_coprime_one_one` use only `[propext, Quot.sound]` |
| `leanchecker -v` on the composition, Phase 59 and `ABC.Main` | 3 of 3 pass (4–5 s each) |
| `leanchecker` on each of the 507 closure modules | 506 pass. `OAI.NumberTheory.ABC.Polar` was killed with signal 9 at 31.8 GB RSS |

No Mathlib rebuild was needed and no OpenAI cache was used. Without a prebuilt Mathlib at `d13f23b7`, `lake exe cache get` in any project pinned there supplies one. The full Lake build of OpenAI's whole tree, about 35 packages with patches, was not attempted. Sutherland reports 1,189 modules and 248,201 lines for the four *abc* challenges together on a 192-core machine. Our single-target closure is smaller.

The runner [`run_composition.sh`](../../scripts/phase64_lean_compositions/abc_composition/run_composition.sh) reproduces the build, port, composition and audit steps. Its `leanchecker` step first failed because elan had no default toolchain. The script now puts the pinned toolchain's `bin` on `PATH`, and that fix was replayed by hand with the same commands. The per-module closure sweep is not part of the script.

## Unresolved

- **`OAI.NumberTheory.ABC.Polar` (56 lines) under `leanchecker`.** It compiles in 4.3 s. Compilation runs the kernel on every declaration, so this module passed one kernel check. An independent `leanchecker` replay exceeded the roughly 31 GB free on Hail, which other jobs share, and was killed. The cause is not diagnosed. It may be a kernel reduction that the elaborator avoids, such as `Nat.div` by `10000` or a `decide`, or simply the replay environment. Sutherland's report states that every kernel accepts the ClassicalABC solution. Before any publication claim, rerun it on a machine with more memory.
- **No Lake-native replay.** The modules were compiled with `lean` and an explicit `LEAN_PATH`, as in the Phase 61 compositions. The run did not use OpenAI's `lakefile.lean`, its `run_cmd` patching or Comparator. That is enough for this composition because the closure imports only Mathlib.

## Publication implications (not authorized here)

- GF-519's conditional radical limits could carry a new evidence line: `External input` (OpenAI, `0a7d702b`, review unchecked; Sutherland checks for ClassicalABC) with a Lean composition at `scripts/phase64_lean_compositions/abc_composition`. Keep the original parameterized theorems and their `Conditional` label. The theorems with `habc` remain valid as implications whatever the status of the external proof.
- No benchmark status changes. The results bound radicals of quadratic cuts. They identify no missing digit, exclude no omission, and do not settle OB-02 or the BA-272/BA-275 controls. Rational *abc* still does not control *D* + 4 (BA-275). Addendum §3 proposes a separate Vojta deduction for that, outside this team's scope.
- No historical priority is claimed.

## Files

- `notes/phase64/add1-abc-composition-opus.md` (this note)
- `scripts/phase64_lean_compositions/abc_composition/`: `README.md`, `Phase64AbcComposition.lean`, `run_composition.sh`, `closure_makefile.py`, `check_axioms.py`, `lean-toolchain` (`v4.34.1`), `lakefile.toml` (marker only)
