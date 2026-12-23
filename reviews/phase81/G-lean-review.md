# Phase 81 · Wave 3 · Package G — Independent Lean 4 type-to-claim and axiom audit

**Reviewed file:** `NormalityChecker/Phase81RatesTransfer.lean` (243 lines, 11519 bytes, LF)
**Reviewed SHA:** `52cb46a6ac0a6f76153eea3b7d9d407b818ae654` (`git rev-parse HEAD` confirmed before any edit)
**Overall verdict: PASS**

Scope read: the Lean file; `notes/phase81/Rates/README.md` §4 (candidate signatures, lines 298–377); `reviews/phase81/G-review.md` ("Candidate Lean 4 statements"); `Phase79LambertTransfer.lean` (`score`, `complete_blocks`); `Phase80LambertObservables.lean` (`progWordFreq`, `progScore`, `strided_complete_blocks`); `Phase80PrimeOrder.lean` (`monotone_intervals_uncovered_card_eq`); `docs/data/lean-units.toml`. Nothing other than this file was written. Nothing was pushed and no child agents were launched.

## 1. Summary

- The module has exactly **4 public declarations**, each a `theorem`. They are the four candidates from README §4. All other declarations (`histogram`, `histogram_nonneg`, `sum_histogram`, `halfL1`, `halfL1_triangle`, `halfL1_normalized_add_le`, `empirical`, `progWordFreq_eq_empirical`, `wordFreq_eq_empirical`, `empirical_prefix_transfer`) are `private`. A scan of the source finds no `sorry`, `admit`, `axiom`, `native_decide` or `opaque`.
- The Lean statements agree with README §4 term for term. The only differences are namespace and surface syntax: `open Finset` replaces `Finset.` prefixes, and `(N % k : ℕ) / (N : ℝ)` replaces `((N % k : ℕ) : ℝ) / N`. Both elaborate to the same term.
- Each public declaration uses exactly `propext`, `Classical.choice` and `Quot.sound`.
- The module compiles on Hail with `-DwarningAsError=true`: exit 0, empty output (zero warnings, zero errors).
- No hypothesis is vacuous. Each is used in the proof, and a satisfying instance exists (see the edge-case column).

## 2. Declaration-by-declaration audit

All four live in `NormalityChecker.Phase81RatesTransfer`. The README candidates named the targets `Phase80LambertObservables` and `Phase80PrimeOrder`. The shared namespace is acceptable and is not a defect.

| # | Declaration (line) | Type-to-claim match | Edge cases checked | Hidden vacuity | Axioms (Hail `#print axioms`) |
| --- | --- | --- | --- | --- | --- |
| 1 | `pushed_cc71_tv_transfer` (117) | Matches README §4.1. The left side is the half-ℓ¹ distance of the real-valued target `∑ w, p w * score k L n v w` from the empirical `wordFreq 2 n x · N`. The right side is the aligned-block pushed discrepancy at `N / k` plus `(N % k) / N`. The proof applies `empirical_prefix_transfer` with `s = k`, then `complete_blocks` at `M = N / k`. | **`N = k`:** `N / k = 1`, `N % k = 0`, so the remainder term is 0 and the bound is the complete-block identity. **Zero remainder (`k ∣ N`):** same. **Nat subtraction:** `k - 1 + n ≤ k * L` is the existing `complete_blocks` hypothesis. `hk : 0 < k` and `hN : k ≤ N` give `0 < N`, so `/ (N : ℝ)` is not a division by zero. **Extreme `k = 1`:** `s = 1`, remainder always 0. Satisfiable, e.g. `k = 1, L = 1, n = 1, N = 1`. | None. `hk` and `hN` are used by `empirical_prefix_transfer`; `h` by `complete_blocks`. `p` is deliberately unconstrained (real-valued; the triangle inequality needs no hypothesis on it). | `[propext, Classical.choice, Quot.sound]` |
| 2 | `strided_pushed_tv_transfer` (135) | Matches README §4.1. With `s = k / gcd k d` and `m = d / gcd k d`, the left side is the half-ℓ¹ distance of `progWordFreq n d a x · T` from `∑ w, p w * progScore …`. The right side is the aligned super-block pushed discrepancy at `T / s` plus `(T % s) / T`. The proof applies `empirical_prefix_transfer` to `t ↦ wordAt 2 n x (d * t + a)`, then `strided_complete_blocks`. | **`d = 1`:** `gcd k 1 = 1`, so `s = k`, `m = 1`, `a = 0` (from `a < d`), and the read-ahead becomes `k - 1 + n ≤ k * L'`, i.e. the case of #1. **`T = s`:** `T / s = 1`, `T % s = 0`. **Zero remainder:** the remainder term vanishes. **`k ∣ d`, `d ∣ k`:** `s = 1` or `m = 1`, both handled by the general `gcd`. **Nat subtraction:** `k / gcd k d - 1` is safe because `hs : 0 < s` is derived in-proof (`Nat.div_pos`, `gcd_dvd_left`, `gcd_pos_of_pos_left`), and `T ≥ s > 0` makes `/ (T : ℝ)` safe. Satisfiable, e.g. `k = d = 1, a = 0, L' = 1, n = 1, T = 1`. | None. `hk`, `hd`, `ha`, `h`, `hT` all feed `strided_complete_blocks` or `hs`. | `[propext, Classical.choice, Quot.sound]` |
| 3 | `missing_offsets_score_tv_le` (160) | Matches README §4.1. For a probability table `q` (nonnegative, sum 1) and nonempty `S ⊆ range k`, the half-ℓ¹ distance between the `score`-pushed and `subScore`-pushed `n`-word laws is at most `1 - |S| / k`. `subScore` uses the same extraction formula `w.val / 2 ^ (k * L - (r + n)) % 2 ^ n` as `score`, restricted to `S` and normalised by `|S|`. | **`S = range k`:** handled by a separate branch (`subst`, `simp [score]`). The bound is `1 - k / k = 0` and the two laws coincide syntactically; the proof avoids a complement of mass zero. **`|S| = 1`:** bound `1 - 1 / k`, the full-complement case of `halfL1_normalized_add_le`. **`k = 1`:** forces `S = range 1`, which is the equality branch. **Nat subtraction:** `k * L - (r + n)` is total Nat subtraction in both `score` and `subScore`. The identical formula means no read-ahead hypothesis is needed for the statement as written. An out-of-window offset truncates to 0 and still gives a residue below `2 ^ n`, so every offset contributes a point mass (`sum_histogram` hypothesis `Nat.mod_lt`). `hS_ne` gives `|S| > 0`, so `/ (S.card : ℝ)` is safe. Satisfiable, e.g. `k = 1, S = {0}, q = Pi.single 0 1`. | None. `hq_nonneg` feeds `hnonneg`, `hq_sum` feeds `hmass`, `hS_ne` feeds the `0 < a` argument. `hk` is implied by `hS_ne` with `hS_sub` (so `k > 0`). It is redundant but harmless: it is used by `simp` in the `S = range k` branch and does not weaken the statement. | `[propext, Classical.choice, Quot.sound]` |
| 4 | `disjoint_shells_uncovered_card_ge` (215) | Matches README §4.2 and the hypotheses of `Phase80PrimeOrder.monotone_intervals_uncovered_card_eq`. The proof rewrites the uncovered cardinality as `(lo 0 - 1) + ∑_{m < M-1} gap m + (N - hi (M-1))`, then bounds `∑_r |shell r| * excess r` by the shell-union gap sum, and that by the whole interior gap sum. The leading and trailing terms are Nat values, so they are `≥ 0`, and `omega` discharges the last step. | **`M = 1`:** `range (M - 1) = ∅`, so `h_sub` forces every `shell r = ∅`, and both sides are 0 apart from the nonnegative uncovered count. **`R = 0`:** empty sum, so the bound reads `0 ≤ card`. **Nat subtraction:** `M - 1` is safe because `hM : 1 ≤ M`. The gap `lo (m+1) - 1 - hi m` is truncated at 0, and `h_gap` is phrased against the same truncated expression, so a shell member with a zero gap forces `excess r = 0` and is not an error. `lo 0 - 1` is safe because `1 ≤ lo 0`. **`N < hi (M-1)`:** the trailing term truncates to 0, which only weakens the right side's lower bound. **`excess r = 0`:** contributes 0. The disjointness hypothesis is the only place double counting is excluded. Satisfiable, e.g. `M = 2, lo m = 2m + 1, hi m = 2m + 1, R = 1, shell 0 = {0}, excess 0 = 1, N = 3`. | None. `hM`, `h_le`, `h_lo_mono`, `h_hi_mono`, `h_active` are consumed by the Phase 80 equality; `h_sub`, `h_disj`, `h_gap` by the calc chain. | `[propext, Classical.choice, Quot.sound]` |

Observation on the shared remainder lemma: `empirical_prefix_transfer` (private, line 91) charges the incomplete tail by `r / (a + r)` with `r = T % s` and `a = s * (T / s)`, via `halfL1_normalized_add_le`. That is sharper than the "≤ 1" argument in `G-review.md`, but the stated bound `(T % s) / T = r / (a + r)` is exactly the sharper form, so claim and proof agree. `histogram_nonneg` and `sum_histogram` (private) supply the nonnegativity and mass hypotheses.

## 3. Public / private surface

A scratch `#eval` over the compiled module lists exactly four non-internal, non-private constants in the module:

```
PUBLIC NormalityChecker.Phase81RatesTransfer.disjoint_shells_uncovered_card_ge
PUBLIC NormalityChecker.Phase81RatesTransfer.missing_offsets_score_tv_le
PUBLIC NormalityChecker.Phase81RatesTransfer.pushed_cc71_tv_transfer
PUBLIC NormalityChecker.Phase81RatesTransfer.strided_pushed_tv_transfer
public_count=4
```

Private declarations are stored in the separate `.olean.private` object, so they are not visible to the public-surface scan. The source scan confirms that each of the other ten `def` and `theorem` declarations carries the `private` keyword. **Public declaration count: 4.**

## 4. Build-unit compatibility

- `docs/data/lean-units.toml` defines `NormalityGeneral` (line 120: families `GF`, `SY`, `OP`, imports `["NormalityCore"]`).
- Its module list already contains `Phase79LambertTransfer`, `Phase80LambertObservables` and `Phase80PrimeOrder`, the three direct imports of `Phase81RatesTransfer`.
- **Recommendation:** register `Phase81RatesTransfer` in `NormalityGeneral`. This keeps every import inside the unit or its single dependency `NormalityCore`. It adds no new unit edge and creates no import cycle.
- `Phase81RatesTransfer` is not yet listed in the unit. Wave 4 owns that registration, so this is **not** recorded as a defect.

## 5. Scope separation: finite Lean transfers versus analytic or conditional consequences

**What the Lean file establishes (kernel-verified, unconditional, finite):**

1. Pushed-score half-ℓ¹ transfer from aligned binary blocks to all starts `N ≥ k`.
2. The strided analogue along `d * t + a`.
3. The `1 - |S| / k` missing-offset bound for a probability table.
4. The disjoint-shell lower bound on uncovered sites in `[1, N]`.

These are inequalities between finite sums. They assert nothing about limits, rates, primes or normality.

**What the Lean file does not establish:**

- **Statements #1 and #2 hold for any real table `p`.** They are not by themselves total-variation statements: that reading needs `p` to be a probability table. Any application also needs the aligned-block discrepancy term to be controlled, which is a separate analytic input (e.g. the Phase 79/80 equidistribution premises).
- **Statement #3 is a bound for a fixed probability table `q`.** Applying it to an empirical or limiting block law requires that law to be a probability table, and relating `subScore` to a real window requires a read-ahead inequality. Neither is part of this theorem.
- **Statement #4 is purely combinatorial.** The prime-gap application (`GF-596` §4.4, including the multi-shell `2 c_DLZ` sharpening) needs the Ding–Li–Zhang gap-count theorem, whose proof relies on Bombieri–Vinogradov-type inputs (`arXiv:2612.11137v2`, Prop. 5.2). That input remains `Conditional` on `External input` (`preprint`). The Lean theorem does not remove or weaken this dependency.
- **No benchmark or registry status** follows from this file: no `BC-*` normality status, no effective rate and no Lambert onset below `10^12` is proved here. Finite computations in `check_rates.py` stay `Finite certificate` and are separate from the kernel-verified theorems above.

## 6. Hail receipt

Run via `ssh -o BatchMode=yes hail`. The file content was streamed from the committed blob (`git show HEAD:NormalityChecker/Phase81RatesTransfer.lean`, LF) over stdin into a private directory and removed on exit. WSL was not used. `~/phase80-hail` was used read-only (its `.lake/build/lib/lean/NormalityChecker/*` objects were linked into a scratch overlay in the temp directory), and neither `~/phase80-hail` nor `~/wave3b-timing` was modified.

| Item | Value |
| --- | --- |
| Host | `Hail`, `Linux 7.0.0-43-generic x86_64` |
| Lean | `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)` (toolchain `leanprover/lean4:v4.36.0` from `~/phase80-hail`) |
| Committed blob | `NormalityChecker/Phase81RatesTransfer.lean`, 11519 bytes, 0 CR characters (LF; `git ls-files --eol` reports `i/lf`) |
| LF SHA-256 | `f22a5e82d49882cb44abdf99107f9b4fa143febf5bb98a7cf25c45e73e9e8528` (identical locally via `git show HEAD:… \| sha256sum` and on Hail) |
| `sorry` occurrences (source scan) | 0 (also 0 for `admit`, `axiom`, `native_decide`) |
| Temp directory | private `mktemp -d /tmp/p81g_lrev.XXXXXX`, `umask 077`, `trap 'rm -rf "$D"' EXIT` |
| Compile | `lean --root=$D -DwarningAsError=true -o $D/out/NormalityChecker/Phase81RatesTransfer.olean NormalityChecker/Phase81RatesTransfer.lean` |
| Compile result | **exit 0**, 0 bytes of output (no warnings, no errors), about 3 s |
| Axiom check | external scratch `Axioms.lean` (`import NormalityChecker.Phase81RatesTransfer`), compiled with `-DwarningAsError=true`: **exit 0** |
| Cleanup | after exit, `ls -d /tmp/p81g_lrev.*` reports `No such file or directory` (directory removed) |

`#print axioms` output (verbatim), for every public declaration:

```
'NormalityChecker.Phase81RatesTransfer.pushed_cc71_tv_transfer' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase81RatesTransfer.strided_pushed_tv_transfer' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase81RatesTransfer.missing_offsets_score_tv_le' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase81RatesTransfer.disjoint_shells_uncovered_card_ge' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
```

Only permitted axioms appear. `sorryAx` and `Lean.ofReduceBool` (which `native_decide` would introduce) do not appear.

Two harness notes. The first scripting attempts failed before any compilation (a stdin conflict between script and blob, and a missing toolchain `PATH`) and left no temp directories. Lean resolves a package by its top-level directory in the first `LEAN_PATH` entry, so the successful run linked the dependency objects into the scratch overlay. The public-surface scan used a scratch `Pub.lean`, and its only warning (an unused `ci` binder) belongs to that scratch file, not to the audited module.

## 7. Limits of this review

This is a cross-model review. It is **not independent human peer review.** The kernel check, the axiom list and the source reading support the narrow finite claims above. They do not establish anything about the analytic or conditional consequences in §5.
