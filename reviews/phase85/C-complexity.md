# Phase 85 · C · Independent complexity review of the common labelling

*Complexity review of Package C, with the bit-cost audit of [`notes/phase85/Common/README.md`](../../notes/phase85/Common/README.md) §7. Cross-model review is not independent human peer review. Finite computations establish finite facts only. No benchmark status changes. Nothing here is a normality statement for the unpartitioned constants ln 3, ln 2 or π.*

**Reviewed commit:** `7e1bd0b80828521b041e8f3f13ef420e5974786b`  
**Tree:** `3b62471a46a0632d52359216348ae2328b105f2f`  
**Parent:** `3c07d532ed63096017c14bbb836e96fa2e37abb5`  
**§7 source also read at:** `12056beda8569cbd242cf9d53b4fb98d3bb521a2`, tree `bf61cfcb067827eb22e3f9e6561d2f4ff8683690`  
**Common blobs, identical at both commits:** README `82f636d09bd294f8844d734765d40ba5f6acdb81` · checker `9652afd824f5128f6aab8a52fc5210c17ef4be2e` · expected output `fa912d7339e94c147006ff653e12989d4c71e678`  
**Actual Efficient at the reviewed commit:** README `1b7d787c9a369374eea0eb4f37beabf14f6ed730`  
**Actual Mixed at the reviewed commit:** README `36dafec7965a0ebce4ecafdeb7fcbd147a252103`  
**Worktree HEAD at start:** the reviewed commit.  
**Sources:** [`docs/phase85-dispatch.md`](../../docs/phase85-dispatch.md) §C and the independent-review prompt · [`docs/phase85-common-series.md`](../../docs/phase85-common-series.md) · [`docs/phase85-potentials.md`](../../docs/phase85-potentials.md) · Common, Efficient and Mixed notes · [A complexity review](A-complexity.md) · [A method review](A-review.md) · [D complexity review of the earlier Mixed text](D-complexity.md) · [LS-39](../../notes/phase84/Computable/README.md) · [LS-42](../../notes/phase84/Transfer/README.md).

The Common note at `12056bed` and at `7e1bd0b8` is the same blob. Efficient and Mixed at `7e1bd0b8` are the later texts: A records an accepted bit-cost review and a method review, and D §6 is the revised selector with ordinary width `L = K` and periodic width `L = MK`. This review counts those actual notes.

## 0. Verdicts

| Claim | Verdict | Evidence |
| --- | --- | --- |
| Common §7 at `12056bed` matches `7e1bd0b8` | **Accept** | Identical Common blobs |
| Finite C checker, ordinary and optimized modes | **Pass**, finite only | Hail replay, §8 |
| Combined C list has size `N^{o(1)}` | **Accept** | Paper count + exact `r = 216` tally |
| Ordinary hidden blocks stay `≤ 8`, completions `(w!)^8` | **Accept** for ordinary windows of width `K` | Window length `3K`, starts `2w` apart |
| Affected starts `≤ 9K` on `α ≥ log_5 2` | **Accept** | Paper interval count; finite max ratio `8.847` at `K = 3` |
| Potential constants `1296 T' K^2` and `6480 N T' K` | **Accept** | `|ΔM| ≤ 36K`, `Q ≤ 5N/K` |
| Budget `6480 T' K r^2 < N` for `216 ≤ r ≤ 2000` | **Accept** as a finite check of that range | Exact integers; worst `r = 216`, `log_10(lhs/N) = -64.09` |
| Stage `N^{7+o(1)}` and cold `m^{7+o(1)}` for a completed C-marginal selector | **Accept after the repairs in §9** | Independent bit count, §2–§4 |
| Written §7.4 is already a determined algorithm | **Fail** | A's selector uses clock 3, ternary weights, `α > 1/2` and precision `3^{3N}` |
| A's list covers `q = 2` and `q = 5` | **Fail**, as C already records | Efficient §1 is the ternary logarithm series |
| Revised D §6 covers every fixed C marginal test eventually | **Accept** for zero background, once `K ≥ 5` | Mixed §6 ordinary list, one radix, height `K` |
| C §7.4 list covers revised D §6 | **Fail** | No mixed clocks for every radix in `[2,K]`, no periodic `L = MK`, grid `32r+1` rather than `r+1` |
| “A's selector extended to D's list is, in effect, D §6” | **Fail** | Different windows, grids, precision, completions and change counts |
| A, C and D selectors are different algorithms | **Accept** | Distinct lists, clocks, scores and precision rules |
| A, C and D already produce different labels | **Fail** as a proved output claim | Different rules do not exhibit an index; the toy greedy winners for lists A and C coincide |
| Exhaustive combined search costs `exp(Θ(m log log m))` | **Accept** | `(w!)^Q` with `w ≍ r/18` on `K = ⌊r/6⌋` |
| Practical runtime at `r = 216`, digit extraction, Lean | **Not claimed** | Common §§7–8 |

**First failed implication.** Section 7.2–7.4 treats distinct scoring lists as already distinct partitions, and treats A's greedy selector as transferable by replacing the test count. The first missing step is a complete common-clock algorithm: source-dependent cuts `s = ⌊log_q N⌋`, weights `a_{q,m}`, endpoints, and a precision rule valid for `b^n < q^{3N}`.

**Strongest defensible complexity statement.** There is a total zero-background algorithm, obtained by running A's quadratic selector on the three ordinary clocks `q ∈ {2,3,5}` with C's cuts, C's weights, ordinary windows of width `K`, at most eight hidden blocks, and a precision rule whose tails dominate `5^{3N}`, that outputs one label `λ(m)` in `m^{7+o(1)}` bit operations and `m^{2+o(1)}` workspace. On that partition the ordinary centered grid sums for the C-marginal list are `o(N)` for each fixed test of that list. This partition is the one produced by that completed selector. Revised D §6 is a second algorithm, with its own list and windows; its cold cost remains polynomial in the numerical index by a separate count, and C §7.4 does not supply that count. Exhaustive search on the combined list remains a valid slower fallback of cost `exp(Θ(m log log m))`.

**Required repairs:** §9.  
**Precise next test:** after those sentences are written, implement the completed C-marginal selector on an artificial shell with three clocks, `w = 2` and a nontrivial remainder, and compare every local forecast with exhaustive completion. Separately, freeze the syntactic tally of the combined list as a checker whose only claim is the finite count.

## 1. What §7 actually specifies

Section 7 uses the cube-root schedule `K_r = max(3, ⌊r^{1/3}⌋)`, `w_r = max(1, ⌊K_r/3⌋)`, except for the exhaustive fallback, which uses `K_r = max(3, ⌊r/6⌋)`. Independent integer roots give `w = 1` for `1 ≤ r < 216` and `w = 2` first at `r = 216`. Also `K ≤ r/6` from `r = 18`. These facts were rechecked through `r = 5000`.

The ordinary observation clock is source-dependent:

```math
x = n \log_q b,\qquad s = \lfloor\log_q N\rfloor,\qquad
B_n = 2\lfloor(x-s)/2\rfloor,\qquad l_n = B_n-2K,\qquad u_n = B_n+K.
```

For `q = 5` and `b = 2` one has `α = log_5 2 ≈ 0.4307 < 1/2`. A's scan bounds `4N+1` and `6N`, A's change bound `8K`, and A's restoration constants therefore belong to the ternary clock. C correctly replaces the start scan by `n < 7N` and the start count by a number `< 5N`, because `3/α_min < 7` and `2/α_min < 5`.

Proposition 7.3 then says: run A's greedy selector with the combined list

```math
T_r^{\mathcal C}
= 2r(r-1)m_r\, r \sum_{d=1}^{K} 3^d (2K+1)^{dw},
\qquad
T' = (32r+1)T_r^{\mathcal C}.
```

A's written selector still uses `α = log_3 b`, cuts with `s = r`, weights `2/(m 3^m)`, templates in `(ℓ, x_1, …, x_d)`, and the cutoff `D r 3^{3N}(1+G) ≤ 3^t`. Those four items are part of the algorithm. Replacing only `T_r` leaves the selector on the ternary series.

The factor `3^d` assigns each of `d` inputs to one of the three clocks, including mixed assignments. A purely marginal list would be three copies of A's family, with factor `3` rather than `3^d`. At `r = 216` the mixed sum is `S = 17017869872577756` and the three-marginal sum is `70310292601770`, a ratio `242.04`. Both remain `N^{o(1)}`. Mixed assignments still need a clock rule and a mixed mean bound. Lemma 3.1 restores one source at a time.

## 2. Independent tally of every combinatorial cost

Write `P_r` for a polynomial in `r`, allowing the degree to increase between rows. Then `P_r = N^{o(1)}`. Schoolbook multiplication and long division are the arithmetic model.

| Factor | Independent bound | Why it stays `N^{o(1)}` or polynomial |
| --- | --- | --- |
| Schedule | Integer powers and cube roots | `P_r` work |
| Combined tests `T_r^{\mathcal C}` | Displayed product, including `3^d` | `Kw log(2K+1) + K log 3 = O(r^{2/3} log r) = o(log N)` |
| Centres | `m_r = 1` on the zero-background algorithm; the budget check uses `m_r = r+1` | Either choice is `N^{o(1)}` |
| Grid | `32r+1` lengths, as in A | Polynomial in `r` |
| Ordinary hidden blocks | `⌈3K/(2w)⌉ ≤ 8` | Independent of `α` |
| Completions | `(w!)^8` | `log(w!) = O(r^{1/3} log r) = o(log N)` |
| Trials | `w!` | Same exponent |
| Steps | `Q ≤ 5N/K = O(N)` | Linear in `N` |
| Starts per test | `≤ 2N/α_min + 1 < 5N`, scan `n < 7N` | Linear in `N` |
| Affected starts | `≤ (3K+2)/α_min + 1 ≤ 9K` for `K ≥ 3` | Linear in `K` |
| `|ΔM|` | `≤ 36K` | Modulus `4` times `9K` |
| Potential step | `≤ 1296 T' K^2` | Square of `36K` |
| Final potential | `≤ 6480 N T' K` | `Q · 1296 T' K^2` |
| Phase visits | `N^{2+o(1)}` | Steps, trials, grid, tests, starts, completions |
| Periodic D windows | `O(K)` hidden blocks, `(w!)^{O(K)}` | Still `N^{o(1)}`, and outside C §7.4 |

At `r = 216`, `K = 6`, `w = 2`, `m_r = 217`:

```math
T_r^{\mathcal C} = 74086809098474110119068160,
```

```math
T' = 512162111297751523253118190080,
```

```math
6480\, T' K r^2 = 929054530867842960278734110905362022400,
```

and `N = 3^{216}`. The budget holds, with `log_10(lhs/N) = -64.09`, matching the note's displayed `-64.1`. The same inequality held for every `216 ≤ r ≤ 2000` with `m_r = r+1` and with `m_r = 1`. The worst ratio was at `r = 216` in both cases.

The change bound `9K` is the uniform statement for `K ≥ 3`. Direct comparison of `(3K+2)/α_min + 1` with `9K` succeeded for every `3 ≤ K ≤ 5000`. A's `8K` fails at `K = 3,4,5` on this slow clock and holds for every `6 ≤ K ≤ 5000`, with worst ratio `0.988` at `K = 6`. The first nontrivial cube-root stage has `K = 6`, so `8K` would already cover those stages. The written `9K` remains the safe bound for the miniatures as well.

A retained start has `l_n ≥ N`, and the first block starts at `N`. Every first-step forecast on a retained ordinary test therefore vanishes, and the lexicographic rule selects the identity for block 1. Any later difference of labels, if it occurs, starts at block 2 or later.

## 3. Bit lengths, precision, coefficients and previous stages

| Work | Independent bound |
| --- | --- |
| Cut integers `b^n`, `n < 7N`, `b ≤ r` | `O(N log r)` bits. The note's `O(N)` bits is short by `log r` and does not change the exponent |
| One `(q,b)` cut scan | Incremental multiply by `b`, then even `B` by powers of `q`. Polynomial in `N`, absorbed by `N^{7+o(1)}` |
| Slot denominator product through `u < 3N` | `O(N^2 log(K+239))` bits, including both Machin factors |
| Endpoint sums through cutoff `t = O(N)` | `O(N^2 P_r)` bits |
| Linear observation | Exact rational slot sum, then the angle. Coefficients `|c_i| ≤ K` and frequencies `|h| ≤ r` add `P_r` bits |
| Nonlinear observation | `d ≤ K` coordinates, unary templates of length `O(log r)`, source-specific endpoints `ln 3`, `ln 2`, `π` |
| One schoolbook multiply of `O(N^2 P_r)`-bit integers | `O(N^4 P_r^2)` bit operations |
| One observation | `N^{5+o(1)}` bit time, including three source products or `d` coordinates |
| Scores | Common denominator dividing `D(w!)^8` on ordinary windows; numerators `O(log N + log(w!) + log(T'+1))` bits |
| Stage bit time | `N^{2+o(1)} · N^{5+o(1)} = N^{7+o(1)}` |
| Stage workspace | `O(N^2 P_r)` bits, streaming tests, prefixes and completions |
| Earlier labels | `O(N log(r+1))` bits |
| Cold query | Rebuild shells `1` through `R = ⌊log_3 m⌋`. Geometric sum gives `m^{7+o(1)}` time and `m^{2+o(1)}` workspace |

A's cutoff `D r 3^{3N}(1+G) ≤ 3^t` is valid for ternary observations with `b^n < 3^{3N}`. On the common law one has only `b^n < q^{3N}`, and `q = 5` forces a larger threshold. A completed C selector needs a precision rule whose tails dominate `5^{3N}`, or D's rule with `2^{-h}` and `K^{3N}`. For purely linear tests the slot sum through `u_n` is already an exact rational, and the remaining approximation is the angle. Nonlinear templates still need the source endpoint and the `q`-dependent tail.

The note's observation sentence, “a sum over three sources of slot terms”, undercounts a template with `d ≤ K` inputs. The extra factor `K` is `N^{o(1)}`. Unreduced common denominators remain essential: pairwise products of unrelated slot denominators would double bit length repeatedly.

History is read from the stored tape. A recursive call to `λ` while scoring a trial is absent from the stated method. Tests may be streamed by mixed-radix counters. Completions may be streamed. No table of all `(w!)^Q` leaves is required for the potential selector.

A query `λ(m)` rebuilds every earlier shell. Stages with `w = 1` write `N` zeros. The queried slot is not an input to the stage list, so repeated queries agree.

## 4. Exhaustive fallback

Proposition 7.2 uses `K = max(3, ⌊r/6⌋)` so that `5^{2K} ≤ √N`. Then `w = ⌊K/3⌋ ≍ r/18`. Enumerating `(w!)^Q` current tuples has bit length `Θ(N log w) = Θ(N log r)`. At numerical index `m` one has `N ≤ m` and `log r = Θ(log log m)`, hence bit time `exp(Θ(m log log m))`. This is the exhaustive strategy named by the dispatch.

The union-bound constant satisfies

```math
\frac{α_{\min}^2}{16(5+α_{\min})^2} > \frac1{2600}.
```

The independent comparison `ln P_r < N/(2600 K r^2)` held at `r = 18, 36, 100, 216`, and the same inequality is the checker's predicate through `r = 700`. The checker majorant uses the largest dimension term and an extra factor `r` for the sum over dimensions. That majorant is an upper bound on `ln P_r`.

The exhaustive list uses LS-39 caps `d ≤ r` and heights `≤ r`, times `3^d` assignments. Coverage of growing heights is the LS-39 quantifier, distinct from the cube-root potential list.

## 5. A+C compatibility with the actual Efficient note

Actual Package A at `7e1bd0b8` computes one label function for the ternary weights `2/(m 3^m)`. Its tests use bases `2 ≤ b ≤ r`, frequencies `1 ≤ |h| ≤ r`, one clock `3`, `α = log_3 b > 1/2`, templates over `ℚ(ln 2)`, grid `32r+1`, at most eight hidden blocks, and at most `8K` changed starts. The accepted A complexity review covers that ternary algorithm.

That list contains no test for `q = 2` or `q = 5`. A's restoration in Efficient §§5–6 is the ternary mesh. Running A's written selector therefore produces A's partition, with A's scores. It does not score C's other two series.

C and A share the cube-root schedule, the block shape, exact centering, local forecasts and quadratic minimization. Through `r = 215` every permutation is the identity, so the labels agree on every odd `m < 3^{216}`. From `r = 216` the scores can differ. Agreement of the schedule is the common input. It does not identify the outputs.

C §7.4's proposed common algorithm is a third object: A's potential method on a three-clock list. Compatibility of A with C is the following interface.

1. Keep A's schedule and block shape.
2. Replace A's ternary cuts, weights, endpoints and precision by C's source-dependent data.
3. Score the combined ordinary list, or score D §6 if mixed and periodic tests are required.
4. Restore means by Lemma 3.1 on each source, rather than by A's ternary mesh.

Until those replacements are written as the algorithm, “run A's greedy selector with the combined list” is an incomplete transfer.

A's method review at this commit accepts Efficient §§1–3 and §§5–7 with minor revisions. Common §7.4 still says that A has no separate method verdict. That sentence is stale relative to `7e1bd0b8`. It was accurate at `12056bed`, which does not contain `reviews/phase85/A-review.md`.

## 6. Coverage under revised D §6, and C+D compatibility

Revised Mixed §6, blob `36dafec7` at the reviewed commit, lists:

- bases `2 ≤ b ≤ r` and dimensions `1 ≤ d ≤ K`;
- each input a radix in `[2,K]` and entries in `[-K,K]` on every label below `w`;
- the minimum assigned radix as clock;
- ordinary tests with `L = K`, logarithm weights, and both conventions at 5;
- periodic tests with `1 ≤ p,M ≤ K` and `L = MK`;
- the first `r` binary strings as templates, including endpoint codes `(0,h)` and `(1,5)`;
- grid lengths `⌊j'A/r⌋` for `0 ≤ j' ≤ r`;
- precision with `K^{3N}` and `2^{-h}`.

C's zero-background marginal test is a source `q ∈ {2,3,5}`, a base, a frequency, a height, and a restriction of a pattern. Once `K ≥ 5`, which holds from `r = 125` and therefore at every nontrivial selection stage, the ordinary D list with all inputs on that one radix contains the corresponding linear test, eventually for each fixed height, base, frequency and template. The Machin pair is the signed-pair convention at 5. This supports C §7.2's coverage sentence for C marginals, with the zero-background restriction of §7.

The same D list also contains mixed radices, radices up to `K`, and periodic tests. C's combined list `T_r^{\mathcal C}` contains none of the periodic tests and does not assign a minimum-radix clock to mixed rows. Scoring C's list therefore leaves D's mixed and periodic tests uncontrolled. Mixed §7 records the same interface: marginal scores do not supply the mixed-lift hypothesis.

C §7.2's sentence “A's selector extended to D's list is, in effect, D §6” fails against the actual Mixed note. D §6 uses ordinary windows of width `K` and periodic windows of width `MK`. At `r = 216`, `M = K = 6`, a periodic window of width `36` already admits more than eight hidden blocks; the crude count `1+3L/(2w)` is `28`. Completions become `(w!)^{O(K)}`. Changed starts become `O(K^3)`. The grid is `r+1` rather than `32r+1`. Precision uses `K^{3N}`. D §6 itself records that its scoring rules and windows differ from Package A, and that identical labels remain open.

The earlier D complexity review `D-complexity.md` counted Mixed at `dd80b387` / `990aa3e1`, blob `2d232e23`. That is the Mixed text present at `12056bed`. It is not the revised §6 at `7e1bd0b8`. C's comparison table in §6 still matches the common law, remainder and ordinary cuts. The deterministic-list comparison in §7.2 needs the revised D list.

One partition serving C and D is D §6, or any selector whose list contains D §6. C §7.4's `m^{7+o(1)}` count is a count for the C-marginal ordinary list. It is not a recount of D §6. D §6 still asks for its own complexity review. The polynomial order of a completed D selector is plausible from the revised bit-cost section, with `(w!)^{O(K)}` and `O(K^3)` changes, but that verdict is outside this C report except as an interface fact: C §7.4 does not inherit it.

## 7. Differing outputs versus different selectors

C §7.2 says that the three potentials differ, so the greedy minimizers differ, and that nothing makes A's partition D's partition. C7 and §7.5 then say that the partitions of A, C and D are in general different.

Different lists, clocks, windows and precision rules establish different selectors. They do not exhibit an index `m` at which `λ_A(m)`, `λ_C(m)` and `λ_D(m)` differ. Revised D §6 states that distinction explicitly.

The toy in Common §7.5 is an artificial shell `N = 27`, `K = 6`, `w = 2`, six free blocks, linear tests, floating-point scores, and a maximum prefix score rather than the quadratic potential. Its printed winners are:

| List | Exhaustive bits | Greedy bits | CD score of exhaustive / greedy |
| --- | --- | --- | --- |
| A (`q = 3` only) | `011010` | `011010` | `8.441 / 8.441` |
| C (`q = 2,3,5`) | `111001` | `011010` | `5.700 / 8.441` |
| CD (C plus two mixed rows) | `111001` | `001100` | `5.700 / 7.532` |

The greedy strings for lists A and C are the same. The greedy string for CD differs. The exhaustive strings for A and C differ. The score `8.441` against the CD minimum `5.700` shows that the A-list winner fails to control the CD list on this miniature. That is a coverage and control statement.

The toy A list is not Package A's algorithm: the toy uses common-law cuts and source weights, while Efficient uses the ternary clock. The toy CD list is not revised D §6. The toy therefore supports a finite combinatorial comparison of three miniature lists. It does not compute `λ_A`, `λ_C` or `λ_D` at a genuine stage.

The correct claim is: the three written selectors are different algorithms; a difference of actual labels is unproved; the miniature shows that adding mixed rows can change a greedy winner, and that an A-list winner can have a poor CD score.

## 8. Hail replay of the C checker

Host `Hail`, Linux 7.0.0-43-generic, Python 3.14.4, isolated directory `/tmp/p85-Ccx.vxGB5faB` created by `mktemp -d`. Files were copied from the reviewed commit. SHA-256:

| File | SHA-256 |
| --- | --- |
| `checker.py` | `0fa26122810a1462e6e669442fb9b84201b0c3d6709235b602477125c83365fc` |
| `expected_output.txt` | `70df03d555d774533f22eb3d7876797b153e43ca5af1bd83cc91c0303c843360` |

```sh
python3 -I -B checker.py > plain
python3 -I -B -O checker.py > opt
cmp plain opt && cmp plain expected_output.txt
sha256sum plain opt
```

Both modes exited 0. The outputs were identical, 20 LF lines, 3152 bytes, no carriage return, and matched the expected file. Output SHA-256 `70df03d555d774533f22eb3d7876797b153e43ca5af1bd83cc91c0303c843360`. Elapsed times were 4.97 s and 5.03 s. The checker uses `require` rather than `assert`, so optimized mode still tests the same predicates. The printed check count is 591604.

The checker certifies finite schedule, cut, mesh, budget and toy facts. It does not implement the §7.4 selector, does not evaluate a genuine shell at `r = 216`, and does not prove the asymptotic bit bound.

An independent integer audit on Hail rechecked the schedule through `r = 5000`, the `9K` change bound, the exact combined-list budget through `r = 2000`, the family size at five stages, the failure of `8K` at `K = 3,4,5`, the periodic block count at `r = 216`, and the exhaustive majorant at four stages. Those checks are finite illustrations of the inequalities used above. Ordinary and optimized audit runs agreed.

## 9. Hidden assumptions and precise repairs

The polynomial exponent survives a completed ordinary C-marginal selector. The written §7 text still needs the following repairs.

1. **Write the algorithm.** Replace “run A's greedy selector with the combined list” by a selector whose cuts use `s = ⌊log_q N⌋`, whose weights are `a_{q,m}`, whose ordinary windows have width `K`, and whose scan is `n < 7N`. Keep A's forecast table, quadratic potential and lexicographic tie rule.
2. **Precision.** Replace any inherited ternary cutoff `3^{3N}` by a rule valid for `b^n < 5^{3N}` on the three designated sources, or by D's `K^{3N}` rule. Name the endpoints `ln 3`, `ln 2` and `π`. Linear tests may use the exact slot sum through `u_n`.
3. **List.** If the selector is only for C marginals, use three copies of the one-source family, or else state the clock of a mixed `3^d` assignment and the mean bound that restores that mixed test. If the selector is also for D, use revised D §6, including periodic `L = MK`.
4. **Coverage sentences.** Keep “D §6 covers every fixed C marginal test eventually”. Delete “A's selector extended to D's list is, in effect, D §6”. Record that C §7.4 does not score periodic windows.
5. **Outputs.** Replace “A, D and C selectors choose different partitions” by “the three selectors use different lists and scores; identity of their labels is unproved”. Record that the toy greedy winners for lists A and C are both `011010`.
6. **A method status.** Update the §7.4 parenthetical: at `7e1bd0b8`, [`reviews/phase85/A-review.md`](A-review.md) accepts the A method with minor revisions. The C transfer still needs its own clock and precision replacements.
7. **Bit lengths.** Write `O(N log r)` for scan integers, and absorb the schoolbook factor `P_r^2` into `P_r`. Neither change affects `7+o(1)`.
8. **Checker disclaimer.** Keep the statement that `checker.py` certifies finite controls only.

Optional clarifications, none required for the completed exponent:

- The budget check with `m_r = r+1` is stronger than the zero-background algorithm with `m_r = 1`.
- `9K` is convenient; `8K` already holds for every cube-root stage with `K ≥ 6`.
- D §6's cold cost is polynomial by the revised Mixed bit-cost section, with a different completion count. A dedicated D complexity review of blob `36dafec7` remains the right place for that exponent.

## 10. Hidden exponential operations

The following exponential processes were tested against the stated potential method.

1. Exhaustive enumeration of `(w!)^Q` shell tuples. This is Proposition 7.2, with the displayed slower cost. It is absent from Proposition 7.3, which uses `(w!)^8` ordinary completions.
2. Averaging over every unrevealed block of the current shell. Ordinary forecasts use at most eight hidden blocks.
3. Recursive evaluation of `λ` while scoring a trial. History is an explicit tape.
4. Adaptive precision search at a seam or grid boundary. A completed rule uses a fixed dyadic grid.
5. Unreduced pairwise products of slot denominators. The stated observation uses one common product per coordinate.
6. Periodic windows scored with the ordinary eight-block bound. That replacement is invalid, and C §7.4 does not claim periodic tests.

The miniature checker enumerates 64 candidates on six free blocks of an artificial shell. That loop is labelled artificial.

No `N^{o(1)}` factor conceals an input-dependent exponential. The queried slot `m` is not an input to the test family. Patterns chosen after the partition affect coverage and onset, not the running time of `λ`.

## 11. Evidence labels

| Label | Contents |
| --- | --- |
| **Paper proof** | Independent ordinary-list count, bit-cost, workspace, cold-history and precision requirements in §§2–4; interface comparison with actual Efficient and revised Mixed in §§5–6; selector-versus-output distinction in §7 |
| **Finite certificate** | Hail replay of `checker.py` in ordinary and optimized modes; finite schedule, budget, change-bound and toy-winner audit |
| **Open** | A written completed C-marginal selector; a genuine label computation at `r = 216`; identity or difference of `λ_A`, `λ_C` and `λ_D`; a dedicated complexity review of revised D §6; Lean verification of the selection |
| **Not claimed** | Normality of ln 3, ln 2 or π; polynomial time in the binary length of `m`; mixed or periodic control from C §7.4; practical runtime |

Prepared as an independent complexity review of commit `7e1bd0b80828521b041e8f3f13ef420e5974786b`, with Common §7 read also at `12056beda8569cbd242cf9d53b4fb98d3bb521a2`. Cross-model review is not independent human peer review.
