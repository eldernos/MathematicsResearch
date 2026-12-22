# Phase 85 · A · Independent bit-complexity review

*Complexity review of Package A at the exact commit below. Cross-model review is not independent human peer review. Finite computations establish finite facts only. No benchmark status changes. Nothing here is a normality statement for the unpartitioned constant ln 2.*

**Reviewed commit:** `88ea2dba451de0e032d1fc8272bbb58ce3eeadde`  
**Tree:** `078e0d385c1c2071e55e21058e6b465341afa6ed`  
**Parent / builder base:** `dcde1c9b03b48c7392775475128fd01a527c7ad1`  
**Worktree HEAD at start:** the reviewed commit, clean.  
**Phase 84 receipt ancestor:** `3bec1c922f526f21020ea46b145328014f00f31d`.  
**Sources:** [`docs/phase85-dispatch.md`](../../docs/phase85-dispatch.md) §A and the independent-review prompt · [`docs/phase85-potentials.md`](../../docs/phase85-potentials.md) · [`notes/phase85/Efficient/README.md`](../../notes/phase85/Efficient/README.md) · [`checker.py`](../../notes/phase85/Efficient/checker.py) · [`inputs.json`](../../notes/phase85/Efficient/inputs.json) · [`expected_output.txt`](../../notes/phase85/Efficient/expected_output.txt) · [LS-39](../../notes/phase84/Computable/README.md) · [Phase 84 cost note](../phase84/A-independent.md#73-cost).

This review counts the stated algorithm. It does not treat the miniature checker as an implementation of that algorithm.

## 0. Verdicts

| Claim | Verdict | Evidence |
| --- | --- | --- |
| Local forecasts use at most eight current blocks; later blocks cancel | **Accept** as a complexity input | Paper reconstruction + finite window counts |
| Test family, restrictions and `(w!)^8` completions are `N^{o(1)}` | **Accept** | Paper count + finite growth table |
| One stage costs `N^{7+o(1)}` bit operations and `O(N^2 P_r)` workspace | **Accept**, with the schoolbook clarification in §6 | Independent bit count |
| Cold label cost `m^{7+o(1)}` and workspace `m^{2+o(1)}`, including earlier shells | **Accept** | Geometric sum over stages |
| Absolute error `2^{-n}` for a fixed `W_i` in `n^{7+o(1)}` bit time | **Accept** for a fixed class index | Same reconstruction, plus the tail bound |
| Width-tradeoff variant keeps polynomial cost in the numerical index | **Accept** as a separate algorithm | Same factors, slower `o(1)` |
| Hidden exponential enumeration of a full shell | **Not present** in the stated selector | Contrast with `(w!)^q` |
| Finite checker replay on Hail | **Pass**, finite only | §7 |
| Practical evaluation at `m = 3^{216}`, digit extraction, Lean verification | **Not claimed** | Note §§4 and 8 |

**First failed implication in the bit-cost argument:** none.  
**Strongest defensible complexity statement:** the zero-background algorithm of [`notes/phase85/Efficient/README.md`](../../notes/phase85/Efficient/README.md) §§1–4 computes `λ(m)` in `m^{7+o(1)}` bit operations and `m^{2+o(1)}` bits of workspace, reconstructing every earlier shell. For each fixed class index the same history yields an absolute `2^{-n}` approximation of `W_i` in `n^{7+o(1)}` bit time. The bound is polynomial in the numerical index `m`, hence exponential in the binary length of `m`.  
**Required repair:** none for the polynomial bit-cost claim. Optional clarifications are listed in §6.  
**Precise next test:** a streaming implementation of the §3 selector on an artificial shell with `w ≥ 2`, compared with the miniature exhaustive forecasts, counting phase calls against `2q(w!)^9(32r+1)T_r(4N+1)`. That test is finite. It does not replace this count.

The analytic restoration in §§5–6 is outside the cost claim except where coverage, precision or onset enter the algorithm. Those interfaces are checked in §4.

## 1. Independent reconstruction of the cost model

Fix background zero, so `m_r = 1`. Write `N = 3^r`, `K = max(3, ⌊r^{1/3}⌋)`, `w = ⌊K/3⌋`, `q = ⌊N/w⌋`. For `1 ≤ r < 216` one has `w = 1`, and the algorithm appends `N` zeros. The first selection stage is `r = 216`, where `K = 6` and `w = 2`. These schedule facts hold by integer cube roots; they were also checked for every `r ≤ 5000`.

A stage-`r` test is a tuple `(b, h, d,` restriction, template, centre`)` with `2 ≤ b ≤ r`, `1 ≤ |h| ≤ r`, `1 ≤ d ≤ K`, all `w` columns in `[-K, K]^d`, `r` templates and `m_r` centres. Counting repeats,

```math
T_r = 2r(r-1)m_r\, r \sum_{d=1}^{K} (2K+1)^{dw} \le 2r^3 m_r K (2K+1)^{Kw}.
```

The grid uses the distinct lengths `⌊kL/(32r)⌋` for `0 ≤ k ≤ 32r`, hence at most `32r+1` prefixes per test and `T' ≤ (32r+1)T_r` test-prefix pairs.

The observation window `(l_n, u_n]` has length `3K`. Block starts are spaced `2w` apart, so

```math
t_n - s_n \le \lceil 3K/(2w)\rceil.
```

The inequality `K/5 ≤ w ≤ K/3` holds for `K ≥ 3`, and therefore `⌈3K/(2w)⌉ ≤ 8`. Direct enumeration of aligned starts in a length-`3K` window for every `3 ≤ K ≤ 80` never exceeded that ceiling; the maximum value observed was 8. A change of forecast at block `j` requires `l_n < m_j ≤ u_n`. The corresponding start interval has length `3K+2` in the variable `αn` with `α > 1/2`, hence at most `6K+5 ≤ 8K` starts per test.

Each nonzero forecast evaluates at most two local averages, each of size at most `(w!)^8`. Completions past `t_n` are identical in number for every lower atom and cancel. Enumerating the unobserved remainder of the shell would replace `(w!)^8` by `(w!)^{q-s_n}`. That replacement is exponential: already at `r = 216`, `q` is larger than `5·10^{102}` and `log_2((w!)^q)` is astronomical, while `(w!)^8 = 256`.

The greedy loop has `q ≤ 5N/K` steps and `w!` trials. A direct implementation that rebuilds every grid prefix separately therefore performs at most

```math
2q(w!)^9(32r+1)T_r(4N+1)
```

phase evaluations per stage. The same upper bound covers start scans, cut comparisons and skipped zero forecasts.

## 2. Every bit-cost and workspace factor

Write `P_r` for a polynomial in `r`, allowing the degree to increase between rows. Then `P_r = N^{o(1)}`. Schoolbook multiplication and long division are the arithmetic model, matching §4 of the note.

| Factor | Independent bound | Why it is not exponential |
| --- | --- | --- |
| `T_r` | `≤ 2r^3 m_r K (2K+1)^{Kw}` | `Kw log(2K+1) = O(r^{2/3} log r) = o(r) = o(log N)` |
| Grid | `≤ 32r+1` | Polynomial in `r` |
| Trials | `w! ≤ w^w` | `log(w!) ≤ w log w = O(r^{1/3} log r) = o(log N)` |
| Local completions | `(w!)^8` | Same exponent, still `o(log N)` |
| Steps | `q ≤ 5N/K = O(N)` | Linear in `N` |
| Starts per test | `≤ 4N+1`, scanned in `n < 6N` | Linear in `N` |
| Phase evaluations | `≤ 2q(w!)^9(32r+1)T_r(4N+1) = N^{2+o(1)}` | Product of the rows above |
| Template strings | length `O(1+log r)` | Length-lex order; unary naturals then have size `O(log r)` |
| Derivative bits | `P_r` | Degrees `O(log r)`, heights `K`, radii `2^{O(log r)}` |
| `ℓ` truncation | `t = 3N + O(P_r)` | Threshold `D r 3^{3N}(1+G) ≤ 3^t` with `G` of `P_r` bits |
| `π` and Taylor | length and degree `O(1+log D)`, `D = Θ(r)` | Geometric tails; no search near a pole |
| One slot denominator product | `O((u+1)^2)` bits, `u ≤ max(3N,t)` | `∑_{m≤u} O(m+log m) = O(u^2)` |
| One observation | `O(N P_r)` unreduced operations on `O(N^2 P_r)`-bit integers | History scan, successive powers, polynomial evaluation, angle reduction |
| One schoolbook multiply | `O(N^4 P_r^2)` bit operations | Square of the bit length |
| One observation, bit time | `O(N^5 P_r^3) = N^{5+o(1)}` | Operations times multiply cost |
| Scores | denominator `D^2 (w!)^{16}`, numerators `O(log N + log(w!) + log(T'+1))` bits | Common units; no product of unrelated denominators |
| Stage bit time | `N^{2+o(1)} · N^{5+o(1)} = N^{7+o(1)}` | Phase count times observation cost |
| Stage workspace | `O(N^2 P_r)` bits | One unreduced observation, `P_r` buffers, history `O(N log(r+1))` bits |
| Earlier labels | `O(N log(r+1))` bits | Labels in shell `r` are `< w = O(r^{1/3})` |
| Cuts | `P_r` arithmetic operations on `O(N log(r+1))`-bit integers | Repeated squaring and binary search for even `B_n` |

The note writes `O(N^4 P_r)` bit operations per arithmetic step. Schoolbook multiplication of two `O(N^2 P_r)`-bit integers costs `O(N^4 P_r^2)` bit operations. The missing factor is absorbed by redefining `P_r`, and the stage bound remains `N^{7+o(1)}`. The same absorption covers long division used to reduce a turn modulo one.

The polynomial bound uses unreduced common denominators. Pairwise rational addition that multiplied unrelated denominators at every slot would double bit length repeatedly and would not be the algorithm counted here. The note specifies the common product, so that exponential bit growth is an implementation error rather than a cost of the stated method.

No table of all tests, all nodes or all leaves is required. Tests may be streamed by mixed-radix counters of `P_r` bits. Completions may be streamed and the phase tape rewound. History is read, never obtained by a recursive call to `λ`.

## 3. Earlier history, cold queries and real approximation

A query `λ(m)` rebuilds stages `1` through `R = ⌊log_3 m⌋`. For each `ε > 0` there is `R_0` such that stage `r ≥ R_0` costs at most `(3^r)^{7+ε}` bit operations. The finitely many earlier stages cost a constant depending only on `ε`. The remaining sum is geometric and `O(3^{R(7+ε)})`. Since `3^R ≤ m < 3^{R+1}`, the cold cost is `m^{7+o(1)}`. Peak workspace is the last stage, `m^{2+o(1)}`. Stages with `w = 1` cost `O(N)` to write zeros and do not affect the exponent.

The same reconstruction through the shell containing the largest odd slot `≤ n+2` produces the labels needed for a fixed class. The tail after `n+2` is at most `3^{-(n+2)}/(n+3) < 2^{-n-1}`. Summing the selected weights and flooring to `n+1` fractional bits costs an additional `n^{5+o(1)}` bit operations on the unreduced denominator product, which is absorbed by `n^{7+o(1)}`. A binary class index `i` is compared once with the largest active label. Canonical digit extraction at a base boundary is not claimed.

Repeated queries rebuild the same finite history. The shell computation does not inspect the requested slot, so the labels are consistent.

## 4. Coverage, precision and evaluation

Every fixed base `b ≥ 2`, frequency `h ≠ 0`, dimension `d`, height `H`, template and labels `u, v` enters the family once `r ≥ max(b, |h|)`, `K ≥ max(d, H)` and `w > max(u, v)`. Dimension and height caps grow like `r^{1/3}`, so coverage is eventual for each fixed test. There is no uniform onset over growing patterns. The note states that limitation.

The default centre list is `{0}`. The stage-32 estimate is claimed for `m_r ≤ r+1`. For `r ≥ 216` the independent exact check

```math
5120\, T' K r^2 < N
```

held for every `216 ≤ r ≤ 4000` with `m_r = r+1` and `T' = (32r+1)T_r`. The worst ratio was at `r = 216`, where

```math
T_r = 102031281718341860102400,
```

```math
5120\, T' K r^2 = 1010947523795241106753334840131584000
```

and `N = 3^{216}`. The written comparison `5120 T' K r^2 ≤ 5120 · 132 · r^9 (2K+1)^{Kw}` also held on that range, as did `ln(2K+1) ≤ K/2` for `K ≥ 6`, `K^3 ≤ r`, and `ln(5120 · 132 · r^9) < 14 + 9 ln r < r/2`. The interpolation and rounding majorant

```math
\frac1r + \frac5{8r} + \frac4N + \frac{130}{D}
```

stayed strictly below `2/r` on the same range. For `32 ≤ r < 216` the permutation is unique, so every auxiliary centred term vanishes.

Precision is a fixed dyadic grid of mesh `1/D` with `D` the least power of two at least `4096r`. The surrogate is formed before centring. Conditional averages are exact on that surrogate. There is no second rounding of the mean and no unbounded accuracy search at a seam, pole or grid boundary. The derivative threshold uses `H = K` on the default schedule. Unary templates make the note's `K^{O(r)}` and `2^{O(r)}` bounds loose: the actual degrees and radii are `O(log r)`. Loose polynomial bit lengths do not change the exponent.

The checker at `r = 216` evaluates one local linear observation with 16 completions. That is a finite local control, not a run of the selector. At that stage `N = 3^{216}` already makes a full shell scan infeasible, which the note records.

The width-tradeoff schedule `K_r = max(3, max_{j≤r} ⌊j / L_j^2⌋)` remains nondecreasing. Through `r = 5000` it never violated `K_r ≤ r/4` for `r ≥ 12`, and the eight-block ceiling still held. Restriction logarithms `O(L_r w log(2L_r+1))` and `log(w!) = O(r/L_r)` stay `o(r)`. Arithmetic sizes remain `O(N^2 P_r)` because the capped height and dimension are `O(log r)`. The same exponents therefore persist. The stage-32 onset is correctly not transferred.

## 5. Hidden exponential operations

The following exponential processes were tested and are absent from the stated selector.

1. Exhaustive LS-39 search over `(w!)^q` shell tuples. At `r = 216` this is already astronomically larger than the local budget `(w!)^8 = 256`.
2. Averaging a nonlinear observation over every unrevealed block of the current shell. The forecast uses only blocks `s_n+1, …, t_n`.
3. Recursive evaluation of `λ` while scoring a trial. History is an explicit tape.
4. Adaptive precision search at a rational seam or near a grid point. The grid is fixed in advance.
5. Unreduced pairwise products of slot denominators. The stated observation uses one common product of `O(N^2)` bits.
6. Enumerating a dense polynomial of degree `r` in `K` variables. Unary templates have `O(log r)` terms and degrees.

The miniature checker does enumerate `(w!)^q` leaves, but only for the artificial shells `(N, w) = (9, 2)` and `(11, 3)`, with 16 and 216 leaves. Those loops are labelled artificial and are not the asymptotic algorithm.

No `N^{o(1)}` factor conceals an input-dependent exponential. The queried slot `m` is not an input to the test family. Column sequences chosen after the partition affect coverage and onset, not the running time of `λ`.

## 6. Findings and precise repairs

No finding forces a change to the exponent `7+o(1)`, the workspace exponent `2+o(1)`, or the polynomial-in-`m` claim.

Optional clarifications, none required for the verdict:

1. In the observation paragraph of §4, replace “each operation costs `O(N^4 P_r)` bit operations” by the schoolbook cost `O(N^4 P_r^2)` for `O(N^2 P_r)`-bit integers, or state that `P_r` may absorb the extra factor.
2. In the precision row, replace `K^{O(r)}` and `2^{O(r)}` by the unary bounds `K^{O(log r)}` and `2^{O(log r)}`. The present bounds are valid but looser than the encoding.
3. In §8, state once more that `checker.py` does not implement the streaming selector of §§3–4. The Hail replay certifies the finite controls only.

The first open algorithmic question recorded by the note remains open: recovering width of order `r` at polynomial cost. Enumerating one such block already has `log(w!) = Θ(r log r)`. That is a limitation of this enumeration, not a lower bound for every algorithm.

## 7. Hail replay of the finite checker

Host `Hail`, Python 3.14.4, isolated directory created by `mktemp -d /tmp/p85_Areplay.XXXXXX` and removed on exit. Files were copied from the reviewed commit. SHA-256:

| File | SHA-256 |
| --- | --- |
| `checker.py` | `4905eae18f4752d7742dc872c28e6a36bcc61f5632e401cdf4950418d553b681` |
| `inputs.json` | `67cb23e6cc790314d64fb81425f4fff95353048c9da082508642ca9b763a22e4` |
| `expected_output.txt` | `2adabc107887a94813c20623a19c0f18194f635233e6d65217c12783198e890f` |

```sh
python3 -I -B checker.py > plain
python3 -I -B -O checker.py > opt
cmp plain opt && cmp plain expected_output.txt
sha256sum plain opt
```

Both modes exited 0. The outputs were identical, 685 LF bytes, and matched the expected file. Output SHA-256 `2adabc107887a94813c20623a19c0f18194f635233e6d65217c12783198e890f`. Elapsed times were 7.13 s and 8.21 s. The checker uses explicit `ValueError` checks rather than `assert`, so optimized mode still tests the same predicates.

An independent integer audit on Hail rechecked the schedule through `r = 5000`, the eight-block window bound, births of labels 1 through 11, the exact grid budget through `r = 4000`, the `2/r` majorant, the prefix-count split, `O_r < 10r`, and `9^K ≤ √N` on the default schedule. Those checks are finite illustrations of the inequalities used above.

The finite controls support the local forecast identities and the displayed `r = 216` budget. They do not prove the asymptotic bit bound. That bound is the paper count in §§1–3 of this review.

## 8. Evidence labels

| Label | Contents |
| --- | --- |
| **Paper proof** | Independent bit-cost, workspace, cold-history and precision count in §§1–4; absence of the hidden exponential processes in §5 |
| **Finite certificate** | Hail replay of `checker.py` in ordinary and optimized modes; finite schedule and budget audit |
| **Open** | Practical running time at the first nontrivial shell; a streaming reference implementation of the selector; polynomial cost at LS-39 width; Lean verification of the selection |
| **Not claimed** | Normality of ln 2; polynomial time in the binary length of `m`; a digit oracle at rounding boundaries |

Prepared as an independent complexity review of commit `88ea2dba451de0e032d1fc8272bbb58ce3eeadde`. Cross-model review is not independent human peer review.
