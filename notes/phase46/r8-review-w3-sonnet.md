# Phase 46 R8 — adversarial cross-provider audit of Wave III escalation (Sonnet)

**Reviewer:** Claude Sonnet 5.5 (Anthropic). **Author under review:** `gpt-6.2-sol xhigh`.
**Audited artefacts (read-only, unmodified):** `notes/phase46/w3-escalation-sol.md` (215 lines) and `scripts/phase46_w3_escalation_sol.py` (585 lines), commit `c00f9a7d3b75e0df7bf4195e9b930ffa18c539e9`.
**Worktree branch at review time:** `t3/phase-46-r8-wave3-escalation-review` (HEAD `c00f9a7`). Nothing was pushed or submitted.

> **Scope statement.** Cross-provider AI review is **not** independent human peer review. This review changes **no** evidence label, benchmark status or registry entry, and touches nothing under `papers/*`, `docs/benchmarks/*`, `docs/registry/*`, `NormalityChecker/*`, `/home/eldernos/NormalitySearch/` or `arithmetic-research-explorer.service`. Finite replays and finite statistics below are finite measurements; they cannot certify the asymptotic theorems. "Accept" means "no error found in an independent re-derivation plus fresh scratch computation", not "kernel-verified".

## 1. Verdicts

| Front | Verdict | Findings |
|---|---|---|
| 1. Multi-radix Stoneham joint law and pre-clearing gaps | **Accept** | none (O-1 numerics only) |
| 2. Ternary `α_{2,3}` (GF-364) recurrence and stitch transfer | **Accept** (one Minor: non-sharp corollary) | M-1 |
| 3. Affine missing-digit carry-automaton classification | **Accept** (one Minor wording point) | M-2 |
| 4. `1→K` order lifts, BC-28 power radices, BC-30 extreme gap | **Accept** | none (O-2) |
| Exact verifier `phase46_w3_escalation_sol.py` | **Accept** with Minor hardening | M-3, M-4, M-5, M-6 |
| **Overall** | **Accept — 0 Critical, 0 Moderate, 6 Minor, 3 Observations** | |

No stated theorem, constant, boundary case or finite table was found false. Every discrepancy is either a non-sharp statement, a wording ambiguity, or a replay check that is weaker than its label.

## 2. Findings

### Critical
None.

### Moderate
None.

### Minor

**M-1 (Front 2, note line 78): the "any five of six changing pairs" corollary is true but not sharp, and its justification understates the criterion.**
The note says the sum of any five of the six ordered changing-pair counts is superlogarithmic "since allowing just one changing edge creates no new cycle." The criterion in §2.1 (every cyclic SCC of the allowed graph is a simple cycle) permits more. Allowing the loops plus a transitive tournament gives singleton SCCs with one loop each, which are simple cycles. I enumerated all 2^9 pair sets `F` with an independent SCC test:

| |F| restricted to changing pairs | subsets forced by ST-10 |
|---|---|
| 1 | 0 of 6 |
| 2 | 0 of 15 |
| 3 | **6 of 20** (exactly the six transitive tournaments, e.g. `{10,20,21}`) |
| 4 | **12 of 15** |
| 5 | 6 of 6 |
| 6 | 1 of 1 |

Over all pair sets the minimum forced `|F|` is 3 (the same six triples), because at most six of nine edges can be allowed. The other claims in lines 78–80 check out. Any sum of two digit counts is forced (3 of 3). A single digit is not forced (0 of 3). The four-pair crossing sum of a singleton cut is not forced (0 of 3), because the other two digits form a branching component. No single pair and no two pairs are forced, so "forces no prescribed single pair or single digit" is correct. The sharper facts also give the exact shape of the consequence: the set of superlogarithmic changing pairs must hit all six transitive triples. The minimal hitting sets are the three 2-cycles `{ij, ji}` and the two directed 3-cycles. This implies the stated "at least two different ordered changing pairs".
*Repair (non-blocking):* at line 78 replace "any five … since allowing just one changing edge creates no new cycle" by "the three non-loop pairs complementary to any transitive ordering of the digits (hence any superset, in particular any four-of-six containing such a triple and any five)". Optionally record the 2-cycle/3-cycle hitting-set statement. Note that the review request's premise ("fewer than 5 ordered changing pairs is not forced") is **false**; the note does not assert it.

**M-2 (Front 3, note line 159): the eventual-avoidance example omits the multiplier.**
"For example `r=1/3` gives a rational-only strict intersection and permits irrational points in the eventual intersection" follows sentences about `m=2, r=0` and `m=1, r=1/2`. It holds for `m=1, 3, 7` and fails for `m=2, 5, 6, 8` (and for `m=4` the strict intersection is already positive-dimensional). I computed the forward-orbit union `{1/3, 0}` with integer-part shifts both with the note's own graph criterion and with my independent cylinder-growth test, and the two agree. `m=1, 3, 4, 7` give P, `m=2, 5, 6, 8` give R.
*Repair:* add "(`m=1`)" at line 159.

**M-3 (verifier lines 276–279): the signed extreme-carry check cannot detect the sign or magnitude of `Z(N)`.**
The assertion `abs(after[w]-before[w]-direction*switched) <= 4*length` has a tolerance larger than every `switched` value produced in the `k=2..6` replay. Mutation 33 (flipping `-` to `+`) survives. The formula in note lines 94–96 is correct: my scratch comparison of true ternary digits of `α_{2,3}` against the stitched model through `r_{11}=111778` found `C_{0^L}-~C_{0^L}-Z` and `C_{2^L}-~C_{2^L}+Z` bounded by 4, but there `Z≤2`, so that run is equally weak. The forced-carry loop at lines 281–290 does compare only non-extreme words.
*Repair:* extend that loop to extreme words with `trail ≥ 10*length` and assert `abs((y[0^L]-x[0^L]) - (trail-length+1)) <= 2*length` and the opposite sign for `2^L`.

**M-4 (verifier lines 547–559): the cube-progression replay is under-parametrised and does not pin the stated step.**
Lines 547–549 hard-code `(r, width) ∈ {(1,2),(2,2),(3,3)}`, with `width` really meaning `r·w`. Only `w=1` is tested for `r≥2`, and `(r,w)=(2,2),(1,1),(1,3)` are not. Mutation 30 (`step = 4*r → 2*r`) survives, since any step with `gcd(step, b^{h+rw}) | b^h` passes. The effective-coefficient step `4r` in note line 209 is correct. I confirmed it by hand from `A_n=2n` or `−(2n+1)` on `n≡offset (mod 2r)`.
*Repair:* parametrise `(r,w)`, use `precision = base**(h + r*w)` with `base**(r*w)` codes, and build each progression from the real `A_n` list rather than the literal `4*r`.

**M-5 (verifier lines 563–570): the "exact" source guard is narrower than its claim.**
`exact_source` bans `Assert`, `Div` (including `/=`), float/complex literals and `__debug__`. It does not ban `float(...)`, `complex(...)`, `math.sqrt`/`math.log` or `int ** negative-int`. Mutations 39, 40 and 41 survive. The committed script contains none of these (see §4.3), so the claim "zero runtime floats" is currently true, but only by inspection.
*Repair:* also reject `ast.Name` ids `float`/`complex`, `import math`, and `Pow` whose exponent is not a non-negative constant. A cheap runtime backstop is `isinstance(x, (float, complex))` checks inside `require` operands.

**M-6 (verifier, note line 116): the R4 tail-reachability fix has no executable replay beyond doubling.**
Eventual avoidance with a non-terminating or non-zero forward orbit (the point of note line 116) is exercised only through `r=0`, line 346. All tables (lines 368–372) are strict. The criterion is correct (cross-checked, see M-2), but nothing in the script would catch a regression in it.
*Repair:* add a replay of `{ρ_N} = {b^N r}` with integer-part shifts, for example base 3, `d=1`, `m=1..8`, `r=1/3`, expected `PRPPRRPR` over `m=1..8` (strict `r=1/3` is `RRRPRRRR`).

### Observations (no action required)

- **O-1.** The offsets override at line 100, `(0,1) if (c,ps)==(3,(2,5))`, is only meaningful for that tuple. Mutation 05 (`(0,0)`) survives because the same-level branch `continue`s at lines 107–108. This is benign: the original code does exercise the mixed-level window, and the independent density check in §4.1 confirms the mixed-level numbers.
- **O-2.** For the parametric `1→K` family the multiplier `m = V·U⁻¹ mod Q` always has `gcd(m, Q) > 1` (checked `K=2..8`). The coprimality condition floated in the review checklist is neither claimed nor needed, since only `mU ≡ V (mod Q)` and `gcd(U,Q)=1` are used. For the five `×7` rows `gcd(7, Q)=1`. The `L=32, k=1` source `3691939935` has `gcd(U,Q)=15`, which the note's argument tolerates because the denominator `Q/15` is still `≥ 1/Q`. The multipliers are residues of size about `Q ≈ 2^L`; the lift is explicit but not small.
- **O-3.** The composite-`c` joint law (`c=6`) converges slowly in finite statistics (§4.1), as expected for an asymptotic statement. No finite sample is evidence of a failure.

## 3. Per-front re-derivation

### Front 1 — joint law and gaps (note §1)
- **Threshold and densities.** Cleared window for radix `B=qb^p` at level `k` is `[⌈c^k/p⌉, s_{k+1})` with `s_{k+1}≈θc^{k+1}` and `θ=log_B b`. It is nonempty iff `B<b^{cp}`. The same-level intersection is `[a_{1,k}, s_{r,k+1})`, so the threshold is `B_r<b^{cp_1}` ⇔ `p_r<cp_1−log_b q`. Equality would force `q=b^{cp_1−p_r}`, contradicting `gcd(b,q)=1`. The window sums give the stated `ρ_*` (at left endpoints) and `σ_*` (at right endpoints). The mixed-level `A_δ, C_δ, V` formulas are correct, and the interiors are disjoint because `θ_i<λ_i`.
- **Fourier proof (same-level and mixed-level).** I re-derived the `H=Dc^j`, `T=c^{K−j}` argument. The step `(1+c^jv)^t ≡ 1+tc^jv (mod c^{2j})` with `2j≥K` is valid, and the extra factor at `ℓ=2` is harmless. Valuations of `a_i=h_iu_ic^{K−k−δ_i}` are bounded and fixed because `u_i` are units and `δ_i` are finite offsets. `v_ℓ(v_i)` is constant by lifting-the-exponent. `F(X)=Σ a_iv_iX^{p_i}` is nonzero because the `p_i` are distinct. The Vandermonde/adjugate argument bounds root classes mod `ℓ^{t_0}` by `p_r`, and `ord_{ℓ^{t_0}}(b)→∞` (`ℓ∤b`). The segment step (shorter than the period `Dc^K`) is handled correctly by nonnegativity and the `J_0`-translate mean square. The mixed-level case has coefficient `c·h_1u_1` on the lower level, still bounded-valuation. I found **no hidden resonance and no coprimality omission** beyond the stated `gcd(b,q)=gcd(bq,c)=1`. The pairs `(20,160)` and `(20,40)` pass the independent checks in §4.1.
- **Gap theorem.** The three cases `(2,3,20),(2,3,40),(3,5,6)` have `cθ>1/p` (`0.692>0.5`, `0.564>0.333`, `3.07>1`). The decomposition `S=q^n/b^e`, the Subspace setup (forms `X−Y,Y` at infinity, coordinate forms at `p|bq`, product `≤h|u−hS|`) and the slope-1 exclusion (`b^e∤h`) are valid. The alternative-numerator CRT counterexample is valid.

### Front 2 — ternary recurrence (note §2)
- The classification "cyclic SCCs simple ⇔ superlogarithmic recurrence follows from ST-10" is verified over all 512 pair languages with an independent SCC test, and the necessity direction (Perron measure, exponent `s=log_3λ`, Borel–Cantelli) checks out. See M-1 for the five-pair non-sharpness.
- **Stitch transfer.** `C_w=~C_w+O_L(1+log N)` for every non-extreme `w`, including `1^L`: only the `2→0` suffix run and one pivot differ, and the run contributes only to extreme words. The signed formula for `0^L, 2^L` is correct. Independent test: true ternary digits of `α_{2,3}` through `r_{11}=111778` against the stitched `P_k` model for `L=1,2,3` gave `max |C_w−~C_w| ≤ 3` for non-extreme `w` over `k=4..10`. The carry changed 3–5 positions in total, so this is a weak test (M-3).

### Front 3 — affine carry automata (note §3)
- **Doubling.** For `m=2, r=0` I recomputed the carry matrices by hand for `b=3, d=0` and `b=4, d=0` and confirmed the Perron formula; the remaining small-base matrices and rates were confirmed through the independent growth test below. `b=5` rates are `2+√2, 3, 3, 3, 2+√2`; `b=4` endpoints have trace 3 and determinant 1 (`λ=(3+√5)/2`); interior digits give quadratic growth; base 3 gives linear growth. Independent cylinder-count growth for every `b=3..8` and every `d` (not using the graph code) confirms: only base 3 (all `d`) and base 4 with `d∈{1,2}` have polynomial counts, and all other cases grow exponentially at the stated rates (`2.618`, `3.414`, `3.0`, …). The entry bound `≥⌊b/2⌋−2` is right, so `b≥6` is always branching.
- **General criterion.** The residual recurrence `t→bt−e+ma` with `I=[u−mv, v−mu]`, the finiteness of the grid, the empty/finite/countable/branching dichotomy, the `a/(b−1)` two-state matrix, the `a/b^k` rule, and the forward-orbit treatment for eventual avoidance (note line 116) all re-derive correctly. The forward-orbit criterion was cross-checked on `r=1/3` (M-2).
- **56 strict Cantor cells.** Independent exact interval-hit cylinder counting (`x`-prefixes whose image `m·cyl+r` meets the Cantor set) for all 8×7 cells agrees with the note's table in **56 of 56** cells. The balanced-ternary independent route and the parity claim for `r=a/3^k` also agree. Transparency: my first run used a crude depth-13 growth threshold and mislabelled 5 slow-growth cells. Depth 34 (and 70 for `m=8, r=0`, counts `35²=1225`, exactly quadratic) resolved every one. There were **zero false exclusions and zero missed irrational-point families**.

### Front 4 — order lifts, BC-28, BC-30 (note §4)
- **`1→K` lifts.** `Q=2^L−1`, `L=3·2^K`, `U=Q/3+1` is the alternating word with last `01→10`. `9|Q` gives `U≡1 (mod 3)`, so `gcd(U,Q)=1` via `Q=3(U−1)`. The thrice-repeated de Bruijn word has exact order `K`. I rebuilt it with the FKM/Lyndon construction (independent of the script's Euler circuit) for `K=2..8`: source order exactly 1, target order exactly `K`, `mU≡V`, `m>1` in every case. The edge case `K=2` (`L=12`) passes. The sparse-perturbation argument (discard `O(log N)` shifts near `2^j`, `D_0` chosen from `m`) is valid even though `m` is of size about `Q`.
- **×7 lifts.** All five rows recomputed by independent cyclic-window counting: `L=8 (1→3)`, `L=16 (1→4)`, `L=32 (1→5, 2→5, 3→5)`; each satisfies `7U≡V (mod 2^L−1)` with the claimed exact orders.
- **BC-28.** Exact pentagonal-series floor of `E_3` to 29470 ternary digits (the alternating-series floor is delicate because of the long 0/2 runs, so I used the exact tail sign). The first block is `1200 1 00 2222 1 222 000000…`, the markers sit at `j(6j−1)` and `j(6j−1)+6j+1`, and the grouped counts match `(M_d/r)√(rN/6)`:

  | radix | observed | predicted |
  |---|---|---|
  | `r=1` | code 1 ×140 | `2×70.1` |
  | `r=2` | 6 rare codes, each ×35 | 35.0 |
  | `r=3` | rare set `{1,2,3,8,9,17,18,23,24,25}`, counts 23–24, plus code 15 once | 23.4 |
  | `r=4` | 16 rare codes, max 18 | 17.5 |
  | `r=5` | 11 rare codes | multiplicity-2 codes give 28 |

  Extremes deviate from `N/2` by at most about `1.2√N` (observed range `0.2√N`–`1.17√N` over `r=1..5`). The gap constant `6√2` follows from the verified second difference `36`.
- **BC-30.** Exact Jacobi digits of `E_b^3` for `b=2` to `N=245350` and `b=3` to `N=101475`:
  - `|C_{0^w}−C_{(B−1)^w}|/√N ≤ 2.1`.
  - `err/√N` against the stated expansion is stable under `J=175, 350, 700, 1400`.
  - The maximal gap divided by `√start` decreases toward `√(2/r)`: `r=2,w=1`: `1.228→1.088→1.068→1.028` against the claimed `1.000`; `r=1,w=2`: `1.503→1.458→1.436` against `1.414`.

  The claimed constant `√(2/r)` is consistent, including the base-4 case.

## 4. Receipts

### 4.1 Fresh scratch computations (not committed; session scratchpad)
- **Densities.** Exact window intersection counted to level 14 versus the formulas: same-level `(20,40)` gives `0.06371/0.16952` versus `ρ_*,σ_*` equal; `(40,80,160)` gives `0.11459/0.27968`, equal; `(20,40,80)` gives 0 (no mixed-level window either); mixed `(20,160)` gives `0.07845/0.20343` versus formula `0.07845/0.20342` with `J=[0.6,3 log_20 2)`, `V=0.0941`; `(40,160)` gives `0.11459/0.27968`.
- **Joint equidistribution.** Phases `(u_iB_i^n mod c^{k+δ_i})/c^{k+δ_i}`, chi-square on grids. `(20,40)` at `k=13`: 36.6 (df 35). `(40,80,160)` at `k=12`: 64.5 (df 63). Mixed `(20,160)` at `k=12`: 31.4 (df 35). The composite `c=6`, `(175,875,4375)` gave `√(χ²/N)` of `0.103, 0.024, 0.017` for `k=6,7,8`: decreasing but slow (O-3). Largest nonzero Fourier mode `|mean e(h·x)|`, `|h_i|≤2`:

  | tuple | max over `k` |
  |---|---|
  | `(40,80,160)` | `0.066, 0.030, 0.018, 0.010, 0.0050` for `k=9..13` |
  | mixed `(20,160)` | `0.039, 0.024, 0.013, 0.0076, 0.0040` |
  | `c=6` triple | `0.38, 0.056, 0.032, 0.013` for `k=5..8` |

  These show decay in every case, so no resonance is visible.
- **Gaps.** True digits of `α_{b,c}` from exact `P_{k+1}`: minimum number of digit changes in subintervals of length `0.1·c^k` grows linearly for `B=20, 40` (`k` up to 8) and `B=6` (`k` up to 6), for example `616` at `B=20, k=8`; longest constant run at most 5.

### 4.2 Verifier replay
`PYTHONUTF8=1 python scripts/phase46_w3_escalation_sol.py` and `PYTHONUTF8=1 python -O …`: both exit 0; stdout byte-identical (7 lines, sha256 `b7c10d6a38884eec990d3f6b4aee66de6600e2c25e3b2c7bb14b3e747f48847a`). Wall time about 10 s on Windows Python 3.13.13.

### 4.3 AST and runtime float audit
- **AST.** 0 float/complex constants (constant types: `str 114, int 666, bool 14`). 0 `Assert`, 0 `Div`/`/=`, 0 `__debug__` references, 0 negative literal exponents. Imports: `ast, Counter, Fraction, product, gcd, lcm, Path`. The 76 `Pow` nodes produced no float at runtime (see below), but the AST audit alone does not prove their exponents are non-negative (M-5).
- **Runtime.** `sys.setprofile` on every return from a script frame (locals, return values, small containers) under both interpreter modes: **0** float or complex observations.

### 4.4 Mutation tests (`python -O`, mutated copies; 43 mutations)
37 killed by an explicit `ValueError` naming the intended check. They covered: threshold sign, radix `q`, both coverage bands, negative mixed-level base, gap tuple and branch witness, SCC criterion (2 variants), doubling expected set and the three small-base matrices, Cantor table rows and shifts, ternary parity, lift codes/orders/sources/targets, E_3 `a_j`/marker/cut/rare-set/second-difference, cube coefficient/effective/core `h`, carry set, and the AST guard for float literal, `/`, `/=`, `assert`, `__debug__` and complex literal.

Six survived:

| # | mutation | classification |
|---|---|---|
| 05 | mixed offsets `(0,1)→(0,0)` | benign skip branch (O-1) |
| 30 | cube step `4r→2r` | test too generic (M-4) |
| 33 | signed extreme correction sign flipped | tolerance too loose (M-3) |
| 39 | `float(1)` injected | guard gap (M-5) |
| 40 | `math.sqrt(2)` injected | guard gap (M-5) |
| 41 | `2 ** (0 - 1)` injected | guard gap (M-5) |

## 5. Closing statement
No Critical or Moderate issue; the mathematics of all four fronts is accepted as written pending the Minor repairs above. This note adds no kernel-verified or Lean-supported claim, upgrades no benchmark status, and edits no registry entry. Cross-provider AI review is not independent human peer review.
