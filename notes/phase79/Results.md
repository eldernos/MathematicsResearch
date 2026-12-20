# Phase 79 · Arithmetic dependence and information persistence

*20 December 2026.* Coordinator integration handoff linking Packages A–E, the blind B2 audit, Wave 2 cross-provider reviews, Wave 3 repairs, Lean 4 formalizations, and independent rechecks. Cross-model review is not independent human peer review. Finite computations are finite certificates or measurements only and do not establish infinite claims.

## Permanent identifiers assigned at Phase 79 close

| ID | Package | Subject | Evidence | Lean module |
| --- | --- | --- | --- | --- |
| **GF-592** | A · [Pell](Pell/README.md) | Adjacent shifted-Pell gap (> 6 + 1/400), omission block-mean floor (≥ 3 + 33/64), nine-trit finite digit-2 form, and `1/(12q)` grid rigidity | `Paper proof` + `Finite certificate` | — |
| **LS-23** | B · [Selection](Selection/README.md) | Refutation of Q79 via universal admissible image (B1) and terminating rapid-decay construction (B2), with `Ω(log log X)` selection cost | `Lean-supported paper proof` + `Finite certificate` | [Phase79GridRuns.lean](../../NormalityChecker/Phase79GridRuns.lean) |
| **LS-24** | B · [Selection](Selection/README.md) | Uniform normality under sparse ternary perturbations (B3) and `M(X) = o(X)` digit-mass criterion (B3′) | `Lean-supported paper proof` + `Finite certificate` | [Phase79GridRuns.lean](../../NormalityChecker/Phase79GridRuns.lean) |
| **GF-593** | C · [Tails](Tails/README.md) | Symmetric conditional transfer between reciprocal-prime sum `P_b` and discarded tails `R_b`, plus shortened binary pair `(P_2, R_{2,α})` | `Lean-supported paper proof` (`Conditional` standalone) + `Finite certificate` | [Phase79TailsTransfer.lean](../../NormalityChecker/Phase79TailsTransfer.lean) |
| **CC-71** | D · [Lambert](Lambert/README.md) | Explicit cellwise aligned-to-overlapping binary word transfer interface for Lambert series, six-row dependency audit, and formal Phase 80 TV budget | `Kernel-verified` (implication); `Paper proof` + `External input` (application) | [Phase79LambertTransfer.lean](../../NormalityChecker/Phase79LambertTransfer.lean) |
| **GF-594** | E · [Bases](Bases/README.md) | Exact greedy `β`-expansion zero-run window, sharp reflection height factor `K(d, A)`, quadratic-unit local finiteness, rational-translate cost 2, and non-integer failure of GF-589 | `Paper proof` + `Finite certificate` (E4/E5 classical reformulation) | — |

**New barriers:** `BA-312` (Pell grid rigidity and update-only controls supply no signed upper bound), `BA-313` (pre-committed compact zero-box-dimension backgrounds refute uniform `log*` selection and force `Ω(log log X)` cost), `BA-314` (qualitative Lambert convergence gives no computable sampling onset; integer-base multiplier separation fails at irrational bases).

**Benchmarks:** `GF-592` is added to `BC-01.registry_ids` (`√2`). No benchmark status in `BC-01`–`BC-50`, `BF-01`–`BF-27`, or `EOP-01`–`EOP-15` changed, and the 50-constant roster is unchanged.

## Errata to the Phase 78 verification receipt

Per [docs/phase79-dispatch.md](../../docs/phase79-dispatch.md#starting-point-and-corrections), the historical [Phase 78 receipt](../../reviews/phase78/Verification.md) is preserved unchanged while the registry-verified mapping is recorded here:

| Phase 78 result | Subject (per `docs/registry/*.toml` and `docs/atlas/barriers.toml`) |
| --- | --- |
| `GF-588`, `BA-310` | Joint Pell controls, two-cut incompatibility, and shifted-cut limiting-mean criterion |
| `LS-21`, `LS-22`, `BA-311` | Binary steering obstruction, grouped growing-gap thin repair, and size-only/random-weight limitations |
| `GF-589` | Uniform count of exceptional multipliers in every translated interval |
| `GF-590` | Concatenated reciprocal-prime blocks (`C_b^rec`) normality and exponential-collision converse |
| `GF-591` | Shifted reciprocal-prime blocks (`T_b`) carry isolation and base-`b ≥ 3` nonnormality |

Classical constant identifiers: `√2` = `BC-01`, `ln 2` = `BC-09`, `e` = `BC-16` (`BC-02` = `√3`, `BC-04` = `φ`, `BC-08` = `π`). Phase 78 added `GF-588` to `BC-01` without changing any status.

## Package A · Final test on initialized Pell rows (`GF-592`, `BA-312`)

- **Files:** [Pell/README.md](Pell/README.md), [Pell/check.py](Pell/check.py), [Pell/expected_output.txt](Pell/expected_output.txt). Review: [A-review.md](../../reviews/phase79/A-review.md) (Opus 5.5; all 6 claims accepted with minor wording/scope edits applied centrally).
- **Established (`Paper proof`):**
  1. For `T_ℓ = 7 sin(2π a_3) + 4 cos(4π a_3)` at `i = j - 3`, adjacent strict-test misses satisfy `max(|T_ℓ - 3|, |T_{ℓ+1} - 3|) > 1/400` (so a liminf block mean below `3 + 1/800` forces arbitrarily late strict successes).
  2. Eventual omission of digit 2 in ternary `√2` forces `∑_{ℓ ∈ I} (T_ℓ - 3) ≥ (33N - 31)/64` on every late block of length `N` (so a liminf block mean strictly below `3 + 33/64` forces recurring digit 2).
  3. Nine-trit finite form: `64 ∑_{ℓ ∈ I} (T_ℓ - 3) ≥ 33N - 31 - 8361 C` where `C` counts distinct digit-2 positions in `[i_m + 1, i_n + 9]`.
  4. Grid rigidity: update errors `< 1/(12q)` on every sufficiently late exact-grid edge restore `b_ℓ = a_ℓ` eventually, whereas rounded changed-initial-point controls achieve `< 5/q` error with opposite signs.
- **Open & Recurrence Stop Rule Decision:** **Pause the recurrence route at Phase 79 close.** Neither Phase 78 nor Phase 79 earned an unconditional arbitrarily late success on a genuine Pell, logarithm, or Padé coordinate. Restoring the grid and consecutive update recovers the exact point without supplying a signed upper bound; changed initial points preserve the update with opposite outcomes, and complete residue averaging discards numerator selection. Reopening requires new arithmetic input coupling `u = 3^{j-3} p mod q` jointly to `q' = p + q` (for example, growing disjoint pair runs with mean pair sum liminf `< 7 + 1/32` or direct cofinal strict successes). This pause applies to the recurrence route only and does not pause the other research tracks.

## Package B · Fixed backgrounds and the cost of selection (`LS-23`, `LS-24`, `BA-313`)

- **Files:** [Selection/README.md](Selection/README.md), [Selection/checker.py](Selection/checker.py) (3,575 exact checks), [Selection/expected_output.txt](Selection/expected_output.txt), [NormalityChecker/Phase79GridRuns.lean](../../NormalityChecker/Phase79GridRuns.lean) (16 public theorems).
- **Independent audits:** Blind adversarial B2 derivation [B2-independent.md](../../reviews/phase79/B2-independent.md) (Carbon High), full Wave 2 review [B-review.md](../../reviews/phase79/B-review.md) (Astra High), Wave 3 Lean review [B-lean-review.md](../../reviews/phase79/B-lean-review.md) (Neon High, PASS), and Wave 3 repair recheck [B-recheck-1.md](../../reviews/phase79/B-recheck-1.md) (Astra Medium, ACCEPT, zero critical/major findings remaining).
- **Separate Q79 verdicts:**
  - **B1 · Universal image (`Paper proof`, CONFIRMED):** Fixing `C = {U(D) : D admissible}` before selection gives a compact Cantor set of upper box dimension 0 at every scale that defeats every admissible `D` via `y = U(D) ∈ C` (surviving nonempty/infinite restrictions and any fixed sublinear budget `β(X) = o(X)`). `C` is not a binary subsum set `C_γ` by asymmetry (`max C - a_9 ∉ C`). For slow tails `1/m^2`, singletons have upper box dimension `1/3` while the full admissible image has upper box dimension `1`.
  - **B2 · Rapid decay (`Lean-supported paper proof`, CONFIRMED):** One fixed compact binary subsum set `C_γ` with `0 < γ_{k+1} ≤ 3^{-2k} γ_k`, `γ_k 3^{k^2} → 1`, and `dim̄_B(C_γ) = 0` refutes the rapid-decay subcase of Q79 (hence Q79 itself): every admissible `D` has a single witness `y_D ∈ C_γ` with error `|y_D - U(D) - r_N 3^{-A}| ≤ (N/2 + 1) 3^{-B}` on infinitely many empty scales, locking places `A + 1 … B - h` to all 0s or all 2s and forcing `liminf f_N(y_D - U(D); 1) = 0`. A nonterminating variant also works via a single-encoding witness (not valid for truncated corrections).
  - **B2 · Selection cost (`Paper proof`, CONFIRMED conditional lower bound):** Any `D ⊆ 𝒪` making `y - U(D)` simply normal in base 3 for all `y ∈ C_γ` satisfies `d_D(X) > log_3(log_2(X)/4) - j_0(D)` for all `X ≥ 16`, eventually exceeding `L(X)` by an unbounded factor. Whether any `D` serves `C_γ` at all, and the optimal cost for the fixed singleton `{0}` (where LS-12 gives `≤ L(X)`), remain `Open`.
  - **B3 & B3′ · Positive control & digit-mass criterion (`Lean-supported paper proof`, CONFIRMED):** Taking `D` from kernel-verified `LS-12` at `{0}` makes `y - U(D)` normal in every base `3^t` uniformly over `C_γ` for `γ_k = 3^{-k^2}`. More generally, every `y ∈ ℚ + 𝒵` (`X^{-1} ∑_{n < X} ‖3^n y‖ → 0`) preserves normality, and `M(X) = o(X)` (cumulative coefficient digit mass) forces `C_γ ⊆ 𝒵` even with arbitrary overlaps and carries (verified finitely in `Phase79GridRuns.turn_sum_le_digit_mass`). B2 satisfies `liminf M(X)/X = 0` with `M(B_j) ≥ B_j/2`, proving `o(X)` cannot be weakened to `liminf = 0`; conversely `3^{-A_j} - 3^{-B_j}` shows `M(X) = o(X)` is sufficient, not necessary.
- **Open & scope:** Q79 for the LS-22 residual image `Ψ` and the all-thin partition target `𝒯` remain `Open`. Hostile compact sets do not refute `𝒯`, and `LS-21` leaves the posted `LS-16` theorem intact.

## Package C · Discarded prime tails (`GF-593`)

- **Files:** [Tails/README.md](Tails/README.md), [Tails/check_tails_transfer.py](Tails/check_tails_transfer.py), [Tails/expected_output.txt](Tails/expected_output.txt), [NormalityChecker/Phase79TailsTransfer.lean](../../NormalityChecker/Phase79TailsTransfer.lean) (12 public theorems, 5 definitions).
- **Reviews:** [C-review.md](../../reviews/phase79/C-review.md) (Astra High), [C-lean-review.md](../../reviews/phase79/C-lean-review.md) (Sonnet 5.5, ACCEPT), and [C-recheck-1.md](../../reviews/phase79/C-recheck-1.md) (Astra Medium, PASS, zero critical/major findings remaining).
- **Established (`Lean-supported paper proof` for implications; `Conditional` for standalone bounds):**
  1. Exact infinite-series decomposition `R_b = P_b - T_b` retaining the prime-base term `1_{b prime} b^{-(b+1)}` (finite `ℚ` identity from `Phase78PrimeBlocks`, infinite passage on paper).
  2. Ergodic restriction lemma: for `b`-normal `x` and any start set `A` with `d_(A) > 0` and `B_N(A) = o(N)`, normalized restricted orbit measures converge weakly to Lebesgue (with digit-selected `A_dig`, `A_iso` negative controls).
  3. Symmetric all-prefix coupling on trimmed uncovered intervals: if either member of `(P_b, R_b)` is `b`-normal, every weak limit of the other dominates `δ_b λ`, every fixed word `w ∈ Σ_b^L` has `liminf f_N(·; w) ≥ δ_b b^{-L}`, and `D^+(·; b) ≤ 1 - δ_b` (`δ_b = max(0, 1 - 1/log b)`). Remark 3.5 clarifies that `(H1)+(H3)` already force this via diagonal joint orbit limits, while Proposition 3.4 shows discrepancy alone (`OP-01`) cannot imply positive word frequencies.
  4. Specializations: decimal `δ_10 ∈ (0.565705518, 0.565705519)`, ternary `δ_3 ∈ (0.089760773, 0.089760774)` (non-vacuous at every `L ≥ 1`), and shortened binary `(P_2, R_{2,α})` for `0 < α < log 2` with `δ_{2,α} = 1 - α/log 2 > 0`, carry isolation `< 1/3` outside `Ũ(2, α)`, and uniform strict separation `R_{2,α} - R_2 ≥ 1/512` witnessed at `p = 5` (kernel-verified finitely in `shortBlock_five` / `shortened_difference_ge`).
- **Open:** Neither normality premise (`P_b`, `R_b`, or `R_{2,α}`) is discharged; positive actual uncovered density in full binary (`α = 1`) and composite-vs-prime non-cancellation for `ln 2` (`BC-09`) remain `Open`.

## Package D · Lambert transfer isolation (`CC-71`, `BA-314`)

- **Files:** [Lambert/README.md](Lambert/README.md), [Lambert/check.py](Lambert/check.py), [Lambert/expected_output.txt](Lambert/expected_output.txt), [NormalityChecker/Phase79LambertTransfer.lean](../../NormalityChecker/Phase79LambertTransfer.lean) (6 public theorems, 3 definitions; promoted from [Phase79LambertInterface.lean](Lambert/Phase79LambertInterface.lean)).
- **Review:** [D-review.md](../../reviews/phase79/D-review.md) (Sonnet 5.5; zero false statements or faulty implications; wording/attribution/scope polish and Lean promotion cleanups applied centrally).
- **Established:**
  1. `Kernel-verified`: `complete_blocks`, `remainder_bound`, `wordFreq_shift_one_bound`, `alignedLaw_of_all_cells`, `overlapping`, and `overlapping_of_offsetMass` transfer an explicit cellwise aligned-word limit `AlignedLaw` (and finite per-offset marginals `OffsetMass`) directly to overlapping `wordFreq 2 n x v` with no axioms beyond `[propext, Classical.choice, Quot.sound]`.
  2. Source audit on 20 December 2026: Ringer `2612.01141v1` remains the sole version (PDF SHA-256 `06c876ab…1711c`, Git HEAD `c71cbfc0`, no journal publication found). Matching-base classification is **Corollary 3.13** (not Theorem 3.13); full support is Lemma 3.7; arithmetic transfer is Theorem 3.6. Six-row dependency table traces ordinary, odd, squarefree, plus, squarefree-plus (`Five.Case`), and CC-69 (outside `Five.Case`) to `BC-37`, `BC-38`, `BC-39`, and `EOP-06`.
  3. Independent `Paper proof` re-derivation of atomlessness and full support (`[q^n, (1-q)^n]`) for all six models via successive parity conditioning (matching Ringer's Corollary 3.9 method at `k = 1` without removing the external arithmetic dependency on Theorem 3.6).
  4. Negative controls confirm qualitative convergence plus exact model knowledge yields no computable sampling onset (`BA-314`). The formal Phase 80 TV budget `0.0015 < 0.00159613` is valid as a sufficient condition, but the `d = 3^{99}` residue coordinate forces `M ≥ 0.999 · 3^{99} ≈ 1.7 · 10^{47}`, so a practical Phase 80 target requires a coarser statistic.

## Package E · Algebraic bases and near misses (`GF-594`, `BA-314`)

- **Files:** [Bases/README.md](Bases/README.md), [Bases/check_bases.py](Bases/check_bases.py), [Bases/expected_output.txt](Bases/expected_output.txt).
- **Reviews:** [E-review.md](../../reviews/phase79/E-review.md) (Neon High; caught `ROUND_HALF_EVEN` bug on 4 printed bounds and narrow hypothesis gaps) and [E-recheck-1.md](../../reviews/phase79/E-recheck-1.md) (Neon Medium; PASS, zero critical/major findings remaining).
- **Established (`Paper proof` + `Finite certificate`):**
  1. Exact greedy `β`-expansion window `max(√x, x - 1) < β < x` for prefix `10.` with zero run `L = ⌈-log(x - β)/log β⌉ - 1` (constant `m - 1` on `[β^{-m}, min(β^{-m+1}, β^2 - β))`), plus upper-approximant reflection `t ↦ A - t` with working base `A - β`.
  2. Two-sided sharp naive primitive polynomial height comparison `K(d, A) = max_j ∑_{i ≥ j} C(i, j) A^{i-j}` attained by `1 + t + … + t^d`.
  3. Classical reformulation (`E4`/`E5`, explicitly labeled non-novel): `limsup L log(base) / log H = 1 + w_d^{*,ℝ}(x)` (`H(α) ≥ 2`), equal to `1 + w_d^*(x)` for `d ≤ 2`.
  4. Family controls: real quadratic units are locally finite away from `{0, ∞}` (`|a| ≤ M + 1/δ`, distance `≥ 0.203` from `√2`); rational translates `p/q + √2` have log-height cost 2 (`score = μ(x - √2)/2`, counting exponent `γ = 1`).
  5. Audit of `GF-589` (`Phase78Multipliers.lean`): `fract(φ · fract(3/2)) - fract(3φ/2) = 2 - φ ≠ 0` and `β = x = φ` refutes `common_cut` for every `n ≥ 2` (`BA-314`); rational `β = u/v` admits separation at threshold `1/((u + v)Q)` (paper proof). Finite zero runs certify neither algebraic degree nor normality (58-fractional-digit indiscernibility control on 15 Pell bases).

## Recommended Phase 80 work

1. **Prime permutations and restored tails (continuing Package C):** Study consecutive continuing-reciprocal sums `U_b = ∑ b^{-S_{j-1}} b^{k_j - 1}/p_j` under intra-class prime permutations, and test whether full-length binary uncovered density `liminf (N - |Ũ_N(2)|)/N` is positive or blocked by a sieve barrier.
2. **Threshold between B2 and B3′ / LS-22 residual image `Ψ` (continuing Package B):** Test whether `Ψ` admits a uniform shell estimate or a structural obstruction beyond `M(X) = o(X)`, and investigate the optimal selection cost for the fixed singleton `{0}` below `L(X)`.
3. **Coarser effective Lambert statistics (continuing Package D):** Design a bounded-Lipschitz or coarser-modulus observable avoiding the `3^{99}` empirical-TV threshold, and isolate a sixth Lean bridge case for `CC-69` if upstream verification permits.
4. **Parry-measure separation for non-integer bases (continuing Package E):** Test whether a Parry-shift analogue of `GF-589` holds at `β = φ`, and evaluate a target-independent dense algebraic family with counting exponent `γ > 1`.
5. **Recurrence route (Package A):** Remains **paused** unless an independent new arithmetic coupling of `u = 3^{j-3} p mod q` with `q' = p + q` emerges.
