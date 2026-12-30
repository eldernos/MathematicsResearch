# Phase 99 · Track C independent review

**REVISE** · 0 Blocker, 3 Major, 5 Minor. Base `bdebc3f2ba8e31ee37ff54f27fedf08b8f643820`, clean before review. Independent review of the submitted proof, formalization and finite certificate against [dispatch §C](../../docs/phase99-dispatch.md#c--independent-challenge-of-the-new-norm-constructions), including the specific alias challenge in the brief.

For fixed real quadratic irrational *x*, either rational norm condition gives changing integer bases with extreme discrepancy above 3/4 − 13/(16N) for N ≥ 2 and, with steering, above 3/4 + 1/(8N) for N ≥ 5. The rational norm −2 star upgrade above 3/4 + 3/(16N) is **correct only after an explicit size restriction** on the chosen unit power. The leading signs and *m* = *N* survive the challenge. The stated sign condition alone can leave the orbit far outside the required arc.

Locators below use [L](../../NormalityChecker/Phase99OppositeNorms.lean), [R](../../notes/phase99/OppositeNorms/README.md), [V](../../notes/phase99/OppositeNorms/verify.py), [E](../../notes/phase99/OppositeNorms/expected.txt), [C0](C0-blind.md) and [C1](C1-blind.md). All lines refer to the base.

| Component | Verdict | Evidence and boundary |
|---|---|---|
| ConjugateEngine | ACCEPT | L87–155, 256–456, 461–721. Order witnesses, integral evaluation, signed trace remainder and uniform bound. |
| C0-OppositeNorm | ACCEPT | L899–1253, 1325–1524, 2056–2131, 2243–2273. Both denominators. The steered Lean result assumes a hit. |
| C0-SearchFree | ACCEPT | L1255–1322 checks the identity. C0:77–106 and R147–164 give the paper construction and runtime. |
| C1-NormNeg2 | ACCEPT | L1530–2042, 2133–2240, 2275–2350. General data and √3. The √219 instance is paper and finite evidence. |
| C1-StarGeneralization | REVISE | R242–260. Size guard missing in Proposition 4. The blind sign choice works. See M1. |
| Verifier-and-Docs | REVISE | All 30 rows reproduced. Two controls test different perturbations than advertised. See M2–M3 and n1–n5. |
| Hail-Lean-Replay | ACCEPT | Isolated build, direct elaboration, kernel replay and module-wide axiom census below. |

## Findings

### M1 · Major · The star proof needs an error bound in addition to the sign bound

R251–260 jumps from a positive tail and signed steering to all designated points within 1/(16N). The hypothesis *z* > ‖P‖₁ᴺ controls the sign. It does not absorb (Aq)ⁱ or ensure the required magnitude.

Take *x* = √3, *N* = *m* = 5, *A* = *d* = 1, *q* = 47, *k* = 10 and *u* = 2 + √3. Here ‖P‖₁ = 6 + 2√3 < 10 and *z* + 1/*z* = 524174, so *z* > 10⁵. The fractional part of 12·47⁴√3 is between 742 and 743 ppm, inside (0, 1/160). Write Tⱼ = Tr(uʲ). The actual base is 47(T₁₀ + Tr((1 + √3)u⁶⁰) + T₁₁₁). For each *i* from 0 through 4, the integer square root of 3(10¹⁶ bⁱ)² modulo 10¹⁶ gives the following lower cell, with upper cell one larger.

```
7320508075688772   3106082635004   278506533   584009622197537   17264348270987
```

Time three misses. Sorting gives 741599–741600 ppm for star, below 787500 ppm. This refutes sufficiency of the displayed conditions for the emitted base. The existence claim remains attainable.

**Resolution test.** After selecting *q*, require *z* greater than the maximum of (H + 2)/c_L, Hᴺ and 32N B(AqH)ᴺ, with fixed H ≥ max(1, ‖P‖₁) and B > max(1, |x − x̄|). Then R70–75 gives |δᵢ| < 1/(32N). Exclude *k* = 10 and retain E20 (*k* = 33 with H = 22 and B = 12), which gives 799257–799258 ppm. Retest both conjugate signs. This affects the paper star deduction and its four-scan use. L1969–1985 already imposes the error bound for extreme discrepancy.

### M2 · Major · The parity control does not exercise parity

V724–736, R23, R346 and E40. The variable `r_even` is unused. The expression is 3T₁₀ + T₈, while the symmetric surrogate in V730 would give T₁₀ + T₈ + 2T₁. The actual odd-mode formula with *r* = 2 would instead subtract √2(u − u⁻¹) = 2√6, losing integrality. Changing the declared 2 to 3 or disabling the V560 parity check leaves Stage 6 green. Its rejection reports a miss for an unrelated integer base.

**Resolution test.** Require `s_odd_sqrt3(2)` to raise `r_must_be_odd`, verify the odd neighbors 1 and 3 return 2 and 10, and require the control suite to fail when the parity guard is removed. Keep any symmetric example separately labelled. This affects the seven-control certificate only.

### M3 · Major · The sign control changes scale and accepts either side

V683–697, R346 and E40. Replacing +12 by −7500 changes magnitude by 625. At *N* = 5, *k* = 35 this yields *q* = 15 and a miss. Flipping only the sign gives *q* = 75, a terminal time-four hit, extreme 798808–798809 ppm and star 599999–600000 ppm. V695 accepts that hit. With just 7500 changed to 12 in this control the harness raises `accepted_bad_input:wrong_time4_sign`. Either side is valid for circular concentration.

**Resolution test.** Keep |12| and the same base formula, switch only the steering side and require the initial arc for √3. Check that *q* = 75 fails the one-sided test and *q* = 47 passes. Preserve the independent missing-d⁴ control. This changes the meaning of the claimed negative evidence, with no effect on the positive rows.

### Minor findings

| ID and location | Impact | Resolution test |
|---|---|---|
| n1 · R15, R35–39, V263 | The synopsis excludes norm +1 in ℤ[√219], contradicting 1 and 74 + 5√219. R36 also prints the impossible comparison 2 > 2. The norm −1 and −2 conditions are separate branches. | Exclude only −1 and ±2 for √219. Check 74² − 219·5² = 1. Drop the class-number aside or account for the factor two between narrow and ordinary class numbers when all units have norm +1. |
| n2 · R7, R15, R49, R187–189, R225, C1:205 | Scope overstatements. A constant zero polynomial fails both base dominance and the quoted positive sum of squares. At *i* = 0 both low coefficients vanish. Lean's two symmetry controls instantiate √3. The blind size line asserts 14 ≤ w⁴ although w⁴ = 7 + 4√3 < 14. | State nonconstancy for dominance, nonzero for the sum of squares, and 1 ≤ *i* < *N* for the signs. Restrict the kernel label to the concrete controls. Use T₂ = 14 and the positive remainder for the blind base bound. Limit the blanket endorsement to the results checked. |
| n3 · R268, R287–292, R316, C1:439 | H₀, H₁ denote growing hit counts immediately before being used as fixed coefficient bounds in the bit estimates. The cited upper bound growing past 1/2 does not establish that the actual fixed-base remainder does so. | Name separate fixed coefficient bounds and specify the first adequate trace index. Check that the unsteered leading factors are constant in *N*. State only loss of the estimate and lack of fixed-base transfer. Use the proved O bound unless justifying a matching lower bound. |
| n4 · R333–337, V775–788 | The byte contract depends on platform. Native Windows Python 3.13.13 produced 2573 bytes in each mode, with 41 CR bytes. Replacing CRLF with LF alone gives E. | State the Linux replay environment or force LF on stdout. Compare raw bytes in both modes on each claimed platform. The stored certificate and Hail results are unaffected. |
| n5 · R345, V565–568, V628–638, V745 | The blind orbit range “5..32” suggests continuous coverage. The slot test uses artificial targets. The alias comment omits the factor 3. | List 5, 6, 7, 8, 9, 12, 16, 24, 32 and identify the four synthetic requests. Check the resonant coefficient 21(α⁶ + ᾱ⁶) = 33901518 for α = 5 + √34, as in C0:135. |

## Mathematical checks

**ConjugateEngine.** L87–155 represents both embeddings by integer coordinates in a quadratic order. The relation ω² = τω − ν closes multiplication, and 2ω ≠ τ forces a fixed pair to have zero ω-coordinate. Reflection and order membership persist under convolution. Thus the constant coefficient is integral and each positive-negative pair evaluates to Tr(cⱼuᵏʲ). With nonconstant *P* and normalized c_L > 0, the lower bound zᴸ⁻¹(c_L z − H) gives *P(z)* ≥ 2 and hence *b* ≥ 2. For *i* ≥ 1 subtract Aⁱ⁻¹qⁱ times the sum of Tr((Ax)dⱼzʲ) over positive *j*. The remaining terms are (Aq)ⁱd₀x and exactly

```math
\delta_i=(Aq)^i(x-\bar x)\sum_{j>0}d_{-j}z^{-j},
\qquad |\delta_i|\le |x-\bar x|(AqH)^N/z.
```

The chosen embedding's coefficient sum is submultiplicative, and z⁻ʲ ≤ 1/z. The two basic families have fixed coefficient sums (R123, R195). Time zero contributes to the sample size only. [Basic.lean, lines 15–19](../../NormalityChecker/Basic.lean#L15) and [BinaryDiscrepancy.lean, lines 11–13](../../NormalityChecker/BinaryDiscrepancy.lean#L11) use the required half-open intervals and range.

**C0.** At *i* < *m*, the small exponent has absolute value below *m*, forcing separate balance. Odd powers vanish. At *i* = 2s, choosing *r* opposite small pairs gives the factor (−1)ʳd²ˢ. The multinomial count is C(2s,s)C(s,r)². The alternating sum extracts degree *s* of (1 − v²)ˢ, zero for odd *s*, giving −12d⁴ at four. Mismatching −25 with +16 gives −18 at two. For √34, integral trace and norm plus squarefreeness give half-integer coordinates, then reduction modulo four forces integral coordinates. Reducing units up to sign into (1, 35 + 6√34] leaves 1 ≤ *b* ≤ 6 in *a* + *b*√34. Only 34·6² + 1 is a square among those neighbors. L2243–2273 independently descends on |b|. Denominator 2 would reduce to 1 modulo four. Norms −9 and −25 yield −972 and −7500. L2105 uses *d* = 5, and L1371 applies to either witness.

**C0 search-free.** The three disjoint blocks in the inner square have norm sum (11 − 12 + 1)ν₀² = 0. With *Y* = uʳ and *p* the inner evaluation, S = p p̄ > 0 eventually, R(Y) = S² and the inner trace error is bounded by 12ν₀²A⁴|x − x̄|J⁴/Y. Multiplying both coefficients by *p* changes their norms to ±ν₀S. This gives −12ν₀²S² at four. An external multiplier *S* would introduce S⁴. For C0:129 at N = 5…9 I obtained time-four cell 0 at precision 10¹⁰, and the inner target with S⁴ instead gives cell 5079215265. The outer sum bound HJY⁵ is variable. With r = Θₓ(log N), choosing k = 5rN plus a sufficiently large linear term absorbs Y⁵ᴺ. Trace seeds have Oₓ(log N) bits and the fixed recurrence runs through kN, costing Oₓ(N⁴ log² N). Only the cancellation identity is kernel-verified here.

**C1.** Since t t̄ = −2, h = t²/2, h h̄ = 1 and t + h t̄ = 0. The autocorrelation loses both first lags and the constant 1 − 2 + 1. Omitting reversal leaves 1, omitting conjugation gives 1 + t² + h² = 12 + 6√3 in the concrete case. For *i* < *m*, separate balance forces equal outer multiplicities. At 2s this gives d²ˢ C(2s,s) times the constant of (hY² + h̄Y⁻²)ˢ, zero for odd *s* and C(s,s/2) otherwise. Time four gives +12d⁴. Modulo three, p² + r² = 3q² forces 3 dividing p, r and then q, contradicting primitivity. For √3 take *t* = 1 + √3 and *h* = 2 + √3. For √219 take (13 + √219)/5, giving dt = 65 + 5√219 and dh = 194 + 13√219 for *d* = 25. The fourth constant is 4687500. The unit reduction in R39 excludes integral −2. The two families extend the unit-only mechanism without claiming coverage of √7.

### The star challenge

**Fast placement at m = N.** In a term with *a* positive outer choices, j = 2a − i and the inner factor is g(Y)ᵃ ḡ(Y⁻¹)ⁱ⁻ᵃ. Solve j + Nℓ = −e for e = 1, 2. For positive time below N, ℓ ≥ 1 or ℓ ≤ −2 violates |j| ≤ N − 1. At ℓ = −1, j = N − e.

* For *e* = 1, only i = N − 1 works. Then a = i, so g(Y)ⁱ has no Y⁻¹.
* For *e* = 2, i = N − 1 has the wrong parity. At i = N − 2 again a = i and the negative lag is absent. For N = 2 the latter time is zero and the polynomial is 1.

Thus the exponent equation alone admits aliases, but none has nonzero weight. Reflection covers the opposite signs. At ℓ = 0, extracting the inner constant amounts to multiplying the autocorrelation power by one or two reversed factors. Only even degrees contribute. For one factor the available weights are 1 and h̄. For two they are 1, 4h̄ and h̄². Balancing against powers of *h* gives exactly R244–249 by Pascal's rule, with the missing term at *i* = 2 equal to zero. This calculation uses no sign assumption on *t*.

| i | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Fast constant divided by dⁱ | 1 | 0 | 0 | 0 | 12 | 0 | 0 | 0 | 420 |
| Fast d₋₁ divided by dⁱ | 0 | 1 | 0 | 3 | 0 | 20 | 0 | 105 | 0 |
| Fast d₋₂ divided by dⁱ | 0 | 0 | 1 | 0 | 16 | 0 | 45 | 0 | 672 |
| Blind first positive exponent | — | 1 | 2 | 3 | 2 | 1 | 2 | 3 | 2 |
| Blind signed weight | — | √2 | 4 | 8√2 | 8 | 20√2 | 120 | 336√2 | 336 |

Independent sparse multiplication checked all *i* < N for N = 2…24 at each of the displayed field witnesses, also negating *t* for √3 and conjugating *t* for √219 (1196 power cases). The table uses N = 9 for fast placement and m = 31 for the blind rows. The latter was checked through i = 24.

**Slow placement.** For odd *r*, √2 wʳ has conjugate −√2 w⁻ʳ. Thus the signed weight is (−1)ᴱ times the positive-exponent coefficient. At odd m ≥ N + 3, every unbalanced second degree gives absolute exponent at least four. An independent extraction writes the coupled expression as X(U − √2) + X⁻¹(U + √2), where U = Y + Y⁻¹. Pairing factors gives U² − 2 = Y² + Y⁻². For exponent *E* take C(i,(i + E)/2) times the constant of (U − √2)ᴱ(U² − 2)⁽ⁱ⁻ᴱ⁾⁄² when parity allows. Odd powers of U have zero constant against the paired factor. For E = 1, 2, 3 the surviving factors are −√2, (U² − 2) + 4 and −√2(3(U² − 2) + 8). This reproduces C1:217–234 and all four leading signs. At i = 7, m = 9 gives coefficient 931 at two, m = 11 gives zero. The leakage changes the leading formula and need not defeat the discrepancy bound.

Switching to +Sᵣ negates exactly the odd weights. At N = 16, q = 47, r = 143, direct brackets give extreme 811757–811758 ppm for both signs. Star moves from that same bracket to 499999–500000 ppm. Recomputed the nine C1:472–480 rows, the five printed unsteered rows, the negative sources and the √6 examples. R236–240 expands correctly, with the fast expression obtained by placing the odd mode on the second variable and inverting that variable to change the sign.

**Both sides and strictness.** With M1's guard the first weight dominates the remaining tail, bounded after factoring out z⁻ᴱ by Hⁱ/z < 1. Steer 12s d⁴A⁴q⁴x with s = sign(x − x̄). A negative sign means subtracting the ceiling of the unsigned central target. Both errors have the same sign and their sum has magnitude below 1/(16N). Use [0,ρ) for positive sign and the deficit on [0,1 − ρ) for negative sign, with ρ strictly between the maximum designated distance and 1/(16N). I checked all 20 fast cases x = ±√3, ±√219 and N = 5…9 by direct integer cells, with q = 47 for √3 and q = 30, 30, 210, 210, 210 for √219.

There are ⌊3N/4⌋ hits before steering, plus time four afterwards. For residues 0,1,2,3 the respective margins above 3/4 in units of 1/(16N) are (−1,−13,−9,−5) unsteered circular, (14,2,6,10) steered circular and (15,3,7,11) steered star. Strict shrinking handles N = 5. The Lean proof uses the complementary interval for circular hits (L773–893). L1433 and L1946 assume the unsigned initial fractional hit with the indicated C0/C1 coefficient. For s = −1 the signed star argument is a separate paper deduction.

## Costs and compilation

[GF-714 D1, lines 68–84 and 200–204](../../notes/phase98/HalfThreshold/README.md#L68) applies to the fixed signed quadratic irrational β, integral because Ax is integral. At degree 4 and width parameter 32 the ceiling is 3·2²⁴⁵ C N²⁴. Each exact trial has Oₓ(log N)-bit operands and costs Oₓ(log² N) bit operations. The finite cap in V149 is only a test budget.

Taking the first adequate trace index gives k log₂ u = N log₂(AqH) + Oₓ(log N) for fixed H. The largest recurrence indices are kN for C0, k(2N + 1) for C1 with seed dh, and r(m + 1)/2 for the blind version. V466 folds h = u into the √3 index, adding one. Linear iteration to index K takes Oₓ(K) arithmetic steps and Oₓ(K²) bit operations. Hence output lengths are Θₓ(N²) unsteered and Oₓ(N² log N) steered. The D1 leading upper coefficients are 24, 48 and 24 respectively on N² log₂ N. Generation costs Oₓ(N⁴) unsteered and Oₓ(N²⁴ log² N) with D1. The search-free C0 cost is given above. These bounds fix the source, field, unit and witnesses.

[GF-697 §4, lines 83–109](../../notes/phase96/BinarySearch/README.md#L83) accepts the stateless polynomial generator with empty lists through four and one canonical binary base thereafter. Request u = N − 4 has even increasing slot 2u·2^⌈√N⌉ ≥ 4u. Only first occurrences with 2(b − 1) greater than the slot activate. Free rank selection covers equality, duplicates and small targets by the deadline. Cutoffs 4j forward and 2(b − 1) inverse need only horizons through the squared cutoff bit length. This gives a single permutation per generator, polynomial in binary input length in both directions, with inverse ≤ 2(b − 1). The slot has logarithm o(N). Instantaneous extreme failure implies persistent extreme failure. A star failure also supplies both star scans. There is no linear height cap, fixed gain, varying-field runtime, fixed-base conclusion or benchmark change.

## Finite certificate and replay

V156–187 propagates open dyadic intervals from time zero with precision (N + 1)ℓ(b) + 96. An upper endpoint exactly on an integer remains excluded. Sorting lower and upper endpoints separately bounds each order statistic. For ranks j starting at one, the maxima of j/N − yⱼ and yⱼ − (j − 1)/N give extreme by addition and star by maximum. V418–489 executes these tests on 15 horizons per field, with no skipped orbits. I independently reconstructed the bases by quadratic pair powering using E5–34's parameters, took direct integer square roots at decimal scale 10³⁰ for each sample, checked the integer floors by squaring, and reproduced all 30 pairs of ppm brackets, all designated arcs and the 432-floor digest in E35.

Ran `python -I -B notes/phase99/OppositeNorms/verify.py` and the same command with `-O` before the script, using Python 3 on both platforms. Both Hail runs (Python 3.14.4, x86-64, approximately 4.4 and 4.6 seconds) exited 0 with empty stderr and matched E exactly, 2532 bytes, 41 LF and zero CR. Native Windows runs also exited 0 with empty stderr, subject to n4. SHA-256 before and after replay was unchanged.

| Input or output | SHA-256 |
|---|---|
| V | `01d81ae0898b55e5e3e55760bb64be72095480523d01b50ad58341d0d95cbde4` |
| E and both Hail stdout streams | `7f891881d48507dec2500dacbd631009b3359f35f345c3cddfcbbd57e4cd5291` |

No floats, true division, network access or Python assertions occur in V. R, V and E are LF-only. No private paths were found. All seven Stage 6 callbacks independently raised their named failures when invoked outside `reject`. Separate optimized, in-memory mutations of the live computations gave these failures.

| Perturbation | Observed rejection |
|---|---|
| V458, terminal instead of initial, same coefficient 12 | `d3_not_initial_arc:5:4` |
| V427, 12 instead of 7500 | `d34_miss:5:4` |
| V340, d = 4 with 3 + √34 | `c0_central_mismatch:4:2` |
| V573, start at r = 2 | `r_must_be_odd` |
| V341, m = 6 | `c0_central_mismatch:5:7` |
| V367, conjugate only | `c1_autocorrelation_mismatch:3` |
| V367, reverse only | `c1_autocorrelation_mismatch:3` |

### Isolated Hail replay

The final run used the base archive with LF source, a private copy of the dependency cache, no retained Phase 99 build products, and only the two additional scratch roots Phase99StrictHalf and Phase99OppositeNorms. The source SHA-256 matched the Git blob content, `dfd8495a95d6ce9ab49ebfb39eae7bac3074df0da7c4ab4a44e5a9cab4505e5e`. Lean 4.36.0 passed all three commands.

```sh
lake build --wfail NormalityChecker.Phase99OppositeNorms
lake env lean -DwarningAsError=true NormalityChecker/Phase99OppositeNorms.lean
lake env leanchecker -v NormalityChecker.Phase99OppositeNorms
```

The build completed 7587 jobs and leanchecker replayed the target. An initial scratch census needed explicit natural-number types for its counters. The corrected run selected constants by exact defining module via `getModuleIdxFor?` and `env.header.moduleNames`, with no namespace, privacy or theorem filter before `Lean.collectAxioms`. All **461 constants** passed, comprising 384 theorem entries (139 neither private nor internal), 68 definition entries and 9 other entries. Five had empty axiom sets. The union was exactly `{propext, Classical.choice, Quot.sound}`, with zero unexpected dependencies. Source counts are 103 theorem statements, 9 private lemmas, 31 definitions, 2 abbreviations and 3 structures. Generated entries account for the difference. Zero `sorry`, `sorryAx` or `admit` occurrences. All isolated staging directories were deleted and absence verified.

Finite checks cover tested inputs only. Cross-model review and Lean checking are not independent human peer review.
