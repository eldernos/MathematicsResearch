# Phase 85 · C · Recheck of the repaired common-list selector

*Recheck of [`notes/phase85/Common/README.md`](../../notes/phase85/Common/README.md) §7 against [the C complexity review](C-complexity.md) and [C-review §4](C-review.md#4-deterministic-selection-is-a-separate-claim). Reviewed commit `886c6cae3bd29a65bad0a7a1a8eb45eed9d21ae2`, tree `7bcda178cf4ba345de460ae9d3dd8357b8b1c790`, parent `2f0f562af1ff4463758de48686c1ae352cb5d8ae`. The §7 rewrite is `f7bbc492f09b84923a091e4544ec9a70a091682b`, tree `39e742b2d9a0f687351fe68ee91f1502386c96dc`, with the same Common README blob as `c20b3f45`. The later commit `886c6cae` repairs §7.1 and §7.3. Cross-model review is not independent human peer review. Finite computations establish finite facts only. No Lean claim is made. No benchmark status changes. Nothing here bears on the digits of the unpartitioned constants ln 3, ln 2 or π. Sections 1–6 and the printed finite-evidence glosses are under separate repair and are not re-proved here.*

[Dispatch C](../../docs/phase85-dispatch.md#c--one-labelling-for-ln-2-ln-3-and-π) · [C/D brief](../../docs/phase85-common-series.md) · [Common note](../../notes/phase85/Common/README.md) · [C complexity review](C-complexity.md) · [C review](C-review.md) · [A note](../../notes/phase85/Efficient/README.md) · [A complexity review](A-complexity.md) · [A method review](A-review.md) · [Mixed note](../../notes/phase85/Mixed/README.md) · [D complexity recheck](D-complexity-recheck.md) · [LS-39](../../notes/phase84/Computable/README.md)

## 0. Verdict

The rewritten §7 now specifies a total ordinary C-marginal selector. Its restoration domain, precision rule, stage-18 exhaustive budget, stage-216 potential budget, bit count and A/C/D coverage match the repairs required by the two earlier reviews. I found no failed implication in the selection, precision or counting argument. The deterministic normality passage still cites Lemma 3.1 and the deterministic steps of Theorem 4.1; those sections are outside this recheck.

| # | Claim at `886c6cae` | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | Common README at `f7bbc492` and `c20b3f45` is the rewrite; `886c6cae` then repairs §7.1 and §7.3 only | **Succeeds** | §1 |
| 2 | §7.4 is a total deterministic algorithm with one label per positive odd `m` | **Succeeds** | §2 |
| 3 | Restoration is restricted to zero centre, nonzero integer frequency, bounded height and a witnessed disagreement (C-review §4) | **Succeeds** | §3 |
| 4 | Precision uses source-dependent boxes and a cutoff valid for `b^n < q^{3N}`, including clock 5 | **Succeeds** | §4 |
| 5 | Exhaustive search is total, uses rational scores, and has true centered sums `≤ 2N/r` from stage 18 | **Succeeds** | §5 |
| 6 | Potential budget `6480 T' K r^2 < N` holds from stage 216 for the marginal list | **Succeeds** | §6 |
| 7 | Stage cost `N^{7+o(1)}` and cold cost `m^{7+o(1)}` | **Succeeds** as a paper count | §7 |
| 8 | A does not cover `q = 2,5`; D §6 covers every fixed C-marginal test once `K ≥ 5`; C §7.4 scores no mixed or periodic test | **Succeeds** | §8 |
| 9 | The three selectors are different algorithms; identity of labels is unproved | **Succeeds** | §8 |
| 10 | Finite C checker, ordinary and optimized modes | **Pass**, finite only | §9 |
| 11 | Practical runtime at `r = 216`, digit extraction, Lean | **Not claimed** | Common §§7.4.8–7.4.9 |

**First failed implication:** none in the rewritten §7 algorithm, precision, budgets or bit count.

**First unreviewed dependency:** the pathwise restoration that §7.1 imports from Lemma 3.1, and the deterministic passage from shell sums to normality that cites Theorem 4.1. Those texts belong to §§1–6.

**Strongest defensible complexity statement.** The algorithm of §7.4.6 computes one label `λ(m)` in `m^{7+o(1)}` bit operations and `m^{2+o(1)}` workspace from a cold start. On that partition every fixed linear marginal test of one source, with nonzero integer frequency and a bounded nonconstant integer pattern, is eventually in the list, and the centered surrogate grid sums of the scored list are `o(N)`. Exhaustive search on the same one-source lists, with `K = max(3, ⌊r/6⌋)`, remains a total slower fallback of cost `exp(Θ(m log log m))`. One partition serving both C and D is D §6, not this C-marginal selector.

**Required repairs for the complexity claim:** none.  
**Nonblocking wording:** §10.  
**Precise next test:** implement §7.4 on an artificial shell with three clocks, `w = 2` and a nontrivial remainder, and compare every local forecast with exhaustive completion. Separately, freeze the syntactic tally of the marginal list as a checker whose only claim is the finite count.

## 1. Sources and identity

Worktree HEAD at the start of this recheck was the reviewed commit, clean.

| Path | `7e1bd0b8` | `f7bbc492` = `c20b3f45` | `886c6cae` |
| --- | --- | --- | --- |
| `notes/phase85/Common/README.md` | `82f636d09bd294f8844d734765d40ba5f6acdb81` | `db910799e910acc205fb5afdf5d0a7c0a5457b57` | `d400b15b7754bd55f5938eecc798c7722c876150` |
| `checker.py` | `9652afd824f5128f6aab8a52fc5210c17ef4be2e` | same | same |
| `expected_output.txt` | `fa912d7339e94c147006ff653e12989d4c71e678` | same | same |
| Common directory tree | | | `5e0a55a8fde12d1f547b34c53175cdcac498e1fc` |

`f7bbc492` writes the C-marginal selector in full and separates selectors from outputs. That is the repair of [C-complexity §9](C-complexity.md#9-hidden-assumptions-and-precise-repairs) items 1–8. `c20b3f45` carries the same Common README onto the integrated line. `886c6cae` then changes only `notes/phase85/Common/README.md`: Proposition 7.1 is restricted to witnessed disagreements, Proposition 7.2 is given a total rational score and the stage-18 elementary bound of C-review §4, the §7.4.7 consequence is restricted to linear nonconstant tests, and the D cost citation is updated to [D-complexity-recheck](D-complexity-recheck.md).

Efficient at this commit is still blob `1b7d787c9a369374eea0eb4f37beabf14f6ed730`. Mixed is blob `b4c798d19d5a959f5c14eac538c0f3562f6c174d`. Relative to the Mixed text counted by D-complexity-recheck, §6 differs only by the decoder clarifications already requested there: both fields of `(1,5)` are read, and an unknown tag or out-of-range field is malformed. The lists, clocks, windows, grids and precision rule used in the C/D comparison are unchanged.

## 2. Totality and determinacy

Every branch of the written algorithm has exactly one result.

* **Index.** `λ(1) = 0`. For odd `m > 1` the shells `1` through `R = ⌊log_3 m⌋` are rebuilt in order. The queried slot is not an input to the stage list, so repeated queries agree.
* **Schedule.** `K = max(3, ⌊r^{1/3}⌋)` uses integer cubes and `w = ⌊K/3⌋`. Independent roots give `w = 1` for `1 ≤ r < 216` and `w = 2` first at `r = 216`. Those shells write `N` zeros. The same facts held through `r = 5000`.
* **List.** Sources, bases, frequencies, dimensions, templates and restrictions are finite and ordered. Template failures become the zero function. Constant restrictions remain in the scored list.
* **Cuts.** The scan is the integer test `q^N ≤ b^n < q^{3N}`. Then `s_q = max{i : q^i ≤ N}` and `B_n` is the largest even `B` with `q^{s_q+B} ≤ b^n`. Retention is `l_n ≥ N` and `u_n < E`. Every comparison is an integer-power comparison.
* **Phase.** The turn is an exact rational, reduced by floor, including negative turns. The angle uses a dyadic `D`, a Machin approximation of `π` for the exponential only, and a Taylor polynomial with componentwise floors. No transcendental comparison is used.
* **Forecasts.** Each retained start reads at most eight current blocks. Completions of a lower straddler stay fixed; an upper straddler is permuted in full and read through `u_n`. If `s_n = t_n`, the observation is already known at the lower field and both endpoint rules give zero.
* **Selection.** Every candidate is scored by an exact rational potential. Ties go to the lexicographically first permutation. History is a stored tape. The recursion `λ(·)` is never called while scoring.

The exhaustive fallback of §7.3 is likewise total: empty lists score zero, every tuple is scored by the maximum squared rational centered surrogate, and the lexicographically first minimizing tuple is chosen.

## 3. Restoration domain

C-review §4 recorded that the previous Proposition 7.1 failed on the zero restriction: every truncated phase and lower mean equals 1, so every centered sum vanishes while the sum of moduli is asymptotic to `2N/α`.

The repaired proposition fixes a source, a base, a nonzero integer frequency `h`, a positive height bound `H` and centre zero. It applies only to a scalar integer restriction of height at most `H` with two distinct values among the current labels. The second sum is `o(N)` uniformly over those restrictions, histories and prefixes. An infinite nonconstant pattern is covered once the width exceeds two labels with different values. There is no common onset over all patterns. Constant restrictions may be scored and do not admit the restoration. Nonlinear restoration is deferred to the separated-derivative stratum of §5.

The potential-selector consequence in §7.4.7 now matches that domain: linear marginal tests, nonzero frequency, bounded nonconstant pattern, fixed height and a fixed witnessed disagreement. The exhaustive proof restores means on the same nonconstant strata.

The zero-restriction example is the correct negative control. Scoring a constant test remains compatible with a vanishing centered sum; it does not restore the uncentered Weyl sum.

## 4. Precision

The previous transfer inherited A's cutoff `D r 3^{3N}(1+G) ≤ 3^t` and the ternary box of radius `K`. Both fail on the common law.

* On clock 5, `b = 5` and `n = 3N-1` is a retained start, and `5^{3N-1} > 3^{3N}`. At `r = 216` the first such `n` is already at least `N` and strictly less than `3N`.
* A constant height-`K` input at 5 has magnitude up to `4K`, because `T_5 = 4`.

Section 7.4.4 now uses source-dependent radii `R_2 = 2K`, `R_3 = K`, `R_5 = 4K`, endpoints `ln 3`, `ln 2` and `π`, and the cutoff

```math
T_q\, D\, r\, q^{3N}(1+G) \le q^t.
```

Retention gives `b^n < q^{3N}`, so the turn error against the true endpoint is below `1/D` along the box segment. For `q = 3` and `T_3 = 1` this is A's ternary rule. A linear projection does not contain the endpoint, and its slot sum through `u_n` is already an exact rational. The five-term surrogate error remains `13/D`, with `|Ẑ_n| ≤ 2`.

At `r = 216`, `D = 2^{20}` and `G = 1`, the least cutoffs are `t_2 = 3N+30`, `t_3 = 3N+19` and `t_5 = 3N+14`. The angle length is `J = 5` and the Taylor degree is `k = 28`. The same `D ≥ 4096 r` is used by the exhaustive search. After centering, fewer than `5N` starts cost at most `130 N/D`. Comparing the rounded minimizer with a good tuple costs that error twice. Then `260 N/D ≤ 260 N/(4096 r) < N/r`, so a true centered bound `N/r` becomes `2N/r`.

The `q = 3` third of the C-marginal list is A's list, test for test: the same cuts `s_3 = r`, weights, templates, radius `K`, grid, `D` and cutoff. Restricting §7.4 to that third recovers A's selector. The full C selector adds the other two sources to the potential.

## 5. Stage 18 and the exhaustive budget

Proposition 7.2 uses `K = max(3, ⌊r/6⌋)`, so `5^{2K} ≤ √N` from stage 18. That mesh inequality held for every `18 ≤ r ≤ 3000`. The LS-39 width `⌊r/4⌋` is correctly rejected at `q = 5`.

The union bound uses the source-specific stride of Lemma 2.1(7) and `α ≥ log_5 2 > 3/7`, hence exponent at least `N/(2600 K r^2)`. The displayed majorant is

```math
\log P_r \le \log 48 + 2r\log 3 + 4\log r + r^3/72
< r^3/40 < N/(2600 K r^2).
```

At `r = 18` the first three terms equal `54.983 < 3.2 · 18 = 57.6`, the majorant equals `135.983`, `r^3/40 = 145.8`, and `N/(2600 K r^2) = 153.300`. The ratio of the first three terms to `r` decreases. Also `240 · 3^{18} = 92980917360 > 2600 · 18^6 = 88431782400`, and `3^r/r^6` increases for `r ≥ 18`. The two inequalities `majorant < r^3/40 < N/(2600 K r^2)` held for every `18 ≤ r ≤ 2000`. The actual three-copy `ln P_r` and the checker's larger `3^d` majorant both stayed below the threshold for every `18 ≤ r ≤ 700`. The checker still tests only that finite range; the elementary bound is what justifies every later exhaustive stage.

The search enumerates `(w!)^Q` current tuples. With `w ≍ r/18` this is bit length `Θ(N log r)`, hence `exp(Θ(m log log m))` at the odd index `m`. That is the exhaustive strategy named by the dispatch.

## 6. Stage 216 and the potential budget

The ordinary window has length `3K` and block starts `2w` apart, so at most `⌈3K/(2w)⌉ ≤ 8` hidden blocks. This count is independent of `α`. Completions are `(w!)^8`.

A block changes a forecast only on an `x`-interval of length `3K+2`, so at most `(3K+2)/α_min + 1 ≤ 9K` starts of one test are affected, for `K ≥ 3`. The comparison held for every `3 ≤ K ≤ 5000`, with worst ratio `0.983` at `K = 3`. A's `8K` fails at `K = 3,4,5` on this slow clock and holds for every `6 ≤ K ≤ 5000`. The first nontrivial cube-root stage has `K = 6`, so `8K` would already cover those stages. The written `9K` remains the safe bound.

Then `|ΔM| ≤ 36K`, each potential step costs at most `1296 T' K^2`, and `Q ≤ 5N/K` gives the leaf bound `6480 N T' K`. The list is three copies of the one-source family:

```math
T_r = 6 r^2 (r-1) S_1, \qquad S_1 = \sum_{d=1}^K (2K+1)^{dw}, \qquad T' \le (32r+1) T_r.
```

At `r = 216`, `K = 6`, `w = 2`, `m_r = 1`:

```math
S_1 = 23436764200590, \qquad 3S_1 = 70310292601770,
```

```math
T_r = 1410570715000117881600, \qquad T' = 9751275352795814915500800,
```

```math
6480\, T' K r^2 = 17688669951198415102322895028224000,
```

and `N = 3^{216}`, so `log_10(lhs/N) = -68.81`. With `m_r = r+1` the value is `-66.47`. The mixed sum `Σ 3^d (2K+1)^{dw} = 17017869872577756` is larger by the factor `242.04` and is no longer the scored list. The checker's combined-list line remains a valid majorant: at `r = 216` its ratio is `-64.09`, matching the printed `-64.1`. Both the marginal inequality and the combined inequality held for every `216 ≤ r ≤ 2000`, worst at `r = 216`.

The displayed majorant `6480 T' K r^2 ≤ 1283040 r^6 K^2 (2K+1)^{Kw}` gives `g(216) = 80.7 < 216 ln 3 = 237.3` and `g'(216) = 0.143 < ln 3`, with `g'` decreasing through `r = 5000`. That is the tail inequality for every stage beyond 2000.

A retained start has `l_n ≥ N`, and block 1 starts at `N`. Every first-step forecast on a retained ordinary test therefore vanishes, and the lexicographic rule selects the identity for block 1. Any later difference of labels starts at block 2 or later.

The every-prefix error

```math
e_r = \sqrt{6480 T' K/N} + \frac4N\Bigl\lceil\frac{5N}{32r}\Bigr\rceil + \frac{130}{D}
```

is `< 2/r` for `r ≥ 216`, using the budget, `N ≥ 64 r` and `D ≥ 4096 r`. For `r < 216` every permutation is unique and every centered term vanishes.

## 7. Bit count

Schoolbook multiplication and long division remain the arithmetic model. `P_r` denotes a polynomial in `r`, and a factor `P_r^2` is absorbed into `P_r`.

| Work | Independent bound |
| --- | --- |
| Combined tests | `ln T_r = O(r^{2/3} log r) = o(log N)` |
| Scan integers | `b^n` with `n < 7N` has `O(N log r)` bits; the scan stops at `q^{3N}`, so `O(N)` bits suffice |
| One `(q,b)` cut scan | Incremental multiply by `b`, then even `B` by powers of `q`. `O(N^2 P_r)` bit operations, once per pair |
| Starts, hidden blocks, completions | `< 5N` retained starts; `≤ 8` hidden blocks; `(w!)^8 = N^{o(1)}` |
| Slot denominators | `O(N^2 log(K+239))` bits through `u_n < 3N`, including both Machin factors |
| One observation | `O(N P_r)` operations on `O(N^2 P_r)`-bit integers, hence `N^{5+o(1)}` |
| Visits | `≤ 50 N^2 T' (w!)^9 / K = N^{2+o(1)}` |
| Stage | `N^{7+o(1)}` bit operations and `O(N^2 P_r)` workspace |
| Cold query | Geometric sum over shells `1` through `R` gives `m^{7+o(1)}` time and `m^{2+o(1)}` workspace |

At `r = 216` the displayed visit bound is `10^{234.7} = N^{2.28}`, so the `o(1)` is not small at the first nontrivial stage. No practical runtime is claimed.

The following exponential processes remain absent from Proposition 7.3: enumeration of `(w!)^Q` shell tuples, averaging over every unrevealed block of the current shell, recursive evaluation of `λ` while scoring, adaptive precision search, and unreduced pairwise products of slot denominators. Periodic windows scored with the ordinary eight-block bound would be invalid; C §7.4 does not score them.

The note's observation count is one source per test, with `d ≤ K` coordinates. That matches the rewritten list. History is `O(N log(r+1))` bits. Tests, prefixes and completions may be streamed.

## 8. A/C/D coverage

The comparison table matches the actual notes at this commit.

| Item | A | C-marginal | D §6 |
| --- | --- | --- | --- |
| Series | ternary ln 2 | one source `q ∈ {2,3,5}` per test | mixed radices in `[2,K]`, periodic totals |
| Clock | `q = 3`, `α > 1/2` | source clock, `α ≥ log_5 2` | minimum assigned radix |
| Window | ordinary width `K` | ordinary width `K` | ordinary `L = K`; periodic `L = MK` |
| Hidden blocks | `≤ 8` | `≤ 8` | `≤ 8` ordinary; 27 in D's `r = 216`, `M = K = 6` example |
| Scan / starts | `n < 6N`, `≤ 4N+1` | `n < 7N`, `< 5N` | `0 ≤ n ≤ 3NK` |
| Changed starts | `8K` | `9K` | `4K^3` |
| Grid | `32r+1` | `32r+1` | `r+1` |
| Precision | `3^{3N}` | `q^{3N}` with `T_q` | `K^{3N} 2^{-h}` |

A's list contains no test for `q = 2` or `q = 5`. The C-marginal list contains every fixed one-source test eventually. D §6's ordinary list, with all inputs on one radix `q ∈ {2,3,5}`, contains the corresponding marginal test once `K ≥ 5`. That holds from `r = 125`, hence at every nontrivial C stage. The Machin pair is the signed-pair convention at 5. The C-marginal list contains no mixed row and no periodic test. Scoring it leaves D's mixed and periodic tests uncontrolled.

The withdrawn sentence "A's selector extended to D's list is, in effect, D §6" is absent. At `r = 216`, `M = K = 6`, a periodic window of width 36 has crude block count `1 + 3L/(2w) = 28`, and D's retained interval contains 27 block starts. A's eight-block bound is unavailable there.

The three potentials use different lists, clocks, windows, grids, precision rules and scores. Different rules do not exhibit an index at which the labels differ. Through `r = 215` every permutation is the identity, so all three selectors give label 0 on every odd `m < 3^{216}`. The toy of §7.5 remains an artificial comparison: the greedy winners for lists A and C are both `011010`, the exhaustive winners differ, and the CD greedy winner is `001100`. The toy A list is not Package A's algorithm, the toy C list is not §7.4, and the toy CD list is not D §6.

One partition serving C and D is D §6. The C-marginal count `N^{7+o(1)}` is not a count for D §6.

## 9. Hail replay

Host `Hail`, Linux 7.0.0-43-generic, Python 3.14.4, isolated directory `/tmp/p85-Ccxr.EX1KKj9Y` created under umask 077 and removed afterwards. The checker and expected-output files were the LF blobs of the reviewed commit. SHA-256:

| File | SHA-256 |
| --- | --- |
| `checker.py` | `0fa26122810a1462e6e669442fb9b84201b0c3d6709235b602477125c83365fc` |
| `expected_output.txt` | `70df03d555d774533f22eb3d7876797b153e43ca5af1bd83cc91c0303c843360` |

```sh
python3 -I -B checker.py > plain
python3 -I -B -O checker.py > opt
cmp plain opt && cmp plain expected_output.txt
```

Both modes exited 0. The outputs were identical, 20 LF lines, 3152 bytes, and matched the expected file. Output SHA-256 `70df03d555d774533f22eb3d7876797b153e43ca5af1bd83cc91c0303c843360`. The printed check count is 591604. The checker uses `require` rather than `assert`, so optimized mode still tests the same predicates.

The checker certifies finite schedule, cut, mesh, budget and toy facts. It does not implement the §7.4 selector, does not evaluate a genuine shell at `r = 216`, and does not prove the asymptotic bit bound. Its budget line is still the combined `3^d` list. That line majorizes the marginal list. The exact marginal values in §6 were recomputed from the displayed formulas.

An independent integer audit on Hail, ordinary and optimized modes, rechecked the schedule through `r = 5000`, the `9K` and `8K` change bounds, the exact marginal and combined budgets through `r = 2000`, the `g(r)` tail, the visit bound at `r = 216`, the projection cutoffs, `J` and `k`, the stage-18 elementary inequalities through `r = 2000`, the three-copy and checker union bounds through `r = 700`, the exhaustive mesh through `r = 3000`, and the clock-5 failure of the ternary cutoff. Both modes agreed. Audit script SHA-256 `82e1336ac5773d524eab3be53a0ac0dbefe52f7c73b177ab131081e8353a9ebf`; output SHA-256 `b42c2aec5b3c18d0021174baf7af123fed0e32d07b50d747642df60d22c08720`. Those checks are finite illustrations of the inequalities used above.

C-review §5 asked for repairs to printed checker glosses, including the weight identity, the decimal residuals and the geometry-case interpretation. Those belong to the separate finite-evidence repair. This recheck uses the checker only as a finite control and does not treat its printed sentences as a proof of §7.

## 10. Remaining items

None of the following blocks the complexity, totality, precision or budget verdict.

1. **Nonblocking.** The §7.3 verdict still says that the exhaustive labelling serves every fixed marginal test of the list, and Theorem 4.1's conclusions for every pattern whose restriction is in the list. The proof restores means only on the nonconstant strata of §7.1. Align the verdict with that domain.
2. **Nonblocking.** The §7.2 cost-status cell still says that the D review counted the earlier Mixed text, not blob `36dafec7`. Section 8 still asks for a dedicated review of that blob. At this commit Mixed is blob `b4c798d1`, and [D-complexity-recheck](D-complexity-recheck.md) has already accepted the repaired §6 count. The coverage facts used above remain true of the current Mixed §6.
3. **Nonblocking.** Section 7.4.7 still writes the vanishing of centered terms for `32 ≤ r < 216`. Proposition 7.3 already covers every `r < 216`.
4. **Nonblocking.** The forecast table does not separately name `s_n = t_n`. Both matching rows give zero.
5. **Dependency.** A later change to Lemma 3.1 or Theorem 4.1 in the separate §§1–6 repair would require a fresh look at the restoration sentences of §7.1 and §7.4.7. It would not change the bit count of the written selector.
6. **Next test.** The miniature requested by C-complexity, comparing every local forecast of the completed three-clock selector with exhaustive completion, has still not been done. The present checker does not implement that selector.

## 11. Evidence labels

| Label | Contents |
| --- | --- |
| **Paper proof** | Totality, restoration domain, precision, stage-18 and stage-216 budgets, bit count, workspace, cold-history and A/C/D coverage in §§2–8 |
| **Finite certificate** | Hail replay of `checker.py` in ordinary and optimized modes; independent schedule, budget, cutoff, change-bound and union-bound audit |
| **Open** | A genuine label computation at `r = 216`; identity or difference of `λ_A`, `λ_C` and `λ_D`; Lean verification of the selection; the separate review of Common §§1–6 |
| **Not claimed** | Normality of ln 3, ln 2 or π; polynomial time in the binary length of `m`; mixed or periodic control from C §7.4; practical runtime |

Prepared as an independent complexity recheck of commit `886c6cae3bd29a65bad0a7a1a8eb45eed9d21ae2`, including the rewrite `f7bbc492f09b84923a091e4544ec9a70a091682b` and the subsequent §7.1 and §7.3 repairs. Cross-model review is not independent human peer review.
