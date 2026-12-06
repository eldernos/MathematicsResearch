# R3-Lean-Opus: Adversarial audit of `ComplementaryRadixBounds.lean`

**Auditor.** Claude Opus 5.5 (high). This is a cross-provider review of the module Sol 6.2 xhigh wrote (lane `W3-Lean-Sol`). The audit was read-only: no repository file was edited, no git write command was run, and nothing on Hail was modified.

**Target.** `NormalityChecker/ComplementaryRadixBounds.lean`, 2,879 lines, SHA-256 `d998f919a25cec8d69dc93f38a6a8582f9ca76c7281e395ea03a17de5bb83646`.

**Paper sources compared.** `notes/phase53/w1-e-limit-transitions-astra.md` (W1-E) and `notes/phase53/w1-w-wildcard-neon.md` (W1-W).

**Evidence discipline.** This is an AI cross-provider review. It is **not** independent human peer review. The kernel checks below establish that the Lean statements are proved. Whether those statements mean what the papers claim was judged by reading definitions and statements, which is the part of this review a human referee should re-check.

## Verdict: **Accept with minor fixes**

All 24 public theorems and both public definitions are kernel-checked. Each one depends only on `propext`, `Classical.choice` and `Quot.sound`. I found no off-by-one error, vacuous hypothesis, junk-value artefact or sign or normalization mismatch against the paper statements the theorems claim to formalize. There are no Critical or Major findings. Two Minor findings need action before the Phase 53 receipt: the module is not registered in the root import or in `Audit.lean`, and several paper claims are **not** formalized, so they must not be labelled as Lean results. There are also five Nits.

## 1. Kernel and hygiene verification

| Check | Where | Result |
|---|---|---|
| SHA-256 of the source | local (Windows) | `d998f919…bb83646`, matches |
| SHA-256 of the source | Hail, `~/phase38-full-gate` | `d998f919…bb83646`, matches |
| Forbidden tokens (`sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `csimp`, `partial`, `Lean.ofReduceBool`, `Lean.trustCompiler`, `debug.skipKernelTC`, `set_option`) | local `grep -nwE` | **0 hits**. The 116 `decide` occurrences are kernel-reduced `decide` calls, not `native_decide`. |
| Olean up to date with this source | Hail, `lake build NormalityChecker.ComplementaryRadixBounds --no-build` | `All targets up-to-date (7629 jobs)`, exit 0. Source mtime 14:46:58 precedes the olean at 14:47. The module replays no warnings or errors; the only replayed `ring_nf` infos come from the upstream `ClassicalDigitObstructions.lean`. |
| Independent kernel replay | Hail, `lake env leanchecker NormalityChecker.ComplementaryRadixBounds` | exit 0, no output, 10.5 s wall |
| `#print axioms`, all 26 public declarations | Hail, `lake env lean --stdin` (no file written) | Every declaration reports `[propext, Classical.choice, Quot.sound]` |
| Hail working tree after the audit | `git status --short` | unchanged: the module is still the only untracked file; HEAD is `e885d655` |

Toolchain: Lean 4.36.0 (commit `611c117b`), Mathlib `v4.36.0`.

## 2. Definitions inspected (as printed by the kernel on Hail)

- `shift b x n = Int.fract (b^n * x)`.
- `wordAt b L x n = ⌊b^L * shift b x n⌋₊`. With `L = 1` this is the fractional digit at **one-based position `n + 1`**, in the greedy (terminating) convention. With `L = 3` it is the three-digit word read at positions `n+1 … n+3`; the module ties words to digits through `LambertDisjunctivity.wordAt_prefix` and `wordAt_suffix`.
- `wordCount b L x v N = #{n < N : ⌊b^L * shift b x n⌋₊ = v}`, which is `#{n < N : wordAt b L x n = v}` by definition. It counts **N starts**, i.e. overlapping occurrences.
- `distInt y = min (fract y) (1 - fract y)`. This is the true distance to the nearest integer (see `near_iff_distInt_le` upstream), not a one-sided proxy.
- `frequency u a c N = #{i < N : a ≤ u i < c} / N`. `radixDiscrepancy b x N` is the `sSup` of `|frequency (shift b x) a c N − (c − a)|` over all `0 ≤ a < c ≤ 1`, i.e. the canonical extreme discrepancy from `BinaryDiscrepancy.lean`. The set is nonempty and bounded by 1, so the `sSup` is genuine.
- `padeDenominator` gives 1, 1, 7, 71, 1001, … via `D(k+2) = (4(k+1)+2)·D(k+1) + D(k)`. Together with `padeNumerator` (1, 3, 19, 193, …) these are W1-E's `(E_k, D_k)`, so W1-E's `X_{k+1} = (4k+2)X_k + X_{k−1}` matches.
- **`completedRuns b d x N`** is `#{n ∈ range N : wordAt b 1 x n = d ∧ wordAt b 1 x (n+1) ≠ d}`. Shifting the zero-based `n` to one-based `n+1`, this is exactly W1-W Thm 4(1)'s `R_d(N; x) = #{1 ≤ n ≤ N : d_n = d, d_{n+1} ≠ d}`. ✔
- **`binaryA1 x N`** is `(Σ_{n<N} (if digit = 0 then 1 else −1)) / N`, which equals `(C_0(N) − C_1(N))/N`, i.e. `N^{−1} Σ (−1)^{d_n}`. This is exactly W1-W §3's `A_1(N; y)`: same sign, normalized by `N`. At `N = 0` Lean's division gives 0, and the theorem assumes `0 < N`. ✔

## 3. Theorem-by-theorem semantic audit

Indexing: "0-based `j`" means one-based digit `j+1`. Paper `F_{a,b}(k) = aD_k + bD_{k−1}`. Lean uses both `(D k, D (k−1))` and `(D (j+1), D j)` (so `k = j+1`); see Nit N3.

| # | Declaration | Paper source | Faithfulness and non-vacuity |
|---|---|---|---|
| 1 | `run_top_le_shifted_zero` | W1-W Thm 4(1), first inequality | `completedRuns b (b−1) x N ≤ wordCount b 1 (x + 1/(b−1)) 0 (N+1)`, i.e. `R_{b−1}(N;x) ≤ C_0(N+1; x+1/(b−1))`. Zero-based `range (N+1)` is one-based `1…N+1`. The `N+1` is required because a run ending at digit `N` can charge digit `N+1` (Case B). ✔ For `b = 2` the translate is by 1, so the statement is true but easy; it has content for `b ≥ 3`. |
| 2 | `run_zero_le_shifted_top` | W1-W Thm 4(1), second inequality | `R_0(N;x) ≤ C_{b−1}(N+1; x − 1/(b−1))`. ✔ |
| 3 | `binary_order3_exclusion_fifth` | W1-W Thm 3(3), order-3 exclusion | LHS is `wordCount 2 3 y 0 N + wordCount 2 3 y 7 N` with `y = x + k/5`: overlapping `000` (word 0) and `111` (word 7) over **N starts**. RHS is `4·min(C_0(N+3; x), C_1(N+3; x))`. A start `n < N` charges source digits `n…n+3 < N+3`, so `N+3` is correct and tight. `0 < k < 5` is exactly `k ∈ {1,2,3,4}`. ✔ |
| 4 | `binary_triple_A1_coboundary` | W1-W Thm 3(1) | `|A_1(N;x)| + |A_1(N;x+1/3)| + |A_1(N;x+2/3)| ≤ 1 + 2/N` for `0 < N`. This is the paper's inequality verbatim. ✔ |
| 5 | `pade_ratio_distance_two_even` | W1-E §1 (1) | `v_2(D_kD_{t−1} − D_tD_{k−1}) = 2 + v_2(k−t)` for distinct positive even `k, t`. The denominators `D_{k−1}D_{t−1}` are odd, so this equals `v_2(R_k − R_t)`. ✔ The paper also allows zero and negative even indices; Lean takes positive indices only (Nit N4). |
| 6 | `pade_ratio_distance_two_odd` | W1-E §1 (1a) | Exponent `4 + v_2(k−t)` for distinct odd `k ≡ t (mod 4)`. `k % 4 = t % 4` with `t` odd forces `k ≥ 1`, so `k − 1` is not truncated. ✔ |
| 7 | `pade_valuation_two_minus_seven` | W1-E §2 | `v_2(D_k − 7D_{k−1}) = 2 + v_2(k−2)` for even `k > 0`. At `k = 2` both sides are `⊤`, since `D_2 = 7`. ✔ |
| 8 | `pade_valuation_two_seven_minus` | W1-E §2 | `v_2(7D_k − D_{k−1}) = 2 + v_2(k+2)` for even `k > 0`. ✔ |
| 9 | `pade_odd_coordinates_signed_congruence` | W1-E §3 | If `2^{n+1} = aD_{j+1} + bD_j` with `n ≥ 2` and `b` odd, then `(−1)^j ab ≡ −1 (mod 8)`. Paper's `σ = (−1)^{k−1}` with `k = j+1` gives `σ = (−1)^j`. ✔ `_ha` is unused (Nit N1). |
| 10 | `pade_valuation_two_product_three_or_five_lt_three` | W1-E §2 (products 3, 5) | For every `j`, `|ab| ∈ {3,5}` and `b` odd give `v_2 < 3`. This covers both parities and implies the form is nonzero. The paper says valuation "1 or 2"; Lean's `< 3` is equivalent once the form is nonzero. ✔ |
| 11 | `pade_dyadic_odd_product_exclusion` | W1-E §3 | For `j ≥ 3`, `n > 5`, odd `a, b` and `2^{n+1} = aD_{j+1} + bD_j`: `|(−1)^j ab| ≥ 9`, and a positive signed product is `≥ 15`. This is the paper's spectrum `(8ℤ − 1)/2` with `−1/2` and `7/2` excluded. ✔ |
| 12 | `pade_dyadic_odd_product_large_index` | W1-E §2 (size argument) | `j ≥ 14` gives `|ab| ≥ 9` for every exponent. ✔ |
| 13 | `euler_dyadic_floor_nine_halves` | W1-E §3 ("first argument … 9/2") | For every `ε > 0`, eventually `9/2 − ε < 2^n · distInt(2^n e)`. With the genuine `distInt` this is exactly `liminf 2^n‖2^n e‖ ≥ 9/2`. The proof covers both odd and even nearest numerators: `dyadic_reduction` covers every `p`, and the eventual bound is applied to both `⌊x⌋` and `⌊x⌋+1`. ✔ |
| 14 | `euler_dyadic_floor_fifteen_halves_pos` | W1-E §3 (first positive candidate 15/2) | Eventually, **every** integer `p` with `0 < 2^n e − p` satisfies `15/2 − ε < 2^n(2^n e − p)`. This includes the floor (rounding down) and all smaller `p`, for which the claim is trivially stronger. It covers all rounding-down shifts. ✔ It is weaker than W1-E's paper value 79/2; see Minor M2. |
| 15 | `pade_valuation_three_add` | W1-E §5 (4) | `v_3(D_k + D_{k−1}) = v_3(k)` for `k > 0`. ✔ |
| 16 | `pade_valuation_three_sub` | W1-E §5 (4) | `v_3(D_k − D_{k−1}) = v_3(k²−1)`, with `⊤ = ⊤` at `k = 1`. ✔ |
| 17 | `euler_bounded_scaled_exp_gap` | W1-E §6, two-hit step | Hypotheses: two exact solutions `aD_k + bD_{k−1} = 2^{n+1}` and `aD_l + bD_{l−1} = 2^{m+1}` with the **same** odd `(a,b)`, the same class (both even, or both odd with `k ≡ l mod 4`), `n < m`, `n ≥ 8`, and scale selection `D_k ≤ 4·2^n`, `D_l ≤ 4·2^m` (the paper's "`D_k ≤ 4·2^n`"). These match W1-E §6. The conclusion `2^{n−3} ≤ l ∧ 2^{n−3} − 3 ≤ m` is the paper's `l > 2^{n−3}`, `m ≥ l − 3`. It follows from the uniform upper bound `v_2 ≤ 4 + v_2(l−k)` instead of the exact `c ∈ {2,4}`, which is sufficient. The derivation is sound: `a·W = 2^{m+1}D_{k−1} − 2^{n+1}D_{l−1}`, `k ≤ n+3 < 2^{n−3}` for `n ≥ 8`, `l ≤ m+3`. The hypotheses are not trivially inconsistent: `h₁` with `hsize₁` is satisfiable, e.g. `k = 1`, `a = 1`, `b = 2^{n+1} − 1`. I did not exhibit a simultaneous pair, which would amount to an actual double hit. Vacuity would be harmless here, because the lemma is a sparsity implication. ✔ It does **not** formalize the `O_U(1 + log* N)` count (Minor M2). `_hb` is unused (Nit N1). |
| 18 | `euler_smooth23_floor_five_halves` | W1-E §5 (5) | For every `s > 0` and `ε > 0` there is `Q` such that **for all `u, v : ℕ`** with `q = s·2^u·3^v ≥ Q`: `5/2 − ε < q·distInt(qe)`. This is uniform over all exponent pairs, so it is at least as strong as the paper's `liminf ≥ 5/2`. ✔ |
| 19 | `euler_ternary_window_has_transition` | W1-E §5, last paragraph | Eventually there is a 0-based `j` with `n ≤ j`, `j + 1 < 2n` and `wordAt 3 1 e j ≠ wordAt 3 1 e (j+1)`. The two digits sit at one-based positions `j+1 ∈ [n+1, 2n−1]` and `j+2 ∈ [n+2, 2n]`, so both lie inside the window `[n+1, 2n]`. The proof negates this and gets constant one-based digits `n+1…2n` (zero-based `n…2n−1`, `n` digits). That gives `3^n·distInt(3^n e) ≤ 1`, or `2·3^n·distInt(2·3^n e) ≤ 2` for the middle digit, contradicting item 18 with `s = 1, 2`. ✔ |
| 20 | `euler_ternary_transition_count` | W1-E §5 (`⌊log₂N⌋ − O(1)`) | `∃ C, ∀ N, Nat.log 2 N − C ≤ #{j ∈ range (N−1) : d_{j+1} ≠ d_{j+2}}`. The window `range (N−1)` means both compared digits lie among the **first N** ternary digits. The injection uses disjoint windows `[2^i, 2^{i+1})` for `K ≤ i < ⌊log₂N⌋`, each ending at `2^{i+1} ≤ N`. Truncated subtraction makes small `N` trivial, but for large `N` the bound grows like `log₂N`, so it is not vacuous. ✔ |
| 21 | `universal_pair_discrepancy_sharp` | W1-W Thm 1(3), witness | At `x = 1/(b²−1)` and at `x + 1/(b+1) = b/(b²−1)`, `radixDiscrepancy b · (2m) = b/(b+1)` for every `m > 0`. ✔ Only even prefix lengths are covered (Minor M2). |
| 22 | `universal_pair_discrepancy_le_of_three_le` | W1-W Thm 1(2), `b ≥ 3` | `min(D_N(x), D_N(x + 1/(b+1))) ≤ b/(b+1) + 1/N` for `0 < N`. This is canonical `radixDiscrepancy`. The paper's slack is `2/(3N)`, so Lean is slightly weaker. ✔ |
| 23 | `universal_pair_discrepancy_le` | W1-W Thm 1(2), all `b ≥ 2` | Same bound. The `b = 2` case uses upstream `binary_pair_transition_coboundary`. ✔ |
| 24 | `universal_pair_liminf_discrepancy_le` | W1-W Thm 1(3), upper half | `min(liminf D_N(x), liminf D_N(x + 1/(b+1))) ≤ b/(b+1)`. **Junk-value check:** `0 ≤ radixDiscrepancy ≤ 1` (the module proves nonnegativity via `interval_le_radixDiscrepancy`; the upper bound holds because both frequencies and lengths lie in `[0,1]`). So `{a | ∀ᶠ N, a ≤ D_N}` contains 0 and is bounded above by 1, and Mathlib's `liminf` (an `sSup`) is the genuine lower limit. Junk values could only make this `≤` statement easier, and that cannot happen here. The proof also passes `IsBoundedUnder (≥)` explicitly to `eventually_lt_of_lt_liminf`. ✔ |
| D1 | `completedRuns` | W1-W `R_d` | See §2. ✔ |
| D2 | `binaryA1` | W1-W `A_1` | See §2. ✔ |

## 4. Findings

### Critical
None.

### Major
None.

### Minor

**M1. The module is not registered in the default build target or in the audit file.** `NormalityChecker.lean` (the root of `defaultTargets = ["NormalityChecker"]`) does not import `NormalityChecker.ComplementaryRadixBounds`, and `Audit.lean` has no `#print axioms` lines for it. Consequences:
- a plain `lake build` and `scripts/verify.sh` will not rebuild or re-check the module. The olean on Hail exists only because it was built explicitly;
- `scripts/readme_theorems.lean` will not list its declarations in the README directory;
- the release gate could pass without ever checking this file.

*Fix:* add `public import NormalityChecker.ComplementaryRadixBounds` to `NormalityChecker.lean` and the 26 `#print axioms` lines to `Audit.lean`, then rerun the full Hail gate and the README theorem-index refresh. These are files I may not edit in this audit, so I am reporting the fix only.

**M2. Several paper claims are not formalized and must not be labelled `Kernel-verified`.** The module is honest about what it proves. However, the CHECKPOINT row for `W3-Lean-Sol` lists targets that go beyond it, so registry and README entries need care. Not formalized:
- **W1-E**: the global floor `73/2`, the `79/2` bounds (off `8 mod 5544` and on rounding-down shifts), the reciprocity sieve, and the `O_U(1 + log* N)` count. Lean proves `9/2`, `15/2`, and only the two-hit exponential-gap lemma (item 17) that the count iterates.
- **W1-W Thm 3(2)**: the `m = 5` weighted coboundaries `3|A_1(x)| + Σ_k |A_1(x+k/5)| ≤ 3 + 6/N` and `2|A_2(x)| + Σ_k |A_2(x+k/5)| ≤ 2 + 8/N`, and the sharp `1/3` constant. Only the `m = 3` `A_1` coboundary and the `m = 5` order-3 exclusion are formalized. The CHECKPOINT phrase "`m=3` & `m=5` coboundaries/exclusion" overstates this.
- **W1-W Thm 1**: the exact equality `D^−(1/(b²−1)) = b/(b+1)`, which needs odd `N`; Lean proves the value at even `N` only. Also the paper's `2/(3N)` slack (Lean has `1/N`) and the zero-slack regime for `b ≥ 4`, `N ≥ N_0(b)`. The Lean results establish the upper bound `≤ b/(b+1)` and that it is attained along even `N`. That suffices for "`b/(b+1)` cannot be lowered at even `N`", but the full liminf equality remains `Paper proof`.
- **W1-W Thm 4(2)–(3)**: the cascade and base-4 consequences.

*Fix:* register only items 1–24 as `Kernel-verified` and keep every item above as `Paper proof` / `Finite certificate`.

### Nits

- **N1.** Unused hypotheses `_ha : Odd a` in `pade_odd_coordinates_signed_congruence` and `_hb : Odd b` in `euler_bounded_scaled_exp_gap`. Both are forced by parity, since each `D_i` is odd and `2^{n+1}` is even. They are harmless; drop them or note in the docstrings that they are redundant.
- **N2.** The name `euler_bounded_scaled_exp_gap` suggests a statement about `C_n ≤ U`, but the theorem is purely arithmetic about two exact Padé–power solutions. Consider `pade_dyadic_two_solution_gap`, or say in the docstring that it is the gap step of the `log*` count.
- **N3.** Index conventions are mixed within one module: `(D (j+1), D j)` with sign `(−1)^j` in items 9–12, and `(D k, D (k−1))` in items 5–8 and 17. Each is internally correct. A one-line module-docstring remark mapping `k = j + 1` (W1-E §3 already says "one greater than Lean's index") would help registry writers.
- **N4.** The 2-adic distance theorems take positive indices only, while W1-E §1 states them for all even integers and for negative anchors. This is a faithful specialization, sufficient for every downstream Lean use.
- **N5.** The `{2,3}`-smooth and dyadic floors are stated in `∀ ε > 0, eventually …` form, not with `Filter.liminf`. That is equivalent and avoids liminf junk-value issues, but registry prose should say "eventually, for every ε" or "lower limit", not quote a literal `liminf` declaration.

## 5. Summary

The module is semantically faithful and kernel-clean. `completedRuns`, `binaryA1`, `wordCount` over `N` starts with `N+1` and `N+3` source windows, the genuine `distInt`, the canonical `radixDiscrepancy` and `padeDenominator` all match W1-W and W1-E exactly. The ternary window really places both digits inside one-based `[n+1, 2n]`. The transition count really counts inside the first `N` digits. The `{2,3}`-smooth floor covers every `(u, v)`. The liminf theorem works on a sequence bounded in `[0,1]`, so it is not junk.

The SHA-256 matches on both hosts, the module has zero forbidden tokens, its olean is fresh, `leanchecker` passes, and all 26 public declarations use only `propext`, `Classical.choice` and `Quot.sound`.

Before the receipt, register the module (M1) and keep the unformalized W1-E and W1-W claims at paper-level evidence (M2).

*This is a cross-provider AI review, not independent human peer review.*
