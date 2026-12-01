# Phase 37 R2 — Cross-provider adversarial review of Tracks E, H, J, L (Sonnet 5.5 reviewing GPT-6.2 Sol)

**Reviewer:** Claude Sonnet 5.5. **Author reviewed:** GPT-6.2 Sol. **Baseline:** branch `t3/phase37-math-review-1`, parent commit `e3efa59`.

**Targets.**

1. Tracks E and H: `notes/phase37/w1-log2-classical-sol.md` and `scripts/phase37_log2_classical_sol.py`.
2. Tracks J and L: `notes/phase37/w1-pointprocess-reciprocal-sol.md` and `scripts/phase37_pointprocess_reciprocal_sol.py`.

> **Scope statement.** This is a cross-provider *AI* review. It is **not** independent human peer review and confers no human-refereed status. Nothing here changes a registry entry, a benchmark status, the README or the site. Evidence labels are those of the reviewed notes. A finding marked "reproduced" means I rebuilt the number or identity with code I wrote myself, or re-derived it by hand. "Not reproduced" means I read the argument and found no defect, but did not re-derive it.

**Environment.** I ran both scripts locally on Windows with Python 3.13.13. No Lean, `lake` or LaTeX step is involved, so Hail was not needed. The reviewed files were not edited.

## 0. Verdict summary

**ACCEPT WITH REFINEMENTS: 0 Critical, 1 Moderate, 8 Minor.**

Both replay scripts exit 0. Every number the notes quote from them matches the output. I rebuilt the following independently and all agree with the notes:

- the Euler-denominator prime classification (including 79);
- the entropy ceiling 0.0847075;
- the whole cubic-gap certificate, including the 56-digit cutoff;
- the Apéry shell valuation law and the plastic-number cell count;
- the stabilized-residue statement for BBP;
- the cyclic bundle word law;
- the Theorem 3 digit structure, by direct expansion.

I found no mathematical error in the proofs I could re-derive. The Moderate finding is a literal misstatement about the positive-entropy diagonal family in J2. The note's own caveat contradicts it, and it is easily repaired. The rest are notation, completeness and sketch-level remarks.

Several large arguments were read rather than re-derived: the Poisson-moment machinery of Theorem 1, Proposition 5, and the E3 torus equidistribution. They are listed in §6 as "not reproduced".

## 1. Script replay (exit 0, all printed numbers checked against the notes)

**`python -B scripts/phase37_log2_classical_sol.py`** (exit 0):

| Printed line | Note says | Match |
|---|---|---|
| `N=4096: V=1357, 01=1052, accepted 001=306, lost 01=1, mean in [492835,492836]/10^6` | 1,357 signed visits; mean interval [492835, 492836]/10⁶ | ✓ |
| `11 primes, 35 shifts, translated visits [0, 9]` | translated packet: 0 visits on the near-zero arc, ≥ J/4 visits on the 0011 arc | ✓ (J = 34, J/4 = 8 ≤ 9) |
| `Euler: 79 is the nonlifting prime through 97, 10584 signed schedule checks` | 79 | ✓ |
| `pi: 86 transverse BBP/Machin and BBP/Bellard prime checks` | qualitative | ✓ |
| `Apéry: 8128 shell-cell differences, 1582 odd second-layer checks, 21 cells modulo 2^12` | 8,128 pair differences; 21 cells mod 2¹² | ✓ |
| `Roster: 50 fixed entries, GF-176 through GF-187 present` | H4 scan | ✓ |

**`python -B scripts/phase37_pointprocess_reciprocal_sol.py`** (exit 0): isolation 1538, words 440, bundles 216, cubic parity 1728, Stoneham lifts 21 / collisions 27, and `752805 752905 19683 13600586798161131821594042829095259751157187732967879822`. This matches (12) and the 752805..752905 gap.

## 2. Independent reproductions

All of these are my own code, written from the definitions. They do not call the reviewed scripts.

- **Euler denominators (H1).**
  - I generated the continued fractions of *e* and 1/*e* directly. For 1/*e* I used [0; 2, 1, 2, 1, 1, 4, …] and checked it numerically against 1/*e*.
  - I took the denominators of convergents followed by a quotient ≥ 2. For *e* these are 1, 7, 71, 1001, 18089, …, and they equal D_{j+1} for the recurrence D_{k+1} = (4k+2)D_k + D_{k−1}, D₀ = D₁ = 1. For 1/*e* they are 3, 19, 193, 2721, …, the script's `reciprocal=True` sequence.
  - Over 7,000 terms for each constant and all odd primes < 100, the classification below holds.
  - For *e*, **79** is the only prime < 100 with a root mod *p* and none mod *p*², and max v₇₉ = 1. This confirms the note.
  - For *e*, the primes 17, 19, 23, 29, 37 (and also 3, 5, 43, 47, 53, 59, 61, 67, 73, 83, 89) are unit primes. This confirms the note's list, which says "include".
  - For 1/*e*, the primes 17, 23, 29, 31, 37 are unit primes (the full list < 100 also has 5, 7, 11, 13, 47, 53, 59, 61, 67, 73, 79, 89, 97). This confirms the note.
  - For 1/*e*, **3** has a root mod 3 but none mod 9. This is not mentioned in the note (see M-5).
- **Entropy ceiling (E5).** I recomputed ω₃(u)·ln 2 from the window formula, taking q ∈ {0, 1}, with 3-component threshold 2a/3^m on (1/2, 3/4) and (3/4, 1) and 4-component threshold 2^q/(6u). At u = 1.01 it gives 0.1694150, matching the GF-182 outward value 0.169415. Half of it is 0.08470749 < 0.0847075 ✓. ω₃ is decreasing in u, so the bound holds on [1.01, 8/7).
- **Fourth-path arithmetic (E4).**
  - Hand re-derivation of the three thresholds for U:
    - the 8-component threshold 2^{q₃−3}·3/(7u);
    - the 36-component threshold (2/7)·36^{w−1};
    - the 3-component threshold 2a/9 for a > 1/2 at cap 1/3.
  - 2/9 + 3/14 + 1/21 = 61/126 < 1/2 ✓ and 4/27 + 3/16 + 3/14 > 1/2 ✓.
  - ln(3/2) + ln(7/6) + ln(8/7) = ln 2 ✓.
  - The error identity ∫₀^{1/6} t^{2K}/(1+t) dt gives positive pair-errors with proxy 36^{−K}/(6(2K+1)) ✓.
- **Prime band (E2).**
  - I re-derived 5/8 < log₃2 (3⁵ < 2⁸), 33/64 < 9/16 and 33/32 < 9/8.
  - The residues are p·A^T ≡ 1/2, p·A^H ≡ 2/3, p·A^Q ≡ 1/3 and p·A^U ≡ 1/3. The inclusion–exclusion count ℓH∏(1−3/p) + O(4^{π_H}) is correct.
  - ℓH ≈ e^{0.0408 s} against 4^{π_H} = e^{o(s)}.
  - In the replay (s = 1090), ℓH ≈ 10¹⁹ against 4¹¹ ≈ 4·10⁶, so the finite check is well inside the asymptotic regime.
- **BBP residue (H2).** Hand re-derivation: p = 8j+1 gives 4·16^{−j}·… ≡ 4·2^{−(p−1)/2} ≡ 4, and p = 8j+5 gives −4·2^{−(p−1)/2} ≡ 4, using the quadratic character of 2. No second multiple fits, since 2p > 12m > 8m+6.
- **Apéry (H2).**
  - v₂ of the *j*-th summand is 1 + 3v₂(*j*) + s₂(*j*), as the script assumes.
  - The cell count 21 = 1 + Σ_{h<12} g_h matches z²/(1 − z² − z³) (g₂ … g₁₁ = 1, 0, 1, 1, 1, 2, 2, 3, 4, 5).
  - The odd-prime statement p³S_M ≡ 5/4 (mod p²) for p ≤ M < 2p holds. Terms with j ≠ p have p-depth ≤ 1 and the *j* = *p* term gives 5/(2·C(2p,p)) ≡ 5/4.
- **Return endpoints (H3).**
  - J_n/2^n = δ_n(2√c ± δ_n 2^{−n}), where δ_n is the distance to the nearest odd integer.
  - |cos πy| = sin(πδ/2).
  - The doubling product identity gives mean log₂(h(δ)/2) with h(δ) = 2 sin(πδ/2)/δ ∈ [2, π]. This recovers the claimed equivalence "deficit ≍ ground-visit density" at return endpoints.
- **Bundle words, cubic parity, Stoneham identities (J2, J3, L2).**
  - I re-derived by hand the identities (ε/a)³ = (a+ε)z₂ − 1 and A/Q − 3t·2^{6t}/q = t/(9qQ). The polynomial identity is (1+V)(V²−V+1) = V³+1, and ε/a = 1/V.
  - Bundle error: for 1 ≤ L ≤ r, every word has exact probability *b*^{−L}. After deleting the omitted bundle the error is at most 1/(*b*^r−1), which is ≤ *b*^{−r}. The note's *b*^{−r} claim is correct because L ≤ r.
- **Theorem 3 digit structure (numerical test).** I expanded the actual series X/d to high precision in Python for the three cases:

  | b | θ | k | n up to | cuts checked | mismatches |
  |---|---|---|---|---|---|
  | 3 | 1/2 | 12 | 260 | 1,729 | 0 |
  | 5 | 1/3 | 12 | 260 | 1,729 | 0 |
  | 4 | 2/7 | 12 | 260 | 1,729 | 0 |

  At every cut whose next start is more than L+2 columns away, the next L digits equal S^L (or 0^L / (*b*−1)^L at S = 0 by the sign of the next start). Here S is the arrival count mod d = *b*−1. This confirms the deterministic half of Theorem 3, including the congruence −(*b*−2) ≡ 1 (mod *b*−1). The probabilistic half (uniform state, independent mark) is the Poisson-model argument and is not testable at these scales. At such small N the arrivals are nearly lattice-regular, so state and sign are correlated. This is exactly why the note takes N → ∞ first.
- **Cubic gap (L3).**
  - I enumerated ordered positive cube triples to 10⁶ with weights 3^{−v₃(xyz)} using exact `Fraction`s.
  - Among all supported degrees < 10⁶, the only gap ≥ 100 is (752805, 752905), with no support strictly between.
  - The reduced denominator of R_M is 3⁹ = 19683.
  - I recomputed T_max as the exact sum through M+164 plus the tail bound (12(M+165)+4)·4^{−165}/9, and the cutoff equals **13600586798161131821594042829095259751157187732967879822** ✓.
  - max c_n / n^{2/3} ≈ 0.646, consistent with the bound c_n ≤ n^{2/3} used for the tail.
  - The exclusion argument (integrality of 19683·v·(4^M Y − R_M) ∈ (0, 1)) is valid.

## 3. Audit of Tracks E and H

### E1–E3: ln 2 equivalences

The sign decomposition holds. R_n ∈ (1/8, 1/4) for n ≥ B+k−3 by the tail estimates R_n ≈ B/(4(m+1))·(1 − 1/(m+1)). Every 01-start in that range is a visit and every other visit starts 001. Also C₀₀₁(N) ≤ C₀₁(N+1) by the shift map.

The equivalence "D⁻(x;2) < 1 ⟺ limsup C₀₁(N)/N > 0" is correct. Both directions hold:

- If C₀₁(N_i)/N_i → 0 along a subsequence, then at most (L−1)(C₀₁+C₁₀) = o(N) positions start a nonconstant length-L window. So all but o(N) phases lie in [0, 2^{−L}) ∪ [1−2^{−L}, 1), and the extreme discrepancy tends to 1.
- The converse follows from a positive-density mass in [1/4, 1/2). That mass cannot be hidden in a short arc, since a point and its double cannot both lie in a short arc away from the seam.

The dyadic-endpoint reduction by monotonicity and factor-two spacing is also correct, for both the limsup and the liminf versions.

The formula V(2^k)/2^k = 1 − (ln 2)/4 − 2^{−k}Σθ_n + o(1) is consistent with the replay. At N = 4096 the right side is 0.33386 against 1357/4096 = 0.33130, a gap of 0.0026, compatible with O(log²N/N). For a uniform phase the same formula gives 0.3267 = 1/4 + (1 − ln 2)/4, as it should.

### E2: common prime-band rational translation

The translation argument is correct.

- *Single multiples.* The cutoff indices for the Taylor, atanh and Mercator-3 series are n + O(log n), (log₃ 2)n + O(log n) and (log₃ 2)n + O(log n), and the Mercator-4 index is n/2 + O(log n). Over s ≤ n ≤ s+⌊s/32⌋ and 9s/16 < p < 5s/8, each of the first three has *p* as its only multiple and the 4-series has none.
- *Residues.* The residues are (1/2, 2/3, 1/3) by Fermat. The three forbidden classes are time-independent. The count of admissible phases follows by inclusion–exclusion, with a bounded error per progression. The factor 2^s permutes the grid because *H* is odd.
- *Limit.* log *H* = (1/16 + o(1))s by PNT and ∏(1−3/p) → 1 by Mertens.
- *Unchanged data.* The translation changes no error, no increment and no rational difference. In particular the U–Q difference carries no pole at *p* (equal residues), so "preserves all differences" is trivial but true.

The near-zero arc gives complete agreement for all clocks because every scaled error exceeds 1/64 while the phase stays below 1/64 throughout the packet. The 0011 arc gives ≥ J/4 − O(1+log s) visits. The replay confirms 0 / 9 at *s* = 1090.

The only caveat is scope. This is a local obstruction with a shared translation, as the note says. It does not bear on the actual ln 2 seed (*i* = 0), which stays **Open**.

### E4–E5: fourth path U and the entropy ceiling

The four error proxies, the thresholds, the independence of *w* given (*u*, *z*, *q*), and the bound ν(m_F > 1/2) ≤ ω₃/2 are all consistent. The claim ν(U-error > 1/2) ≤ 1/2 reduces to the arithmetic 61/126 < 1/2, which I checked. The ceiling 0.0847075 on [1.01, 8/7) follows from E3 of Phase 36 (Ent ≤ ν(m_F > 1/2)·ln 2). The decay-to-zero-null-graph argument via the term 2^h(1−36^{−j})(2/7)·36^{w−1} is sound.

The clock law (du dz dw Unif{0..5}) rests on three facts:

- 1/(2λ), 1/(2+2λ) and 1 are rationally independent. The relation reduces to a quadratic in λ = log₂3, and λ is transcendental by Gelfond–Schneider.
- The drift in *u* is frozen on small subintervals.
- Each nonzero torus character is summed geometrically.

That sketch is correct but terse (see m-2).

The open window (2/3 < a < 7/10, q = 5, 36^{w−1} > 3/4) has error > 4/27 + 3/16 + 3/14 > 1/2 ✓. The statement that this gives positive entropy "in an abstract full-agreement joining, with no inference about intrinsic entropy" is honestly scoped.

### H1: bounded-prime-power valuation theorem

The theorem is correct as follows. Let r/s be the lowest terms of a/(mb^n), so s | mb^n and s ≤ mb^n.

1. If r/s is not a convergent, Legendre gives error ≥ 1/(2s²).
2. If r/s is a convergent followed by a quotient 1, the error is > 1/(3s²) ≥ 1/(3m²b^{2n}).
3. If r/s is followed by a large quotient 2j+2, then s = D_{j+1}, v_p(s) ≤ V, and s/(mb^n) ≤ p^{V−nv_p(b)}. The Euler bound c/(s² log 2s) applies since the next quotient is O(log s), and (s/(mb^n))²·log(2s) ≤ p^{2V}·e^{−2nv_p(b)ln p}·(e^{γn} + O(n)) → 0 exactly when γ < 2v_p(b) ln p.

So the range m ≤ exp(exp(γn)) is correct. The note's sentence "q/(mb^n) ≤ p^{−nv_p(b)+O(1)}" needs the hypothesis "*q* the reduced denominator of a/(mb^n)", which is implicit. The note says "unit primes beyond earlier lists", which is accurate and consistent with my table.

The claim about 79 is correct. The antiperiod D_{k+p^a} ≡ −D_k is asserted by the script at moduli 79 and 79², and the periodic extension is justified. The note's phrase "first odd prime with a root mod *p* but none mod *p*² among primes up to 97" is correct and applies to *e* only.

The factorial-schedule projection identities are correct: d_r = (t mod r) + r − 1, A_r = ⌊A₁/b^{d_r}⌋ and b^{d}D_r = D₁ + Q(A₁ mod b^{d}). The adjacent-column unimodular basis statement is also correct, with a = (pq₁−p₁q)/det and b = (p₀q−pq₀)/det.

### H2: BBP, Machin and Bellard prime-band projection; Apéry shell; odd-prime layer

- **BBP.** The residue statement pA_m ≡ 4 (mod p) is correct for every prime 6m < p < 7m with p ≡ 1 (mod 4). Machin and Bellard have no pole in the band, since their odd denominators stay below (1/2+o(1))N and (1+o(1))N, against p > 6n = 1.5N. The projection onto the band is 4Σ1/p.
- **Apéry.** The valuation law v₂(F(v) − F(u)) = 3d − 1 − j is reproduced exactly by the replay for all 8,128 pairs at *k* = 7. That covers every pair, so the law is verified at this depth and follows in general by the argument in the note. The leaf-counting generating function z²/(1−z²−z³) and the growth rate (plastic number, r³ = r + 1) are correct.
- **Odd-prime layer.** The statement p³S_M ≡ 5/4 (mod p²) is correct, and the second layer is preserved by the translation: p³·(i/H) has a pole of order 1 at *p*, so it is ≡ 0 (mod p²).

### H3: return endpoints and large-gap mass

The formula "mean deficit ≍ i/τ_i at N = τ_i" is correct *in the GF-184 convention*. There the orbit is y_n = {2^n √c} and J_n relates to y_{n−1}, so the boundary term sin π y_N is bounded below at a ground visit. In the note as written, y_n = {2^n α} with α ∈ {√2, √3, φ}. That orbit is a one-step shift of the orbit of √c (√8 = 2√2, √12 = 2√3, √5 = 2φ−1). See m-3.

The phase-only obstruction (isolated ones with gaps 10 + ⌊log₂(j+1)⌋) is replayed with exact rationals and passes.

### H4: roster scan

BC-16 is *e* and BC-17 is 1/*e* ✓. BC-23 is π/4, and its binary phases are a two-shift translate of π's ✓. No status change is claimed, consistent with AGENTS.md.

## 4. Audit of Tracks J and L

### J1: Theorem 1 (marked arithmetic point process)

The Poisson identification is standard and correct:

- thin each comparison count independently;
- the factorial-moment expansion plus even and odd Bonferroni truncations give the void probability;
- the grid-cell argument then gives point-process convergence.

The completed-word step is sound. After discarding the stated bad cuts:

- the first packet at q = j+h lies entirely to the right;
- it contributes a signed tail of absolute value in [b^{−h}, b^{1−h});
- the tail has the sign of that packet and lies within b^{−L} of 0.

So the completed word is 0^L or (*b*−1)^L. The first-label probabilities δ_ℓ/δ are correct. The unsigned-only transfer (the fraction of cuts whose first later start has the corresponding sign) is also correct. The carry bound and the gap law δ(e^{−δu} − e^{−δv}) follow by the stated secant squeeze.

**Recovery of GF-176.** The intensities are δ₊ = 1/2 and δ₋ = 1/4. This follows from a(2^e m) = (1−e)τ(m): the positive sources are the odd *n*, with density 1/2, and the negative sources are e ≥ 2, with density Σ_{e≥2} 2^{−e−1} = 1/4. Hence (2/3)δ_{0^∞} + (1/3)δ_{1^∞} ✓ matches the registry law.

**Recovery of GF-186.** 1 * μ² = 2^ω, so there is one unit packet at *kn* − ω(*n*), with δ = 1. This gives (2) with e^{−u} − e^{−v} ✓.

The arithmetic inputs delegated to Phase 36 Proposition 4.1 (finite residue-class approximation, the Mertens sum in progressions) were **not reproduced** here.

### J2: Theorems 2 and 3, and the diagonal family

**Theorem 2.**

- The weights are σ(n)·b^{ω(n)}, with sign chosen by the van der Corput value u(n) < θ.
- The divisor-inversion identity Σ f(n)/(b^{kn} − 1) = Σ a(n)b^{−kn} with f = μ * a is exact.
- The sign is periodic modulo 2^m except on one cell of density 2^{−m}. That cell is absorbed into an exceptional set of arbitrarily small density.
- Every real θ ∈ [0, 1] is realized, with (1 − θ) on 0^∞ and θ on (*b*−1)^∞.

**Theorem 3.**

- The congruences are correct: *b* ≡ 1 and −(*b*−2) ≡ 1 (mod *b*−1), so the head is ≡ (number of arrivals) (mod *d*).
- The fractional part of (head + τ)/d has digits S^L for 1 ≤ S ≤ d−1 whichever sign τ has, and 0^L or (*b*−1)^L at S = 0 by sign.
- The averaging argument is rigorous. The true initial state may depend on the whole configuration. The note bounds the sample average by the maximum over the *d* hypothetical initial states, and the Poisson-mod-*d* mixing rate is e^{−c_d u}. The stated TV bound ½(d−1)e^{−c_d u} is valid, though the sharper √(d−1) holds.
- The masses (3) sum to 1: (1−θ)/(b−1) + (b−2)/(b−1) + θ/(b−1) = 1 ✓.
- The numerical test in §2 confirms the deterministic digit law on 1,729 cuts for each of three (*b*, θ).

**Diagonal family Y_{r,k}.** See M-1.

### J3: cubic phase parity and unsigned Poisson law

- **Local factors.** For 1 * χ at a nonsplit prime, e ≡ 2 (mod 3) kills the coefficient; e ≡ 1 contributes a sixth root of unity with *odd* phase (t = 1 for χ(p) = ω, t = 5 for ω²); split primes contribute e+1 with phase 0. So (−1)^{t(n)} = η(n) and e^{2πi t/3} = χ(n°) ✓.
- **Projections.** a₊ = 2x − y and a₋ = y vanish as claimed (a₋ at t ≡ 0 mod 3) and are odd under t ↦ t+3.
- **Rates.** The local density at a nonsplit prime is (1 − p^{−2})/(1 − p^{−3}) = p(p+1)/(p²+p+1) = 1 − 1/(p²+p+1), so δ₊ is as stated. δ₋ = (2/3)δ₊, since χ(n°) is equidistributed among 1, ω, ω² (the Selberg–Delange exponent is 0 < 1).
- **Sign balance.** The odd-index exponents (1 + 2cos(πj/3))/3 are 2/3, −1/3, 2/3 < 1, giving one-point balance ✓.
- **Open item.** (7) remains **Open** for moduli seven, nine and thirteen. The residual is exactly the omitted-prime parity. The two-primes-versus-one construction (p₁p₂ ≡ p₃ mod *D*, phases 2 vs 5, opposite signs for both projections) is valid by Dirichlet's theorem. The explicit gap-length-weighted obstruction gives positive-mark fraction E[Y·1_{Y>ln 2}] = (1 + ln 2)/2 ✓ with balanced endpoint signs.
- **Proposition 5.** The truncation argument (model mean ∏(1 − 2/p) → 0 over the nonsplit primes between the cap and *z*, then the Bonferroni estimate on the isolation sum) is internally consistent. It explains why the same argument cannot reach primes above X^β. I read it but did not re-derive it.

### L1: logarithmic discrepancy barrier

- The length ℓ_T = ⌊½log_b T − ½log_b(1+loglog 4T) − C′⌋ is exactly what the error C√(T(1+loglog 4T)) allows against a window of length ≥ T/8.
- At an occurrence of 0^{ℓ_T}, the next M = ⌊c log_b T⌋ shifts lie in [0, b^{−(ℓ_T−M+1)}), and the extreme discrepancy is ≥ 1 − b^{−(ℓ_T−M+1)} → 1 for c < 1/2.
- This is an elementary consequence of GF-179's cylinder-count error, and it is stated as such.
- The matching selected-field lower bound and the leading coefficient are honestly left **Open**.
- The result inherits GF-179's conditional status (Li's estimate as external input).

### L2: reciprocal Stoneham lift

The identities (9) are reproduced (see §2). The approximation |2^{3t}x − A/Q| = O(2^{−6t}/t) holds, with α − (a+ε) < 2·2^{−9t}/(9t).

**Theorem 7.**

- Spacing: lifts (a₀ + Dv)/Q are spaced D/Q = 1/U.
- Existence: an interval of length 2^{−d−L} > 1/U contains a lift, since U is odd and > 1.
- Coherence: for the leftmost subinterval of a dyadic interval, the phases of 2^{d+j}y lie in (0, 2^{j−L}) for 0 ≤ j < L. The character sum differs from L by at most 2π|h|, giving prefix sum ≥ (L − 2π|h|)/2 by differencing.
- Unit property: every lift is a unit mod *Q*, because gcd(A, U) = gcd(t/9, U) = 1.

**Criterion (11).**

- The excess identity Σ C_u² = m²/2^l + Σ(C_u − m/2^l)² is exact (the replay checks it).
- The Cauchy–Schwarz bound 2^{l/2}(Σ(C_u − m/2^l)²)^{1/2} and the endpoint replacement cost 2π|h|m·2^{−l} give "cancellation ⟺ (11)".
- The packets for t = 3^k cover digit positions [3t, 9t), then [9t, 27t), so they tile the digits with no gap ("geometric packet partition").
- The note labels the actual-class estimate **Open**.

### L3: cubic rational exclusion

Reproduced exactly (§2). The tail bound and the strictness argument are correct. The evidence label **Finite certificate** is appropriate.

## 5. Findings

### Critical

None.

### Moderate

**M-1 (J2, last paragraph: the diagonal family Y_{r,k}).** The sentence "The r k_r stretches of Y_{r,k_r} then have iterated symbolic limit the uniform Bernoulli measure in base *b*, of entropy log *b*" is not correct literally.

- For fixed *r*, the iterated limit as *k* → ∞ is a uniform mixture of periodic bundle sequences (digits 0, …, B−2 in base B = b^r). That is a zero-entropy measure, not Bernoulli. The note says this itself in its last sentence.
- What is true is narrower. After the choice of *k_r*, the prefix word frequencies of Y_{r,k_r} for all base-*b* words of length ≤ *r* are within 1/*r* of the uniform Bernoulli frequencies *b*^{−L}. Hence the family of prefix measures converges weak-* to Bernoulli as *r* → ∞.
- Entropy is only upper semicontinuous, so the weak-* limit has entropy log *b*, but no single Y_{r,k_r} is shown to have positive intrinsic entropy.
- The section title "a positive-entropy large-stretch family" invites the stronger reading. AGENTS.md requires the scope of each result to be identified.

*Repair (wording).* Replace the last sentence of the paragraph by: "For each *r* choose *k_r* ≥ *r* so that the prefix frequencies of every base-*b* word of length ≤ *r* differ from *b*^{−L} by at most 1/*r*. Then the prefix word-frequency measures of Y_{r,k_r} converge weak-* to the uniform Bernoulli measure as *r* → ∞. No entropy rate is asserted for any single Y_{r,k_r}, and the weak-* limit has entropy log *b* only by upper semicontinuity." Retitle the paragraph accordingly (for example, "Bernoulli limits of a diagonal family").

### Minor

**m-1 (E2, display after "Fermat gives the three residues").** The math block reads `(1/2,,2/3,,1/3)`. The double commas render literally. Write `(1/2, 2/3, 1/3)`.

**m-2 (E4, clock-law sketch).** The statement of the du dz dw Unif{0..5} law is correct. The justification "freeze the continuous drift in *u* on small subintervals and sum each nonzero torus character by a geometric sum" is a sketch. A fuller proof should state two things: the uniformity of the o(1) in the real stopping roots (n − log₂ n)/log₂ a + const + o(1) over compact *u*-intervals, and the exact character, e(hz + jw + lq/6), whose multiplier hα + jβ + l/6 is non-integral unless h = j = l = 0. I verified the independence algebra: 4aλ² + (4a+2b+2c)λ + 2b = 0 forces a = b = c = 0.

**m-3 (H3, notation).** The note defines y_n = {2^n α} with α ∈ {√2, √3, φ} and says "ground visits of y_n", while v_n is the nearest odd integer to 2^n√c. The orbit that the ground intervals and the replay's `in_ground(c, n, …)` refer to is {2^n√c} = {2^{n+1}α} (for φ, {2^n√5} = {2^{n+1}φ}). That is a one-step shift of the orbit of α. Define y_n = {2^n√c} to match GF-184 and the replay. The boundary-term argument (sin π y_N bounded at a ground visit) is correct only in that convention.

**m-4 (H1, theorem statement).** "A reduced convergent denominator *q* in the indicated class satisfies q/(mb^n) ≤ p^{−nv_p(b)+O(1)}" should read "if *q* is the reduced denominator of a/(mb^n)". This is implicit in the proof but absent in the statement.

**m-5 (H1, completeness; not an error).** My independent classification shows results that the note does not record. These are optional additions. They do not affect correctness of what is claimed.

- *e* has more unit primes than listed: 43, 47, 53, 59, 61, 67, 73, 83, 89.
- 1/*e* has unit primes 47, 53, 59, 61, 67, 73, 79, 89, 97.
- For 1/*e*, **3** has a root mod 3 and none mod 9, so v₃ ≤ 1 on all large-quotient denominators. Radices divisible by 3 are therefore covered for 1/*e*, which GF-183 does not claim (its 1/*e* list is {2, 5, 7, 11, 13}). This is analogous to 79 for *e*.
- My full table for 1/*e* (odd primes < 100): unit {5, 7, 11, 13, 17, 23, 29, 31, 37, 47, 53, 59, 61, 67, 73, 79, 89, 97}; nonlifting {3}; lifting {19, 41, 43, 71, 83}. Primes in the "lifting" class have a root mod *p*² and are not covered by this argument.

**m-6 (E-section statement of D⁺ equivalence).** The sentence giving the D⁺ < 1 equivalence is one clause long. I verified it (monotonicity of C₀₁(N) gives both the limsup and liminf dyadic reductions), but a one-line proof would help.

**m-7 (L3, definition).** The note defines *c_m* and *Y* = C₁(3)³ = Σ *c_m* 4^{−m} but never defines C₁(3). The weights 3^{−v₃(xyz)} are what the replay uses and what I used. Add "C₁(3) = Σ_{n≥1} 3^{−v₃(n)} 4^{−n³}" (consistent with the weight law) or cite GF-63 for the definition.

**m-8 (J3 Proposition 5, density).** The truncated-sign paragraph compresses a long CRT and band-sieve calculation into one block. It is labelled **Paper proof**, but it is the least checkable passage of the pair. I found it consistent, but I did not re-derive it. I recommend it be flagged as the passage most in need of human review, or split into lemmas (cap, anchor parity, Bonferroni, truncation limit) with the four limits displayed in order.

## 6. What was not reproduced

- The Phase 36 Proposition 4.1 input to Theorem 1 (Fourier comparison, lattice Gaussian sums in progressions) and the GF-176 input-3 moment budgets.
- Proposition 5's CRT and band-sieve error control.
- The GF-182 packet/mark lemma, beyond the verification that the fourth path's total threshold is < 1/2 when *w* < 1/2.
- The uniform-in-*u* torus equidistribution (E4).
- GF-179's long-block chaining (as flagged in the Stage 0 audit), on which L1 relies.
- GF-63 and GF-74, behind the cubic denominator claims beyond the certificate itself.

None of these is contradicted by anything I found.

## 7. Evidence-label check

- Paper-proof results (E, H, J, L infinite arguments) are labelled **Paper proof**. The exact replays are labelled **Finite certificate**. Open items (the actual ln 2 seed, the exact large-gap mass, (7), (11), the irrationality of C₁(3)³) are labelled **Open**. PNT, Dirichlet, Gelfond–Schneider and Ridout appear as **External input** where used.
- No conditional or finite-computation result is presented as a theorem. No benchmark status is changed. Finite digit data are treated as finite measurements.
- The 4,096-shift Taylor mean is correctly described as "does not establish the dyadic mean".
- The note correctly states that cross-model review is not independent human peer review.

## 8. Recommendation

Apply M-1 (rewording only) and the Minor repairs as convenient. The notes may then be cited as written for the claims they label **Paper proof** and **Finite certificate**. The "not reproduced" items in §6 are the places where a human referee's time is best spent. Cross-provider AI review of this kind does not replace that.
