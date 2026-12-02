# Phase 38 R1 cross-provider adversarial review: Tracks G/H (Lambert closure) and Track I (cyclotomic, point-process)

Reviewer: Claude Sonnet 5.5 (High), `R1-Sonnet`. Authors under review: GPT-6.2 Sol (`W1-GH-Sol`, `W1-I-Sol`). Repository base: `a5c36bf`.

**Scope disclaimer.** This is a cross-provider AI review. It is **not independent human peer review**. "No Critical finding" means that one model, re-deriving the arguments and re-running the scripts, found no fatal error. It does not mean the results are refereed.

Reviewed files (none was edited; only this file is added):

- `notes/phase38/w1-lambert-closure-sol.md` with `scripts/phase38_lambert_closure_sol.py` (Tracks G, H).
- `notes/phase38/w1-cyclotomic-pointprocess-sol.md` with `scripts/phase38_cyclotomic_pointprocess_sol.py` (Track I).

Line references `L<n>` are to the note being discussed. `S<n>` are to its script. §11 of the review protocol was not available in the repository, so I applied the ten criteria in §6 below, reconstructed from the assignment.

---

## 0. Verdict

| Target | Critical | Moderate | Minor | Verdict |
|---|---:|---:|---:|---|
| Lambert closure, §1–§3 (thresholds 18/16, `E_+(8)` for `ℓ ≥ 8`) | 0 | 1 | 4 | **Accept with repairs.** Arithmetic and replay are correct. The packet-charge accounting is prose-only, and the margins are thin. |
| Lambert closure, §4 (`D⁺(E(4);2) ≤ 0.882230790`) | 0 | 1 | 1 | **Accept, conditional on the inherited Phase 37 moment constants.** I found no smuggled word floor and no `BA-70` conflict. |
| Lambert closure, §5 (critical `E*(2)`, superpolynomial) | 0 | 1 | 2 | **Accept with repairs.** The argument is correct in structure. The growing-window moment comparison is a sketch. |
| Track I (I1–I4) | 0 | 1 | 5 | **Accept with repairs.** The new proofs hold. The equal-dimension claim needs reframing for priority and for `BA-79`. |

**No Critical finding.** Both scripts exit 0 and every number printed matches its note (§1). The new `D⁺` bound survived an adversarial orbit search (§2.1).

---

## 1. Reproduction

From the worktree root:

```
python -B scripts/phase38_lambert_closure_sol.py             # exit 0, several minutes
python -B scripts/phase38_cyclotomic_pointprocess_sol.py     # exit 0, seconds
```

### Lambert script, printed numbers versus the note

| Quantity | Script output | Note | Match |
|---|---|---|---|
| `F_1,F_4,F_6(200)` bands | [0.008938574, 0.008961883], [0.359377482, 0.359859029], [0.748493006, 0.748959600] | same (L31) | ✓ |
| Ordinary raw budgets `+`, `−` | ≤ 0.582092207, ≤ 0.336438585 | same (L59) | ✓ |
| `E_+` k=18: late, early, credit | 0.012960, 0.008326, 0.010691 | same (L33) | ✓ |
| `E_+` k=17 | 0.495385 | 0.495385 (L35) | ✓ |
| `E_+*` k=15 | 0.492096 | 0.492096 (L35) | ✓ |
| `f₀⁻` bands | 0.503800 (k=18..29), 0.501648 (k=16..29, squarefree), 0.525609 / 0.533806 (k ≥ 30) | same (L35) | ✓ |
| Envelopes | [0.206807, 0.496200] k=18; [0.217475, 0.481692] k=20; [0.298053, 0.377341] k=78; sqfree [0.203853, 0.498352] k=16; [0.300319, 0.373878] k=78; sqfree k=3 [0, 0.998188] | same (L67) | ✓ |
| NAF density `E_+(8)` | ≤ 0.303977546; floors 135/448 (ℓ=7), 313/1024 (ℓ=8), …, 26093/81920 (ℓ=15) | same (L75) | ✓ |
| `E(4)`: `O_13`, capped-run mass, `D⁺` | ≥ 0.929115632, ≥ 0.021629802, ≤ 0.882230790 | same (L83–L85) | ✓ |
| `E*(2)` N=32768 | holes 9638, singles 14525, ≥2: 7623+929+53 = 8605; carry means 4329/16384, 6253/16384, 7363/16384, 1879/4096, 15061/32768; full 15065/32768 | same (L116) | ✓ |

Extra consistency: the script prints ones = 17705/32768 and full carry sum 15065. Their total is 32770, against N = 32768. This matches the conservation identity `mean(A) = f₁ + mean(c)` up to the two endpoint units.

The script's AST audit covers six files (the script and its five imported certificate modules) and found no float constants or constructors. The old mode `previous.adaptive_cut_bound` is recomputed side by side with the new bound for k ≤ 20. The "old" numbers (0.500740 at k=20, and so on) reproduce Phase 37.

### Track I script

All nine `check_*` sections pass and print the lines quoted in the note, including the 84-digit exclusion bound `6388404282991859…3969 > 6.38 × 10⁸³` (I counted the digits). The script has **no AST float audit**, although its last line states "(zero floats)". I ran one myself. There are no float literals, `float()` or `complex()` calls, and every `/` has a `Fraction` operand (finding T-m1).

---

## 2. Independent checks I ran (none is part of the repository)

### 2.1 The `D⁺(E(4);2)` bound against explicit invariant measures

I re-evaluated the Phase 37 helpers `radial_floors` and `phase_gap` at `t₀ = (O₁₃ − C_upper/2)/12 = 0.0216298027` and got `1 − gap = 0.88223078935`. This agrees with the note.

I then tested the bound against periodic orbits. These are legitimate counterexample candidates, because the proof uses only the capped-run mass `Σ min(m,12)/N ≥ 12 t₀ = 0.259558`.

- **Single-one orbits** `1/(2ⁿ−1)`: the capped-run mass is `12/n`, so the input allows `n ≤ 46`. The exact discrepancy is `D₄₆ = 0.8817934783`. The claimed bound exceeds it by `4.4 × 10⁻⁴`. The next orbit has `D₄₇ = 0.8836436`, and it is excluded because `1/47 < t₀`. So the bound sits in the narrow window `(D₄₆, D₄₇)`. This is strong evidence that the bound is not violated. It is also nearly sharp for any argument that uses `t₀` alone.
- **Two-ones orbits**, all n ≤ 69 (2104 admissible): max `D = 0.8528`.
- **Random 3–6-ones orbits** (20 000) and **hill-climbing** over bit flips (60 restarts, length 20–80): max `D = 0.8799` (single one, n=45). Nothing exceeds 0.88223.

### 2.2 The identities behind §4

1. **Window carry inequality.** If a window of `G` raw columns contains a raw arrival and all `G` completed digits are 0, then `c_j ≥ 1`. Indeed `c_j = 0` forces `A_i = c_i = 0` along the window.
2. **Capped-run identity.** `P(window contains a one) = f₁ + N⁻¹ Σ_runs min(m, G−1)`. Each one at `i` with `m` preceding zeros is the first one for `min(m+1, G)` starts.
3. **Carry mean.** The carry mean is `C/k − f₁`, since `ΣA = Σd + Σc` up to endpoints.

Together these give `R_cap/N ≥ O_G − C/k` with `f₁` cancelling. The same chain was used in Phase 37, and now only `O_G` has improved (0.836 → 0.929, with `G` going from 16 to 13). The per-run phase count `(r+1)·min(m,G−1)/(G−1) ≤ min(m,r)+1` holds for `r ≤ G−1`. I checked both cases `m ≥ r` and `m < r`.

I also re-derived the escape accounting. The number of `(source, start)` pairs with nominal column in the inner interval but actual column outside the window is exactly `(L−W)₊ + (W−R)₊` per source. The loss formula `E(L−W)₊ = Σ_{r<L} F_r` and `E(W−R)₊ = log 200 − R + Σ_{r<R} F_r` is right.

A back-of-envelope check: the Poisson void `e⁻³ = 0.049787`, the loss `0.02108` (using the printed upper CDF bands) and the claimed `1 − O₁₃ = 0.070884` leave a polynomial slack of about `2 × 10⁻⁵`. This is consistent with the Phase 37 factors, which I printed: even orders `1.0000001`, odd orders `≈ 1 − 10⁻⁶`, 14 entries. So `factors[order−1]` is in range for degree 14 and for `tags=2`.

The majorant polynomial is correct. Its roots `1,2,3,4,5,6,7,8,9,10,12,13,15,16` come in consecutive pairs, so it is nonnegative on integers and equals 1 at 0. The `ceil`/`floor` directions in `void_coefficients` are right: negative odd coefficients are multiplied by lower factors and rounded up.

### 2.3 Mark CDF recursion

I re-derived `uF_r(u) = ∫_{u−1}^{u} F_r + ∫_0^{u−1} F_{r−1}`. Right sums give the lower bound with denominator `n−1`, and left sums give the upper bound with denominator `n`. This matches S29–S50, including the `lower[r−1][split+1] − SCALE` and `upper[r−1][split]` indices.

### 2.4 Grouped-prime popcount bound

- The tail formula `(cap+1)(p−1)+1 / ((p−1)p^cap)` is right.
- The `mass_loss·bitlength` correction at S103–S108 is a valid overcount control: ℓ¹ loss at most `6·675` ticks and `metric ≤ bit_length`.
- Path savings are nonnegative because both popcount and NAF weight are submultiplicative.

### 2.5 Raw-window variance at accessible `N` (calibration only)

For critical `E*(2)` I computed the variance of the raw window count `S_v` for `N = 2²¹`. For `v = 16, 64, 256, 1024` it is `0.77, 0.75, 0.78, 0.75`. It does not grow with `v`, whereas the §5 reference law is Poisson with variance `v`. There is **no contradiction**. The Phase 37 statement takes `N → ∞` first. The shift `ω(n)` then has spread `√log log N` far exceeding `√v`. At `N = 2²¹` it is about 1.6. This has two consequences:

- The finite measurements in §5 cannot corroborate any Poisson-regime claim. The note labels them finite measurements and correctly claims nothing from them.
- The order of limits (`N` first, then `W`) is essential in the §5 argument. It is stated at L89 and L99–L101.

### 2.6 Cyclotomic denominators with other parameters

I re-implemented formulas (1)–(2) with exact fractional parts. I used random admissible exponents (`o | m`, `p ∤ m`, `m ∈ (S/p, S)`) and the weight pattern `p, p+1, …, p−1`. The cases were `(p,b,r) ∈ {(3,2,1), (3,2,2), (5,2,1), (5,2,2), (3,4,2), (7,2,1), (5,3,2)}`, with 2–3 blocks and about 3400 cuts each, including every `m·p^j ± 1`. I compared the true denominator with the prediction "first nonresonant settled block, depth `k` before the first switch and `k+1` after". There were **zero mismatches** in about 24 000 cuts. This is independent of the script's single `(3,2,1)` case.

---

## 3. Lambert closure: audit

### 3.1 §1 threshold descent (k ≥ 18 ordinary signed, k ≥ 16 squarefree signed): **replay correct; proof is prose-level**

I re-derived the components and found no error.

- **Two-sided mark bands.** Correct, as in §2.3 above. The bands tighten the Phase 37 upper-only values, as expected.
- **Capped charge.** The indicator bound `1[Σx_i ≥ 1] ≤ Σ min(1, x_i)` is right and handles joint overflow with one shared threshold.
- **Missed-anchor charge** `s·F_{ℓ₀−1}(200)/k` per horizon is right. The per-horizon use is legitimate because the cut `j = q₀ − a − 1 − h` differs for each `h`. Charges therefore add over `h`, as the script does with `tails`.
- **Pair bound.** The two-case minimum is right: `(s/k)·factor₂` against the integral of the polynomial `q_adj` over `[t − s/k, t]`. I checked that `q` with roots in pairs `(1,4,7,10,13,16)` is nonnegative on integers, that `tags=2` shifts the factor order correctly, and that `capped ≥ 0` is asserted.
- **Layer decomposition.** `costs[0] + Σ incr_i 1[W>i]` gives `pair·prefix[index] + suffix[index]`, with `index = first i with survival_i < pair`. This is correct.

Replay is exact: every rounding direction I checked is outward, and `old`/`new` bounds are printed side by side for `k ≤ 20`.

**S-M1 (Moderate).** The proof of the packet inequality (L37–L59) is prose. It is a modification of the Phase 37 accounting, with four new devices: a minimum omitted count `ℓ₀ ∈ {1,2}` chosen per horizon, a "jointly counted" capped overflow charge, a second pair bound with integrated priorities, and an enlarged void polynomial. The script certifies the arithmetic of the inequality. It does not, and cannot, certify that every deduction is charged exactly once. The conclusion has small margins: `+0.0038` at ordinary `k=18` and `+0.0016` at squarefree `k=16`. An unaccounted deduction of a few thousandths would flip it. I found no uncharged event, but the injectivity statement at L39 ("injective into cuts even with adaptive Δ_h") is inherited with a changed rule (`ℓ₀`, `(a,b)` pairs, two exclusion windows).
**Repair:** add a short lemma listing, for one anchor and one horizon, the disjoint events whose probabilities are charged (anchor miss, left spill, overshoot, right bad opponent, far opponents, near guarded pair, bad strip), and show that their union contains every failure of the selected cut. Mark the threshold as **Paper proof + Finite certificate with the charge lemma pending**.

### 3.2 §2 fixed-window envelopes: **correct**

The consecutive-integer carry range `[⌊(V−L)/2^H⌋, ⌊(V+L)/2^H⌋]` is right (S291–S299; I confirmed `12480` exhaustive window checks). The `f₁` envelopes are cluster envelopes and are labelled as such.

### 3.3 §3 grouped primes and power-of-two radices: **correct, one gap**

The NAF floors reproduce, and `135/448 < 0.303977546 < 313/1024`.

**S-m1 (Minor).** "Every length 8,…,15 clears the new bound, giving every ℓ ≥ 8 by superadditivity" (L75). The statement and proof of superadditivity of `ℓ·κ(ℓ)` are not given. The Phase 37 R1 review flagged exactly this (A-M1). Every ℓ ≥ 16 is a sum of parts from `{8,…,15}`, so the repair is one sentence plus the lemma.

**S-m2 (Minor).** The script prints `[exact] E_+*(8): density 1/4 equals the block floors for l=2 and l=3` (S265) without an assertion. I checked it independently: `naf_floor_dp(2) = naf_floor_dp(3) = 1/4`. Add the assert.

**S-m3 (Minor).** `naf_floor_dp(4) = 9/32 > 1/4`, so squarefree `E_+*(8)` is already decided for `ℓ ≥ 4`. This is only implicit in L13 ("open: bases 4, 8"). State it, or cite the Phase 37 theorem that contains it.

### 3.4 §4 `D⁺(E(4);2) ≤ 0.882230790` (the new theorem): **correct; does not violate `BA-70`; no unproved word floor**

What the proof uses beyond Phase 37 is only an improved lower bound for the occupancy `O₁₃`. The input `t₀` is the normalized capped zero-run mass, derived rigorously in §2.2 above. **No lower frequency of a specific word (`01`, `10`, `101`, `110`) enters.**

`BA-70` states that no argument using transition floors `≤ 1/59` can reach `0.9`. Here the effective floor is `t₀ = 0.0216298 > 1/59 = 0.016949`, which is exactly the barrier's stated bypass. The orbit `1/(2⁵⁹−1)` has capped-run mass `1/59` and is excluded by the input, while the new bound is consistent with the surviving orbits (§2.1). The pin by `1/(2⁴⁶−1)` is a stronger statement than the note's own, and I recommend recording it (finding G-m1).

**G-M1 (Moderate).** The headline depends on an inherited hypothesis that the note states only in one line (L81): "the unanchored CRT sum of order `i` ... has the same two-sided factors as the companion". The factor list was certified in Phase 37 for the signed companion (`adjusted_polynomial`). For the ordinary row the nominal shift is `v₂(τ_{≤z}(m))`, which differs from the squarefree shift `ω_{≤z}(n)`. The note argues that the Gaussian lattice sum and the local CRT density are the same. This is plausible and I found no error. But the dependence is exactly where the `0.9` milestone could fail: `t₀ ≥ 1/47` needs `O₁₃ ≥ 0.9249`, so any loss of 0.004 in the occupancy bound would void the conclusion.
**Repair:** add a short lemma "unanchored ordinary moment comparison up to order 14" stating the exact factors used and their dependence on the mark period. Keep the label **Paper proof** until it is written.

**G-m2 (Minor).** `O_G` is defined as a lower prefix probability and `C` is replaced by `C_upper` (`1.339116`). This is correct, but the note should state that `C` is the limit of the raw mean and that `liminf` and `limsup` are used consistently.

### 3.5 §5 critical `E*(2)` (superpolynomial `0^W`, `1^W`, carry truncation): **structure correct; growing-window comparison is a sketch**

What I verified from first principles:

- **Window identity.** `S_i = Σd + Σc_{j−1} + c_left − c_right`. For `1^W`: `S_i ≥ v − c_right`. For `0^W`: if a guard arrival exists, then a zero carry at any selected column would force all later raw entries in the zero run to vanish, contradicting the guard. Hence `c_{j−1} ≥ 1` throughout and `S_i ≥ v − c_right`. Both parts are correct.
- **Cubic statistic.** With `g(x) = −x(x−1)²` and `X = (Z − v + M)/⌈√v⌉`, the Poisson centered moments `0, λ, λ` give `E g(X) → 2`, since `E X → 0`, `E X² → 1`, `E X³ → 0`. On the good event all `X_i ≥ 0`, so `g(X_i) ≤ 0`. Markov applied to the `2p`-th centered moment of the average of `m ≍ W^{1/2}` independent terms gives `O_p(m^{−p}) = O(W^{−p/2})`. Taking `p > 2A` is enough.
- **Carry truncation.** `0 ≤ c_j − c_j^{[W]} ≤ a + 1[0^r] + 1[a ≥ 2^{−r}]` is right (case `a < 2^{−r}`: the carry increases only if the completed phase is `< a`, forcing `0^r`; otherwise `⌊x+a⌋ − ⌊x⌋ ≤ a+1`). With `r = ⌊W/2⌋` it gives power savings.
- **Run tails.** A run of length `g > 2W` contains at least `g/2` copies of the length-`W` word.
- **No conflict with a barrier.** This is a far weaker statement than simple normality, and none of `BA-71`, `BA-75`, `BA-79` is touched.

**G-M2 (Moderate).** The comparison of mixed proxy moments with independent Poisson moments, uniformly as the window `W` grows, to error `O(W^{−B})` for all `B`, is asserted from a sketch (L99–L101). The Phase 37 error is `O_{k,r}(W^r(β + W^{−r−4} + T^{−2}))` with fixed parameter choices that give only `W^{−4}`-type savings. The new argument re-chooses `T = W^C`, `β = W^{−C'}` and band degree `O(log W)`. I believe the exponent `−1 + 1/8 + (2m₀+4)β` stays negative, because `m₀ = O(log W)` and `β` is a negative power of `W`. But the following are not written out:

1. the mutual consistency of the parameter choices with the strip, product-cutoff and Brun/band errors for all moment orders `≤ 6p`;
2. the expansion of the `2p`-th centered moment of the cubic average into raw moments with polynomially bounded coefficients;
3. that bins separated by `≥ v ≥ B₀ = O(log W)` remain disjoint after the right-edge extension.

**Repair:** state as a lemma "(multi-bin moment comparison) for all `A, p`, there are `C, C'` so that for `W ≥ W₀` and any `≤ 6p` bins inside a span `O(W)`, the proxy raw moments of degree `≤ 6p` agree with independent Poisson(`v+B₀`) moments within `W^{−A−6p}`", with parameters listed, and give the Phase 37 step-3 exponent computation again with these parameters.

**G-m3 (Minor).** L91: the layout "`m ≍ W^{1/2}` disjoint subwindows of width `v` separated by gaps ≥ v, plus a guard of `v`" needs `m ≤ (W−v)/(2v) ≈ W^{1/2}/2`. Fix the constant (`m = ⌊W^{1/2}/2⌋ − 1` suffices).

**G-m4 (Minor).** The "Finite measurement" (L116) is accurate and labelled. It should add one clause saying that the raw window variance at accessible `N` is bounded, not `~v` (§2.5 above). The prefix data therefore do not test the Poisson regime of the proof.

### 3.6 §6, §7 (multi-one words; dyadic cancellation)

The `window_digits` examples (11 from raw `(1,1)`/`(0,2)`, 101 from `(0,2,1)`/`(0,2,0)`) are right and checked at S317–S318. The coefficient identities `K(Q) = 2E(Q²) − E(Q⁴)`, `M*(Q) = K*(Q²)` and `I_j(P+K, M+K) − I_j(P,M) = J_j(P,K) − J_j(M,K)` are exact (S360–S377: 5155 checks). No barrier is touched: `BA-73`/`BA-78` are only restated, not circumvented.

### 3.7 Lambert-side header

**G-m5 (Minor).** L3 says "Baseline 780f4fb" while the assignment base is `a5c36bf` (Phase 38 base `153bdcd` in the ledger). The commit exists, but state the intended base to avoid ambiguity.

---

## 4. Track I: audit

### 4.1 I1.1 exact denominators (including activation): **correct**

I derived (1) from lifting the exponent: `b^{−mp^j} ≡ 1 (mod p^{j+1})` and `(p−1)Σ_{j≤d}p^{−j} = p − p^{−d}`. I derived (2): `(p−1)p^{−k−1}(p − Q_j)` with `Q_{2r} = p−1`. It vanishes exactly on odd stages, and has denominator `p^k` before the first switch and `p^{k+1}` on the other nonresonant stages. The strict dominance of the first nonresonant settled block follows from `L_{i+1} ≥ L_i + 2` (exponent `≥ k_i` against `≤ k_{i+1}+1 ≤ k_i − 1`). Unsettled blocks have depth 0 and integral contributions. My independent replay agrees in all 24 000 cuts (§2.6).

### 4.2 I1.2 equidistribution, extrema and word/discrepancy laws: **correct**

- **Completion estimate** (L42). I re-derived it. Split `j` modulo `o_B p^{v−λ}`. Then `(1 + p^v w₁)^i ≡ 1 + i p^v w₁ (mod p^d)` for `2v ≥ d`, giving geometric sums with ratio `e(aB^{j₀}w₁/p^{d−v})`. The residues repeat at most `p^{2v−d} ≤ p` times, and the sum of `1/‖x/p^{d−v}‖` over distinct residues is `O(p^{d−v} log p^d)`. The bound `O(√(p^d) log(2p^d))` for an interval of any length is correct for `p` odd and `d` large. It needs `d − v ≥ λ`, which holds for large `d`.
- **Aggregation across cells.** The `O(log²N)` event intervals times `O(√N log N)` give `O(√N log³N)`. The first nonresonant block (index `≤ J`) has depth `→ ∞`, which is needed, because for bounded depth the sum is a Gauss period and does not vanish.
- **Extrema.** For a single run `[a,c)` I computed `ζ_min = (c−a)/((p−1)a)` and `ζ_max = p(c−a)/((p−1)c)` from (4). They satisfy `(1−ζ_min)/ζ_min = p(1−ζ_max)/ζ_max` exactly (the sharp odds bound). This is also asserted at S120. The `p=3, b=2` example `[4/3, √5)` is right.
- **Mixture formulas.** `D_N = ζ_N D(ν)` follows from linearity. The entropy sandwich `[(1−ζ)ℓ, (1−ζ)ℓ + log_b(2π)]` follows from concavity and the binary-mixture bound.

So `(TW)` and `(AG)` are discharged for this nested bounded-weight family. The scope is correctly limited to that family (L59). `BA-79` is correctly acknowledged: for this family equal pairs remain excluded.

**T-m2 (Minor).** The grid approximation needs the endpoints of `R` to lie in the open interval `(1, p)` (since `pm/S_i ∈ (1,p)`). This is handled by "rotate the logarithmic scale so a gap contains the seam" (L55). I verified that a rotation only reparametrizes (4), but say so in a sentence.

**T-m3 (Minor).** Notation: the letter `π` is used both for the period of `r₀` and in `log_b(2π)` (L57). Rename the period.

### 4.3 I1.3 square packets and equal dimensions: **mathematics correct; framing needs repair**

The construction is correct:

- `P = b^r r! + 1 ≡ 1 (mod ℓ)` for `ℓ ≤ r`, so aligned and ordinary `ℓ`-word counts agree over one period (checked at S49–S52 for `b ∈ {2,3}`, `r ≤ 4`).
- The error budgets (`o_ℓ(N)` from per-period errors, `O_ℓ(N^{3/4})` from partial periods, `O_ℓ(√N)` from seams) are right.
- The era rule gives cluster interval `[α, β]` for the active fraction.
- The example `b=2`, `r₀ = 1/5` gives `D(ν) = 2/5` and `D_N = (1 − 2/5)(2/5) = 6/25`. This is verified at S74–S81.

**T-M1 (Moderate, novelty and priority; not a mathematical error).** Two points.

1. The note correctly says abstract realizability of pairs is classical (L67). The cited source, the introduction of Doty–Lutz–Nandakumar, is a paper on rational-affine invariance. I could not confirm (a short web search did not surface it) that it states the pair-realizability result. The classical Eggleston-style "free digits on a density-`α` set" construction and the Athreya–Hitchcock–Lutz–Mayordomo strong-dimension framework ([arXiv cs/0211025](https://arxiv.org/pdf/cs/0211025)) are the more likely references. Please re-check the citation and cite the right source for the existence statement.
2. This construction is **not cyclotomic**. `BA-79` lists "a non-cyclotomic construction" as the bypass for equal dimensions and states that frozen lacunary cyclotomic combinations cannot give `α = β`. The Phase 37 question (`I3.3`) was whether a coupled cyclotomic series can. The note correctly says that remains **Open** (L67), but the front matter (L3) and any registry entry should not suggest that the equal-pair question for the cyclotomic family is resolved. The genuinely new content is the explicit packet formula with simultaneous word-frequency and discrepancy laws.
**Repair:** register it as a separate result ("explicit arithmetic series with prescribed `(dim_FS, Dim_FS)`, word frequencies and discrepancy"), and leave the cyclotomic equal-pair item Open.

### 4.4 I1.4 mixed primes: **correct as a conditional bound; honestly left Open**

The two-prime Gauss-sum/bounded-index argument (L73) is a sketch (**Paper proof**). The conclusion is labelled correctly: cancellation for two fixed primes with both moduli of order `N` is **Open**. The script checks only the synchronized period at modulus `3⁴·7³` (3 fibres of the top digit each). I found no error.

### 4.5 I2 dense arithmetic remainder: **correct, conditional on GF-192**

- The type mass `O(1/(2^j 3^k))`, the Cauchy–Schwarz label budget `√(lcm)·√(mass)`, and the summability of (7) are right. The mass of a fixed type tends to `1/(3·2^j 3^k)`.
- With `M = K = ⌊(κ/2)log_b N⌋` the bracket in (5) is `O(1/M)`, which gives `O((log N)^{−1/2})`. For the Stoneham-type principal part the Erdős–Turán computation with cutoff `N^{1/4}` gives `D_N(y) = O(N^{−1/4})`. I redid it: `Σ_{h≤H}(√N log²N + h)/(hN) ≪ N^{−1/2}log³N + N^{−3/4}`.
- Digits are in `{1,2,3}` and valid for `b ≥ 4`.
- The full-support argument against any fixed finite grid is correct (`k = 0` types have unbounded periods `2(2j+3)`).

(5) itself, and its extension to jointly compressed representatives that are real phases rather than digit words (L90), are inherited from GF-192 and not re-derived here. This is the same inheritance as in Phase 37.

### 4.6 I3 cubic regrouping: **correct**

Formula (8) is right: `1/((1−X)(1−cX)) = (1 − c̄X)/(1 − X³)`, so `f(p^e) = 1, −c̄, 0` for `e ≡ 0,1,2 (mod 3)`. The uniqueness of `n = d³m`, the Möbius inversion (9) and the shell-truncation error `O(R/D²)` are right. The limitation example is right: for modulus 7, `51 = 3·17 ≡ 23 (mod 7)` with coefficients `ω` and `−ω` (I recomputed). Likewise `22 ≡ 13 (mod 9)`. The script checks 3600 coefficient and inversion identities.

### 4.7 I4 reciprocals: **correct**

- **(10)**: the difference of centered counts on `[a, a+L+M)` and `[a+L, a+L+M)` is `(1−1/b)L`, so one of the two is at least half of that; normalizing by the window length gives the stated bound. It correctly stays **Conditional** on the GF-179 numerical calibration.
- **(11)**: `1536/t² = 24³/(9t²)` from `U ≥ tB/24`, `Σ_{j<3t}2^j ≤ B³`. Verified, and checked exactly at S373.
- **(12)**: the Hölder step is right.
- **(13)–(14)**: the identity `H_J − H_{J+1} = 3^{d−(J+1)}X^d H_J H_{J+1}` is exact. For (14) I rederived the bounds `u/A² − (9/4)u² ≤ Δ/(A(A+Δ)) ≤ u/A² + v` with `v ≤ (s/2)z^{3d+1}`, and the geometric sums `−9s²/(4(4^{2d}−1))` and `+s/(2(4^{3d+1}−1))`.
- **150-column gap**: the 84-digit bound is replayed exactly. The upper tail uses `c_m < m` and the sum `(12·start+4)/(9·4^{start−cut})`. This is dimensionally consistent with the unscaled true coefficient (the other part is divided by `modulus`). The irrationality criterion for a gap `g ≥ (4/3+δ)log₄M` is correct: `3^{e_M} ≤ M`, tail `≪ M^{1/3+ε}4^{−g}`, requiring `ε < δ`.

**T-m4 (Minor).** The cube set in the 150-column certificate uses positive `x, y, z ≥ 1`. State that this matches the definition of `C₁(3)³` in GF-191 (the replay is exact, but its convention is inherited).

### 4.8 Track I script

**T-m1 (Minor).** No AST float audit, although the last line states "(zero floats)". Add the same audit as in the Lambert script (I verified there is none).

**T-m5 (Minor).** `check_cyclotomic` exercises only `p=3, b=2, r=1`. My own check (§2.6) shows no problem for other parameters, but the script should include one case with `r=2` and one with `p=5`.

---

## 5. Not independently verified

- The Phase 37 inputs used as black boxes: the signed descent machinery (Prop. 2.1 and the CRT/Selberg/band factors `single`, `factors`), GF-136, GF-165, GF-176, GF-178, GF-186, GF-189. I checked that the *interfaces* are used consistently (orders, tags, rounding directions).
- GF-192 (formula (5)), GF-179 constants, and the GF-187/GF-191 definitions underlying I3–I4.
- The Bourke–Hitchcock–Vinodchandran block-entropy characterization and the Erdős–Turán inequality (cited as **External input**).
- Dirichlet's theorem (used in I3) and the CM sign facts for 13 (the script checks the `13m+1` relation for `m` up to 16000).
- The sieve counts of `E*(2)` and the signed NAF floors beyond the stated replay.

---

## 6. §11 criteria summary

| # | Criterion | Outcome |
|---|---|---|
| 1 | Exact equality and identities | Window/carry, coefficient/gauge, borrow, lag-resolvent, Stoneham, extrema-odds identities all verified (exact). |
| 2 | Summation, convergence, regrouping | Absolute convergence for (9), the `K*` series, and geometric tails in (14) is justified. |
| 3 | Term counting, multiplicities, off-by-one | Escape counts, per-run phase counts, `1,3,6` multiplicities, run-capping formula verified. Minor spacing in G-m3. |
| 4 | Hypotheses and order of limits | `N → ∞` first is stated and essential (§2.5). Inherited hypotheses are flagged G-M1, G-M2, T-M1. |
| 5 | Radix | Base-`2^ℓ` claims for `ℓ ≥ 8` (ordinary) and squarefree `ℓ ≥ 4` rely on superadditivity (S-m1, S-m3). |
| 6 | Barrier conflicts | `BA-70`: no conflict, bypass used legitimately and with a near-sharp pin (§2.1). `BA-75`: threshold lowered as its bypass allows. `BA-79`: consistent (T-M1). No other barrier touched. |
| 7 | Novelty | `D⁺ < 0.9` for `E(4)`, the lower thresholds, and the superpolynomial `E*(2)` words are new relative to Phase 37. The equal-dimension realization is classical in substance (T-M1). |
| 8 | Historical priority | Citations for pair realizability need re-checking (T-M1). Classical sources (Erdős–Turán, BHV) are correctly marked External. |
| 9 | Evidence labels | Mostly accurate. The packet inequality and the growing-window moment comparison should carry a "charge lemma pending" caveat (S-M1, G-M2). |
| 10 | Replay fidelity | Both scripts exit 0; all printed numbers match; rounding directions are outward; two unasserted/unaudited items (S-m2, T-m1). |

---

## 7. Complete findings list

**Critical:** none.

**Moderate:**

- **S-M1** (L37–L59). Packet-charge accounting for the new thresholds is prose; margins are `0.0038` (k=18) and `0.0016` (squarefree k=16). Add a charge lemma.
- **G-M1** (L81). The ordinary unanchored moment factors are inherited from the signed companion; `D⁺ < 0.9` depends on `O₁₃ ≥ 0.9249`. State the lemma and its factors.
- **G-M2** (L99–L101). Growing-window multi-bin Poisson moment comparison to `O(W^{−B})` is a sketch. Write the lemma and re-do the exponent computation.
- **T-M1** (L63–L67). The equal-dimension realization is classical in substance, the cited source may be wrong, and it does not resolve the cyclotomic `I3.3`/`BA-79` question. Reframe and re-cite.

**Minor:**

- **S-m1** superadditivity unproved (L75). **S-m2** unasserted print (S265). **S-m3** squarefree `ℓ ≥ 4` implicit (L13). **G-m1** record the `D₄₆` pin and update `BA-70`. **G-m2** state `liminf`/`limsup` use for `O_G`, `C`. **G-m3** subwindow layout constant (L91). **G-m4** add the bounded-variance remark to the finite measurement (L116). **G-m5** baseline label (L3).
- **T-m1** no AST audit in the Track I script. **T-m2** endpoints in `(1,p)` and rotation (L55). **T-m3** `π` notation (L57). **T-m4** state the positive-triples convention (L213). **T-m5** broaden `check_cyclotomic`.

---

## 8. Evidence-label hygiene and registry impact

- The `D⁺(E(4);2) ≤ 0.882230790` result closes the Phase 37 `0.9` milestone. Its label, **Paper proof + Finite certificate**, is accurate only while the inherited moment lemma (G-M1) is stated. The registry entries `GF-178`/`GF-185`, `BF-18` and `BA-70` should be updated together. Add the `D₄₆ = 0.8817934` pin: no argument that uses only a capped-run floor `t₀ ≤ 1/46` can go below that value.
- Binary simple nonnormality for `E_+(2^k)`, `k ≥ 18`, and `E_+*(2^k)`, `k ≥ 16`, rests on the `k ≥ 30` Phase 37 uniform bounds plus the replayed band. Label: **Paper proof + Finite certificate**.
- The `E*(2)` superpolynomial statements are **Paper proof** (with G-M2 as the open exposition gap). Simple normality of `E*(2)`, the critical carry comparison with `1/2`, and the finite carry means remain **Open / Finite measurement**.
- Track I statements are **Paper proof** with the stated **External input** and **Conditional** labels. I3.3 equal pairs for cyclotomic series stays **Open**.
- Nothing in either note changes a benchmark status from finite computation, heuristics or cross-model review. No benchmark roster item is added, removed or renumbered.

**Reminder.** This review is a cross-provider AI review and is not independent human peer review. The Moderate repairs should be made and re-audited before any result is promoted in the registry.
