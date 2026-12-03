# Phase 42 Wave I cross-provider review `R3-Sonnet`: Tracks D, G/H and Wildcard-Astra

Reviewer: Claude Sonnet 5.5. Base: `c8a42f5` on `t3/phase42-wave-i-cross-provider-review`.
Reviewed: [w1-automata-astra.md](w1-automata-astra.md) with [phase42_automata_astra.py](../../scripts/phase42_automata_astra.py); [w1-joint-crossapp-sol.md](w1-joint-crossapp-sol.md) with [phase42_joint_crossapp_sol.py](../../scripts/phase42_joint_crossapp_sol.py); [w1-wildcard-astra.md](w1-wildcard-astra.md) with [phase42_wildcard_astra.py](../../scripts/phase42_wildcard_astra.py).

**Scope statement.** This is a cross-provider AI review. It is **not independent human peer review**. It changes no registry entry, benchmark status, note or script. Line references are to the files as committed at `c8a42f5`.

## Verdicts

| Deliverable | Verdict | Critical | Moderate | Minor |
|---|---|---|---|---|
| Track D, `W1-D-Automata-Astra` | **Sound with repairs** (all repairs are presentation or scope) | 0 | 1 | 4 |
| Tracks G and H, `W1-GH-JointCrossApp-Sol` | **Sound with repairs** (two finite-certificate labels overstate what the script checks; the mathematics holds) | 0 | 2 | 5 |
| Wildcard Astra (Stern) | **Sound with repairs** (attribution and scope sentences only) | 0 | 0 | 4 |

No mathematical error was found in any headline claim. Every claim I could test independently reproduced. The findings below concern evidence labelling, scope statements, hypotheses and novelty accounting.

## 0. What was run

All three verifiers pass on a clean checkout (`python scripts/phase42_automata_astra.py`, `…_joint_crossapp_sol.py`, `…_wildcard_astra.py`). Their final lines match the notes' quoted numbers (minima 1, 5, 15, 255 and 527; 8,192 cells; 331 leaves with losses 791..920; 27,100 rows; slack `57/2·10⁴⁶ = 285/10⁴⁷`; Stern 5/8, 5/12, 3/5, 1/5, 13/24, 5/36, 21/40, 1/12).

Independent checks (my own code, scratchpad only, no files left in the repository):

| # | Independent check | Result |
|---|---|---|
| 1 | Stern `H(n) mod d` density, brute force to 2²⁴ terms, all `d ≤ 60` plus 72, 81, 96, 100, 144, 162, against `A_d·B_d/d` | worst deviation 1.1·10⁻³ (finite-N); exactly 0 hits at 3 mod 4 |
| 2 | Stern site→word mechanism by long division, `d = 3,5,7,9,15,21`, 5-bit words, against predictions from the actual finite `H(n+1)` | residual ≤ 58 words of 43,702 (edge shifts only) |
| 3 | `ψ(1/2)/d` one-frequency, `d` up to 45, numerics against an independent row model against `(1−z)/2` | all three agree (e.g. 0.375 at `d=5`, 0.4286 at `d=7`, 0.45 at `d=11`) |
| 4 | Witnesses `11/255·φ(−2⁻⁸)` and `1/527·φ(−2⁻⁸)` at 2²² bits | 4-bit words uniform to 2.4·10⁻⁴; `00000` frequency 0 and 0.0349 (≈ 7/200) |
| 5 | Undilated `φ(−1/2)/d`: numerics for `d ≤ 63`; row-model scan of **every odd `d ≤ 1201`** (no descent) | simply normal for all; order-2 uniform for none |
| 6 | **Independent exhaustive minimum-denominator search** (own numpy row model, all odd `d`, all dilations `h ≤ ord`, all unit numerators) | free numerator: first hits 5 (h=4), 15 (h=4), 255 (e.g. a=11, h=8), no order ≥ 5 up to 255; numerator 1: first order-4 hit 527 (h=8), none below to 530 |
| 7 | Operator laws `P=x²−x+1` at `d=7,9,25` (E and E³), `P=x` at `d=5` incl. aligned base 4, numerics at 2²² bits | all within 3·10⁻³ of the note's fractions |
| 8 | Exhaustive `d=3`: 27 residue functions × 2 signs, own model | **15** laws for E, **3** for E³, uniform law absent in both |
| 9 | Quartic `W`, `r=3` degree-8 formula, dense spectrum `−S_m+S_n`, polygonal `T−G_s` (s = 4,5,7,8) at 2²³ bits | all within 2·10⁻³ of the closed forms; `T−G₆` frequency 0.0002 |
| 10 | Four-ray resets, `n ∈ {1,2,3,5,10,37,100}`: seeds, parities, `Σ(−1)^m/m=0`, proper subsets nonzero, `3^{j+1} ∣` packet for `j ≤ 5`, spread `= z/w` | all hold; spread 1.48 → 1.0099 |
| 11 | Mask flow behind `(2+1/28, 2+5/32)`: past average of the prime-5 rank mask over `N ∈ 5^e·[1,5)`, e = 8..25 | min → 1/28 (from below), max = 5/32 |
| 12 | Padé reduced-denominator coprimality, `x ∈ {−1,1,2}`, `p ∈ {3,5,7,11,13}`, `n < 140`, plus the 2-adic rule at `x=2` | 2,208 checks, 0 mismatches |
| 13 | `log den` slopes: π/4 row at `X=1765`; `L(1,χ₁₂)` row at `X=1801`; Cahen prefixes `k ≤ 8` | 4.052 vs 4.071; 3.169 vs 3.185; `log(next term)/log Q → 3.00` |
| 14 | Row identities for `a_m`, `l_m` against π/4 and `log(2+√3)/√3` | agree to 40 digits |
| 15 | Cap-M bound against **computed** Hausdorff dimensions (Chebyshev transfer operator, N = 28, reproduces `dim E_{1,2}` and `dim E_{1,2,3}` to 10⁻¹⁵), every nested pair in `{1..M}`, `M ≤ 6` | holds for all pairs; smallest actual/bound ratio ≈ 60 |
| 16 | `178481` prime; `ord₂ = 23`; `p−1 = 2⁴·5·23·97`; `v₂(130!) + G(130) = 128 + 663 = 791` | matches the note's least loss |

---

## 1. Track D: `W1-D-Automata-Astra`

### What I verified mathematically

- **ψ(1/2)/d (L19).** The reflection `H_{−2−n} = −H_n` is correct (I re-derived it from `u_{−1−n} = u_n`). Opposite heads give complementary leading bits, and a zero row always faces a positive tail, so the one-frequency is exactly `(1−z)/2 < 1/2`. The independent row model reproduces this exactly at d = 3..15 and numerics agree.
- **φ(−1/2)/d simple normality for every d (L19).** The paired rows `n ↔ −1−n` have opposite heads and opposite next signs; this also pairs the two zero rows. The argument is rigorous for every numerator and dilation. It is *simple* normality only, and the note says so.
- **Drift reduction (L21–27).** The identity `F_g(j'/B) = j'/B` is equivalent to uniformity at `d` because `m` permutes the nonzero dyadic cut indices. I re-derived it.
- **Odd-order obstruction (L29, L41).** With `o` odd, the total `(row, clock)` count has exactly one factor of two, so no bin mass can equal `1/4`. This justifies "7 cannot give order two for any numerator or dilation". My search is consistent: no `d` with odd order appears among the order ≥ 2 hits for small `d`.
- **Support bound (L45).** `b^k ∣ k·lcm(2,k)` leaves only `k = 1,2,4` for `b = 2`, and no `k` for `b ≥ 3` (since `3^k > 2k²`). Correct.
- **§2 phase boxes.** The survival-function integral `π_i = (w/W_i)∫₀¹Π(1−wz/W_j)dz` is correct (I re-derived it). The linear independence of `√(squarefree)` over `ℚ` gives independent phases. The Euler–Maclaurin remark gives `O(√N)` character sums.
- **§3.** `W = 1−√2/4−√3/6+√6/18`; the degree-`2^r` formula and its exact degree; the dense spectrum `1−u/2`, `1/(2u)`; the dilation/denominator closing lengths (`2·lcm(d,ord)` closes at each local factor since `2M` is a multiple of every local `2·lcm(ℓ,ord_ℓ)`). All correct and numerically reproduced.
- **§4.** The falling-factorial enumeration is injective (evaluate at `x=j`); the 27 functions mod 3 are all of them; 15 and 3 laws reproduced.
- **Minima 5, 15, 255, 527** (L35): reproduced by an independent exhaustive search. Both witnesses, including the "00000 has mass zero / 7/200" statement (L41), are confirmed numerically.

### Findings

**D-M1 (Moderate) · §5, L152–181: the single largest unaudited block.** The CM paragraphs (odd-part tightness for `E²`, width law and 2-adic valuation for `E⁴`, prime-power exclusion estimates, preceding-gap Hölder step) are dense sketches resting on several external inputs. I did **not** verify them, and the finite replay (494→431, 673→528 nonzero counts, the congruence `E⁴ ≡ E(q²)² mod 4`) checks only coefficient bookkeeping, not the analytic claims. Nothing downstream depends on them: the digit implication is already labelled **Conditional** (L171, L178). *Repair (drop-in, header L11 and the section title):* label §5 "**Paper proof from external inputs; not audited by cross-model review**", and add one sentence at L178: "The odd-part and valuation statements are not used in §§1–4 or §6."

**D-m1 (Minor) · L186–190: scope of the polygonal formula.** The formula `1/(2√(s−2))` is stated for `s−2` nonsquare, and `s=6` is treated as the cancelling case. But every `s−2 = k²` is a same-square-class case. For `k ≥ 3` there is no cancellation, and the stated formula would be wrong if applied: `s=11` gives `1/9` (not `1/6`), `s=18` gives `3/16`, `s=27` gives `1/25`, `s=38` gives `1/9`. My numerics give 0.1113 for `s=11`. The verifier's own `quadratic_word_law` returns these exact values, so only the note is silent. *Repair (append after L190):* "If `s−2=k²` with `k≥3` the two series lie in one square class and the maximal-digit frequency is computed by the §2 algorithm with no cancellation and no irrational value; for example it equals 1/9, 3/16, 1/25 for `s = 11, 18, 27`."

**D-m2 (Minor) · L47 and script `fixed_scan`: the 50,000 claim goes through the peeling reduction.** The "every denominator through 50,000, all of exact order one" statement uses the prime-peeling descent (L47), so its correctness depends on that descent. My independent scan of every odd `d ≤ 1201` uses *no* descent (a full row cycle per `d`) and agrees (no non-simply-normal `d`; no order-2 `d`). *Repair:* add to the verifier an optional descent-free cross-check for `d ≤ 1000` (≈ 10 lines), and cite it as corroboration of the descent.

**D-m3 (Minor) · L19: "Row weights are equal".** Row weights are proportional to the gap `n+1`; they are *asymptotically* equal on each residue class of the period, which is what the proof uses. *Repair:* "…are asymptotically equal on each residue class modulo the forcing period, because successive triangular gaps `n+1` grow linearly."

**D-m4 (Minor) · L49–51: the necessary-condition chain (`v₂(o) ≥ max(2,⌈k/2⌉)`, `d ≥ p₀(2p₀+1)`).** Not reproduced. It is correctly framed as a necessary condition for *undilated* witnesses, and nothing in the headline results uses it. *Repair:* mark "(not exercised by the replay)".

### Hidden-hypothesis checks requested (all clear)

- *Carry/leading-zero/sign:* the zero-site rule (positive tail → word `0^k`, negative → `(b−1)^k`) and the strips of width `ε` that exclude boundaries and distance ties are correct. Ties between distinct square classes have measure zero because `W_g/W_h` is irrational. Within a class only one group exists, so no tie arises.
- *Merging at a common `m`:* the identity `Σ c_i b^{γ_i'−γ_i}` is an exact finite regrouping, so cancellation and bounded carries are handled exactly. The non-vanishing is a polynomial-in-`m` statement, so only finitely many exceptional `m` per class.
- *Base conversion:* shifts by `b^h/u` and finite initial exceptions are exact (checked by the verifier's `twice` vs `shifted` identity).
- *Only `0^L` and `(b−1)^L` irrational:* correct, since the irrational volumes enter only through the zero-site deposit. Confirmed on `−S₁/3+S₂+S₃`, whose limit law has atoms at `0, 1/3, 2/3, 1`.
- *Joint extension (L95):* correctly stated as not carrying the rationality refinement.

**Track D verdict: Sound with repairs.** Repairs D-M1 (label), D-m1 (scope sentence), D-m2, D-m3, D-m4.

---

## 2. Tracks G and H: `W1-GH-JointCrossApp-Sol`

### What I verified mathematically

- **Joint pair `(2+1/28, 2+5/32)` (L42–54).** The rank formula `1_{j>0}+k+1_{j≥2}·mask` is right given the cell dictionary (I re-derived the three rows `(a,c,a+c)`, the order-2 row for `Z`, and the prime-5 entry `4/5^{j₁}−4/5^{j₂}`; the three first-coordinates `a,c,a+c` are nonzero and pairwise distinct because `c₂/c₁ ∈ {2, 2/3}`). Marginals normal (rank 1 each), pairs among the first three have rank `1+mask`, pairs with `Z` have rank 2, and the conditional information rate of coordinate 3 given 1,2 is zero. Mutual information `1−f(t) ∈ [27/32, 27/28]` is consistent. **No confusion between a non-product law and joint normality**: the note proves *failure* of joint normality of pairs within the first three (rank loss on an open set of cells) and never claims joint normality of the tuple. The extremes `1/28`, `5/32` are reproduced from the actual integer-cutoff mask (my check 11). Joint-dimension arithmetic rests on GF-258 (external to this review).
- **Four-ray positive resets (L60–75).** Seeds, parities, reciprocal-pair identity `2/(q+d)+2/(q+d′)=2/q`, signed-sum zero, `2^{−m3^j} ≡ (−1)^m mod 3^{j+1}`, 3-adic integrality of packets, spread `= z/w < 2`, and the pair `(Δ/(2m₋), 3Δ/(2m₊))` are all correct. The minimum at `N = m₋3^k` and maximum at `N = m₊3^k` are correct, and windows are disjoint since `m₊ < 3m₋`. Gauge multiplication by `lcm(m)` does not change finite-state dimension. The statement is about a *sub-sum*, and the note says so (L256: "The full Taylor remainder still requires…").
- **Sparse-injection normal example (L90).** `R=Σ3^{−k}2^{−E_k}`: primitive root mod `3^k`, full cycles, incomplete-cycle cost `O(3^k) = o(N)`. Correct. Denominator `n^{o(1)}` correct.
- **Digit-transfer lemma (L98).** The grid-point argument is correct (consecutive failures force a common grid point, hence rationality).
- **Per-digit costs (L100–141).** Verified numerically: the π/4 row slope 4.052 against `log 42 + 1/3 = 4.071`, with the depths at 2, 3, 7 equal to `X−1, X−2, X−1` exactly as claimed; the `L(1,χ₁₂)` slope 3.169 against 3.185, depths at 3 and 5 as claimed; poles for all primes `≤ X/3` and none above (the `Σ_{h≥3}(1/h−1/(h+1)) = 1/3` telescoping). Costs are consistently *nats of log-denominator per common digit*; the base conversion `×log b/log 2` is correct for the "full" column. The BBP costs follow GF-261 (`2/5, 3, 3/2` times `X`) divided by `X/2` digits: `4/5, 6, 3`. **No conflation of denominator size with digit entropy was found**, but see G-m4.
- **Padé classes (L143–155).** Reproduced (check 12), including the 4-periodic `V_n` and the `n ≡ 1 mod 3` even-denominator rule at `x=2`.
- **Cube floors (L202–218).** `u(m)` and the floor `c_m ≥ m^{−(3−u)/3}` are correct (cubes mod 9 and the count of unit coordinates); the three required delays follow.
- **Reciprocal start (L190–200).** Identities `V = 3UB²+1`, `R ≡ 3tB⁶ mod V`, `O(1/t)` summed error: all checked, and the script verifies `k ≤ 4` exactly. The residual is honestly labelled **Open**.
- **Cap-M comparison (L222–236).** The derivation is correct step by step (distortion 4, `ρ=(M+1)⁻²`, `P_B(d_A) ≥ log(1+kρ/(4|A|))`, then `d_B−d_A ≥ P_B(d_A)/log(1/ρ)`), and the bound is numerically true (check 15).
- **Mixed shells (L173–187).** Slack `= (11/4)η + δ = 285/10⁴⁷` exactly; `a ≤ 65`, `d ≤ 95`, offsets 67/98 are the script's `power_floor` values; the Phase 40 precedent (η=10⁻³⁰, 43/63, 66/46, depths 18/15, slack 285/10³²) scales exactly. The single-shape maximum is `(p−1)(q−1)/(2pq−p−q) = 8/22 = 4/11` (ST-35). The bound is conservative (the reinstated mass costs at most `(7/11)ε`).
- **Degree 130 (L167–171).** The least loss 791 equals `v₂(130!)+G(130) = 128+663` (Phase 17 Cor 2), so the partition is anchored to theory. The `ones == degree−1` leaf rule matches "the 130-th binary one including the integer digit". Maximum 920 `<` precision 921 is asserted.

### Findings

**G-M1 (Moderate) · note L250 vs script `check_cube_and_cap` (L301–312): the cap-M "finite certificate" is vacuous.** The note says the script "checks the rational pressure increments at `s=1`". The loop defines `gap = 1/(4·size·(m+1)²)` and then asserts `(1+gap)·size == size + 1/(4(m+1)²)`, which is an algebraic identity (it tests Python's `Fraction`, not pressure, a transfer operator, or a dimension). *Repair (drop-in):* either relabel as "arithmetic identity for the constant in the bound" or replace by a real check, e.g. my scratchpad computation: Chebyshev collocation of `L_{A,s}f(x)=Σ_{a∈A}(a+x)^{−2s}f(1/(a+x))` (N=28), bisection for `s` with spectral radius 1, then `assert dim(B)−dim(A) ≥ log(1+kρ/(4|A|))/(2log(M+1))` for all nested `A⊂B⊆{1..M}`. That passes for `M ≤ 6` with margin ≥ 60 and reproduces `dim E_{1,2}=0.5312805062772` and `dim E_{1,2,3}=0.70566090802874`.

**G-M2 (Moderate) · note L56 vs script `check_joint_cells` (L73–96): the headline endpoints are asserted, not computed.** The 8,192 projections do verify the rank formula on cells `u₅ ∈ [32,160)`, but the line `assert (Fraction(4,4*28), Fraction(5*4,4*32)) == (Fraction(1,28), Fraction(5,32))` compares two spellings of the same rational numbers. It never computes the past-average flow, so nothing in the script would fail if the mask `[28,32)` were wrong. *Repair (drop-in):* compute the mask set `{u: 28/last₅(28,u) ≠ 32/last₅(32,u)}` for `u ≥ 32`, confirm it equals `⋃_{j≥1}[28·5^j, 32·5^j)` on `u < 2·10⁵`, and assert `min_N A(N) → 1/28` and `max_N A(N) = 5/32` over `N ∈ 5^e[1,5)`, `e ≥ 8` (my check 11; closed form `(5^e−1)/(28·5^e)` at `N = 28·5^e`).

**G-m1 (Minor) · L38 vs L48: hypothesis mismatch.** L38 requires `S_p ≥ max m` (= 32 at `p = 5`), but L48 uses the shell `[25,125)`. The replay scans cutoffs `u₅ ∈ [32,160)`, which is consistent, and the extremes are shell-independent. *Repair:* at L48 write "on the shell `[25,125)` at all scales `≥ 5` (the first scale, `u<32`, is a finite initial segment)".

**G-m2 (Minor) · L167 and L171: novelty accounting for `4·178481^r`.** Phase 17 Certificates 5.1 already gives `4·p^r` for `p = 65537, 131071, 524287, 2³¹−1` for every `r ≥ 0`. Hence degree 4 is not new, and the mechanism (first-order cyclic descent, `e=4<p`) is Phase 17 Theorem 4 (`k=1`); here only the pair `(4,178481)` is new, and it adds new degrees only for `r ≥ 1`. The "weighted base-p digit reduction for every `d`" paragraph (L165) is more general than what is used and is not exercised by the replay (which tests only `e=4`, `p=178481`, over all 27,100 reachable rows). *Repair (L167 and BF-02 bullet L266):* "a further infinite family `4·178481^r` (the pair `(4,178481)` is new; the case `r=0` and the descent mechanism are Phase 17 Theorem 4 and Certificate 5.1)".

**G-m3 (Minor) · L183: 175,492 near-ternary pairs.** Random placement of 6,175 roots modulo `2·3²²` with window 67 predicts about 0.04 such pairs, so the roots are structured. The conclusion (none within quinary distance 98) is a deterministic exhaustive check and is valid, but readers may misread it as a random-coincidence statement. Phase 40 shows the same structure (46,437 near pairs against about 1). *Repair:* one sentence at L183: "The abundance of near-ternary pairs is structural, not random; the quinary test is exhaustive."

**G-m4 (Minor) · L159 and L257–258: state the unit conversion once.** *Repair (drop-in after L159):* "Costs are nats of log-denominator per common binary digit: `(2/5)X ÷ (X/2) = 4/5`, `3X ÷ (X/2) = 6`, `(3/2)X ÷ (X/2) = 3`. For scale, one binary digit carries `ln 2 ≈ 0.693` nats; the table compares denominator size with accuracy, not with digit entropy." Also at L88 write "lower density **over prefixes `N`**" for `d_L`, since the stated conclusion is for *strong* dimension and needs the bound at every large `N`.

**G-m5 (Minor) · L66: omitted same-parity case.** L66 treats "two seeds of opposite parity"; same-parity pairs are nonzero because their signed terms have equal sign. Verified numerically (all proper subsets nonzero for seven values of `n`). *Repair:* add "(equal-parity pairs have terms of one sign)".

**Track G/H verdict: Sound with repairs.** Repairs G-M1, G-M2 (relabel or strengthen the two replays), G-m1..G-m5 (sentences).

---

## 3. Wildcard Astra: Stern partial sums

### What I verified

- **Theorem 1.** `p_d(r)=A_d(r)B_d(r)/d` matches brute force over `2²⁴` indices for `d ≤ 60` and for `d = 72, 81, 96, 100, 144, 162` (largest deviation 1.1·10⁻³ at small `d`, consistent with the `N^{1−η}` rate); no partial sum is `3 mod 4` in `2²⁴` terms. I also re-derived: the maps `L, R` (including `H(2j)=3H(j)+s(j)`), the 12-entry table mod 4 (counts 4, 4, 4, 0 and mod 2 counts 2:1), the translation identities, the suffix argument for `3^e`, and the coordinate law `9/(8q)`, `3/(4q)`.
- **Theorem 2.** The mechanism `r = b^t H(n+1) mod d` with positive tail, the tail bound `(2n+4)b^{t−Q(n+1)}/d`, irrationality, and the weighting by `Δ_n` (summation by parts gives `O(M^{k−η_d})`) are correct. Independent long division confirms that predictions built from the actual finite `H(n+1)` match the digits (check 2).
- **Corollary 3.** `p_d(0)` gives zero frequency `(1+p_d(0))/2`: `5/8` for `d=3`, `3/5` for 5, `13/24` for 9, `21/40` for 15. Extreme discrepancy: weights `(1/4,3/8,3/8)` at `d=3`, arc `{1,2}` gives `3/4−1/3 = 5/12`. The deviation sequence `−2,1,1` gives `1/d+2/(8d)=5/(4d)` for `3∣d`. The convention (half-open intervals, absolute difference, shifts `0 ≤ t < N`) matches `docs/research-objectives.md` L22 and the Phase 41 usage.
- **Carry/overlap (the specific worry).** The note uses `s(n) ≤ n`, which is true by induction. The sharper `s(n) ≤ n^{log₂φ}` also holds (max ratio 1.0 over `n < 2²³`) but is not needed. Block `n` has bit-length `≤ log₂n+1` while the gap is `Q(n+1)−Q(n) = 2((n+1)³−n³) = 6n²+6n+2` (14 at `n=1`: `Q(1)=2`, `Q(2)=16`), and the proof never relies on non-overlap: it uses the residue `b^t H(n+1) mod d` plus a tail `≤ (2n+4)b^{t−Q(n+1)}/d`, which only needs `Q(n+1+j)−Q(n+1) ≥ j`. No carry from `s(n)` can reach an adjacent block, and none is assumed away.
- **Base cases.** `n=0` (shifts `t<2`, `H(1)=0`), the first gap, and `r=0` (tail positive, so the word is `0^ℓ`, never `(b−1)^ℓ`) are handled by "outside the last `O(log)` shifts of each gap".

### Findings

**W-m1 (Minor) · L22: attribution.** No source for the residue law of the *partial sums* was found in two web searches (Reznick 2008 and Northshield's "Some generalizations of a formula of Reznick" treat `s(n) mod d` and related sequences, not `Σ s(j)`; Bettin–Drappeau–Spiegelhofer treat the summatory function's real asymptotics). This is not a priority claim: I read neither Northshield nor the OEIS entries in depth. *Repair (L22):* add the Northshield reference as the nearest known work, and keep the existing sentence "Historical priority of this formula has not been established".

**W-m2 (Minor) · L136: unchecked auxiliary numbers.** "(4,5,5) against (2,3,3)/8": the stationary marginal `(2,3,3)/8` is confirmed (it equals `p₃`), but the vertex-count vector `(4,5,5)` was not independently rechecked. *Repair:* none needed beyond "(from the replay)".

**W-m3 (Minor) · L134: scope of the replay.** The replay covers `1 ≤ d ≤ 32` and `36, 45, 60, 72`. The theorem is for all `d`. My brute force extends this to `d ≤ 60` plus 81, 96, 100, 144, 162 against the formula (check 1). *Repair:* add "and brute-force prefix counts to `2²⁴`".

**W-m4 (Minor) · L3 and L119: hypothesis in the headline.** The digit result needs the dilation `Q(n)=o·n^k` with `o = ord_d b` (note L84); the unaltered undilated series is correctly stated **Open** at L140. The headline example (`d=3`, `o=2`, `Q=2n³`) is consistent. *Repair:* in the headline write "`X = (1/3)Σ s(n)2^{−2n³}`" (already present) with "(`2 = ord₃ 2`)".

**Wildcard verdict: Sound with repairs.**

---

## 4. Consolidated repair list (for the next editor)

1. D-M1: relabel §5 as unaudited external-input proof (header L11 and section title).
2. D-m1: add the `s−2=k²` sentence after `w1-automata-astra.md` L190.
3. G-M1: replace or relabel the vacuous cap-M "pressure increment" check.
4. G-M2: compute the mask-flow extremes in `check_joint_cells`.
5. G-m2: correct novelty accounting for `4·178481^r` (Phase 17 Thm 4, Cert 5.1).
6. Small sentences: D-m2, D-m3, D-m4, G-m1, G-m3, G-m4, G-m5, W-m1..W-m4.

None of these changes a result, a benchmark status or a registry evidence label other than the two finite-certificate descriptions (G-M1, G-M2).

*Cross-provider AI review is not independent human peer review.*
