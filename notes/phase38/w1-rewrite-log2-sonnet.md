# Phase 38 · Wave I · Tracks B & C — Rewrite grammar and ln 2 synthesis (Sonnet approach)

- **Agent:** `W1-BC-Sonnet` (Claude Sonnet 5.5, high effort). Base commit `780f4fb`.
- **Script:** [`scripts/phase38_rewrite_log2_sonnet.py`](../../scripts/phase38_rewrite_log2_sonnet.py) — standard library only, exact `Fraction`/integer arithmetic, no float in any proof-relevant check (an AST audit at start-up rejects float literals, `float()`, `round()`, `complex()`, `math.*` other than `gcd`, and true division outside one helper `qdiv`). Last run: **exit 0, 190 checks, "all checks passed"**, about 10 s.
- **Not touched:** `docs/registry/`, `docs/benchmarks/`, `docs/atlas/`, `README.md`, `site/`. No benchmark status is changed by this note.

> **Epistemic status.** Every statement below carries one of the labels `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`. "Paper proof" means a proof written here and spot-checked by the script on finite ranges; it is **not** Lean-verified. `External input` marks published theorems used without re-proof (Zsigmondy–Bang; Baker/Stewart S-unit bounds). Cross-provider AI review is **not** independent human peer review. Finite digit and prefix statistics are finite measurements only.

## 0. Summary of results

| # | Result | Label | Script section |
|---|---|---|---|
| 1 | A 16-rule rewrite grammar over Λ(t) = −log(1−t) = Σ tⁿ/n; 11 rules are *regroupings* (class R) that return the **same** formal series, 5 are *substitutions* (class S). Each rule instance is verified as an exact identity in ℚ[[t]] (or exact value), and the FPS-versus-special-value gap is certified. | Paper proof + Finite certificate | `B` |
| 2 | **Invariance corollary.** Every class-R rewrite yields the same exponent-weight function ω(n) = 1/n, hence the same chronological prefixes Σ_{n≤N} 2⁻ⁿ/n; BA-10/OP-11, BA-52 and BA-37 transfer verbatim. New frontier information can only come from non-chronological truncations or class-S/value-level coincidences. | Paper proof | `B`, `C1` |
| 3 | **Rank-2 theorem.** Finite integer relations Σ a_k ln(1−2⁻ᵏ) ∈ ℚ ln 2 form exactly the lattice spanned by e₁ and e₆−e₃−2e₂, i.e. 2ℓ₂+ℓ₃−ℓ₆ = ln 2. | Paper proof (uses Zsigmondy) + Finite certificate | `C3a` |
| 4 | **Dyadic-rational logarithm identities** ln 2 = Σ aⱼ ln(1+cⱼ/2^{kⱼ}) escape the BA-03 class. Odd-denominator rate window [1/(2κ), 1/κ]; the cost is 2-adic depth growing linearly. Explicit identities with κ_min = 4.375 and 5. | Paper proof + Finite certificate | `C3b` |
| 5 | Exact Gaussian/arctan relations with branch control (e.g. 2 arctan(1/2) + arctan(3/4) = π/2). | Paper proof + Finite certificate | `C3c` |
| 6 | Möbius/divisor-lattice synthesis: ln 2 = ½ + Σ_{d≥2}(μ(d)/d) ln(1−2⁻ᵈ); radix-3 form; rough-Möbius localised logs X_S with exact finite compensators that never lie in ℚ ln 2. | Paper proof + Finite certificate | `C4` |
| 7 | Generalised ordered-tail law for the cyclotomic/Mahler product tails, radix p ≤ 13, with explicit limit constants c_K^{(p)}; CR-01 cyclotomic normality test certified for ordered sums, and the CR-06 non-example fails at u = 84. | Finite certificate (CR-01 test is Lean-backed) | `C2`, `C5-C6` |
| 8 | Decompositions ln 2 = y_m + z_m: numerical smallness of z_m is separated from entropy; an obstruction shows smallness plus normality of y_m carries no information about ln 2. | Paper proof (obstruction); rest `Open` | `C5-C6` |

## 1. Notation

- Λ(t) = −log(1−t) = Σ_{n≥1} tⁿ/n. For radix b, ℓ_d^{(b)} = −ln(1−b⁻ᵈ), and ℓ_d = ℓ_d^{(2)}. So ln 2 = Λ(1/2).
- An *expansion* is a formal series Σ ω(n) tⁿ; its *chronological prefix* is P_N = Σ_{n≤N} ω(n)2⁻ⁿ. For Λ, ω(n) = 1/n.
- **FPS equality** means equality of coefficients in ℚ[[t]]. **Special-value (SV) equality** means equality of the real numbers obtained by evaluating at a specific t. FPS equality implies SV equality at t only if both sides converge absolutely at t (or by Abel/analytic continuation with an argument).
- μ is the Möbius function; Li_s(t) = Σ tⁿ/nˢ.

## 2. B1–B2: the rewrite grammar

Each rule is stated as a transformation of a representation of Λ(t) (or of Λ(1/2) = ln 2). **Class R** = the output series is again exactly Λ, coefficient by coefficient. **Class S** = the output is a different series, a substitution, or an exact value coincidence.

| Rule | Name | Class | Equality | Convergence justification (at t = ½ unless stated) |
|---|---|---|---|---|
| G-01 | Geometric interval partition [2ᵏ, 2ᵏ⁺¹) | R | FPS + SV | nonnegative terms for 0<t<1 (Tonelli); finite blocks |
| G-02 | Valuation partition n = pʲm, p∤m (cf. SY-09) | R | FPS + SV | nonnegative terms; unique factorisation |
| G-03 | Residue-class filter by q-th roots of unity | R | FPS; SV only if \|ζt\|<1 | exact in ℚ[x]/Φ_q; evaluation off the circle is absolutely convergent |
| G-04 | Möbius inversion Σ_d μ(d)F(t^d) = Λ(t) (GF-09) | R | FPS + SV | F(t) = Σ_d Λ(t^d) = Σ σ₋₁(n)tⁿ; the double sum Σ_d Σ_k t^{dk}/k ≤ Σ_d Λ(t^d) < ∞ at t = ½ |
| G-05 | Möbius–polylog collapse Σ_d μ(d)d⁻ˢ Li_s(t^d) = t (s=0..4) | R | FPS; SV for \|t\|<1 | absolute convergence for \|t\|<1 |
| G-06 | Dirichlet convolution / deconvolution: weights A(n)/n ↔ kernel a(d) = (1/d)Σ_{e∣d}μ(d/e)A(e) | R | FPS | at ½ need \|a(d)\|≲Cᵈ, C<2 |
| G-07 | Inclusion–exclusion; S-rough and S-smooth Möbius kernels | R | FPS + SV | finite inclusion–exclusion plus G-04 |
| G-08 | Cyclotomic factorisation log(1−tⁿ) = Σ_{d∣n} log Φ_d(t) | R | FPS + SV | finite sums, then Möbius |
| G-09 | Telescoping product 1/(1−t) = Π_j P_r(t^{r^j}) | R | FPS; SV for \|t\|<1 | uniform tail ≤ \|t\|^{r^J} |
| G-10 | Partial fractions 1/(n(n+1)) = 1/n − 1/(n+1) | S | FPS + SV | absolutely convergent |
| G-11 | Summation by parts Σ Hₙtⁿ = Λ(t)/(1−t) | S | FPS + SV | Abel summation, \|t\|<1 |
| G-12 | Rational carry gauge (EA-40 type) | S | exact telescoping | finite sums; value unchanged, prefix changed |
| G-13 | Rational substitution Λ(t) = 2 atanh(t/(2−t)) | S | FPS; SV at t=½ gives u=⅓ | \|u\|<1 |
| G-14 | Integral-kernel subdivision ln 2 = Σ_{k=K}^{2K−1} ln(1+1/k) | S | exact | finite telescoping product |
| G-15 | Mahler functional equation, mixed-radix signed Mahler transform | R | FPS + SV | rows ≤ Σ_j ℓ_{r^j}, finite |
| G-16 | Polylog duplication Li_s(t)+Li_s(−t) = 2^{1−s}Li_s(t²) (ln(1+x)=ℓ_{2k}−ℓ_k rewrites) | R | FPS + SV | absolutely convergent for \|t\|<1 |

Counts verified: **11 class-R, 5 class-S**; `rule()` verifies every instance in exact arithmetic up to degree E (Section `B`).

### 2.1 FPS versus special value

*Certified hazard.* Rearrangement of a conditionally convergent series changes its value. Take the alternating harmonic series and rearrange it as one positive term followed by two negative terms: the partial sum of the first N blocks (3N terms used) is exactly ½ of the corresponding 2N-term partial sum of the original, a finite exact identity checked by the script. The unsigned harmonic series diverges (H₁₀₀₀ > 7), which is what makes the rearrangement possible. Hence a formal identity such as G-11's Λ(t)/(1−t) has **no** value at t = 1; and G-03 loses SV equality as soon as |ζt| reaches 1. The grammar therefore always records the pair (FPS, SV) and the evaluation point.

### 2.2 Invariance corollary

**Corollary B (class R is information-free).** *If a rewrite is class R then its output series equals Λ in ℚ[[t]], so its exponent-weight function is ω(n)=1/n and its chronological prefixes are P_N = Σ_{n≤N}2⁻ⁿ/n. Consequently every barrier phrased for chronological prefixes of Λ(½) transfers verbatim: the superpolynomial rational periods of BA-10 (OP-11), BA-52 (regrouping gives identical frontier observations) and BA-37 (carry gauges).* — **Paper proof.** Immediate from the definitions; the only content is that these rewrites change the *order of summation*, not the coefficients.

*Kernel inversion (G-06).* If F = Σ_d a(d)Λ(t^d) then the coefficient of tⁿ is A(n)/n with A(n) = Σ_{d∣n} d·a(d). Inversion gives a(d) = (1/d)Σ_{e∣d}μ(d/e)A(e). Absolute convergence at ½ needs |a(d)| ≲ Cᵈ with C<2. **Paper proof**; verified for n<400 in `C1` (GF-09: (μ*σ₋₁)(n) = 1/n).

**Consequence.** Any genuinely new ln 2 data must come from (i) a non-chronological truncation (rows, kernels, rough masks), (ii) a class-S substitution, or (iii) a value-level coincidence between logarithms. The remaining sections investigate each.

## 3. C1: representation history and barriers

Reconstructed from the registry/atlas; exact identities re-verified in `C1`.

| Route | Recorded status | Barriers |
|---|---|---|
| Taylor / Mercator Σ 2⁻ⁿ/n | prefix denominators superpolynomial | BA-10, BA-20, BA-26, BA-27, BA-54, BA-55, BA-59, BA-60 |
| atanh / rational logs; 18 acoth 26 − 2 acoth 4801 + 8 acoth 8749; 144 atanh(1/251)+… | exact product identities `Finite certificate` | BA-03, BA-04, BA-52 |
| BBP/Bellard type | periodic masks | BA-20, BA-26, BA-27, BA-29 |
| Integral/polynomial kernels (GF-60/72) | — | BA-43, BA-07, BA-42, BA-26 |
| Rays SY-08/CR-07 and localisations | uniformity open | BA-11 |
| OP-13 horizontal dyadic rows | finite combinations only; termwise identity 2⁻ⁿ/n = (1/d)2^{−(d2ʲ+j)} verified n<3000; recursion r_{j+1}=2^{d2ʲ+1}r_j+1 (mod d) | — |
| CC-37 | width growth open | — |
| GF-09 Möbius | BA-10 verbatim, BA-52 | |
| OP-22 signed Mahler prefix | BA-10 | |
| GF-194 three-term ln(3/2)+ln(7/6)+ln(8/7) = ln 2 | exact | BA-55, BA-58, BA-59, BA-60 |
| Pareto/insertion ratio | lacunary ratio ≥ 4 only | BA-36 |
| Carry gauges | | BA-37 |

Additional `Finite certificate` items in `C1`: Mercator encloses ln 2; the GF-09 truncation error ≤ (16/9)2⁻ᴹ for M ∈ {3,6,12,24,40}; the OP-22 sandwich (2/3)·2^{−(K+1)}/(K+1) ≤ (−1)ᴷ(ln 2 − A_K) ≤ 2^{−(K+1)}/((K+1)(1−2^{−(K+1)})) for K = 1..40; CC-01: 0 ≤ 2ᴺ ln 2 − Y_N ≤ 4/(N+1) and denominator of Y_N | lcm(1..⌊N/2⌋) for N<160.

## 4. C3a: the rank-2 theorem

**Theorem (rank 2).** *Let a = (a_k)_{k≥1} be finitely supported integers. Then Σ a_k ln(1−2⁻ᵏ) = m ln 2 for some m∈ℚ iff a ∈ ℤe₁ + ℤ(e₆−e₃−2e₂); the corresponding value is m = β − a₁ for a = a₁e₁ + β(e₆−e₃−2e₂).* — **Paper proof**, **External input**: Zsigmondy–Bang.

*Proof (repaired per `R3-Sol` B3).* Since ln(1−2⁻ᵏ) = ln(2ᵏ−1) − k ln 2, the relation says Σ a_k ln(2ᵏ−1) ∈ ℚ ln 2. Clearing rational denominators and working directly in the Mersenne coordinates 2ᵏ − 1: let k_max be the largest active index with a_{k_max} ≠ 0. If k_max > 6, by Zsigmondy–Bang, 2^{k_max} − 1 has a primitive odd prime divisor p dividing no earlier 2^k − 1 (k < k_max), so taking the p-adic valuation forces a_{k_max} = 0, a contradiction. Hence every active index satisfies k ≤ 6. Among k ≤ 6, the primes 31 (k = 5) and 5 (k = 4) force a_5 = a_4 = 0, while 2^1 − 1 = 1, 2^2 − 1 = 3, 2^3 − 1 = 7, and 2^6 − 1 = 3^2 · 7 yield a_2 = −2 a_6 and a_3 = −a_6 (with m = a_6 − a_1). Thus the lattice is spanned by e_1 and e_6 − e_3 − 2e_2, corresponding to the exact identity 2 = (63/64)/((7/8)(3/4)²), i.e., 2ℓ_2 + ℓ_3 − ℓ_6 = ln 2. (For ± atoms ln(1 ± 2⁻ᵏ), eliminating plus atoms via ln(1 + 2⁻ᵏ) = ℓ_k − ℓ_{2k} gives rank 2 modulo these duplication identities.) ∎

`Finite certificate`: exceptions among k ≤ 400 are exactly {1, 6}; the valuation matrix of 2ᵏ−1 on the 95 odd primes dividing some 2ᵏ−1, k ≤ 64, has rank 62 and nullity 2.

**Periodic-mask pencil.** For a periodic divisor mask W_μ(n) = (1−μ) + μ(4[2∣n] + 3[3∣n] − 6[6∣n]) the first index with nonzero weight is 1 (μ=0), 2 (μ=1), 1 (μ=2), 1 (μ=−1). CC-01 is μ=1, the only member with W(1)=0 and hence the rate ½. This explains CC-01/CC-02/BA-03 for the ±2⁻ᵏ class: *within finite integer combinations of ln(1±2⁻ᵏ) the value-level coincidences are exhausted by two relations, so BA-03 cannot be circumvented without leaving the class.* General (non-gcd) periodic masks are only a multiplicative-relation sketch here (`Open`).

## 5. C3b: dyadic-rational logarithm identities (leaving the BA-03 class)

Consider ln 2 = Σ_j a_j ln(1 + c_j/2^{k_j}) with **reduced** dyadic arguments (odd nonzero integers c_j, k_j ≥ 1), κ_j = log₂(2^{k_j}/|c_j|) (the exponent in the geometric ratio x_j = c_j/2^{k_j}). Its prefix Y_N uses a common cutoff M(N) with M/N → λ = 1/κ_min > 0.

**Proposition (rate window; repaired per `R3-Sol` B4).** *If s = Σ a_j x_j ≠ 0 and M/N → λ = 1/κ_min > 0, then the odd part q_N of the reduced denominator of the N-bit prefix Y_N satisfies (log q_N)/N ∈ [1/(2κ_min), 1/κ_min] asymptotically (by the prime number theorem on (M/2, M] for primes p ∤ num(s) together with log lcm(1..M) ~ M).* — **Paper proof.** **2-adic depth bound (repaired):** for reduced dyadic arguments (odd c_j), the 2-adic denominator exponent of 2^N Y_N satisfies the upper bound e_N ≤ max(0, max_j k_j M − N) + O(log M) (a matching lower bound requires a separate 2-adic valuation cancellation analysis; unreduced presentations like 2/4 are excluded). Thus while these identities lower the odd-denominator rate below 1/2, the 2-adic depth upper envelope scales linearly when max_j k_j > κ_min. *Qualitative remark* (**External input**, Baker/Stewart S-unit): for fixed prime support, κ ≲ C log k, so depth grows rapidly with κ.

**Named identities** (exact products verified in `C3b`):

- **I3:** 2 = (1−3/128)⁻¹(1−11/256)⁻⁹(1+383/8192)⁶. κ_min ≥ 35/8 = 4.375; depth ratio ≤ 1.971; window ⊂ [0.1142, 0.2285].
- **I5:** terms (k,c,a) = (7,−3,−10), (11,−23,−9), (14,491,12). κ_min ≥ 5; depth ratio ≤ 1.8; window ⊂ [0.1, 0.2].

`Finite certificate` prefix data at N = 120 — (log q)/N: Taylor ≈ 0.947, CC-01 ≈ 0.456 (limit ½), I3 ≈ 0.155, I5 ≈ 0.115; 2-adic depth e_N/N ≈ 1.92 (I3) and 1.81 (I5).

**Exhaustive search** (prime supports from pairs/triples of {3,5,7,11,13}, k ≤ 28, 20 smallest |x| per set):

| κ₀ | identities found | best height | κ_min | depth ≤ |
|---|---|---|---|---|
| 3 | 22709 | 3 | 3.062 | 4.22 |
| 4 | 21155 | 5 | 4.125 | 5.06 |
| 5 | 18491 | 10 | 5.000 | 3.80 |
| 6 | 8025 | 17 | 6.125 | 3.08 |

The bound κ_min ≥ 6 is reached but with growing heights and depth: the trade-off, not a free improvement of the rate, is the result. Whether a fixed-κ family with bounded depth ratio exists is `Open`.

## 6. C3c: Gaussian dyadic points and branch control

For z_j = 1 + i x_j with x_j = c_j/2^{k_j}, an exact relation Π z_j^{a_j} = R·iᵗ (R rational) gives Σ a_j Log z_j = ln R + i(tπ/2) with the **principal** branch resolved uniquely by rational enclosures of arctan and π (π from Machin, enclosed to ≥ 2⁻⁷⁰⁰). Re Log is branch-free, and |z|² = 1 + c²/4ᵏ is again a dyadic rational, so the Gaussian real part adds no new class beyond §5. Certified relations (`Paper proof`, exact products; branch `Finite certificate`):

- (2+i)²(4+3i) = 25i, so 2 arctan(½) + arctan(¾) = π/2 and Σ Log = ln(25/16) + iπ/2.
- (2+i)² / ((4+i)(16+13i)) = 1/17, so ΣLog = ln(16/17) + 0i.
- (4+i)(4+3i)(16+13i) = 425i, so ΣLog = ln(425/256) + iπ/2.

A systematic Gaussian relation search beyond these is `Open`.

## 7. C4: Möbius and divisor-lattice synthesis

**Identities** (`Paper proof`; first terms checked numerically in `C4`):

1. Σ_d μ(d)d⁻ˢ Li_s(t^d) = t for s = 0..4; s = 1 is Σ_d (μ(d)/d)[−ln(1−t^d)] = t (G-04/G-05).
2. At t = ½ with ℓ_d = −ln(1−2⁻ᵈ): ½ = Σ_d (μ(d)/d) ℓ_d, equivalently ln 2 = ½ + Σ_{d≥2}(μ(d)/d) ln(1−2⁻ᵈ). The first terms are (d, (μ(d)/d)ln(1−2⁻ᵈ)): (2, 0.14384), (3, 0.04451), (5, 0.00635), (6, −0.00262), (7, 0.00112), (10, −0.0000977).
3. Radix identity 1/b = Σ_d (μ(d)/d) ℓ_d^{(b)}. For b = 3, using atanh(⅓) = ½ ln 2: ln 2 = ⅔ + 2Σ_{d≥3}(μ(d)/d) ln(1−3⁻ᵈ).

**Rough-Möbius localisations.** For a prime set S let X_S(2) = Σ_{d S-rough}(μ(d)/d) ℓ_d, where "S-rough" means no prime factor in S. Then X_S < ln 2, and `Finite certificate`:

| S | ln 2 − X_S | dominant omitted term |
|---|---|---|
| {2,3} | 0.0075245386 | rough prime 5: 2⁻⁵/5 = 0.00625 |
| {2,5} | 0.0456852405 | prime 3: 2⁻³/3 = 0.041667 |
| {2,7} | 0.0509125144 | prime 3: 0.041667 |
| {2,3,5} | 0.0011747990 | prime 7: 0.001116 |

The finite S-rough inclusion–exclusion parts have closed forms R_S = −Σ_{d∣P}(μ(d)/d) ln(2ᵈ−1): R_{2} = ½ ln 3, R_{3} = ⅓ ln 7, R_{5} = ⅕ ln 31, R_{2,3} = ⅙ ln 21, each a rational combination of logs of integers with **no ln 2 component**. By the rank-2 theorem, S-rough finite masks are never in ℚ ln 2. The exact compensators (e.g. S={2,3}: ln 2 − ⅙ln 3 − ⅙ln 7) are verified in `C4`.

**Barrier reading.** Everything in §7 is class R at the level of series (so BA-10/BA-52 transfer) with *value-level* finite compensators outside ℚ ln 2 (so BA-03 gives no help). The only route to new information is non-chronological truncation (X_S rows), treated in §8.

## 8. C2/C5/C6: products, templates and decompositions

### 8.1 Products beyond OP-22

For radix r the signed Mahler transform Σ_k (1/k)Σ_j(1−r_j[r_j∣k])t^{kR_j} = Λ for mixed-radix chains (2), (3), (2,3), (5,2,2), (2,4,8), (6,2); exponent weights are exactly 1/e for e ≤ 400 (**Finite certificate**; **Paper proof** by Möbius).

**Cyclotomic form** (r prime): the row-j factor satisfies f_j(½) = Φ_{r^{j+1}}(2)/2^{φ(r^{j+1})} and partial products equal 2(1−2^{−r^{J+1}}) exactly. Prime factors p ≠ r of Φ_{r^m}(2) satisfy p ≡ 1 mod r^m (checked φ(r^m) ≤ 60). Absolute-convergence majorants Σ_j ℓ_{r^j}: ≈ 1.0493 (r = 2) and ≈ 0.8286 (r = 3), finite.

### 8.2 Generalised ordered-tail law and CR-01

Let F_K^{(p)} be the ordered radix-p partial sum with K retained rows (OP-22 for p = 2).

**Law.** |(K+1)2ᴷ(ln 2 − F_K^{(p)}) − c_K^{(p)}| ≤ 1/(K+1), with c_K^{(p)} = 1 − 2^{−(i₀+1)}/(1−2^{−p}), i₀ = (−(K+1)) mod p. For p=3 the constants are 6/7, 5/7, 3/7. — **Finite certificate** (K up to 40; worst observed (K+1)·deviation = 0.72 (p=3), 0.87 (p=5), 0.92 (p=7), 0.92 (p=11)); the limit constants are nonzero for all radices 2 ≤ r ≤ 100 and all residue classes (so the tail never degenerates; `Finite certificate` for the range).

**CR-01 test.** Using the Lean-backed `cyclotomic_normal_iff` criterion, the ordered cyclotomic sums F_K^{(p)} pass for p=3 (K ≤ 60), 5 (≤ 40), 7 (≤ 30), 11 (≤ 24), 13 (≤ 20). The CR-06 non-example T₂₀+T₂₈+T₃₅ fails at u = 84. (**Finite certificate**; the Lean-backed criterion is the registry's CR-01.) Radix-3 analogue ordered-tail constants satisfy (K+1)·dev ≤ ≈ 0.52.

### 8.3 Localised-row decomposition

ln 2 = Σ_{r coprime to 2p} (1/r)·X_{2ʳ,2,p}, where each row is normal by LS-04 (`Localized.series_normal`, base 2ʳ, q = 2) together with the classical base-2ʳ ⇔ base-2 equivalence and Wall (rational multiples). **No finite-sum normality is claimed** since the sum over r is infinite and BA-11 is functional-level only.

### 8.4 Decompositions ln 2 = y_m + z_m

*Numerical smallness versus asymptotic entropy.* With z_K = ln 2 − F_K^{(3)} (CR-07 tail) one has z_K = 0.02702767·2⁻ᴷ at K=30 and z_K agrees with its explicit rational c_K/((K+1)2ᴷ) for ≈ K + 2log₂(K+1) leading binary digits (K=12: 20; 20: 27; 30: 37; 40: 51; 50: 60). So only O(log K) binary digits beyond the 2⁻ᴷ scale are controlled by the template: the tail is numerically tiny but its digit expansion is not forced to carry entropy. Nested truncations satisfy z_K − z_L = F_L − F_K exactly.

**Obstruction (smallness is not information).** For every real x and every m there is a normal y with |x−y| < 2⁻ᵐ (take y = x + 2⁻ᵐ⁻¹ν with ν a generic normal number). Hence "ln 2 = y + z with y normal and |z| < 2⁻ᵐ" asserts nothing about ln 2 without an entropy/discrepancy bound on z. — **Paper proof** (measure-theoretic: normality is a full-measure property of ν, translation- and scaling-invariant up to rational shifts).

## 9. What the note does not establish

- **Open:** value-level exclusion of finite localised/lacunary combinations (BA-11 is functional-level only; BA-36 covers lacunary ratio ≥ 4 only); Dim_FS(z_K); template membership of ln 2 for any registered family; finite-sum normality of localised rows; a total-denominator lower bound for dyadic-rational identities; a Gaussian relation search beyond three relations; non-gcd periodic masks.
- **Conditional/External:** the rank-2 theorem relies on Zsigmondy–Bang; the depth-growth remark relies on Baker/Stewart S-unit bounds.
- No normality or nonnormality claim for ln 2 is made; no benchmark status changes.

## 10. Reproduction

```
python3 -B scripts/phase38_rewrite_log2_sonnet.py   # exit 0, 190 checks
```

Sections: `B` (grammar), `C1` (history), `C3a` (rank-2, masks), `C4` (Möbius), `C2` (products, tails), `C3b` (dyadic-rational), `C3c` (Gaussian), `C5-C6` (templates, decompositions).
