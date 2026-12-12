# Phase 45 Review R9 · Adversarial cross-provider audit of `NormalityChecker/DiscoveryIntegration.lean`

Reviewer: `claude-sonnet-5-5` (high), read-only audit at commit `86559eb` (branch `t3/phase45-r9-discovery-audit`).
Audited: [DiscoveryIntegration.lean](../../NormalityChecker/DiscoveryIntegration.lean) (2008 lines), [NormalityChecker.lean](../../NormalityChecker.lean) (one added `public import`) and [Audit.lean](../../Audit.lean) (72 new `#print axioms` lines plus the extended `run_cmd` census), read against the Phase 45 notes [w1-ab](w1-ab-wrap-recurrence-sol.md), [w1-abc](w1-abc-alternative-sonnet.md), [w1-c](w1-c-collective-carry-sol.md), [w1-de](w1-de-order-classical-sol.md), [w1-hj](w1-hj-phases-chains-sol.md) and [w1-o1](w1-o1-open-problems-sol.md).

**Cross-provider AI review is not independent human peer review.** This audit re-runs the Lean toolchain and re-reads statements against the notes. It does not replace refereeing by mathematicians, and I did not re-derive the paper-side identification of the quoted polynomials (Moderate finding M2) or any external input.

## Verdict

**Sound with repairs**, where the repairs are documentation and evidence-label repairs only. I found **no Critical finding**: no unsound or vacuous main theorem, no axiom leak, no statement that claims to resolve an open problem. I found **two Moderate** findings (both about what a docstring or name asserts relative to what Lean verifies) and **ten Minor** findings. No Lean proof needs to change. The Moderate items should be fixed, by wording or registry labelling, before any registry entry or README text cites these declarations as kernel-verified counterparts of the paper theorems.

## 1. Independent Hail build, axiom census and kernel replay

All commands ran on `hail` over SSH (no WSL). `~/phase38-full-gate` is at `fe02fa5f` (Phase 44 receipt), older than the audited commit. `git diff fe02fa5f 86559eb -- '*.lean' lakefile* lean-toolchain` touches exactly the three audited files, so I cloned the gate into `/tmp/p45-r9-lean-j8jtr7`, copied `.lake/build` and `.lake/config`, symlinked `.lake/packages`, and shipped the three files as LF blobs via `git show HEAD:<path>` (the Windows worktree has CRLF). The clone showed only those three files as modified or untracked.

| Step | Result |
| --- | --- |
| `lake build NormalityChecker.DiscoveryIntegration NormalityChecker` | exit 0, 8876 jobs, `DiscoveryIntegration` rebuilt (8.1 s) and `NormalityChecker` rebuilt (1.4 s); no `warning:` or `error:` lines |
| `lake env lean Audit.lean` | exit 0; `Auditing 3899 public declarations`; `Auditing 191 private or internal ArithmeticOptimization declarations`; **`DiscoveryIntegration has 72 public declarations and 161 private or internal declarations`**; **`DiscoveryIntegration generated brecOn declarations: 0`** |
| Axiom census of the audit log | `sorryAx` 0, `Lean.ofReduceBool` 0, `Lean.trustCompiler` 0; every `DiscoveryIntegration` declaration (70 blocks matched by my regex, all 72 + 161 are checked in-file by the `permitted` filter that would `throwError`) depends only on `propext`, `Classical.choice`, `Quot.sound` |
| `lake env leanchecker NormalityChecker.DiscoveryIntegration` | exit 0, empty output. A second invocation with `--fresh` also exited 0 with empty output |
| Source grep for `sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `implemented_by`, `extern`, `ofReduceBool` | no match |

The 72 public declarations are 61 authored public theorems, 7 authored public definitions (`oddCutoff`, `binaryTransitionIndex`, `signedPhase`, `stonehamDen`, `factorialHead`, `chainLambert`, `quadraticFourExcess`) and 4 generated `.eq_1` equation lemmas (`oddCutoff`, `signedPhase`, `stonehamDen`, `chainLambert`). That equals the 72 `#print axioms` lines added to `Audit.lean`. The 161 private or internal declarations comprise 25 `private theorem`, one `private def` (`packedDigitSum`) and auxiliary `_proof_N` constants. Only `lake build` and `lean`/`leanchecker` were run; the README theorem index was not refreshed (see m9).

Hail cleanup: I removed the `.lake/packages` symlink first (`rm`, confirmed unlinked, link target still holding 9 packages), then `rm -rf` of `/tmp/p45-r9-lean-j8jtr7`. `~/phase38-full-gate` is unchanged and clean. I did not touch `/home/eldernos/dev/mathresearch/MathematicsResearch` or `/home/eldernos/NormalitySearch/`.

## 2. Targeted checks requested

**Multiplier five (W1-DE).** `binary_multiplier_five_witness` is about the real greedy binary digits, not a proxy. `OrderNormal 2 L X` is defined in `HigherOrderTower.lean:69` as the limit of `wordFreq 2 L X v` for all `v < 2^L`, and `wordFreq` counts `wordAt` (floor of `b^m` times the fractional shift). The witness is `X = 1499/(2^16−1) + u` with `u = sparseQuadPerturb (2^16)`, and the lemma `multiplier_template_order` transfers the cyclic word counts of the rational `r/(2^16−1)` to `X` through `wordFreq_tower_limit` and `u ∈ zeroOrbitSubgroup 2` (via `zeroOrbitSubgroup_pow_eq`). The statement proves: `X` irrational, order-2 normal, not order-3 normal, `5X` order-3 normal, `5X` not order-4 normal. The decided counts match W1-DE exactly: source pair count 4 per cell (`cyclicCount 2 16 2 1499 v · 2² = 16`), image triple count 2 per cell (`cyclicCount 2 16 3 7495 v · 2³ = 16`), and the omitted four-bit word `0000` (`cyclicCount 2 16 4 7495 0 · 2⁴ ≠ 16`), with `7495 = 5·1499` as in the note's `(b,L,u,v) = (2,16,1499,7495)`. This is one explicit witness for the step order 2 → order 3 under `X ↦ 5X`; it is not a general lifting theorem, and the statement does not claim one.

**Divisibility-chain simple nonnormality.** `lambert_chain_simply_nonnormal_of_radix_or_initial_period` has hypotheses `2 ≤ b`, `StrictMono a`, `2 ≤ a 0`, `a j ∣ a (j+1)` and `3 ≤ b ∨ 3 ≤ a 0`. Hence for `b = 2` it needs `a 0 ≥ 3` and for `b ≥ 3` it covers every chain with `a 0 ≥ 2`. The case `(b, a 0) = (2, 2)` is excluded by the hypothesis and nothing is claimed about it. The proof matches the intended mean-digit argument: `chainNumerator` is the greedy prefix (`lambert_chain_greedy_prefix`), its digit sum `C k` satisfies `C(k+1) ≤ m·C k + (0 or 1)`, and the digit average at `a k` is bounded away from `(b−1)/2` (bound 1 for `b ≥ 4`, `(a 2 − 1)/a 2` for `b = 3`, `4/9` along even indices for `b = 2` using the odd-numerator counter `lambert_chain_low_counter`). The statement is accurate and does not overclaim; m3 asks for one explicit sentence on `(2,2)`.

**Reusability and non-triviality.**

- *Cross-radix Stoneham.* `cross_radix_clearance` (`den = d / gcd(d, B^n)` for coprime `A`) and `cross_radix_word_carry` (any `B > 0`, any tail `T`) are clean general types. `stoneham_23_prefix_numerator`, `stoneham_23_ternary_split` and `stoneham_23_actual_ternary_split` are hard-wired to `(b,c,s,g) = (2,3,1,3)` and observation radix 3, and the last one is stated for the repository's real `StonehamStatements.stoneham 2 3`. There is no single general `α_{b,c}` in radix `B` theorem (m2).
- *Odd-denominator schedule.* `oddCutoff j = j − log₂ j` matches `m = j − ⌊log₂ j⌋` of W1-AB Theorem 5.1; `odd_cutoff_step`, `odd_cutoff_surjective_positive`, `odd_cutoff_repeated_iff` (repeated positive value exactly at `m = 2^k − k`, `k > 0`; I checked `m = 1` at `j = 1, 2`) and `odd_cutoff_fibre_at_most_two` are non-trivial and consistent. The definition also assigns values at `j = 0, 1` where the note starts at `j ≥ 2`.
- *Wrap duration.* `positive_wrap_duration_from_exit` is non-vacuous (`L = 0` with any `n > 0` whose carry is not 1 satisfies it); integer division by 2 is safe because `log_carry_symbols` already forces the exit carry into `{0, 2, 3}`. `wrap_run_lower_bound` is generic in `t`, holds for `exit` of either sign, and degenerates harmlessly when `H ≥ L` (natural-number `L − H`).
- *Collective carry.* `collective_threshold`, `collective_digit_transfer`, `finite_collective_carry`, `countable_collective_carry` (summable `Y`, signed phases) and `binary_collective_balance_iff` are non-trivial and have consistent hypotheses (the last is satisfiable with `A` normal and `R = 0`).
- *Erdős #68.* `factorialHead`, `factorial_head_step`, `mixed_radix_carry`, `factorial_digit_carry`, `factorial_carry_corridor` and `factorial_tail_budget` are exact identities and corridor bounds. `factorial_tail_budget` states `0 < E < T < 1 ∧ T − E ≤ 2/(q((N+1)²−1))` with real subtraction (the final `change` would fail otherwise), matching W1-O1 `W_N`.
- *Erdős #406.* `ternary_lift_multiplier` (`2^(2·3^k) ≡ 1 + 3^(k+1) mod 3^(k+2)`; I hand-checked `k = 0, 1`) and `erdos406_ternary_lag` (among `n`, `n+P`, `n+2P`, `P = 2·3^k`, one exponent has ternary digit 2 at position `k+1`) are clean and unconditional.
- *Markov.* `finite_markov_optimum_unique` (max-form Bellman equality with `p < 1` or strict rank descent on every edge), `finite_markov_policy_rational`, `rational_cycle_value` and `rational_discrepancy_from_extrema` are generic, non-vacuous and well typed. I saw no hidden finiteness or nonemptiness gap.
- *Polynomial phases.* See M2 and m5, m6.

**Docstring honesty on open problems.** No declaration or docstring claims to resolve `ln 2` normality, base-3 normality of `α_{2,3}`, Erdős #68 irrationality, Erdős #406 finiteness or Erdős #264. The module header states that tail, empirical-law and finite-certificate hypotheses are explicit, and every transfer theorem takes its tail or enclosure as an explicit hypothesis or arbitrary real. The ln 2 results concern the exact carry bookkeeping of `ArithmeticBalance`; the Stoneham results are identities for arbitrary tails.

## 3. Findings

### Critical

None.

### Moderate

**M1 · The order-extension limit interface is not tied to `wordFreq` (scope and evidence-label risk).** `endpoint_order_extension` and `endpoint_order_extension_limit` take an abstract array `H` (`ℚ`-valued, resp. `ℕ → …→ ℝ`-valued) with row and column hypotheses and conclude that free endpoint cells determine all cells (resp. that all entries tend to 0). Nothing in the file instantiates `H n a c` with the empirical word-frequency defects of a real number, so the W1-DE "Priority 6" goal (the limit statement on `wordFreq` with empirical prefix and suffix laws) is only interface-level here. The docstring ("without assuming a longer-word law") is honest, but the names and the `OrderExtension`/`OrderLimits` sections can be read as the Lean counterpart of the W1-DE order-extension theorems. *Repair:* in the registry and any README prose label these as kernel-verified linear-algebra and limit interfaces, and cite `binary_multiplier_five_witness` as the only kernel-verified order-lifting statement. Add one docstring sentence saying the instantiation with `wordFreq` is not formalized.

**M2 · Docstrings assert paper-side identifications that Lean does not verify (polynomial phases).** `binary_quadratic_five_obstruction` ("the width-five marginal has a nonzero excess"), `ternary_cubic_chamber_obstruction` ("the explicit ternary cubic chamber value at the algebraic witness") and the definition `quadraticFourExcess` ("the piecewise polynomial from the binary quadratic slice law") present as semantic facts what are, in Lean, statements about bare closed-form expressions: `3τ² − 2τ + 1/4 ≠ 0` given `τ² = 1/12`, and `(67 − 162δ + 108δ²)/1944 ≠ 1/3⁵` given `δ² = 1/2`. No Lean definition connects these expressions to a width-five marginal, a cubic chamber, or the slice law. I checked the algebra (the first reduces to `τ ≠ 1/4`; the second to `δ ≠ 113/162`) and the piecewise formula against W1-HJ (`1/12 − τ²`, `2τ² − 2τ + 5/12`, `−τ² + 2τ − 11/12`, continuous at `1/3` and `2/3`). The theorems are correct; the overstatement is in the prose. *Repair:* reword to "the quoted polynomial does not vanish at …" and register the semantic identification as `Paper proof`, with the Lean part labelled `Kernel-verified` algebra.

### Minor

- **m1 · Decorative conjuncts in `binary_multiplier_five_witness`.** `1499 + 1 < 2^16 ∧ 5 * (1499 + 1) < 2^16` are closed numerical facts (the note's no-translation condition at `r = 1`). They are not used by the proof, and the docstring's phrase "fit in base 2^16 without a carry" is not what they state. The result holds because `u` is in the zero-orbit subgroup, so no carry analysis is needed. Drop the conjuncts or reword the docstring.
- **m2 · Stoneham specialization.** The numerator unit theorem (`A % 8 = 1`, `A % 3 = 1`) and the ternary split are specific to `(2,3,1,3)`. State this in the docstrings and, if the paper wants `α_{b,c}` in radix `B`, add a generic composition of `stoneham_den_step`, `cross_radix_clearance` and `cross_radix_word_carry`.
- **m3 · Chain theorem hygiene.** Add an explicit sentence that `(b, a 0) = (2, 2)` is not covered and no claim is made. The hypothesis `2 ≤ a 0` is implied by `3 ≤ a 0` in the binary branch. The Lean chain is indexed from `0` while W1-O1 item 3 writes `a_1 ∣ a_2 ∣ …`; note the offset.
- **m4 · Radix convention in `endpoint_order_extension`.** The alphabet is `Fin (b+1)`, so the radix is `b + 1` and the free cells are `Fin b × Fin b`; the dimension `(b+1)^m · b²` is radix-to-the-`m` times `(radix−1)²`. `walsh_order_extension` uses `Fin 2` directly. Document that `b` is the largest digit. The `finrank` conjunct is independent of `H` and its row and column hypotheses and is packaged only for convenience.
- **m5 · `ternary_cubic_visible_relation`.** The moment equations force `3 ∣ h₂`, so the visibility hypothesis `h₂ = 0 ∨ h₂ % 3 ≠ 0` is equivalent to `h₂ = 0`. The theorem is correct (I checked the generator `(−1, 2, 0, −2, 1)` and that `(1, −3, 3, −1, 0)` is excluded), but say that the second disjunct is contradictory.
- **m6 · `binary_quadratic_exceptional_phases` range.** The iff holds on all of `ℝ`, so its solution set includes the out-of-range `τ = −1/√12` and `1 + 1/√12`. Add `τ ∈ Set.Icc 0 1` or a docstring remark before reuse as a statement about phases in `[0,1)`.
- **m7 · Low-content wrappers.** `finite_certificate_excludes`, `protected_residue_exclusion`, `weighted_reset_conservation`, `rational_cycle_value`, `quadratic_phase_difference` and `cubic_phase_difference` are logical or `ring` identities. They are fine as reusable lemmas but must not be registered as results, and `walsh_order_extension` ("exactly the anchored Walsh tests are needed") proves equivalence, not minimality of the test family.
- **m8 · Twelve public declarations lack docstrings:** `odd_cutoff_step`, `odd_cutoff_fibre_at_most_two`, `binary_transition_iff_odd_index`, `collective_digit_transfer`, `finite_collective_carry`, `ternary_three_lifts_excluded`, `stoneham_den_step`, `factorial_head_step`, `factorial_digit_carry` (an identity for arbitrary `x`, only meaningful with `x` the series), `cubic_phase_difference`, `cubic_relation_visible_iff`, `binary_quadratic_exceptional_phases`.
- **m9 · Index and registry not refreshed.** `docs/theorems.md` and `docs/data/declarations.json` contain no `DiscoveryIntegration` entry, and I found no mention in `docs/registry` or the README. Per `AGENTS.md`, after changing Lean statements run `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` on Hail and update the registry and portal. This audit did not run that script.
- **m10 · Audit harness fragility and `leanchecker` evidence.** `Audit.lean` hard-codes four `.eq_1` constants (those realized on demand), and logs the `72`/`161` counts without asserting them, so a change that realizes or drops an equation lemma shows up only as a missing-constant error, not a count mismatch. `leanchecker` produced no output and `--help` printed nothing, so I can state only exit 0, not a verbose replay transcript.

## 4. Evidence labels

| Item | Label supported by this audit |
| --- | --- |
| All 72 public declarations compile, depend only on `propext`, `Classical.choice`, `Quot.sound` | Kernel-verified (Hail build, `Audit.lean`, `leanchecker` exit 0) |
| `binary_multiplier_five_witness` | Kernel-verified single witness for order 2 → order 3 under `X ↦ 5X`; not a general lifting theorem |
| `lambert_chain_simply_nonnormal_of_radix_or_initial_period` | Kernel-verified for `b ≥ 3` and for `b = 2` with `a 0 ≥ 3`; silent on `(2,2)` |
| Stoneham, `ln 2` wrap, Erdős #68, #406, Markov declarations | Kernel-verified exact identities and bounds; none resolves its associated open problem |
| Polynomial-phase obstructions (M2) | Kernel-verified algebra; semantic identification is Paper proof |

No benchmark status should change on the strength of this review.

*Cross-provider AI review is not independent human peer review.*
