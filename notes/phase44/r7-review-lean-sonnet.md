# R7 — Cross-provider review of `W2-Lean-ArithmeticBalance-Sol` (Sonnet)

**Reviewer.** Claude Sonnet 5.5 (`R7-Review-Lean-Sonnet`), reviewing GPT-6.2 Sol output.
**Reviewed commit.** `e67b1b9` (`W2-Lean-ArithmeticBalance-Sol`: `NormalityChecker/ArithmeticBalance.lean`, `NormalityChecker.lean`, `Audit.lean`), based on `87694fc` on `research/phase-44-arithmetic-balance`.
**Epistemic status.** Cross-provider AI review is not independent human peer review. This review reads Lean statements against the Phase 44 Wave I notes and recomputes the finite data. It does not re-derive the Wave I paper proofs, and it does not certify that any Lean statement says what the prose claims in the sense of a human referee.

## Verdict

| Deliverable | Critical | Moderate | Minor | Verdict |
|---|---|---|---|---|
| `W2-Lean-ArithmeticBalance-Sol` (`e67b1b9`) | 0 | 4 | 8 | **Sound with repairs** |

The module builds, audits and replays clean on Hail with standard axioms only. All 77 authored public theorems are true as stated, none is a degenerate `0 = 0`, none hides a junk-value loophole, and every hypothesis set is satisfiable. Two statements (`pair_complement_block`, `pair_complement_prefix`) are **model-only**: they are not tied to any real digit expansion and must not be cited as formalizing the Track A factorial or square examples (M1). The cyclotomic residue certificate is likewise not tied to `wordAt` (M2). One theorem has a conjunct that restates its hypothesis (M4). The larger issue is scope (M3): the module supports the exact identities and finite inequalities of Wave I, not the headline infinite theorems of Track A. The Wave IV evidence labels must reflect that. The stale README theorem index is an integration gate item (I1), the same class as Phase 43 `L-M1`, and is not charged to the Lean author.

No mathematical defect was found. No `.lean`, registry or other file was edited by this review.

## 1. Independent Hail receipts (Hail only; no WSL)

**Method.** `git clone --local --no-hardlinks ~/phase38-full-gate /tmp/phase44-r7-lean-audit` (HEAD `f16eb79`), then `.lake/build` and `.lake/config` copied and `.lake/packages` symlinked to the Phase 38 packages target. `git diff --stat f16eb79 e67b1b9` restricted to `NormalityChecker/`, `NormalityChecker.lean`, `Audit.lean`, `lakefile*`, `lean-toolchain` and `lake-manifest.json` shows exactly the three audited files, so the rest of that tree is the committed tree. The three files were shipped as LF blobs with `git show HEAD:<file> | ssh hail 'cat > …'`. The first 16 hex digits of SHA-256 match between the worktree blob and the Hail copy (`ArithmeticBalance.lean` `8ae6c72f52f6850a`, `NormalityChecker.lean` `4105fb62ffd98db1`, `Audit.lean` `c6c42f5435791713`), and the shipped `ArithmeticBalance.lean` has 0 carriage returns. All commands ran with `PATH=$HOME/.elan/bin:$PATH` (Lean 4.36.0, Lake 5.0.0).

| Check | Command | Result |
|---|---|---|
| Build | `lake build NormalityChecker.ArithmeticBalance NormalityChecker` | exit 0 (11.5 s wall). `✔ [8870/8874] Built NormalityChecker.ArithmeticBalance (8.1s)`, `✔ [8872/8874] Built NormalityChecker (1.5s)`, `Build completed successfully (8874 jobs)`. The log is 7 lines, with **0 errors and 0 warnings**. Only these two modules were compiled, so no Mathlib or other project module was rebuilt. |
| Axiom audit | `lake env lean Audit.lean` | exit 0 (5.3 s, 5,273 output lines). `Auditing 3827 public declarations.` (= 3,725 baseline + **102** new = 77 authored theorems + 25 generated `.eq_1` equations) and `Auditing 191 private or internal ArithmeticOptimization declarations.` (unchanged). The `run_cmd` sweep (`Audit.lean:495-1743`, allowlist `{propext, Classical.choice, Quot.sound}`) throws on any other axiom and did not. |
| Forbidden axioms | `grep -c` over the Audit output | `sorryAx` **0**, `Lean.ofReduceBool` **0**, `trustCompiler` **0**. The 40 case-insensitive `error`/`warning` hits are declaration names such as `pell_binet_error`; the pattern `: error` or `: warning` has 0 hits. |
| Independent census | throwaway `R7Count.lean`, `collectAxioms` over every constant whose module is `NormalityChecker.ArithmeticBalance` | **305 constants**: public theorems **88** (77 authored + 11 equation theorems already materialized in the `.olean`), public defs **25**, private theorems **177** (21 authored `private theorem`s + 156 auxiliary `_proof_*` and similar), private defs **1**, internal **14**, other 0. Union of axioms over all 305 (private and internal included) is exactly `{propext, Classical.choice, Quot.sound}`. None of the three forbidden axioms occurs. |
| Axiom profile of the 77 | same census | 73 use `{propext, Classical.choice, Quot.sound}`. 2 use `{propext, Quot.sound}` (`cyclotomic_half_turn`, `odd_taylor_residue_update`). 2 use no axioms (`pair_complement_block`, `multiplier_thirteen_block`). The four `decide +kernel` theorems use only the standard set (no `ofReduceBool`). |
| Audit coverage | local parse of `Audit.lean:5-106` | 102 `#print axioms NormalityChecker.ArithmeticBalance.*` lines, exactly the 77 authored theorems plus the 25 `.eq_1` of the 25 defs. Nothing missing, nothing extra. |
| Kernel replay | `lake env leanchecker NormalityChecker.ArithmeticBalance` | exit 0, no output (6.5 s). |
| Source hygiene | `grep` of the module | No `sorry`, `native_decide`, `admit`, `axiom`, `unsafe`, `implemented_by`, `set_option` or `maxHeartbeats`. `decide +kernel` occurs 8 times (lines 425, 956, 960, 961, 975, 978, 981, 993), each on a closed numeric statement. |
| Theorem index gate | `NORMALITY_UPDATE_THEOREM_INDEX=0 lake env lean scripts/readme_theorems.lean` with HEAD `README.md`, `docs/theorems.md`, `docs/data/declarations.json` overlaid | **exit 1**: `README theorem links are stale. Run NORMALITY_UPDATE_THEOREM_INDEX=1 …`. `declarations.json` has 0 `ArithmeticBalance` entries. See I1. |

**Stray files.** `NormalityChecker/` has 303 tracked `.lean` files (304 tracked files including `Analysis/LICENSE-Weyl`), and `find` in the Hail clone also counts 303. Parsing every `import` and `public import` from the root gives a transitive closure of **303 of 303**: **zero** unimported `.lean` files and no import of a missing file. The new import is `NormalityChecker.lean:189`.

**Audit.lean change.** The catch-all sweep changed at `Audit.lean:1723-1729`: the `let some idx … | continue` guard was replaced by an `Option` origin, and theorems are now included when the name has prefix `NormalityChecker.ArithmeticBalance` or the origin is a `NormalityChecker` module. The extra case exists because the 14 equations generated by `#print axioms X.eq_1` live in the audit file itself and have no module index. The Phase 43 count is unchanged (3,725 = the baseline) and the delta is exactly 102, so the change has no side effect on earlier families.

**Cleanup.** The `.lake/packages` symlink was removed link-only first, then `/tmp/phase44-r7-lean-audit` and my four `/tmp/phase44-r7-*.log` files were deleted. `ls` returns ENOENT for both, the packages target is intact, and `~/phase38-full-gate` is unchanged (`f16eb79`, `git status --short` empty, no file under its `.lake/build` newer than the review start).

## 2. Independent recomputation and non-vacuity probes

**Python.** A stdlib-only script (`fractions`, `itertools`, `random`; run with `python3 -I`; it imports no repository code) ran **87 checks, 0 failures**, including 7 negative controls. It recomputes, with exact integers and rationals, every finite certificate in the module and random instances of the generic identities. Key results:

- Seven-ray diagonal: `Σ (−1)^m/m = 0` over `{15,20,21,28,30,35,42}`; signed numerators over 420 are `−28, 21, −20, 15, 14, −12, 10`; the 3-free seeds are `{5,7,10,14,20,28,35}`; all indices lie in `[15,45)`. Pole clearing: the cleared numerator has 3-adic valuation exactly `k+2` for `k = 0..8` (so `3^(k+1)` divides it with room to spare). Control: dropping the `m = 42` term breaks `3 ∣ N` at `k = 0`.
- Completed dyadic packet (`[5,7,14,71,87,98,142,147,174,284,355,514,686,2048,2056,2058,2059]`): exactly four atoms have input depth `n + v₂(n) = 2059` (`2048, 2056, 2058, 2059`), all depths are at most 2059, and `Σ 1/(n 2^n)` has reduced denominator **exactly `2^2058`** (odd part 1). Control: without atom 2059 the denominator is not `2^2058`.
- Simultaneous seeds: `A = [2048,2056,2058,2059]`, `B = A + 8192`; both scaled sums have odd denominator and numerator `≡ 2 (mod 4)`; the `ℕ`-subtraction `E − n` never truncates (`E ≥ n` on both lists).
- Cap-two certificate: popcounts of 27, 29, 16 are 4, 4, 1; `43 mod 31 = 12` has popcount 2 (`2·2 = 4 < 5`), `45 mod 31 = 14` has popcount 3 (`6 > 5`). The rows `27 = 0b11011` and `29 = 0b11101` are the raw patterns `(2,1^a,0,1^b)` for `(a,b) = (1,2), (2,1)` read least-significant-column-last, matching the Track D note.
- Multiplier 13: `13·63 = 819`, `13·126 = 1638`; 12-bit words `000000111111, 000001111110 → 001100110011, 011001100110`; all 8 `(t,a,c)` triples of the cyclic pair table check (`5` or `1` before, `3` after).
- Logarithm orbit (exact `R_n`, `ln 2` to 1,400 bits, `n ≤ 1100`): tail bounds `0 ≤ t_n ≤ 1/(n+1)`; `wrap_n = 1 ⇔ u_n < t_n`; `q_n = d_n + 2w_n − w_{n+1}`; `q_n ∈ {0,1,2}` for `n ≥ 1` (and `q_0 = 1`); wrap forces digit 0; all runs of 1s resolve as in `log_carry_run_recovery` (543 nontrivial runs, longest 8). Positive wrap times in `1..1100` are `4, 15, 93, 94, 95` (so exactly the note's **five positive wraps among 1..512**), episode starts are `4, 15, 93`, and there are **262 ones in the first 512 digits**, matching the Track A finite-certificate milestone. Separation and the episode and total bounds hold for `M ∈ 1..255` and `M < 80`.
- Generic identities (random exact instances, 2,000 to 5 million cases each): Walsh duality, inversion and reconstruction (`m ≤ 4`), `centerTable` zero margins and the contrast identity, the zero-margin dimension `(b+1)^m b^2` by exact Gaussian elimination for `b ≤ 3`, `m ≤ 2` (dimensions 0, 1, 2, 4, 4, 12, 36, 9, 36, 144, …), NAF region and charging (39,943 events), Lambert chain identities on divisibility chains, `polynomial_phase_relation` (1,202 constant instances), Gould height divisibility (`j < 3000`), odd-period bias, protected-prime reflection (4.98 million orbit pairs, odd-order generators only), the grid-word step (12,409 admissible instances), and the local-model bounds.

**Lean witnesses.** A throwaway `R7Probe.lean` (outside the repository, compiled on Hail against the build; exit 0) instantiates the hypotheses of eight theorems with concrete data, and proves a positive-wrap witness, so non-vacuity holds in the kernel and not only on paper: `cyclotomic_period_balance` (`q=3, h=1, a=1`), `protected_prime_excludes_reflection` (`p=7, g=2`, order 3), `large_prime_seed_obstruction` (`K=1, q=2, S={1}`), `protected_grid_word_step` (`q=3, u=1, v=0, x=1/3, y=0, B=4`), `taylor_transition_cylinder` (`x=y=1/2, ε=1/8`), `complement_involution_pairing` (`Fin 2`, swap), `naf_orbit_set` (`u=1/5`), `pair_complement_simply_normal` (`x = 1/3`, with `shift 2 (1/3) n ∈ {1/3, 2/3}` proved by induction). It also proves `logWrap 4 = 1`, a genuine positive wrap, from `Real.log_two_gt_d9`, `Real.log_two_lt_d9` and `log_wrap_iff`; this is the satisfiability witness for the hypothesis `logWrap n = 1` of `log_wrap_forces_zero` (the digit `d_4 = 0` is checked in Python).

**Reproduction (core finite certificates).**

```python
from fractions import Fraction as F
v2 = lambda n: (n & -n).bit_length() - 1
E7 = [15, 20, 21, 28, 30, 35, 42]
assert sum(F((-1)**m, m) for m in E7) == 0
for k in range(9):
    N = sum((420 // m) * 2**(3**k * (42 - m)) for m in E7)
    assert N % 3**(k + 1) == 0
P = [5,7,14,71,87,98,142,147,174,284,355,514,686,2048,2056,2058,2059]
assert sum(1 for n in P if n + v2(n) == 2059) == 4
assert sum(F(1, n * 2**n) for n in P).denominator == 2**2058
pc = lambda w: bin(w).count("1")
assert 2 * pc((27 + 16) % 31) < 5 < 2 * pc((29 + 16) % 31)
```

## 3. `W2-Lean-ArithmeticBalance-Sol`: theorem-by-theorem audit of all 77

**Method.** Each statement and proof was read against its Wave I source. Source key: **A** `w1-arithmetic-balance-sol`, **B** `w1-balance-families-sonnet` (SB-xx), **C** `w1-order-extension-sol`, **D** `w1-classical-intrinsic-sol`, **E** `w1-partitions-lambert-sol`, **F** `w1-finite-family-sol`, **G** `w1-general-discovery-sol`. Witness key: **0** unconditional (no hypotheses), **L** Lean-compiled instance (section 2), **P** Python instance or exhaustive check (section 2), **hand** a satisfying instance checked by hand. `✓` means true, faithful, non-vacuous, no projection-only equality and no junk-value exposure. Every theorem below is a **Kernel-verified** statement. What it supports in the notes is given in the last column; none of these rows upgrades a note's infinite claim beyond `Lean-supported paper proof`. The lines are in `ArithmeticBalance.lean`. Axioms: **S** standard three, **PQ** `{propext, Quot.sound}`, **∅** none.

| # | Line | Theorem | Witness | Ax | Assessment |
|---|---|---|---|---|---|
| 1 | 24 | `greedy_digit_step` | 0 | S | ✓ `d = b·u − u'`. A §1, B SB-01 core. True for every `b` (generalizes `b ≥ 2`). |
| 2 | 33 | `radix_digit_sum` | 0 | S | ✓ Scalar identity for all `a, L`. A §1, B SB-01. |
| 3 | 75 | `binary_one_freq_balance` | 0 | S | ✓ `N = 0` gives `0 = 0` on both sides, consistently. A §1. |
| 4 | 123 | `binary_simply_normal_iff_mean` | 0 | S | ✓ State mean `→ 1/2` iff simply normal in base 2. The liminf/limsup version in A §1 is not formalized. |
| 5 | 148 | `log_prefix_sum` | 0 | S | ✓ `R_n` closed form. `n−1−i` is `ℕ` subtraction but `i < n` on the range, so exact. |
| 6 | 164 | `log_tail_step` | 0 | S | ✓ `t_{n+1} = 2t_n − 1/(n+1)`. Bookkeeping (m2). |
| 7 | 178 | `log_wrap_identity` | P (n ≤ 1100) | S | ✓ `u_n = {R_n} + t_n − c_n⁺`. Positive half of the A §2.1 floor decomposition. |
| 8 | 197 | `log_wrap_iff` | L (`n = 4`), P | S | ✓ `c_n⁺ = 1 ⇔ u_n < t_n`. |
| 9 | 215 | `log_wrap_forces_zero` | L+P (`n = 4`) | S | ✓ `0 < n` is needed (`t_n ≤ 1/(n+1) ≤ 1/2`). A §2.2. |
| 10 | 228 | `log_rational_carry` | P | S | ✓ `q_n = d + 2c_n − c_{n+1}` in `ℤ`. A §2.2. |
| 11 | 247 | `log_carry_symbols` | P | S | ✓ `ℤ`-division `q/2` is applied only to `q ∈ {0,2}`, which the proof forces. That `q_n ∈ {0,1,2}` is not a stated theorem (M3). |
| 12 | 266 | `log_carry_run_recovery` | P (543 runs) | S | ✓ Recovers the wrap flag from the first non-1 symbol. The digit statement "a run ending in 0 gives a binary 1" is not stated (M3). |
| 13 | 286 | `collective_carry_state` | 0 | S | ✓ Exact collective carry, any `Fintype`; empty index consistent. F §2. |
| 14 | 297 | `two_component_carry` | 0 | S | ✓ Instance of 13 (m2). |
| 15 | 302 | `collective_binary_digit_balance` | 0 | S | ✓ Hand-checked: difference is `−ΣC_n − C_0 + C_N`. |
| 16 | 324 | `reflected_carry_defect` | 0 | S | ✓ Uses `fract(−u) = 1 − fract u − 1[fract u = 0]`; both sides agree. |
| 17 | 332 | `pair_complement_block` | 0 | ∅ | ⚠ **M1**: `ℕ` arithmetic on `1 + e`; docstring claims binary carries of a real block. |
| 18 | 340 | `pair_complement_prefix` | 0 | S | ⚠ **M1**: `pairBit` pairs sum to 1 by definition; unused downstream. |
| 19 | 352 | `pair_complement_simply_normal` | L (`x = 1/3`) | S | ✓ The real principle: aligned complementary pairs force simple normality, including prefixes ending mid-pair. |
| 20 | 393 | `prime_ray_unique` | hand (`p=2, n=12` gives `(3,2)`) | S | ✓ `∃!` seed and exponent, `0 < n`; the seed `0` is excluded by `¬p ∣ q.1`. F §1. |
| 21 | 406 | `binary_three_free_rays` | 0 | S | ✓ Instance `p = 3` (m2). |
| 22 | 410 | `ternary_odd_five_free_rays` | hand (`n=15` gives `(3,1)`) | S | ✓ Oddness of the seed follows from `Odd n`. |
| 23 | 421 | `seven_ray_diagonal` | P | S | ✓ Finite certificate, kernel-checked. Matches F §4 (`−28, 21, −20, 15, 14, −12, 10` over 420). |
| 24 | 428 | `large_prime_seed_obstruction` | L (`K=1,q=2`), P (all `S ⊆ [1,7]`) | S | ✓ `K!/i` is exact for `0 < i ≤ K`. Both `hq` and `hH` are needed. F §4. |
| 25 | 473 | `seven_ray_pole_clearing` | P (`k ≤ 8`, control) | S | ✓ Divisibility of the cleared numerator by `3^(k+1)`. `420/m` is exact and `42−m` never truncates on `[15,42]`. |
| 26 | 492 | `block_coverage` | 0 | S | ✓ Disjoint blocks, lengths may be 0. |
| 27 | 502 | `local_model_frequency_bounds` | P (3,000) | S | ✓ A §5 transfer inequality, in count form. All subtractions are real (checked with `pp.coercions`). `b` is unconstrained but unused in the proof (m4). |
| 28 | 531 | `local_model_mismatch_budget` | P | S | ✓ Correct under `propext`; the `Prop`-equality form is unnatural (m4). |
| 29 | 552 | `sliding_marginal_identity` | P | S | ✓ Telescoping. |
| 30 | 558 | `sliding_marginal_bound` | 0 | S | ✓ `N = 0` gives `0 ≤ 1/0 = 0`, consistent. |
| 31 | 566 | `sliding_marginal_tendsto_zero` | 0 | S | ✓ Corollary. |
| 32 | 603 | `complete_table_marginals` | P | S | ✓ `b = 0` degenerate and correct. C §1. |
| 33 | 613 | `complete_table_unique` | hand (`P = 0`) | S | ✓ |
| 34 | 652 | `independent_order_extension_dimension` | P (rank `b ≤ 3, m ≤ 2`) | S | ✓ Finite-dimensional, so `finrank` is not a junk 0 (the equivalence `marginCoordinates` lands in a `Fintype` function space). The radix is `b+1` (m3). C §1. |
| 35 | 658 | `endpoint_contrast_stability` | P | S | ✓ Sharp at the corner cell. Radix `b+1` (m3). C §3. |
| 36 | 697 | `walsh_duality` | P (`m ≤ 4`) | S | ✓ C §2/§6 item 5. |
| 37 | 720 | `walsh_inversion` | P | S | ✓ |
| 38 | 737 | `anchored_walsh_count` | 0 | S | ✓ Bare `Fintype.card_fun` (m2). |
| 39 | 740 | `anchored_walsh_reconstruction` | P | S | ✓ Hand-checked at `a = c = 0`; exact for all `m`. C §2. |
| 40 | 756 | `binary_transition_correlation` | P | S | ✓ |
| 41 | 762 | `binary_correlation_zero_iff` | P | S | ✓ |
| 42 | 774 | `digit_contrast_zero_mean` | P | S | ✓ Radix `b+1`. |
| 43 | 779 | `zero_mean_contrast_reconstruction` | P | S | ✓ |
| 44 | 793 | `contrast_eliminates_marginals` | P | S | ✓ C §3. |
| 45 | 818 | `complement_involution_pairing` | L (`Fin 2`) | S | ✓ Holds for any permutation, not only involutions (stronger than the name). |
| 46 | 827 | `complemented_digit_counts` | P + control; `hx` for `x = 1/3` follows from the compiled `shift_third` | S | ✓ Dyadic control (`x = 1/2`) fails, so `hx` is needed. B §5, A §4. |
| 47 | 849 | `complement_bias_direction_barrier` | 0 | S | ✓ Abstract three-line barrier on an arbitrary `F`; no digit frequency is instantiated (m2). |
| 48 | 857 | `two_sided_digit_mass` | P | S | ✓ A §4 packet-budget inequality. |
| 49 | 872 | `binary_simply_normal_of_two_mass_budgets` | hand (`x = 1/3`, `U N = N/2`, `V N = (N+1)/2`, since `2/3 = 0.1010…` has `⌈N/2⌉` ones) | S | ✓ Pointwise in `N`; the subsequence form `N_j` of A §4 is not formalized. |
| 50 | 894 | `odd_period_bias` | P + control (`T` even) | S | ✓ Sharp at `ones = (T ± 1)/2`. B §6. |
| 51 | 916 | `cyclotomic_half_turn` | L | PQ | ⚠ **M2**: residue-level; no link to `wordAt`. |
| 52 | 931 | `cyclotomic_period_balance` | L, P (4,164 pairs) | S | ⚠ **M2**, as 51. |
| 53 | 951 | `four_tied_atoms_depth_drop` | P + control | S | ✓ Finite certificate, kernel-checked. E §E4. |
| 54 | 966 | `simultaneous_four_atom_seed_drop` | P | S | ✓ Finite certificate. Docstring wording ("odd denominators … recorded separately") matches. |
| 55 | 987 | `cap_two_popcounts_insufficient` | P | S | ✓ as an `n = 5` instance only (m1). E §E5–E6. |
| 56 | 997 | `variable_overlap_record_bound` | P (2,000) | S | ⚠ **M4**: conjunct 2 restates `hactive`; `hactive` plays no role in conjunct 1. |
| 57 | 1031 | `naf_orbit_set` | L (`u = 1/5`), P | S | ✓ Region `[1/6,1/3) ∪ [2/3,5/6)` hand-checked on all six sixths. B §7. |
| 58 | 1051 | `naf_nonadjacent` | P | S | ✓ |
| 59 | 1069 | `naf_digit_charges` | P (39,943 events) | S | ✓ Next two digits are `01` or `10`. |
| 60 | 1097 | `naf_charging_bound` | P | S | ✓ Injectivity checked by hand (events are never adjacent). Matches B §11 "`nafEvents N ≤ ones (N+2)`", for both digit values. |
| 61 | 1138 | `polynomial_phase_relation` | P | S | ✓ Both directions; value is the remaining moment. F §3. |
| 62 | 1168 | `relation_geometric_factor` | P | S | ✓ `a = 0` consistent (`b ∣ 0`). |
| 63 | 1183 | `relation_fourier_divisibility` | hand (`K = ℂ, z = −1, b = 2`) | S | ✓ Algebraic factor lemma only; no Fourier transform is formalized (m3). |
| 64 | 1201 | `lambert_chain_reflection` | P | S | ✓ `i = 0` contributes `k`, plus the leading 1. E §F. |
| 65 | 1269 | `lambert_chain_cleared_prefix` | P + control | S | ✓ `hdvd` is needed (control without it fails). |
| 66 | 1286 | `lambert_chain_prefix_from_tail` | P | S | ✓ `hpos` is derived from `StrictMono` and `h0`, so no `b^0 − 1 = 0` exposure. |
| 67 | 1305 | `gould_height_divisibility` | P (`j < 3000`) | S | ✓ `hj : j ≠ 0` makes the height nonzero; no `multiplicity` junk. G §4.3. |
| 68 | 1319 | `gould_discrepancy_cell` | P | S | ✓ The four values reproduce G §4.3 (`−1, −1/4, −5/4, −1/2` in units of `1/3^e`, cell width `−3/2`). Pure linear arithmetic on formulas; no link to the Gould law (m2). |
| 69 | 1333 | `multiplier_thirteen_block` | P | ∅ | ✓ Finite certificate. C §5 Q20. |
| 70 | 1338 | `multiplier_thirteen_pairs` | P (8 triples) | S | ✓ Finite certificate. |
| 71 | 1349 | `odd_taylor_residue_update` | P | PQ | ✓ No oddness hypothesis is used (stronger than the name). D §D2. |
| 72 | 1360 | `taylor_transition_cylinder` | L | S | ✓ `⌊4x⌋ ∈ {1,2}`. D §D2. |
| 73 | 1372 | `protected_prime_excludes_reflection` | L (`p=7,g=2`), P + control | S | ✓ The step "`p ≡ 7 (mod 8)` ⇒ `orderOf 2` odd" of D §D1 is not formalized (m6). |
| 74 | 1386 | `protected_grid_word_step` | L, P (12,409) | S | ✓ Floors are taken in `ℚ`, with no tie to `wordAt` (m6). D §D1/D2. |
| 75 | 1459 | `positive_wrap_starts_separated` | P (starts 4, 15, 93) | S | ✓ `n + H < m` is strictly stronger than the disjointness the note uses. |
| 76 | 1472 | `positive_wrap_episode_bound` | P | S | ✓ `H · #starts ≤ N + H`. A §2.2 (positive side only). |
| 77 | 1505 | `positive_wrap_total_bound` | P | S | ✓ `H · #starts ≤ H·M + N + H` for `2^H ≤ M+2`. The asymptotic `(1+o(1)) N / log₂ N` is not formalized (M3). |

**Junk-value and truncation sweep.** The module has no `padicValInt`, `multiplicity` or `Nat.factorization` in a position where the argument can be 0 (`inputDepth` is applied only to the packet entries, and `gould_height_divisibility` carries `j ≠ 0`). The `ℕ` subtractions in statements are `n−1−i` (guarded by `i < n`), `42−m` (`m ≤ 42` on `sevenRayIndices`), `E−n` in `simultaneous_four_atom_seed_drop` (checked `E ≥ n` on both lists), `2^n−1` in `periodicPopcount` (used only at `n = 5`) and `1 − (e _).val` (value at most 1). Integer divisions are exact where used (`K!/i`, `420/m`, `(1+e)/2`, and `q/2` with `q ∈ {0,2}`). Real divisions by `N`, `T`, `b+1` are guarded by hypotheses or by `Fin (b+1)`.

## 4. Findings

### Critical

None.

### Moderate

**M1 — `pair_complement_block` and `pair_complement_prefix` are model-only (`ArithmeticBalance.lean:330-348`).** `pair_complement_block` (332-335) states `ℕ` arithmetic on `1 + e` (carry count `(1+e)/2 = e`, remainder `(1+e)%2`), yet its docstring (330-331) says that adding the block of `1/3` creates exactly `e` binary carries. `pairBit` (337-338) is defined so that `pairBit e (2k) + pairBit e (2k+1) = 1`, so `pair_complement_prefix` (340-348) is an induction over a by-definition-complementary sequence. Neither is used by another declaration or by any script, and neither mentions `wordAt`, `shift` or a real number. The link "base-4 digits in `{1,2}` produce complementary binary pairs" holds (checked in Python on 200 random digit strings) but is not formalized. The real Lean content is `pair_complement_simply_normal` (352-386). **Consequence:** Wave IV must not cite these two as formalizing the Track A factorial or square example (A §4), whose frequency claim remains a `Paper proof`. **Drop-in fix (docstring, no proof change):** replace lines 330-331 by

```lean
/-- Finite arithmetic on the block value `1 + e`; it attaches no real number. The identification of
this block with base-four digits `1, 2` of `1/3 + ∑_{m ∈ F} 4^{-m}` is a paper step (Track A §4). -/
```

and add before `pairBit`: `/-- Combinatorial model: complementary aligned pairs by definition. No real expansion is asserted. -/`. Recommended upgrade (not blocking): a bridge `∃ x : ℝ, ∀ n, wordAt 2 1 x n = pairBit e n` (take `x = ∑' n, pairBit e n / 2^(n+1)`; each aligned pair has a 0, so no trailing run of 1s), which with `pair_complement_simply_normal` makes the pair principle unconditional for every `e`. This bridge was not compiled by the reviewer.

**M2 — the cyclotomic certificate is not tied to the orbit digits (`ArithmeticBalance.lean:914-940`).** `residueBit r` (914) is a predicate on `ZMod q`; `cyclotomic_half_turn` (916-929) and `cyclotomic_period_balance` (931-940) prove pairing and balance of these residue bits. The Track A §3 claim is about the binary digits of `a/q`, and Lean contains no statement that `wordAt 2 1 (a.val/q) j = residueBit (2^j * a)`. That identity is true (checked in Python for `q ∈ {3,9,11,13,27,65,257}`, all `a`, `j < 60`). **Consequence:** the modular certificate is `Lean-supported paper proof` at the residue level only. **Drop-in fix (statements for the author to prove; the reviewer did not compile them):**

```lean
theorem residue_shift {q : ℕ} [NeZero q] (a : ZMod q) (j : ℕ) :
    shift 2 ((a.val : ℝ) / q) j = (((2 : ZMod q)^j * a).val : ℝ) / q
theorem residue_digit {q : ℕ} [NeZero q] (a : ZMod q) (j : ℕ) :
    SimpleNormalityKernel.wordAt 2 1 ((a.val : ℝ) / q) j = residueBit ((2 : ZMod q)^j * a)
```

The first follows by induction with `shift_succ_eq_fract_mul` and `ZMod.val` of a product; the second from `Nat.floor_eq_iff` and `q ≤ 2·r.val ⇔ 1/2 ≤ r/q`.

**M3 — scope of what the module supports against the Track A note (labels for Wave IV).** The module formalizes the exact identities and finite inequalities of Wave I. It does not formalize the headline infinite theorems of `w1-arithmetic-balance-sol.md`, namely:
- the **negative-tail half** of the two-tail theorem (`S_n`, `v_n`, `c_n⁻`, `z_n`, A §2.1) and the combined episode bound `E⁺ + 2E⁻` (A §2.2); only the positive side exists (`ArithmeticBalance.lean:215-276, 1428-1523`);
- the **asymptotic** `(1+o(1)) N / log₂ N` start count: only the finite `H · #starts ≤ H·M + N + H` (1505-1523);
- the classification headline "a run of 1s ending in 0 contributes a binary 1 at digit `n+1`, ending in 2 a binary 0" (the module recovers only the wrap flag, `log_carry_run_recovery`, 266-276) and the standalone `q_n ∈ {0,1,2}`;
- the pairing bounds and the `11/63` reflection example (A §1), the Bertrand-based exclusion of finite-offset reflection and the Padé approximant (A §3), the packet theorem, Taylor packet obstruction and the factorial and square examples (A §4), and the circle-error certificate, sharpness and barrier (A §5).

The note itself (`w1-arithmetic-balance-sol.md:7`) still says that it "supplies no new Kernel-verified or Lean-supported paper proof results", and that sentence is now stale in the other direction. **Recommended Wave IV labels:** the Track A theorems whose key step is one of the 77 (scalar identity, positive wrap decomposition and separation, collective carry, complement counts and two-budget criterion, local transfer inequality) become `Lean-supported paper proof`; the finite certificates in section 3 (rows 23, 25, 53, 54, 55, 69, 70) become `Finite certificate` with a `Kernel-verified` statement; the infinite claims in the bullet list stay `Paper proof`; no benchmark status changes (the standing rule). `Kernel-verified` is correct for the individual Lean statements and for nothing broader.

**M4 — `variable_overlap_record_bound` has a hypothesis-restating conjunct (`ArithmeticBalance.lean:995-1015`).** Conjunct 2 (`card {j ∈ Ico i (i+L+1) | start j ≤ N ∧ N < stop j} = L+1`, 1008-1015) is `filter_eq_self` applied to `hactive`, so it restates the hypothesis (the Phase 43 `L-M2` pattern, though only on one conjunct). In conjunct 1 (`start (i+L) ≤ R^L * start i`, 1003-1007), `hactive` is only threaded through the induction and never used; conjunct 1 follows from `hstep` alone. The docstring (995-996) states the contrapositive ("spanning a larger factor than `R^L` … needs more than `L` groups"), which is not what the theorem says. **Drop-in fix:** keep conjunct 1 as its own theorem without `hactive`, delete conjunct 2, and add the stated corollary

```lean
theorem variable_overlap_group_count (start : ℕ → ℕ) (i L L' R : ℕ) (hR : 1 ≤ R)
    (hstep : ∀ j < L', start (i+j+1) ≤ R * start (i+j))
    (hspan : R^L * start i < start (i+L')) : L < L'
```

(by contradiction: `L' ≤ L` gives `start (i+L') ≤ R^L' * start i ≤ R^L * start i` using conjunct 1 at `L'` and `pow_le_pow_right₀ hR`). The corollary is a reviewer sketch and was not compiled.

### Minor

- **m1 — `cap_two_popcounts_insufficient` is a single instance (`ArithmeticBalance.lean:985-993`).** It certifies `n = 5`, `(a,b) ∈ {(1,2),(2,1)}`. The note's statement "for all `a, b ≥ 1`, independently of `a, b`" (E §E5–E6) is not formalized. Conjuncts `16 ≤ 27 ∧ 27 % 2 = 1` (990-991) are closed decorations. Rename docstring to "`n = 5` instance of the cap-two limitation".
- **m2 — bookkeeping lemmas inflate the count of 77** (Phase 43 `L-m4` analog): `anchored_walsh_count` (737, `Fintype.card_fun`), `two_component_carry` (297, instance of `collective_carry_state`), `binary_three_free_rays` (406, instance of `prime_ray_unique`), `log_tail_step` (164, `ring`), `binary_correlation_zero_iff` (762), `sliding_marginal_tendsto_zero` (566, corollary), `complement_bias_direction_barrier` (849, abstract and uninstantiated) and `gould_discrepancy_cell` (1319, `linarith` on formulas). Quote "77 authored public theorems" with this caveat in the portal text.
- **m3 — notation hazards.** In `independent_order_extension_dimension` (652), `endpoint_contrast_stability` (658), `digit_contrast_zero_mean` (774) and `centerTable` (578) the radix is `b+1` (`Fin (b+1)`), while the notes use radix `b`; the dimension `(b+1)^m b^2` is the note's `b^{k-2}(b-1)^2` with shifted names. Add "radix `b+1`" to the docstrings. `relation_fourier_divisibility` (1183) is the algebraic factor lemma only. `odd_taylor_residue_update` (1349) uses no oddness and `complement_involution_pairing` (818) holds for any permutation; both are stronger than their names, which is harmless.
- **m4 — statement shape of the local-model lemmas.** `local_model_mismatch_budget` (531-545) counts positions where `actual n ≠ model n` as an equality of `Prop`s; correct only through `propext` (which is in the audited set). State it as `¬ (actual n ↔ model n)`. `local_model_frequency_bounds` (502) leaves `b` unconstrained (`/0` is harmless since the proof never uses `b`); note this in the docstring.
- **m5 — instance arguments.** `[DecidablePred positiveWrapStart]` (1473, 1506), the two `DecidablePred` arguments of `naf_charging_bound` (1098-1099) and the one in `local_model_mismatch_budget` (533) force every caller to supply instances. Prefer `open Classical in` or a statement with `Classical.propDecidable`.
- **m6 — links left in prose.** `protected_prime_excludes_reflection` (1372) takes `Odd (orderOf g)`; the step "`p ≡ 7 (mod 8)` ⇒ `orderOf 2` is odd" of D §D1 is not in Lean. `protected_grid_word_step` (1386) and `taylor_transition_cylinder` (1360) work with floors in `ℚ` or `ℝ`, not `wordAt`. Both are honest abstractions; cite them as such.
- **m7 — private lemma worth exporting.** `three_power_double_neg` (455-469, `3^(k+1) ∣ 2^(3^k) + 1`) is exactly Track A §3's `Q = 3^k`, `h = 3^(k−1)` congruence and the natural hypothesis family for `cyclotomic_*` (`(2 : ZMod (3^(k+1)))^(3^k) = -1`). Exporting it gives a Lean-checked infinite witness family for rows 51-52.
- **m8 — extremal-limit form of row 4.** The extremal-limit form of the base-2 mean criterion (A §1: "including both extremal limits") is not stated; only the `Tendsto` iff is. State both limits if the note's wording is retained.

### Integration gate items (not charged to the Lean author)

- **I1 — stale repository theorem index** (the analog of Phase 43 `L-M1`). `README.md:266` and `docs/theorems.md:5` still say **2974**; `docs/data/declarations.json` has 0 `ArithmeticBalance` entries. With 77 new public theorems the target is 2974 + 77 = **3051**. `scripts/verify.sh` runs `NORMALITY_UPDATE_THEOREM_INDEX=0 lake env lean scripts/readme_theorems.lean`, which exits 1 on this branch (reproduced above). Fix at Wave IV: `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` after `lake build`, then `python3 scripts/portal.py build` and `python3 scripts/portal.py check`.
- **I2 — ledger counters.** `notes/phase44/research-ledger.md:23-24` lists 2,974 indexed theorems and 3,725 / 191 audited declarations; after integration these are 3,051 and 3,827 / 191 (the audited count was observed above).
- **I3 — registry and labels.** No `docs/registry/*.toml` entry yet refers to `ArithmeticBalance`. Register the families with the labels recommended in M3; do not change any benchmark status on the basis of this module.

## 5. Summary table

| Item | Result |
|---|---|
| Hail build, 0 errors, 0 warnings | ✓ (`8874` jobs, 11.5 s) |
| `Audit.lean`, standard axioms only | ✓ (`3827` public, `191` private ArithmeticOptimization; `sorryAx` 0, `ofReduceBool` 0, `trustCompiler` 0) |
| `leanchecker NormalityChecker.ArithmeticBalance` | ✓ exit 0 |
| Declarations in module | 77 authored public theorems, 25 defs with 25 `.eq_1` audited, 21 private theorems, 305 constants in total |
| Stray `.lean` files | 0 (303 of 303 reachable) |
| Python recomputation | 87 checks, 0 failures, 7 negative controls |
| Lean non-vacuity witnesses | 8 theorems instantiated in the kernel, plus the positive-wrap witness `logWrap 4 = 1` |
| Findings | 0 Critical, 4 Moderate (M1-M4), 8 Minor (m1-m8), 3 integration items (I1-I3) |
| Verdict | **Sound with repairs** |

Cross-provider AI review is not independent human peer review.
