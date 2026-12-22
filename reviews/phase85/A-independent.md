# Phase 85 · Independent A challenge · Conditional potentials and bit cost

*Prepared HEAD reviewed: `8d823483bbfc756eaf5e502ceee047d6e8820417`. Baseline documents read from `dcde1c9b03b48c7392775475128fd01a527c7ad1`: `docs/phase85-dispatch.md`, `docs/phase85-potentials.md`, and Phase 84 LS-39 material only. No Phase 85 builder note, Phase 85 history, or other Phase 85 review was inspected. This is a blind paper reconstruction, not review of an unseen implementation. Cross-model review is not independent human peer review.*

## 0. Separate verdicts

| Question | Verdict | Scope |
| --- | --- | --- |
| Finite conditional-potential method | **Pass, with the conventions below.** The local forecasts are exact at lower and upper straddlers, later blocks integrate out, the one-step quadratic identity holds, and grid plus rounding losses are harmless. | Paper proof reconstructed independently; exact finite controls in §7 |
| Claimed polynomial bit cost | **Pass for the stated asymptotic claim in the numerical index.** Under the slowed schedule, local permutation enumeration and the test family are subpolynomial in `N`, while all arithmetic has polynomial bit length. Reconstructing earlier shells preserves a polynomial bound in `m`. | Zero background, or an explicitly supplied polynomial-cost center list; no real-number oracle |
| Practical evaluator, polynomial time in binary input length `log m`, or a uniform effective normality modulus | **Not established and not claimed by this verdict.** | The bit-cost exponent is large and unspecified; the algorithm is exponential in `log m` |

The only necessary precautions are: round the phase once **before** centering, never round the successive conditional averages again, use exact rational potential comparisons, include coincident cuts as below, and control the terminal grid segment explicitly. The earlier `2/r` centered bound from stage 32 is not inherited; a new onset must be derived. These are not fatal to the proposed method.

## 1. Exact setting and schedule

At stage `r`, put

```text
N = 3^r,  K = max(3, floor(cuberoot(r))),  w = max(1, floor(K/3)),
q = floor(N/w),  s = N - qw.
```

The current shell has `q` independent uniform full-block permutations of width `w`, followed by its deterministic remainder. Earlier shells are frozen. Only observations whose lower and upper cuts lie in the full-block region are retained, as in LS-39. Thus no previous-shell or remainder permutation enters a conditional average.

Both `K` and `w` are nondecreasing and divergent, and eventually `K <= r/4` and `w >= K/5`. A fixed label appears in every sufficiently late full block, so every class is infinite. The dominant shell in the prefix count now has order `N/w`, giving the uniform upper count

```text
O(X / (log X)^(1/3))
```

for each class, rather than LS-39's faster-schedule `O(X/log X)` bound. The geometric tail and the deterministic remainder change only constants.

For a fixed test, let `alpha = log_3 b >= log_3 2` and use LS-39's even centers `B_n` and cuts

```text
l_n = B_n - 2K,   u_n = B_n + K.
```

Let `s_n` and `t_n` be the numbers of full blocks whose **starts** are at most `l_n` and `u_n`, respectively. Let `F_j` reveal the first `j` complete blocks. Every probability below is on the auxiliary finite product for the current shell, with the frozen past fixed.

The test family satisfies

```text
T_r <= r^O(1) (2K+1)^(Kw).
```

Consequently

```text
log T_r = O(r^(2/3) log r) = o(log N).
```

Using `O(r)` grid prefixes per test gives `T' = O(r T_r) = N^o(1)` test-prefix pairs. Also `log(w!) = O(r^(1/3) log r)`, so both `w!` and any fixed power of it are `N^o(1)`.

## 2. Round once, then center exactly

For each observation, let `Z_n` be the true truncated complex phase through `u_n`. Construct a deterministic dyadic surrogate `Z'_n` by exactly the same routine on every completion, with uniform error

```text
|Z'_n - Z_n| <= delta = O(1/r),   |Z'_n| <= 2.
```

Rounding real and imaginary parts of a unit phase to a fixed dyadic grid is sufficient; the crude modulus bound 2 is harmless. Define

```text
A_n = E[Z'_n | F_{s_n}],   Y_n = Z'_n - A_n.
```

The conditional average is an exact rational complex number. It is **not** rounded again. Since `Z'_n` is `F_{t_n}`-measurable, `Y_n` is bounded by 4 and is centered at `F_{s_n}`. The safe bound is 4, not the true-phase bound 2.

If `Y_n^true` denotes the corresponding centered true phase, then

```text
|Y_n - Y_n^true| <= 2 delta.
```

This follows by applying the triangle inequality to both the phase and its conditional average. Summing over at most `4N+1` retained starts therefore costs only `O(delta)` after division by `N`.

A nonlinear test does **not** factor into a product of one-block averages. The averages below are over joint local completions. This is essential even though later blocks integrate out.

## 3. Local forecast, including both straddlers

For a grid prefix `G`, define

```text
S_G = sum_{n in G} Y_n,   M_{j,G} = E[S_G | F_j].
```

For one observation, its contribution to `M_{j,G}` (when `n` is in `G`) is exactly

| Position of `j` | Contribution | Reason |
| --- | --- | --- |
| `j <= s_n` | 0 | Tower identity and centering at `F_{s_n}` |
| `s_n < j < t_n` | `E[Z'_n | F_j] - A_n` | Only still-hidden blocks through `t_n` are averaged |
| `j >= t_n` | `Z'_n - A_n` | The truncated phase is known |

If `s_n = t_n`, the lower field already determines the truncated phase, so `A_n = Z'_n` and `Y_n = 0`. This covers coincident cuts without a special probabilistic argument.

### Lower/first straddler

A block straddling `l_n` has its start at most `l_n`; hence the whole permutation is already revealed by `F_{s_n}`. It is part of the frozen atom of the lower average and must not be permuted again. If the lower cut equals a block start, that block is likewise revealed.

### Upper/last straddler

A block straddling `u_n` has its start at most `u_n`, so its whole permutation belongs to `F_{t_n}`, while `Z'_n` reads only its slots through `u_n`. At an intermediate field, average over that whole block together with the other hidden local blocks. A block starting exactly at `u_n` is included; a block starting after `u_n` is irrelevant.

### No unobserved-future summation

Only blocks with starts in `(l_n,u_n]` occur. Their number is at most

```text
ceil(3K/(2w)) + 2 = O(1),
```

because `w >= K/5`. Thus a conditional average needs at most `(w!)^O(1) = N^o(1)` joint completions. Blocks after `t_n` integrate out exactly by measurability. No enumeration of the remaining shell is required.

These formulas also show why conditioning on a candidate as a point mass is invalid: it would replace the nontrivial `Y_n` by zero and erase the very deviation the potential is meant to control.

## 4. One block changes only `O(K)` starts per test

Fix a test and a block `j`, and let `a` be its first slot. A one-observation forecast can change only when

```text
s_n < j <= t_n,
```

which is equivalent to `l_n < a <= u_n`, or

```text
a - K <= B_n < a + 2K.
```

Thus every active even center lies in one interval of length `3K`. For two starts separated by `d`, LS-39's floor estimate gives

```text
B_(n+d) - B_n >= alpha d - 2.
```

Hence `d <= (3K+2)/alpha`, and `alpha >= log_3 2` gives `O(K)` active starts per test, including endpoints, ties, and a clipped grid prefix. No independence between tests is used.

For a fixed grid prefix, each changed individual contribution has modulus at most 8: it is a difference of two conditional expectations of a variable bounded by 4. Therefore a changed forecast satisfies

```text
|Delta M_(j,G)| = O(K),
```

and its squared modulus is `O(K^2)`. Summing over all `T'` test-prefix pairs gives the one-step increment `O(T'K^2)`.

## 5. Quadratic potential and greedy selection

Put

```text
Phi_j = sum_G |M_(j,G)|^2.
```

For each grid prefix, `M_(j,G)` is a martingale. If `Delta M = M_(j,G)-M_(j-1,G)`, then `E[Delta M | F_(j-1)] = 0`. Expanding the squared complex modulus gives

```text
E[Phi_j | F_(j-1)]
 = Phi_(j-1) + sum_G E[|Delta M_(j,G)|^2 | F_(j-1)]
 <= Phi_(j-1) + O(T'K^2).
```

The cross term vanishes separately for every test-prefix pair; no independence between pairs is needed.

At each node, enumerate the `w!` permutations and choose one minimizing the exactly computed next potential, with lexicographic ties. The minimum is at most the uniform average, so deterministically

```text
Phi_j <= Phi_(j-1) + O(T'K^2).
```

Since `M_(0,G) = 0` and `q = O(N/K)`, the final potential is

```text
Phi_q = O(T'NK).
```

At `j = q`, every forecast is its actual grid sum. Consequently every grid sum satisfies

```text
|sum_(n in G) Y_n| / N = O(sqrt(T'K/N)) = N^(-1/2+o(1)).
```

This is a deterministic every-history bound, not a probability-one assertion about a separately selected outcome.

## 6. Every prefix, restoration, and the exact scope

Divide the ordered retained observation interval into `O(r)` pieces of length `O(N/r)`. Include a terminal prefix immediately after the last retained start, or equivalently charge the final one-term gap explicitly. Since every centered surrogate increment is bounded by 4, an intermediate prefix differs from the preceding grid prefix by `O(N/r+1)`. Empty prefixes are zero, and rounding a grid endpoint changes only the constant in this bound. Restored retained ranges remain consecutive for each base.

Combining grid, interpolation, and pre-centering rounding errors gives, for **every** retained prefix of every sufficiently late shell,

```text
(centered true-phase error)/N
 = O(sqrt(T'K/N) + 1/r).
```

The omitted starts and restored conditional means are then treated exactly as in LS-39. For fixed nonlinear data on a stratum with a nonzero directional derivative, the mean terms tend to zero because

```text
K^(-1/8) -> 0,   w^(-1/2) -> 0,
```

while the old exponential tail and linearization estimates still apply once `K <= r/4`. This yields the same ternary, every-integer-base, polynomial, and rational restoration on the one computed partition. The deterministic least-degree descent needs no intersection with another probability-one set.

Every fixed template, base, frequency, dimension, height, center, and column restriction is eventually present. Therefore an arbitrarily late or adaptively named bounded pattern is still handled as a fixed test at every sufficiently late shell. This is not uniform convergence over the growing stage-`r` family.

The old numerical onset `r >= 32` and error `2/r` came from the old entropy estimate. They must not be copied. A new explicit onset follows only after fixing the constants in the active-start count, interpolation, and rounding budget.

## 7. Independent exact finite controls

I ran an artificial exact-rational miniature with four width-two blocks (16 completions), three tests, and five observations. Its cut pairs `(s_n,t_n)` were

```text
(1,3), (1,3), (2,2), (2,4), (2,4).
```

These include a lower straddler, an upper block read through an interior slot, upper cuts exactly at block starts, and coincident lower/upper block counts. Dyadic Gaussian surrogates were obtained by exact coordinate rounding of non-dyadic rational test values. Conditional means and potentials used `fractions.Fraction`, with no floating-point arithmetic and no second rounding.

For every test, observation, history, and `j`, the three-case local forecast was compared with direct averaging over all 16 completions. At every node and candidate, the average one-step potential identity and zero cross term were checked. The greedy path used exact rational ties. Additional checks covered the pre-centering `2 delta` budget, the `|Z'| <= 2` bound, nonzero centered terms that a point-mass control would erase, every final grid sum, and every intermediate-prefix interpolation bound.

Both ordinary and optimized Python produced identical output:

```text
assignments 16 cut_counts ((1, 3), (1, 3), (2, 2), (2, 4), (2, 4))
forecast_checks 1200 identity_checks 64
precision_checks 240 prefix_checks 18
rounded_delta_squared 1/18 nonzero_centered_terms 192
greedy_blocks [0, 0, 1, 1] final_potential 115/128
EXACT FINITE CONTROLS PASS
```

Commands were local `python -I -B -` and `python -I -B -O -`, with the same inline source. These are finite certificates only; they do not prove the asymptotic theorem or test a real nontrivial shell.

## 8. Bit-complexity reconstruction

Use the following deliberately wasteful implementation; optimization is unnecessary for the claimed bound.

1. Freeze earlier shells and enumerate the current tests and `O(r)` grid prefixes.
2. At each of `q` blocks, try each of `w!` permutations.
3. For each test and grid prefix, rescan all `O(N)` observations. Evaluate only the active local forecasts, using at most `(w!)^O(1)` completions per average.
4. Recompute a phase from the frozen slots when needed. Use the LS-39 dyadic approximations of `ln 2`, `pi`, and the exponential, then round the phase once. Keep all later conditional averages and scores exact.
5. Store only frozen labels, the current trial, current forecasts, and polynomially many exact rational accumulators. Recompute rather than forming an iterated product of unreduced denominators.

The number of local phase/forecast evaluations is at most

```text
q * w! * T_r * O(r) * O(N) * (w!)^O(1) = N^(2+o(1)).
```

A phase evaluation is polynomial in `N`: the template encoding bounds coefficient bit lengths and degrees by a polynomial in `r`; the required tail length is `O(N+poly(r))`; and LS-39's unreduced rational denominators have polynomially many bits. Common-denominator reuse for dyadic phases and the bounded local factorial divisors keeps every forecast and score numerator polynomial in bit length. Exact squaring, comparison, summation, and tie-breaking therefore use polynomially many bit operations. Workspace is also polynomial in `N` bits.

For a query at numerical index `m`, earlier shell sizes form a geometric series, so recomputing all of them changes only the constant exponent. The resulting label cost is polynomial in `m`, with subpolynomial factors bounded by

```text
exp(O((log m)^(2/3) log log m)).
```

It is not polynomial in the binary input length `log m`.

For a fixed generator, approximating to `n` bits requires only `O(n)` series terms by the geometric tail. Thus the new label algorithm also gives polynomial-time approximation in `n`, with constants depending on the fixed expression. It does not by itself give canonical digit extraction at rounding boundaries, a practical implementation, or a uniform effective normality modulus. Merely computable backgrounds or centers supply no such cost bound; their approximation and cover costs must be included explicitly.

## 9. Failure controls and remaining work

- **Do not permute the lower straddler afresh.** It is already in the lower-field atom.
- **Do not truncate the upper block's permutation.** Permute the whole block, but read only slots through `u_n`.
- **Do not enumerate later blocks.** Measurability removes them exactly; coincident cuts contribute zero.
- **Do not center at a candidate point mass.** The auxiliary product law is indispensable.
- **Do not factor nonlinear averages into one-block products.** Enumerate their bounded joint local completion.
- **Do not round conditional averages at each step.** That would destroy the exact martingale cross term and could accumulate drift over `q` blocks.
- **Do not omit the last grid segment.** Add a terminal endpoint or charge the remaining bounded terms explicitly.
- **Do not reuse stage 32 or `2/r`.** Derive the new effective onset from the slower schedule.
- **Do not claim uniformity over growing tests or arbitrary computable backgrounds.** The conclusion is eventual for each fixed test, and extra inputs need explicit cost and modulus data.
- **Do not infer a statement for unchanged `ln 2`.** The construction controls the selected partition and its restored means only.

Within those controls, I found no first/last-straddling, hidden-future, centering, precision, prefix, or bit-length obstruction. The first remaining work is an implementation-independent explicit constant sheet and a reference implementation compared against exhaustive completion on small genuine schedule shells; thereafter the new restoration onset can be calculated.
