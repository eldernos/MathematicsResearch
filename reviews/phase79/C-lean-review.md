# Phase 79 · Wave 3 · Independent Lean review of `Phase79TailsTransfer.lean`

Reviewed revision `0bdbeb1b3165a3c9180b2ccc6f923c8416cefb06` (HEAD of `t3/phase79-tails-transfer-lean-review`, confirmed with `git rev-parse HEAD`; worktree clean). Reviewed file: [`NormalityChecker/Phase79TailsTransfer.lean`](../../NormalityChecker/Phase79TailsTransfer.lean), 283 lines, git blob SHA-256 `72a92507fd230cc1166126aea8cf9cf7e008438f1b9e97a285c79b7e6f236fa2`. Reference documents: [the Tails note](../../notes/phase79/Tails/README.md), [the Wave 2 review](C-review.md), [`Phase78PrimeBlocks.lean`](../../NormalityChecker/Phase78PrimeBlocks.lean) and [`Basic.lean`](../../NormalityChecker/Basic.lean). This is an internal cross-model review, not independent human peer review.

**Verdict — ACCEPT.** The module compiles with no errors and no warnings, contains no `sorry`, and every public theorem depends only on `[propext, Classical.choice, Quot.sound]`. Every statement matches the finite claim that the note assigns to it. No statement is vacuous or silently weakened. There are no defects that block acceptance. One **required bookkeeping action** (unit placement, §3) and four optional cleanups (§5) follow.

## 1. Independent compilation and axioms

Run on Hail (`ssh -o BatchMode=yes hail`; no WSL). `~/phase78-hail` was used read-only. Its `NormalityChecker/Basic.lean` (`14fa9eeb0430cba5…`) and `Phase78PrimeBlocks.lean` (`ce8a0b63350f663a…`) are byte-identical to the blobs at the reviewed revision, so its built `.olean` files are valid dependencies. The reviewed blob was streamed to `/tmp/c79rev/` with twelve `#print axioms` lines appended, and checked with `lake env lean` under toolchain `leanprover/lean4:v4.36.0`. The scratch directory was removed afterward (confirmed absent). Nothing in `~/phase78-hail` or in the repository was changed.

| Check | Result |
| --- | --- |
| Exit status | 0 |
| Errors / warnings | 0 / 0 (no linter output at all) |
| `sorry`, `admit`, `native_decide`, `axiom`, `unsafe` in source | 0 occurrences (grep over the blob) |
| `#print axioms`, all 12 public theorems | `[propext, Classical.choice, Quot.sound]` each |

The five definitions are `def`s and carry no proof obligations. The two private helpers (`short_term_eq`, `shortBlock_loss_nonneg`) are used by public theorems whose axiom sets are exactly the three standard ones. This was a file-level check with `lake env lean`, not a `lake build` of the unit or `Audit` run. Those belong to the phase-closing steps.

## 2. Type-to-claim audit

Edge cases below were checked by reading the proof terms and, where useful, by exhaustive evaluation on Hail (scratch only). **Brute force:** for every `N ≤ 9`, `m ≤ 3` (so `N = 0` and `m = 0` included) and every coverage set `C ⊆ [0, N+m+1]`, with `R` = the number of maximal runs of `U`, both `runStarts_image` and all four inequalities of `trimmedCenters_card` held (`true`). **Numerics:** `shortBlock_loss` for all `p < 80`, every `0 ≤ l ≤ blockLen 2 p`; the decomposition `1/(p·2^p) = shortBlock + shortTail` and `shortBlock_eq` for every prime `< 300`, every `0 ≤ l ≤ blockLen 2 p`. All held.

### Definitions

| Name | Meaning in Lean | Audit |
| --- | --- | --- |
| `boundaryCount A N` | `#{n < N : ¬(A n ↔ A (n+1))}` | Orbit indices 0-based. The last transition compares `A (N-1)` with `A N`, as the docstring says. Correct. `N = 0` gives 0. |
| `runStarts N m U` | starts `i ∈ [1,N]` with `[i, i+2m] ⊆ [1,N] \ U` | Whole window inside the prefix, as in `uncovered_zero_run_card_ge` with `L = 2m+1`. `m = 0` is the set of uncovered places. `N = 0` is empty. Correct. |
| `trimmedCenters N m C` | centers `j ∈ [1,N]` with `m < j` and no `C`-point in `[j-m, j+m]` | `m < j` makes `j - m ≥ 1`, so ℕ subtraction cannot wrap. The right margin is tested against the *global* `C`, so `j + m` may exceed `N`. This matches the note's `G_N^{(m)}` and is the reason `trimmedCenters_card` has the `+ m` edge term. Correct. |
| `shortBlock p l` | `⌊blockVal 2 p / 2^(k−l)⌋ / 2^(p+k−1+l)` with `k = blockLen 2 p` | For `l ≤ k` this is the first `l` bits at their original place values. `l = 0` gives 0 because `blockVal < 2^k`. `l = k` gives the Phase 78 term. `p = 2` has `blockVal 2 2 = 0`, so `shortBlock 2 l = 0` for every `l`. **For `l > k` the definition is total but meaningless** (truncated `k − l = 0`, e.g. `shortBlock 5 4 = 3/1024 ≠ shortBlock 5 3 = 3/512`). Every theorem that uses it carries `l ≤ blockLen 2 p`, so nothing is affected. See cleanup C-3. |
| `shortTail p l` | whole summand `1/(p·2^p)` if `p = 2 ∨ l = 0`, else `(2^(k−1+l) mod p)/(p·2^(p+k−1+l))` | Equation (4.3): inactive primes and 2 keep the whole summand. The `l = 0` branch agrees with the generic formula, since `2^(k−1) < p` for odd `p`, so the split is harmless. At `l = k` it is the Phase 78 discarded tail for odd `p`. `p = 2` gives `1/8 = b^{-(b+1)}`, as in `discarded_tail_partial_sum_eq`. Correct. |

### Theorems

| Theorem | Claim in Lean | Audit |
| --- | --- | --- |
| `boundary_telescope` | `\|∑_{n<N, A n}(f(n+1) − f n)\| ≤ M·(boundaryCount A N + 2)` | Matches Theorem 2.1 Step 3 (`(B_N A + 2)·M`). Both endpoints are charged, as the docstring says. `N = 0`: LHS is 0. Tight: constant `A` with `f 0 = −M`, `f N = M` gives `2M`. **Redundant hypothesis:** `hM : 0 ≤ M` follows from `hf 0`, so it is never false and never harmful (C-1). |
| `runStarts_image` | `(runStarts N m (C ∩ [1,N])) + m = trimmedCenters N m C ∩ {j : j+m ≤ N}` | **Equality**, not just inclusion. This is the Lemma 3.1(1) bijection with the right-margin condition built in. Exhaustively checked. The hypothesis form `U = filter C` is exactly what the paper uses (`Ũ_N = Ũ ∩ [1,N]`). |
| `trimmedCenters_card` | with `U = C ∩ [1,N]` equal to a union of `R` closed intervals: `N − \|U\| − 2m(R+1) ≤ \|H\| ≤ \|G\| ≤ N − \|U\|` and `\|G\| ≤ \|H\| + m` | Matches (3.1) and the "≤ m extra centers" clause of Lemma 3.1(1). ℕ truncation is harmless: `a − b ≤ x ↔ a ≤ x + b` in ℕ. The statement gives **no equality** between `\|G\|` and `\|H\| + m`, which is correct, because the Wave 2 review refuted that gloss at `(2,1,1)`. `R = 0` forces `U = ∅`. `N = 0` and `m = 0` hold. The hypothesis `hU` demands that the *clipped* union equal `U` exactly (intervals with `lo > hi` are dummies). The caller must clip extended prime intervals to `[1,N]`, as the note does. It does not need `R = π(N)`, so no PNT enters. |
| `fract_coupling` | `fract(P−R) < ε` and `0 ≤ u`, `v ≤ 1` give `fract P ∈ [u+ε, v−ε) → fract R ∈ [u,v)` and the symmetric clause | Both directions are correct. The key facts, `fract P − η ∈ [0,1)` for the first and `fract R + η < 1` for the second, follow from `u ≥ 0`, `v ≤ 1`. No `u < v` hypothesis is needed. If `u + ε ≥ v − ε` the premise interval is empty and both clauses are vacuously true, which is the intended behavior, not a defect. `ε > 0` is implied by `h`. Both `hu` and `hv` are used. Cut at 0 and 1 are handled. |
| `prefix_coupling` | for `S ⊆ range N` and `shift b (P−R) n < ε` on `S`: `#{n ∈ S : P-shift ∈ [u+ε, v−ε)} ≤ #{n < N : R-shift ∈ [u,v)}` and the symmetric inequality | Matches (3.5a)/(3.5b) exactly, including the 0-based orbit index and the use of `range N` on the right. `shift b x n = fract(b^n·x)` and `b^n(P−R) = b^n P − b^n R` is handled by `mul_sub`. `b` is unconstrained, and nothing needs `b ≥ 2`. `N = 0` forces `S = ∅`. `S = ∅` gives 0 ≤ anything. |
| `shortBlock_full` | `shortBlock p k = blockVal 2 p / 2^(p+2k−1)` | Holds for **every** `p` (`k ≥ 1` always, so `p + 2k − 1` is exact). Matches the term in `discarded_tail_partial_sum_eq`. |
| `shortBlock_eq` | for prime `p ≠ 2` and `l ≤ k`: `shortBlock p l = ⌊2^(k−1+l)/p⌋ / 2^(p+k−1+l)` | Equation (4.1). `p ≠ 2` is **essential**: at `p = 2`, `l = 2` the right side is `1/8` while `shortBlock 2 2 = 0`. `l ≤ k` is essential for the `2k−1 = (k−1+l) + (k−l)` split. Covers `l = 0` (both sides 0, since `2^(k−1) < p`) and `l = k`. Verified numerically for every prime `< 300`. |
| `shortened_partial_sum_eq` | `∑_S 1/(p·2^p) = ∑_S shortBlock p (ℓ p) + ∑_S shortTail p (ℓ p)` for primes `S` and `ℓ p ≤ k_p` | Finite (4.3). `ℓ` is an arbitrary function, including `ℓ p = 0` and `ℓ p = k_p`. `S = ∅` gives `0 = 0 + 0`. `p = 2 ∈ S` is allowed and handled by the `p = 2` branch. |
| `shortBlock_loss` | for `l ≤ k`: `shortBlock p k − shortBlock p l = (blockVal mod 2^(k−l))/2^(p+2k−1)` | Exact lost value, as in (4.4). No primality needed. `l = 0` gives `blockVal/…`, `l = k` gives 0. Verified for `p < 80`, all `l`. |
| `shortened_difference` | `∑ blocks(full) − ∑ blocks(ℓ) = ∑ tails(ℓ) − ∑ tails(full)` and this is `≥ 0` | Finite (4.4) with its sign. Correct for `S = ∅` and for sets containing 2. |
| `shortBlock_five` | for `l ≤ 1`: `1/512 ≤ shortBlock 5 3 − shortBlock 5 l` | `blockLen 2 5 = 3`, `blockVal 2 5 = 6`. `l = 0`: `6/1024`. `l = 1`: `6/1024 − 1/256 = 1/512` **exactly**, so the constant is sharp. This is the missing strictness witness identified in Wave 2 (`p = 5`). It does **not** itself say `ℓ_α(5) ≤ 1` (§4). |
| `shortened_difference_ge` | for `5 ∈ S` with `ℓ 5 ≤ 1`: `1/512 ≤ ∑ tails(ℓ) − ∑ tails(full)` | Correct, hypotheses all used (`hp`, `hl` for nonnegativity of the other terms via `single_le_sum`, `h5`, `hℓ`). Gives strict positivity for every prefix `S ∋ 5`, which is what the strictness `R_{2,α} > R_2` needs on partial sums. |

**No vacuous hypothesis, no silent weakening** was found. The only observations are C-1 (redundant `hM`), C-2 (the `hU` hypothesis form) and C-3 (docstring for `l > k`). None changes any claim.

## 3. Unit placement (`docs/data/lean-units.toml`)

The imports are `NormalityChecker.Basic` (unit `NormalityCore`) and `NormalityChecker.Phase78PrimeBlocks` (unit `NormalityGeneral`). `NormalityGeneral` already imports `NormalityCore`, and a core module cannot import a general-unit module without a cycle. So the **single** valid unit is **`NormalityGeneral`**. `NormalityCore` would invert the graph. `NormalitySupplement` imports only `NormalityCore`, `NormalityStoneham`, `NormalityResonance` and `NormalityClassical`, so it cannot import `Phase78PrimeBlocks`.

**Required action.** `python3 scripts/lean_units.py check` currently fails at this revision with `module Phase79TailsTransfer belongs to no unit` (and the same for `Phase79GridRuns`, `Phase79LambertTransfer`). The `propose` command suggests `NormalitySupplement` (no registered result yet) for all three. For `Phase79TailsTransfer` that suggestion would violate the import graph, so it must not be adopted as-is. Add `"Phase79TailsTransfer"` to the `modules` array of `NormalityGeneral`, then run `python3 scripts/lean_units.py sync` and `check`, as the project instructions require. Never edit the generated files by hand. The other two Phase 79 modules need their own placement from their own imports, which is outside this review. This review changed none of these files.

## 4. Boundary: kernel-verified versus paper proof

**Kernel-verified here** (`Kernel-verified`, `[propext, Classical.choice, Quot.sound]`, exact statements above):

- the finite telescoping bound for any restricted sum of increments, with the boundary count and two endpoints (Theorem 2.1 Step 3 as an inequality on real sequences);
- the trimmed-run bijection and the four cardinality inequalities of Lemma 3.1(1), given a union-of-`R`-intervals description of the covered set;
- the two-way cut-at-zero fractional-part inclusion of Theorem 3.2(1) and its prefix-counting form (3.5a)/(3.5b), for any selected subset of a prefix and any radix `b`;
- the finite shortened-block arithmetic: the exact value formula (4.1) for odd primes, the finite partial-sum decomposition (4.3), the exact lost value and the finite sign/difference identity (4.4), and the `p = 5` witness giving a uniform `1/512` on every prefix containing 5 whenever at most one bit is kept there.

**Remains paper proof, external input or finite certificate** (nothing below is in this module):

- everything about limits and measures: Theorem 2.1 compactness, weak limits, the invariance and ergodicity argument, the Haar identification, and Corollary 3.3 (word bounds, `D⁺ ≤ 1 − δ`);
- the PNT inputs `ϑ(N) ∼ N` and `π(N) = o(N)`, the Phase 78 union bound `ϑ(N)/log b + 2π(N)`, and therefore the lower density `δ_b`;
- that the extended prime intervals are the `R` intervals, with `R ≤ π(N)`, and the transition bound `B_N(A_m) ≤ 2(π(N)+1)`. This module bounds `|G|` and `|H|` but does **not** prove (3.3), and it does not count transitions;
- the circular proximity `η_{n+1} < ε_m` on `A_m` and the carry estimates. They rest on `finite_shifted_carry_lt_inv_base` (Phase 78) and the shortened strict-below-`1/3` estimate, neither of which is applied here;
- the passage from finite partial sums to the infinite series (4.3)–(4.4) and the equation `R_{2,α} = P₂ − T_{2,α}`;
- the definition `ℓ_α(p) = ⌊α·log₂ p⌋` and its consequences, such as `1 ≤ ℓ_α(p) ≤ k−1` for active odd primes, `p = 2` inactive, and `ℓ_α(5) ≤ 1` for all `α < log 2`. The Lean `ℓ` is an arbitrary function with `ℓ p ≤ k_p`, and the hypothesis `hℓ : ℓ 5 ≤ 1` is supplied by the caller, from the paper argument `α·log₂ 5 < log 5 < 2`;
- the bit-multiplicity asymptotic `(1 − α)/log 2 · N` and the all-ones witness at `p = 71, 73`, which stay with the paper proof and with the finite certificate `check_tails_transfer.py`;
- Theorems 3.2(2)–(3), 4.2, Corollary 4.1 and Proposition 3.4. Normality premises are never assumed or discharged. This module makes no claim about a limiting law and no benchmark status changes.

The Tails note labels its theorems `Lean-supported paper proof`. That label is accurate for this module: it supplies finite inputs, and nothing in the infinite chain is machine-checked here. It must not be upgraded to `Kernel-verified`.

## 5. Cleanups (optional, none blocks acceptance)

- **C-1.** `boundary_telescope`: drop `hM` (it is `(abs_nonneg _).trans (hf 0)`), or note in the docstring that it is implied. Removing it changes the public signature and every caller.
- **C-2.** `trimmedCenters_card`: the exact-union hypothesis `hU` makes the caller clip the prime intervals to `[1,N]`. A containment `U ⊆ ⋃ Icc (lo t) (hi t)` would need a monotonicity step inside `uncovered_zero_run_card_ge`, which Phase 78 states with equality. Leave as is. The paper's application note should say "clipped" explicitly when it cites this lemma.
- **C-3.** Add to the `shortBlock` docstring that the intended domain is `l ≤ blockLen 2 p`, with the value for larger `l` unspecified.
- **C-4.** `shortBlock_five`: the docstring says "leaves at most 4". The proof also shows `l = 1` is the sharp case (the loss is exactly `1/512`). A sentence would let the paper cite sharpness.

## 6. Disposition

Accept `NormalityChecker/Phase79TailsTransfer.lean` as written at `0bdbeb1b3165a3c9180b2ccc6f923c8416cefb06`. Before the phase closes: place the module in `NormalityGeneral` and re-run `lean_units.py sync` and `check`. Run `lake build` and `Audit` on Hail as the phase-closing steps require. Keep the Tails note's `Lean-supported paper proof` label, and in the registry entry list the 12 declarations as the Lean evidence for finite parts only. This review does not resolve any normality premise or any benchmark status.
