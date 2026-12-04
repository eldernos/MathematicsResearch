# Phase 46 Review R5 (L5) · Formal acceptance audit of the Track L modules

**Reviewer:** `claude-sonnet-5-5` (high), cross-provider review of Track L output. **Scope:** [CrossRadixStoneham.lean](../../NormalityChecker/CrossRadixStoneham.lean), [DigitRecurrenceConsolidation.lean](../../NormalityChecker/DigitRecurrenceConsolidation.lean), [NormalityChecker.lean](../../NormalityChecker.lean), [Audit.lean](../../Audit.lean), the notes [L1](w1-l1-lean-stoneham-sol.md) and [L2](w1-l2-lean-consolidation-sol.md), and [formalization-coverage.toml](../../docs/atlas/formalization-coverage.toml). **Commit reviewed:** `14c0f50` on `t3/phase46-r5-formal-acceptance-audit`. No Lean file or other repository file was edited. Cross-provider AI review is not independent human peer review.

## Verdict

**Accept both modules as kernel-verified at the scopes stated below. There is no Critical finding.** Both modules build, pass the full axiom sweep and replay in the independent kernel checker on Hail. Every headline Lean statement concerns the repository's actual greedy objects, and the hypotheses are satisfiable. The only gaps are bookkeeping lags in the coverage map, the registry and the theorem index, plus scope labels in the L2 note that should be narrower. All of them understate rather than overstate what is proved.

| Severity | Count | Items |
| --- | --- | --- |
| Critical | 0 | none |
| Moderate | 1 | M1 coverage map and registry do not yet reflect the L2 module |
| Minor | 6 | m1–m6 below |

## 1. Hail replay (Lean 4.36.0, over `ssh -o BatchMode=yes hail`, no WSL)

I made a throwaway clone of `~/phase38-full-gate` at `13fc2655`, copied `.lake/build` and `.lake/config`, and symlinked `.lake/packages`. I shipped LF versions of the four files taken from the `HEAD` blobs, which contain no carriage returns. The SHA-256 values of the two modules equal those in the L1 and L2 notes.

| File | SHA-256 (LF) |
| --- | --- |
| `NormalityChecker/CrossRadixStoneham.lean` | `75b367526cbb906223fc2e2bc948062f01f9995ae15bab03145384167456b2db` |
| `NormalityChecker/DigitRecurrenceConsolidation.lean` | `e594cc4be8890fa7def4cffa94e82d13d99b884cd51b623329908f1e729ae5f7` |
| `NormalityChecker.lean` | `4f342d7fc1d0095d2ebbee1fd8be19c7b3633b53bcfed2a58c61d96f975cfad9` |
| `Audit.lean` | `6d9e8f69537ae59d8215b8101abb720c09e82c020efcad23c67735145cb9e65b` |

| Check | Result |
| --- | --- |
| `lake build NormalityChecker.CrossRadixStoneham NormalityChecker.DigitRecurrenceConsolidation NormalityChecker` | exit 0, `Build completed successfully (8880 jobs)`, no warnings |
| `lake env lean Audit.lean` | exit 0 at 17:36 UTC, 4 December 2026 |
| Audit totals | `Auditing 3950 public declarations`; `191` private or internal ArithmeticOptimization; DiscoveryIntegration 72 public and 161 private or internal; **CrossRadixStoneham 21 public and 80 private or internal; DigitRecurrenceConsolidation 30 public and 158 private or internal** |
| Forbidden tokens in the 6,529-line audit output | `sorryAx` 0, `Lean.ofReduceBool` 0, `Lean.trustCompiler` 0; generated `brecOn` in either module would raise `throwError`, and none was raised |
| Axiom sets of all 21 + 30 public declarations of the two modules, both generated equations included | `[propext, Classical.choice, Quot.sound]` or a subset; no other axiom. Every one of the 51 names appeared in the audit output |
| `validate_axiom_output(output, mode="axioms-full")` from `scripts/verification/runner.py` (unchanged since `13fc2655`) | **accepts** the exact output. Expected sweep 3950 + 191 … = 4540 lines, found 4540 |
| Negative controls on the validator | an injected `sorryAx` line and an injected `ofReduceBool` line were rejected; truncating 20 lines was rejected with `expected=4540, found=4532` |
| `lake env leanchecker NormalityChecker.CrossRadixStoneham` | exit 0, empty output |
| `lake env leanchecker NormalityChecker.DigitRecurrenceConsolidation` | exit 0, empty output |

The counts 21/80 and 30/158 match the L1 note (101 declarations) and the L2 note (158 private or internal). The L2 note's 35 public receipts are the 30 prefix-matched public declarations plus five generated equations of imported definitions (see m3). The wiring in `NormalityChecker.lean` (lines 191–192) imports both modules, and `Audit.lean` sweeps private and internal constants of each module as well as public ones.

Cleanup: I unlinked `.lake/packages` before `rm -rf` on the clone and removed my log files. `~/phase38-full-gate` still has its nine package directories and a clean `git status`, and I did not touch the other protected directories.

## 2. Statement-versus-paper audit

### 2.1 `CrossRadixStoneham.lean`

**`classical_of_coprime_divisor` (and `classical`, `stoneham_23`, `stoneham_35_radix6`) — Complete kernel-verified at this scope.**

The Lean statement is, for `B = b^p·r`, `x = StonehamStatements.stoneham b c` and `D = classicalDefect c r B = c/(c−1) · log r / log B`:

```
limsup radixDiscrepancy B x ≤ D,   D < 1,
∀ L w < B^L,  0 < (1−D)/B^L ≤ liminf wordFreq B L x w.
```

- *Actual objects, not proxies.* `StonehamStatements.stoneham b c` is `∑' j, 1/(c^(j+1) b^(c^(j+1)))`, the classical series. `wordFreq B L x w` counts starts `n < N` with `⌊B^L · fract(B^n x)⌋₊ = w`, the overlapping greedy word frequency with leading zeroes. `radixDiscrepancy` is the supremum over half-open intervals of `|frequency − length|`. The private bridge `wordFreq_eq_frequency` is a short floor characterisation, so the passage from interval frequencies to word frequencies is exact.
- *Agreement with the paper (Phase 45 W3, Theorem 2 classical instance).* The window parameters are `l = 1/p` and `h = c·log b / log B`, which are `λ = 1/p` and `gθ` with `g = c`, `s = 1`. The constant `ρ = (h−l)/((c−1)l)` is shown equal to `1 − D`. The hypothesis `r < b^(p(c−1))` is exactly equivalent to `D < 1`: `c/(c−1) · log r < p log b + log r` iff `log r < p(c−1) log b`. The lower frequency `(1−D)/B^L` and the discrepancy bound `D⁺ ≤ c/(c−1) · log_B r` are the headline numbers.
- *The two named instances.* `stoneham_23` fixes `b=2, c=3, r=5, B=5·2^p` for `p ≥ 2`; `p = 1` is correctly excluded because `5 < 2^(2p)` fails at `p = 1` (`D ≈ 1.048` there). `stoneham_35_radix6` fixes `b=3, c=5, r=2, B=6` and proves the strictly stronger `D < 1/2` (`D = (5/4)·log₆2 ≈ 0.4836`) through `2⁵ < 6²`.
- *Non-vacuity.* I compiled instantiations of `classical_of_coprime_divisor` with `(b,c,p,r,u) = (2,9,1,5,3)` (non-prime `c`, `u < c`), `(5,6,1,2,3)` (a residual factor `v = 2 ≠ 1`) and `(2,3,1,1,3)` (`r = 1`, so `D = 0`). Each instance depends only on the three standard axioms. The `r = 1` instance returns discrepancy tending to zero and every word frequency at least `B^(−L)`, which is consistent with the known base-`b` normality theorem for coprime Stoneham pairs and is a useful regression check on the proof.
- *Generality.* The Lean theorem is more general than the paper's classical instance. The paper takes `r` prime with `r ∤ bc` and `u = c`. Lean needs only one divisor `u > 1` of `c` coprime to `b^p r` and `r > 0` arbitrary. The register could record this extension.

**`twisted_cycle_energy_bound`, `twisted_cycle_unit_bound`, `twisted_cycle_reduced_bound` — Complete kernel-verified for their own scope; Supporting for GF-365.** The first proves `H·‖S‖² ≤ Q·P` for the time-twisted full-cycle sum `S` whenever the first `H` frequencies `B^j x` are distinct; I checked that the proof uses Parseval over `ZMod Q` and the invariance of `‖S‖` under the shift `x ↦ B x`, which needs `z^P = 1`. The reduced form gives `‖S‖ ≤ √((q·d)·d)` at frequency `d·A` with `A` coprime to `q`, which is the paper's `√(Q d)` with `Q = qd`; the order inequality `P ≤ d·ord_q(B)` is proved by contradiction: otherwise the `d+1` quotients `(B^(H·j) mod qd)/q`, `j ≤ d`, would inject into `range d`.

**`incomplete_exponential_sum_bound` — Complete kernel-verified for its own scope; Partial/Supporting for paper Lemma 1.** It bounds a contiguous segment of length `T ≤ P` by `√(Qd)·(2 + log P)` through time Fourier inversion and the harmonic-sum bound. It is *not* the paper's Lemma 1: it has no interval-indicator coefficient estimate, no divisor-harmonic weight `K_u`, and no cycle-grid term `d²M/Q`. Moreover, a repository-wide search shows `incomplete_exponential_sum_bound` and `twisted_cycle_unit_bound` have no downstream use, and `twisted_cycle_reduced_bound` feeds only the former. The classical conclusions come from the qualitative `fixed_support_orbit_estimate` and `PolynomialMasks.interval_block` (m2).

**`window_interval_estimate`, `geometric_uniform_component`, `discrepancy_and_interval_frequencies` — Complete kernel-verified for the qualitative scope.** The estimate is uniform in the starting shift, the length and both endpoints, with error `ε·g^k` for every `ε > 0` beyond a common scale. This is `o(g^k)`, not the paper's `O(N^(−η)(1+log N)²)`. The conclusions give `limsup D ≤ 1 − ρ` and both interval bounds `ρ(e−a) ≤ liminf` and `σ(e−a) ≤ limsup` for a clock whose clearance threshold is supplied as a hypothesis. The `σ` bound is proved here at interval level but is not specialised to words in `classical`.

**`reduced_prefix`, `tail_bound`, `shifted_prefix_den`, `residual_factor`, `series_classical` — Complete kernel-verified.** The module's `series b c s g` is indexed from the first term and `series_classical` identifies the case `s = 1`, `g = c` with `StonehamStatements.stoneham`, so there is no off-by-one gap between the two indexings.

**GF-365 coverage classification — accurate.** The TOML marks GF-365 `partial` and lists the missing quantitative steps: the all-prefix rate `O(N^(−η)(1+log N)²)`, the shorter-segment rate, the valuation-threshold specialisation, the cycle-grid bias, the weighted divisor-harmonic Fourier estimate, and the matched endpoint perturbation. The headline's “η = 1/2” and “upper frequency at least (λρ/θ)/B^L” are not formalised, so `partial` is correct and `complete` would be wrong. I parsed the file: 64 records (35 unformalized, 20 partial, 9 complete), 102 distinct declaration references, and all 15 CrossRadixStoneham references resolve to declarations in the source.

### 2.2 `DigitRecurrenceConsolidation.lean`

**`binary_lambert_initial_two_prefix_bias` and `lambert_chain_simply_nonnormal` — Complete kernel-verified; the `b = 2, a₀ = 2` gap is genuinely closed.**

- *Statement.* For `a` strictly increasing with `a 0 = 2` and `a j ∣ a (j+1)`, and every `m`, `digitFreq 2 (chainLambert 2 a) 1 (a (4+4m)) ≥ 1/2 + 37/(225·a 4)`. This is the manuscript's `1/2 + 37/(225 a₅)` with the zero-based shift (`a 4` is `a₅`). `digitFreq` is `wordFreq b 1`, which floors `2·fract(2ⁿ x)`, so the frequency is of actual greedy binary digits of the real `chainLambert 2 a = ∑' 1/(2^(a j) − 1)`. The proof ties the count of ones among the first `a k` digits to `packedDigitSum 2 (a k) (chainNumerator 2 a k)` through the kernel theorems `lambert_chain_greedy_prefix` and `prefix_digit_sum_eq`, which hold for the true floor `⌊2^(a k)·x⌋`.
- *Proof structure.* It matches the paper's argument line by line. The counter law gives `w_k ≡ k+1 mod 4`, so `Δ_k = 1` at even `k+1` and `Δ_k = 0` at `k+1 ≡ 1 mod 4`. The negative terms appear only at `k+1 ≡ 3 mod 4`, with `Δ_k ≥ −k` from the run bound. The initial loss cancels against the preceding gain, and the later losses are charged to the telescoped tail `(120m+188)/(225·a₄·16^m)`, whose `m = 0` value `188/(225 a₄)` plus `37/(225 a₄)` equals `1/a₄` (the positive term at `k = 4`).
- *Conclusion.* `lambert_chain_simply_nonnormal` takes `b ≥ 2`, `a` strictly increasing, `2 ≤ a 0` and the chain divisibility, and concludes `¬ SimplyNormalIn b (chainLambert b a)`. It dispatches `3 ≤ b ∨ 3 ≤ a 0` to the existing Phase 45 theorem and otherwise forces `b = 2`, `a 0 = 2`, then passes to the limit along `m ↦ a (4+4m)`, where simple normality would force `digitFreq → 1/2`, contradicting the strict gap `37/(225·a 4) > 0`.
- *Non-vacuity.* I compiled `lambert_chain_simply_nonnormal` at `a j = 2^(j+1)` and at the non-geometric chain `a j = 2·3^j`, both with `a 0 = 2` and `b = 2`, and the bias theorem at `2^(j+1)`. All three depend only on the three standard axioms. The hypotheses are satisfiable and the strict inequality is not obtained from a degenerate chain.
- *Scope.* The claim is the simple-nonnormality clause. Existence of the limiting frequency `p₁`, arbitrary-prefix word laws and discrepancy convergence remain outside the module, as the L2 note says. As a finite measurement only (not evidence), I computed the exact first `a_k` binary digits for `a_j = 2^(j+1)` and five other chains (successive ratios repeating `[3]`, `[2,3]`, `[5,2]`, `[2,2,7]` and `[11]`, all starting at `a₀ = 2`), and the ones frequency exceeded the bound `1/2 + 37/(225 a₄)` at every computed cutoff (`k = 4` and `8` for all six chains, and `k = 12` where feasible); for `2^(j+1)` it was `0.5371` and `0.5370` at `k = 8, 12`, near the manuscript's `0.53701…`.

**`binary_positive_lower_transition_iff_strict_upper_discrepancy` (GF-322) — Complete kernel-verified as stated; Supporting for GF-322 as registered.** It is `(discrepancy_lt_one_iff_transitions x).symm` with `asymptoticDiscrepancy x = limsup (radixDiscrepancy 2 x)`, and the transition cylinder is `[1/4, 3/4)` with the overlapping-start convention. The theorem existed already in `BinaryDiscrepancy.lean` and is already listed in the TOML for GF-322. The GF-322 headline also asserts equivalence with the lower mean distance to the nearest integer and a guarded-rational-window test, and neither is in this module (m1).

**Disjoint-window transfer — Complete kernel-verified generic tools.**
- `wordCount_ge_sum_windows` bounds the global count from below by the sum of hits whose whole length-`L` word lies inside each window (`startsInside`), for any finite family of pairwise disjoint windows ending at or before `N`.
- `wordCount_tendsto_atTop_of_windows` gives divergence of the count from one contained hit per window in an infinite disjoint family, at zero coverage density.
- `wordFreq_ge_coverage_sub_boundary` charges at most `L−1` starts per window when the local count includes crossing words, and `wordFreq_liminf_ge_of_partial_coverage` concludes `ρ·p ≤ liminf wordFreq` under `0 ≤ p`, a liminf coverage `ρ` and a boundary term whose normalised sum tends to zero. I checked `window_boundary` for the off-by-one (`Ico` of length `length + 1 − L`) and found it sound. The transfer is conditional on caller-supplied certificates, as the L2 note states, and no cofinal gap is hidden.

**`hamming_preserves_limits`, `wordFreq_sub_tendsto_zero_of_hamming`, `discrepancy_sub_tendsto_zero_of_hamming` — Complete kernel-verified, all `b ≥ 2` (for words `b ≥ 1`).** If the fraction of sites where the greedy first digits differ tends to zero, then each word frequency difference and the discrepancy difference tend to zero, and the extremal limits agree. The mechanism is correct: a shared length-`L` word places both phases in one cylinder of width `b^(−L)`, so `discrepancy_le_hamming_word` loses at most `2/b^L` plus the mismatch rate. The Stoneham-specific claim that the stitched α(2,3) differs from its greedy ternary digits on a density-zero set is not formalised here (see m1 and M1).

**`ternary_strict_upper_discrepancy_iff_pairs` (GF-364) — Complete kernel-verified for every real `x`.** The statement is `limsup D_N < 1 ↔ 0 < liminf (outer pair rate) ∧ 0 < liminf (middle pair rate)` for the actual `otherWordFreq 3 2` (pairs outside `00`, `22`) and `1 − wordFreq 3 2 x 4` (pairs outside `11`). The forward direction is the paper's finite estimate `D_N ≤ 1 − min(1/30, outer, middle)` for `N ≥ 4` (via the Phase 45 dichotomy at `1/3³`, and `1/30 < 1/27`). The converse uses the scaling `dist(T z) = 3·dist(z)` of the fixed-point distance (to `0` or `1` for the outer class, to `1/2` for the middle class) on good pairs, so a run of `k` good pairs stays within `3^(−k)/2` of a fixed point. `GF-364` as registered, which also includes the stitching claim, remains `partial`.

**`ternary_stream_*` — Complete kernel-verified, supporting, on symbolic streams.** These statements concern the symbols of a stream `d : ℕ → Fin 3` and the real `ternaryStreamValue d`, not the greedy digits, which is correct for the intended use at a tail of twos. `ternary_stream_strict_upper_discrepancy_of_pairs` identifies each symbolic pair with its greedy pair through `ternaryStream_digit_of_nontop` and discharges the non-twos tail from the outer-pair hypothesis.

**`card_words_avoiding_digit` — Complete kernel-verified, elementary.** It proves the exact cardinality `(b−1)^k` of the words of length `k` over `Fin b` avoiding a given digit, by an equivalence with `Fin k → {a // a ≠ d}`. It states the counting fact only and no complexity theorem.

**`digitFreq_liminf_of_certificate` and the rational LP bridge — Complete kernel-verified, conditional.** `checkDigitLowerCertificate` is a `Bool` that decides `0 < c`, `0 ≤ μ i` and the pointwise rational inequality `c + ∑ μ_i (g_i(w) − rhs_i) + Φ(suffix w) − Φ(prefix w) ≤ 1[leading digit = d]`. `stationary_digit_lower_of_certificate` bounds every feasible stationary law, and `digitFreq_liminf_of_certificate` transfers this to the actual greedy digit frequency: the rows are supposed to hold asymptotically along the orbit with arbitrary slack `ε`, the coboundary telescopes through `orbit_telescoping_wordFreq_bound`, and the boundary difference divided by `N` vanishes. The conclusion `0 < c ≤ liminf digitFreq b x d` is therefore conditional on the supplied rows `hcons`, as the L2 note says. The guarded `#eval` tests of one exact LP witness are interface tests only.

## 3. Findings

### Moderate

**M1 · The coverage map and registry do not reflect the L2 module.** `formalization-coverage.toml` has no reference to `DigitRecurrenceConsolidation`, and its header still reads “Phase 46 Track L1 checkpoint”. As a result:
- GF-385 `missing_infinite_deductions` still lists “simple nonnormality in binary with initial period two”, now kernel-closed by `lambert_chain_simply_nonnormal`;
- GF-364 still lists the density-zero Hamming bound and the two-pair characterisation as missing, although both are kernel-verified for general reals and radices (the Stoneham-specific stitching remains open);
- the registry scope of GF-384 sends the binary `a₀ = 2` case to a written deduction in GF-385, and GF-385's scope calls the binary bias proof “written”.

This understates the formal status, so it is safe, but the mismatch will confuse the next audit. Update the coverage map and registry at W4 integration and then run `python3 scripts/portal.py build` and `check`.

### Minor

- **m1 · Label of GF-322 in the L2 note.** The note labels GF-322 “Kernel-verified”, but the new declaration is a symmetry wrapper of an earlier theorem and covers only the first equivalence of a registered statement with three clauses. Use “Supporting; GF-322 stays `partial`”.
- **m2 · Unused supporting lemmas in L1.** `incomplete_exponential_sum_bound` and `twisted_cycle_unit_bound` are unused downstream. They are correct, but the front-page language “proves the incomplete exponential sum bound” must not be read as formalising paper Lemma 1 or the power saving. The L1 note and the TOML already say so, and I record it for the acceptance verdict.
- **m3 · Receipt counts.** The L2 note reports 35 public receipts and 158 private or internal declarations, while `Audit.lean` reports 30 public and 158 private or internal for the module. The five extras are generated equations or congruence lemmas of imported definitions (they are swept in the main public count, which is why the validator's total of 4540 balances). The note should quote the `Audit.lean` counts and the validator acceptance.
- **m4 · Docstring.** The docstring of `hamming_preserves_limits` says “in base three”, but the statement holds for every `b ≥ 2`; the L2 note states this correctly.
- **m5 · Hard-coded zero in `Audit.lean`.** The lines `… generated brecOn declarations: 0` are string literals, backed by the `throwError` guard in the loop. The behaviour is correct, and it matches the existing DiscoveryIntegration pattern.
- **m6 · Theorem index not refreshed.** `docs/theorems.md` (3112 declarations), `docs/data/declarations.json` and the README directory do not contain either module, although `AGENTS.md` requires the refresh after changing Lean statements. The L1 note reports the refresh only in its clone. The repository performs this step at each W4 integration (see the history of `docs/theorems.md`), so this is expected lag.

## 4. Per-theorem acceptance summary

| Declaration | Verdict |
| --- | --- |
| `classical`, `classical_of_coprime_divisor`, `stoneham_23`, `stoneham_35_radix6` | Complete kernel-verified (limsup discrepancy bound, `D < 1`, lower greedy word frequency) |
| `geometric_uniform_component`, `discrepancy_and_interval_frequencies`, `window_interval_estimate` | Complete kernel-verified, qualitative `o(g^k)` scope; Partial for the quantitative rate |
| `twisted_cycle_energy_bound`, `twisted_cycle_unit_bound`, `twisted_cycle_reduced_bound`, `incomplete_exponential_sum_bound` | Complete for their own statements; Partial / Supporting for GF-365 and paper Lemma 1 |
| `reduced_prefix`, `tail_bound`, `shifted_prefix_den`, `residual_factor`, `series_classical` | Complete kernel-verified |
| GF-365 record | **Partial** (coverage classification correct) |
| `binary_lambert_initial_two_prefix_bias`, `lambert_chain_simply_nonnormal` | Complete kernel-verified; closes the simple-nonnormality clause for every strict chain, radix `b ≥ 2` and `a₀ ≥ 2`; GF-385 as a whole stays Partial |
| `binary_positive_lower_transition_iff_strict_upper_discrepancy` | Complete as stated, Supporting for GF-322 (Partial) |
| `startsInside`, `wordCount_ge_sum_windows`, `wordCount_tendsto_atTop_of_windows`, `wordFreq_ge_coverage_sub_boundary`, `wordFreq_liminf_ge_of_partial_coverage` | Complete kernel-verified generic tools; conditional on supplied window certificates |
| `hammingRate`, `wordFreq_sub_tendsto_zero_of_hamming`, `discrepancy_sub_tendsto_zero_of_hamming`, `hamming_preserves_limits` | Complete kernel-verified; Stoneham stitching not formalised, GF-364 Partial |
| `ternary_discrepancy_le_pair_rates`, `ternary_upper_discrepancy_le_pair_liminfs`, `ternary_strict_upper_discrepancy_of_pairs`, `ternary_strict_upper_discrepancy_iff_pairs` | Complete kernel-verified for all real `x` |
| `ternaryStream*`, `ternary_stream_hamming_preserves_limits`, `ternary_stream_strict_upper_discrepancy_of_pairs` | Complete kernel-verified, symbolic-stream supporting results |
| `card_words_avoiding_digit` | Complete kernel-verified, elementary |
| `checkDigitLowerCertificate`, `stationary_digit_lower_of_certificate`, `digitFreq_liminf_of_certificate` | Complete kernel-verified, conditional on the supplied rows and witness |
| `NormalityChecker.lean` imports and `Audit.lean` sweep | Accepted; the validator accepts the exact output |

## 5. Limits of this review

- The Hail build, sweep, validator and kernel replay are machine checks of the files at `14c0f50`. The non-vacuity instances, the finite digit computations and the numerical sanity runs of the Stoneham pairs are measurements I made and are not evidence for any theorem. For example, the first 20,000 base-40 digits of α(2,3) contained a two-digit word with count 2, below the asymptotic lower bound `(1−D)/B²` scaled by `N`, which is within Poisson noise at about 12 expected occurrences per word and does not bear on a limit inferior.
- The paper arguments in Phase 45 and Candidate L v2 were compared with the Lean statements for assumptions, constants and quantifiers, and I did not re-derive every written proof.
- Cross-provider AI review is not independent human peer review.
