# Phase 37 Wave I — Euler–Mascheroni's constant γ (new frontier) and Cahen's constant (BC-44)

Baseline `2a17ac2`. Tracks F1–F6 (γ) and G1–G2 (Cahen / Sylvester). Evidence labels follow `docs/research-objectives.md`. Cross-model review is not independent human peer review. Finite digit statistics and finite scans are finite measurements only.

**Headline.** Irrationality of γ is not decided here, and no new digit theorem for γ or for Cahen's constant is claimed. What the run establishes is a calibrated picture of *where the known criteria sit* and *why the four proposed tools do not escape*:

| ID | Statement | Label |
| --- | --- | --- |
| F1.2 | Sondow's and Sondow–Zudilin's escape conditions are equivalent to the **one-sided** exclusion *u*ₙγ mod 1 ∉ [δₙ − θₙ, δₙ] (implied by, and implying up to one-sidedness, the two-sided restricted-denominator bound ‖*M*γ‖ ≥ θ); decay exponents τ ∈ [0.2046, 0.2047] / [0.5137, 0.5138] / [0.7261, 0.7262]. | Paper proof + Finite certificate |
| F1.4 | Prime-local logarithmic forms, bracketing, synchronized phases and shrinking targets each reduce to the same statement or to a Lebesgue-null avoidance property; Baker-type bounds fall short by orders of magnitude. | Paper proof / External input |
| F2.2, F3.2 | *v*₂(*R*ₘ) = *v*₂(*m*+2) − *m* − 1 for *R*ₘ = (*m*+1)*H*₂ᵐ − *m**H*₂ᵐ⁺¹ (all *m* ≥ 1), via the 2-adic stabilization of 2ᵐ*H*₂ᵐ. | Paper proof + Finite certificate |
| F3.3, F3.4 | Prime shells of den(*R*ₘ) and the top-shell obstruction: no rational combination of dyadic harmonic numbers of bounded height cancels the primes of its last dyadic shell; ln den ≥ (½ − *o*(1))2ᴹ. | Paper proof + Finite certificate |
| G.1–G.5 | Resonance-refined restricted-denominator bound for Cahen's constant, exact near-resonance equation *X* = *q**D*ₖ ± *j**D*ₖ₋₁ (consecutive partial sums are Farey neighbours), reduction to a two-logarithm problem, and the doubling barrier. | Paper proof + Finite certificate |

Replay: `python3 -B scripts/phase37_gamma_cahen_sonnet.py` (exit 0; about 12 s locally, 9 s on Hail; zero floats; stdlib only). [Replay](../../scripts/phase37_gamma_cahen_sonnet.py)

## 0. Sources and retrieval status

- **Sondow**, *Criteria for irrationality of Euler's constant*, arXiv:math/0209070 (v2), Proc. AMS 131 (2003). Read in full from the arXiv source (all theorems and the appendix). Definitions below are Sondow's; they were re-derived and replayed exactly (B1–B3). **External input.**
- **Sondow–Zudilin**, *Euler's constant, q-logarithms, and formulas of Ramanujan and Gosper*, arXiv:math/0304021. Sections 1–8 read (base-2 and base-3 criteria, Lemmas 1–9, Theorems 1–7); §9–§10 (base-q asymptotic formulas, concluding remarks) not read. **External input.**
- **Kalisch–Monderer–Leibtag–Weinbaum–Shalyt–Kaminer**, *An infinite family of Apéry-like recurrences for Euler's constant*, arXiv:2610.13919 (9 Oct 2026). The abstract page was retrieved (γ expressed through a Meijer G-function and its first derivatives; infinitely many Apéry-like approximations from a Conservative Matrix Field). **The PDF text was not readable** (binary stream only). No recurrence, numerator/denominator data, error rate or sign behaviour of that paper is reproduced or assumed below.
- Rivoal (at least one of γ and the Gompertz constant is irrational), Aptekarev (forms in *N*γ + ℤ that do not tend to zero), Brent–McMillan and Papanikolaou (continued-fraction denominator bounds 10¹⁵⁰⁰⁰ and 10²⁴⁴⁶⁶³): taken from search-result summaries only, not independently read. **External input**, used only for comparison in F4.
- Priority search for the dyadic combination *R*ₘ (F3): two web searches found no source stating it, its 2-adic valuation or the top-shell obstruction. Absence of evidence is not proof of novelty; the elementary pieces (Euler–Maclaurin for *H*ₙ, Richardson extrapolation, 2-adic valuations of *H*ₙ) are classical.

## F1. Sondow's and Sondow–Zudilin's criteria

**Notation.** *d*ₙ = lcm(1,…,*n*), *H*ₙ harmonic numbers, ‖·‖ distance to ℤ, {·} fractional part.

**Theorem F1.0 (Sondow, reconstructed).** Let

~~~math
I_n=\int_0^1\!\!\int_0^1\frac{(x(1-x)y(1-y))^n}{(1-xy)(-\ln xy)}\,dx\,dy,\qquad
c_k=2\sum_{i<k}\binom ni^2(H_{n-i}-H_i),
~~~

~~~math
L_n=\sum_{k=1}^{n}c_k\ln(n+k),\quad A_n=\sum_{i=0}^{n}\binom ni^2H_{n+i},\quad S_n=\exp(d_{2n}L_n).
~~~

Then *I*ₙ = C(2*n*,*n*)γ + *L*ₙ − *A*ₙ, *d*₂ₙ*c*ₖ ∈ ℤ, *d*₂ₙ*A*ₙ ∈ ℤ, *S*ₙ is an integer, and 0 < *d*₂ₙ*I*ₙ < 2⁻ⁿ. Hence γ is rational ⟺ {ln *S*ₙ} = *d*₂ₙ*I*ₙ for all large *n* ⟺ for some *n* with the denominator dividing *d*₂ₙC(2*n*,*n*).

*Replay (B1–B3, Finite certificate).* The identity was checked for *n* = 1,…,8 against the independent partial-fraction evaluation of *I*ₙ = Σ_{ν>n} ∫_ν^∞ (*n*!/(*x*⋯(*x*+*n*)))² d*x*; integrality and 0 < *d*₂ₙ*I*ₙ < 2⁻ⁿ for all *n* ≤ 200; *n* = 1,…,6 reproduce Sondow's Table 1 to four decimals ({ln *S*ₙ} = 0.7725, 0.4566, 0.3446, 0.7212, 0.9645, 0.5546); the factorizations *S*₃ = (24¹¹5³⁸)²⁰, *S*₄ = (40²⁵42¹⁸⁵)¹⁴⁰, *S*₅ = (60¹³⁷63¹⁷⁶²8³⁷⁶²)⁸⁴ are recovered exactly; *S*ₙ is a perfect 2(*d*₂ₙ/*d*ₙ)-th power for every *n* ≤ 200 (Sondow's remark); every prime ≤ 2*n* has a nonzero exponent in *S*ₙ for *n* ≤ 200. {ln *S*ₙ} > 2⁻ⁿ for every *n* ≤ 200 (min of 2ⁿ{ln *S*ₙ} over 6 ≤ *n* ≤ 200 is 25.9, at *n* = 7). This is a finite measurement; Sebah's range is larger.

**Theorem F1.0′ (Sondow–Zudilin, base 2, reconstructed).** For 2ⁿ⁻¹ ≤ *m* ≤ 2ⁿ⁺¹ let

~~~math
L_{n,m}=2^m n\ln2+\sum_{j=2}^{m}\binom mj\sum_{k=1}^{j-1}\frac{(-1)^{k-1}}k\ln_2\!\Big(1+\frac k{2^n}\Big),\qquad
A_{n,m}=2^m\sum_{\ell=1}^n\sum_{i=1}^{2^\ell-1}\frac{(-1)^{i-1}}i+\frac{2^m-1}{2^n},
~~~

where ln₂(1+*z*) = Σ_{ℓ≥1} *z*/(2^ℓ+*z*) is the 2-logarithm. With *I*_{*n*,*m*} = Σ_{ℓ>*n*} ∫₀¹ (1−*x*)ᵐ *x*^{2^ℓ−1}/(1+*x*) d*x* one has *I*_{*n*,*m*} = 2ᵐγ + *L*_{*n*,*m*} − *A*_{*n*,*m*}, *d*_{2ⁿ}*A*_{*n*,*m*} ∈ ℤ, and 0 < *d*_{2ⁿ}*I*_{*n*,*m*} < θ_{*n*,*m*} := 8^{2ⁿ⁻¹}·6·ρ(*r*)ᵐ with *r* = 2ⁿ⁺¹/*m* and ρ(*r*) = *r*^r/(*r*+1)^{r+1}. So γ ∈ ℚ forces {*d*_{2ⁿ}*L*_{*n*,*m*}} = *d*_{2ⁿ}*I*_{*n*,*m*} for all large *n*; the tests are *m* = 2ⁿ (θ = 6(128/729)^{2ⁿ⁻¹}) and *m* = 2ⁿ⁺¹ (θ = 6·2^{−5·2ⁿ⁻¹}).

*Replay (C1–C2b, Finite certificate).* One sign in my first reading of the 2-logarithm term was wrong; the identity above is the one verified against the series definition for all 24 pairs (*n*, *m*) with *n* ≤ 3. The tests {*d*_{2ⁿ}*L*_{*n*,2ⁿ}} > 6(128/729)^{2ⁿ⁻¹} hold for *n* = 3,…,9 (they fail for *n* = 1, 2, outside "*n* large"); {*d*_{2ⁿ}*L*_{*n*,2ⁿ⁺¹}} > 6·2^{−5·2ⁿ⁻¹} holds for *n* = 3,…,8. SZ's published example at *n* = 12 was not reproduced (*n* = 11, 12 exceed the replay budget).

### F1.1 Phase transfer and the Diophantine form

**Lemma F1.1.** Let 0 < δ < θ ≤ ½ and *z* real. (i) ‖*z*‖ ≥ θ ⟹ {δ − *z*} > θ. (ii) {δ − *z*} ≤ θ ⟹ ‖*z*‖ < θ.

*Paper proof.* Write *z* ≡ *t* with |*t*| ≤ ½. If *t* ≤ −θ then δ − *t* ∈ (θ, 1), so {δ − *z*} = δ − *t* > θ. If *t* ≥ θ then δ − *t* < 0 and {δ − *z*} = 1 + δ − *t* ≥ ½ + δ > θ. For (ii), {δ − *z*} = *w* ∈ [0, θ] gives *z* ≡ δ − *w* ∈ (−θ, θ). ∎ (exact replay: 16128 cases, B6.)

**Theorem F1.2 (Diophantine form of the criteria).** Put *u*ₙ = *d*₂ₙC(2*n*,*n*), *a*ₙ = *d*₂ₙ*A*ₙ ∈ ℤ, δₙ = *d*₂ₙ*I*ₙ ∈ (0, 2⁻ⁿ). Then ln *S*ₙ = δₙ + *a*ₙ − *u*ₙγ, and therefore

~~~math
\|u_n\gamma\|\ge 2^{-n}\ \Longrightarrow\ \{\ln S_n\}>2^{-n},\qquad
\{\ln S_n\}\le 2^{-n}\ \Longrightarrow\ \|u_n\gamma\|<2^{-n}.
~~~

The same holds for the SZ tests with *M*_{*n*,*m*} = *d*_{2ⁿ}2ᵐ and θ_{*n*,*m*}. Precisely (per [R3 review](reviews/r3-transducer-gamma-cahen-lit-gemini.md)), because ln *S*ₙ = δₙ + *a*ₙ − *u*ₙγ with 0 < δₙ < 2⁻ⁿ, Sondow's escape condition "{ln *S*ₙ} > 2⁻ⁿ" is **equivalent** to the **one-sided** exclusion *u*ₙγ mod 1 ∉ [δₙ − 2⁻ⁿ, δₙ] (which is implied by the two-sided restricted-denominator bound ‖*u*ₙγ‖ ≥ 2⁻ⁿ, i.e., |γ − *a*/*u*ₙ| ≥ 2⁻ⁿ/*u*ₙ for all *a* ∈ ℤ, and whose failure forces ‖*u*ₙγ‖ < 2⁻ⁿ):

~~~math
\|u_n\gamma\|\ge 2^{-n}\ \Longrightarrow\ u_n\gamma\bmod 1\notin [\delta_n-2^{-n},\delta_n]\ \Longleftrightarrow\ \{\ln S_n\}>2^{-n},
~~~

and the SZ conditions have the exact same one-sided equivalence with denominator *M*_{*n*,*m*} = *d*_{2ⁿ}·2ᵐ and threshold θ_{*n*,*m*}.

*Paper proof.* Theorem F1.0 and Lemma F1.1 with *z* = *u*ₙγ, θ = 2⁻ⁿ (resp. θ_{*n*,*m*}). ∎

**Corollary F1.3 (exponents).** Write the threshold as θ = (height)^{−τ}. Using *d*_N = e^{N(1+*o*(1))} (PNT) and C(2*n*,*n*) = 4ⁿ·*n*^{O(1)}:

- Sondow: height (4e²)ⁿ, threshold 2⁻ⁿ, τ = ln 2/(2 ln 2 + 2) ∈ [0.2046, 0.2047].
- SZ, *m* = 2ⁿ (*r* = 2): τ = (3 ln 3 − (7/2) ln 2)/(1 + ln 2) ∈ [0.5137, 0.5138].
- SZ, *m* = 2ⁿ⁺¹ (*r* = 1): τ = (5/2) ln 2/(1 + 2 ln 2) ∈ [0.7261, 0.7262]. This is the strongest published test.

(enclosures computed in C2b; **Finite certificate** for the numerical values, **Paper proof** for the formulas.)

*Reading.* Each criterion asks that γ have **no** rational approximation of exponent 1 + τ ∈ {1.20, 1.51, 1.73} with denominator exactly *M*ₙ, for infinitely many *n*. In repository language this is a restricted-denominator statement of the type used for Cahen's constant (GF-183), but in the opposite trade-off regime: **one** denominator per scale and a sub-Dirichlet exponent (< 2), instead of **all** denominators *m**b*ⁿ with exponent 2. For the SZ test the denominator is *d*_{2ⁿ}·2^{2ⁿ⁺¹}, a number of the form *m*·2^{*N*} with *N* = 2ⁿ⁺¹ and 1 ≤ *m* = *d*_{2ⁿ} ≤ 2^{*N*}, so it lies inside the Phase 36 family (here *m* = *d*_{2ⁿ} ≈ 2^{0.72 *N*}); an exponent-2 bound for that family would give only ‖*M*γ‖ ≫ 1/*M*, far below the threshold *M*^{−0.726}.

**Binary-window form (F2-flavoured).** Write *M*_{*n*,*m*} = 2^{*m*+*n*}·*o*ₙ with *o*ₙ the odd part of *d*_{2ⁿ} (*v*₂(*d*_{2ⁿ}) = *n*). Then ‖*M*γ‖ < θ means that the binary expansion of the integer multiple *o*ₙγ has a constant window (0^w or 1^w, *w* = ⌊log₂(1/θ)⌋) at positions *N*+1,…,*N*+*w*, *N* = *m* + *n*. So non-constancy of that window is **sufficient** for the SZ inequality, and failure of the inequality forces constancy. For *m* = 2ⁿ: *n* = 3: *N* = 11, *w* = 7, bits(*o*ₙ) = 7; *n* = 6: *N* = 70, *w* = 77, bits(*o*ₙ) = 84; *n* = 9: *N* = 521, *w* = 639, bits(*o*ₙ) = 734 (**Finite certificate**). Since {2ᴺ*o*γ} = {*o*·{2ᴺγ}} depends only on the digits of γ in the dyadic block of length about bits(*o*) + *w* after position *N*, the test is a statement about digits of γ itself in a block of ratio about 3.7 around 2ⁿ.

### F1.4 The four proposed tools

**Prime-local logarithmic forms.** ln *S*ₙ = Σ_{p ≤ 2n} *E*_p(*n*) ln *p* with integer *E*_p = Σ_m *d*₂ₙ*c*_{m−n} *v*_p(*m*), all divisible by 2(*d*₂ₙ/*d*ₙ) (Sondow's remark; replayed for *n* ≤ 200). The escape condition is that Σ*E*_p ln *p* is not within 2⁻ⁿ above an integer. The integers *E*_p and the constant term have height at most *u*ₙ·*O*(*n* log *n*) (since *c*ₖ ≤ 2C(2*n*,*n*)*H*₂ₙ), i.e. (4e²)^{n(1+o(1))}. The form has π(2*n*) logarithms, an inhomogeneous integer constant, and value δₙ = (e²/16)^{n(1+o(1))}; the ratio ln(1/δₙ)/ln(height) is 0.312, 0.347, 0.297, 0.219, 0.240 at *n* = 10, 20, 50, 100, 200 with limit (4 ln 2 − 2)/(2 ln 2 + 2) = 0.2281 (B4; the limit uses Sondow's Laplace asymptotics (12), **External input**). **Barrier (External input, qualitative; constants not re-derived):** a Baker-type lower bound |Λ| > height^{−*C*(*k*)} for *k* logarithms has, to my knowledge, *C* of order at least 10 even for two logarithms and several orders larger (growing exponentially in *k*) for general *k* in the published explicit versions (Laurent, Baker–Wüstholz, Matveev); the escape threshold needs *C* < 0.21, with *k* = π(2*n*) unbounded. Baker's method is off by at least two orders of magnitude at the exponent level, and a Nesterenko-type independence criterion in a fixed basis is unavailable.

**Opposite-sign approximants.** Every explicit family below is one-signed: δₙ > 0 for all *n* (Sondow, SZ); the Brent–McMillan error is positive (D5 for *n* = 1,…,32; positivity of *K*₀(2*n*)/*I*₀(2*n*) is external); all Romberg members in the table of F3 are above γ. The rational brackets *R*ₘ − (*m*+2)/2^{*m*+2} < γ < *R*ₘ (F3.1) are genuinely two-sided but have accuracy/height ratio → 0. No opposite-sign pair with controlled height is available.

**Synchronized phase restrictions.** For γ = *p*/*q* the pair ({ln *S*ₙ}, {ln *S*ₙ₊₁}) equals (δₙ, δₙ₊₁) with δₙ/δₙ₊₁ = (*d*₂ₙ/*d*₂ₙ₊₂)·*I*ₙ/*I*ₙ₊₁, where *I*ₙ > 16*I*ₙ₊₁ (verified *n* ≤ 59; *I*₅₉/*I*₆₀ = 16.270…). Sondow's Corollary 8 uses only the fixed-measure necessary region {*x* > 16*y*} when *d*₂ₙ = *d*₂ₙ₊₂. Finite data (*n* < 200, 107 such *n*): the escape hypothesis {ln *S*ₙ} ≤ 16{ln *S*ₙ₊₁} holds for 103 and fails for *n* = 17, 43, 57, 92. The expected failure rate for independent uniform phases is 1/32; observed 4/107. **Finite measurement** about the hypothesis, not about γ: there is no relation between ln *S*ₙ and ln *S*ₙ₊₁ modulo 1 (their ratio is about 29.6, not an integer), so no theorem controls the joint distribution. No synchronized statement is available beyond the marginal ones.

**Shrinking targets.** Leb{*x* : ‖*u*ₙ*x*‖ < 2⁻ⁿ} = 2^{1−n}, summable. By Borel–Cantelli, **almost every** real number escapes for all large *n*; the exceptional set *F* is Lebesgue-null and contains ℚ (*q* | *u*ₙ for 2*n* ≥ *q*). The expected number of level-(*N*+1) centres *j*/*u*_{N+1} inside a level-*N* component of radius 2^{−N}/*u*_N is about 2^{1−N}·*u*_{N+1}/*u*_N ≈ 59·2^{−N}, again summable, so a heuristic count predicts *F* = ℚ. **Barrier (Paper proof of the reduction):** a proof that γ ∉ *F* from the arithmetic of *u*ₙ alone would be a theorem about all irrational reals, independent of γ; nothing in the repository proves it, and the constraints at consecutive levels (|*j*ₙ₊₁*u*ₙ − *j*ₙ*u*ₙ₊₁| ≤ 30*u*ₙ2⁻ⁿ with *g*ₙ = gcd(*u*ₙ,*u*ₙ₊₁) ≥ *d*₂ₙ) leave room for non-rational chains. Measure-theoretic tools (Borel–Cantelli, quantitative mixing) give almost-everywhere conclusions only; for the fixed point γ they need γ-specific input.

**Where this leaves F1.** Escape from [0, 2⁻ⁿ] is the full Diophantine content of irrationality at the chosen scale. It does not follow from any irrationality measure (all known measures give ‖*u*γ‖ ≫ *u*^{−(μ−1)−ε} with μ ≥ 2, i.e. below the required *u*^{−τ} with τ < 1), from bounded partial quotients, or from digit statements on γ itself. **Open.**

## F2. Dyadic harmonic convergence

Let *X*ₘ = 2ᵐ*H*₂ᵐ and Θₘ = *X*ₘ − ½ − *m*2ᵐ ln 2.

**Theorem F2.1 (Euler–Maclaurin coupling).** For every *m* ≥ 1, 0 < 2ᵐγ − Θₘ < 2⁻ᵐ/12.

*Paper proof.* The standard bounds ln *N* + γ + 1/(2*N*) − 1/(12*N*²) < *H*_N < ln *N* + γ + 1/(2*N*) − 1/(12*N*²) + 1/(120*N*⁴) (**External input**) at *N* = 2ᵐ. ∎ **Finite certificate** for *m* ≤ 14 (D1).

**Theorem F2.2 (2-adic stabilization).** For *m* ≥ 1: (i) *v*₂(*H*₂ᵐ) = −*m*, so *X*ₘ ∈ ℤ₍₂₎^×. (ii) *X*ₘ₊₁ − *X*ₘ = 2ᵐ⁺¹ Σ_{*j* odd < 2^{m+1}} 1/*j* has 2-adic valuation ≥ 2*m* + 2. Hence *X*ₘ converges 2-adically to *X*_∞ ∈ ℤ₂^× with *X*ₘ ≡ *X*_∞ (mod 2^{2m+2}).

*Paper proof.* (i) The term *j* = 2ᵐ is the unique one of minimal valuation. (ii) Splitting *H*₂ᵐ⁺¹ by parity of *j*, the even terms give exactly *X*ₘ. Pairing odd *j* with 2^{m+1} − *j* gives 1/*j* + 1/(2^{m+1}−*j*) = 2^{m+1}/(*j*(2^{m+1}−*j*)) with an odd denominator, so Σ_{odd}1/*j* ∈ 2^{m+1}ℤ₍₂₎. ∎ **Finite certificate:** exact for *m* ≤ 14; *X*_∞ ≡ 0x367f0033 (mod 2³⁰) (D1b).

**Proposition F2.3 (what γ = *p*/*q* forces on the coupled arithmetic).** Write *q* = 2^a*q*′ with *q*′ odd. For *m* ≥ *a*, *q*′2ᵐγ ∈ ℤ, hence

~~~math
q'\,m2^m\ln 2\ \equiv\ q'\big(X_m-\tfrac12\big)+q'\varepsilon_m\pmod 1,\qquad 0<\varepsilon_m<2^{-m}/12.
~~~

The rational on the right has denominator divisible by every prime *p* ∈ (2ᵐ⁻¹, 2ᵐ] with *p* ∤ *q*′ (F3.4), i.e. height ≥ e^{(1+o(1))2^{m−1}}/*q*′, while the condition fixes only about *m* bits of {*m*2ᵐ ln 2}. It is one scalar shrinking-target condition of measure about *q*′2⁻ᵐ/6 on the quasi-orbit *m*2ᵐ ln 2 (summable), with explicit moving centres *X*ₘ − ½ mod 1/*q*′. It is the same class of statement as F1.2, with moving instead of fixed centres. **Paper proof**; no additional arithmetic constraint follows.

**Brent–McMillan at *n* = 2ᵐ (calibrated frontier).** Since ln *n* = *m* ln 2, the Brent–McMillan rational *A*/*B* satisfies *A*/*B* = γ + *m* ln 2 + (positive error ≈ π e^{−4n}): the doubly-exponentially accurate version of F2.1. Exact data (D5, *K* = ⌊3.6*n*⌋ + 12): *n* = 1, 2, 4, 8, 16, 32 give accuracy 4, 9, 21, 44, 90, 183 bits (4*n*/ln 2 = 5.8, 11.5, 23.0, 46.1, 92.3, 184.6) at heights 100, 107, 168, 304, 652, 1445 bits: ratio 0.040, 0.084, 0.125, 0.144, 0.138, 0.126. It peaks near *n* = 8 and decays (the common denominator is about (*K*!)², so the ratio is O(1/log *n*)). **Finite certificate**; asymptotics heuristic.

**Open.** A non-vacuous constraint would need a γ-free arithmetic input about the binary orbit of ln 2 or the 2-adic limit *X*_∞ (nature of *X*_∞ unknown).

## F3. Rational harmonic extrapolation

*R*ₘ := (*m*+1)*H*₂ᵐ − *m**H*₂ᵐ⁺¹ = *H*₂ᵐ − *m*(*H*₂ᵐ⁺¹ − *H*₂ᵐ). The coefficient of ln 2 cancels because (*m*+1)*m* − *m*(*m*+1) = 0. The expansion stated in the task is confirmed, with the next terms:

**Theorem F3.1 (expansion).**

~~~math
R_m=\gamma+\frac{m+2}{2^{m+2}}-\frac{3m+4}{48\cdot4^m}+\frac{15m+16}{1920\cdot16^m}+\varepsilon_m,\qquad |\varepsilon_m|<\frac{m+1}{200\cdot64^m}.
~~~

*Paper proof.* Euler–Maclaurin at *N* = 2ᵐ and 2ᵐ⁺¹ through the *B*₄ term; the remainder is bounded by the first omitted term (*B*₆/(6*N*⁶) = 1/(252*N*⁶)). ∎ **Finite certificate** *m* ≤ 14 (D1). *R*ₘ > γ > *R*ₘ − (*m*+2)/2^{m+2} for all *m* ≤ 14.

**Theorem F3.2 (exact 2-adic valuation).** *v*₂(*R*ₘ) = *v*₂(*m*+2) − *m* − 1 for every *m* ≥ 1.

*Paper proof.* With Δₘ = *X*ₘ₊₁ − *X*ₘ,

~~~math
2^{m+1}R_m=2(m+1)X_m-mX_{m+1}=(m+2)X_m-m\Delta_m .
~~~

*X*ₘ is a 2-adic unit and *v*₂(*m*Δₘ) ≥ 2*m* + 2 > log₂(*m*+2) ≥ *v*₂(*m*+2). Hence *v*₂(2^{m+1}*R*ₘ) = *v*₂(*m*+2). ∎ **Finite certificate** *m* ≤ 14, including *m* ≡ 2 (mod 4), where the naive leading term (2−*m*)/2^{m+1} has the wrong valuation (*m* = 6: −4 ≠ −5). 2-adic dual: 2^{m+1}*R*ₘ ≡ (*m*+2)*X*_∞ (mod 2^{2m+2}), i.e. both the real and the 2-adic expansions have the shape (*m*+2)ξ/2^{m+1} (ξ = 1/2 in ℝ, ξ = *X*_∞ in ℚ₂), and the constant term γ exists only on the real side.

**Theorem F3.3 (prime shells).** For *m* ≥ 6 every odd prime *p* ∈ (2ᵐ⁻¹, 2ᵐ⁺¹] divides den(*R*ₘ) exactly once. Consequently ln den(*R*ₘ) ≥ θ(2^{m+1}) − θ(2^{m−1}) = (3/2 + *o*(1))2ᵐ, and trivially ≤ ln lcm(1,…,2^{m+1}) = (2 + *o*(1))2ᵐ.

*Paper proof.* For *p* > 2ᵐ⁻¹ only multiples *kp* with *k* ≤ 3 occur and *p*² > 2^{m+1}. For *p* ∈ (2ᵐ, 2^{m+1}] the pole is −*m*/*p* and *p* ∤ *m*. For *p* ∈ (2ᵐ⁻¹, 2ᵐ] the polar coefficient is ((*m*+1) − *m**h*_b)/*p* with *h*₂ = 3/2, *h*₃ = 11/6, i.e. (2−*m*)/(2*p*) or (6−5*m*)/(6*p*); its numerator is nonzero and of absolute value < *p* when *m* ≥ 6. ∎ **Finite certificate:** exact for *m* = 6,…,14 (polar-coefficient formula checked on every prime of the shell; exceptions for *m* ≤ 5 are exactly (*m*, *p*) = (2, 3) and (5, 19), where 5*m* − 6 = 19 = *p*). Observed: bits(den *R*ₘ) = 741, 5916, 47219 against bits(lcm(1..2ᵐ⁺¹)) = 743, 5925, 47230 at *m* = 8, 11, 14.

**Theorem F3.4 (top-shell obstruction; cancellation question).** Let *w*₀,…,*w*_M ∈ ℚ, *w*_M ≠ 0, Φ = Σ_{j≤M} *w*_j*H*₂ʲ, and define the total weight height *H*_{\mathrm{prod}}(*w*) := |num(*w*_M)| · ∏_{j=0}^M den(*w*_j) (so ln *H*_{\mathrm{prod}}(*w*) ≤ (*M* + 2) ln *H*_{\max}(*w*) where *H*_{\max}(*w*) = max_j max(|num(*w*_j)|, den(*w*_j))). If a prime *p* ∈ (2^{M−1}, 2^M] divides no denominator of any *w*_j and does not divide the numerator of *w*_M, then *v*_p(Φ) = −1. Hence ln den(Φ) ≥ θ(2^M) − θ(2^{M−1}) − ln *H*_{\mathrm{prod}}(*w*) = (½ − *o*(1))2^M whenever ln *H*_{\mathrm{prod}}(*w*) = *o*(2^M) (in particular whenever (*M* + 2) ln *H*_{\max}(*w*) = *o*(2^M)).

*Paper proof.* 1/*p* occurs in *H*₂ᴹ once and in no earlier *H*₂ʲ (*p* > 2^{M−1} ≥ 2ʲ). ∎ **Finite certificate:** three arbitrary weight vectors with *M* = 10 (D3).

*Answer to the cancellation question.* Synchronized linear combinations with weights of subexponential height **cannot** cancel the primes of the last dyadic shell. Denominator growth is intrinsic: height ≥ e^{(1/2−o(1))2^M}, while the tabulated Romberg members below reach at most 41 bits of accuracy. It destroys any transfer of irrationality information: the quality ν = log(1/error)/log(height) is small and decays with *M* in every computed case (a proof that ν → 0 is given only for *R*ₘ, from F3.1 and F3.3).

**Richardson/Romberg tower (D4, exact weights).** Using *H*₂ᵐ,…,*H*₂ᵐ⁺ᴶ with exact rational weights chosen to give Σ*w* = 1, Σ*w*(*m*+*j*) = 0 and Σ*w*₂^{−jk} = 0 for the first *J* − 1 exponents *k* ∈ {1, 2, 4, 6,…} (the Euler–Maclaurin series has no odd powers beyond *N*⁻¹), *J* = 1 gives *R*ₘ. Accuracy/height in bits (*J*, *m*):

| *J* | *m* = 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 2/4 | 3/7 | 3/18 | 4/47 | 5/85 | 6/179 | 6/361 | 7/741 |
| 2 | 5/7 | 7/16 | 9/40 | 11/81 | 12/177 | 14/353 | 16/734 | |
| 3 | 11/15 | 15/46 | 19/75 | 23/176 | 26/356 | 30/732 | | |
| 4 | 18/49 | 24/88 | 30/179 | 35/352 | 41/740 | | | |

All errors are positive (Φ > γ). The largest ratio is 0.733 (*J* = 3, *m* = 1); for fixed *J* the ratio decays with *m*. **Finite certificate.** For fixed *J* the accuracy grows roughly linearly in *m* (slopes about 1, 2, 4, 6 for *J* = 1,…,4), while the height is 1.44·2^{*m*+*J*} bits up to 1% (e.g. 740 bits at (*J*, *m*) = (4, 5)).

**Priority (cross-referenced with `W1-M-Sonnet` and `SignedBorrowClosure.lean`).** `W1-M-Sonnet` Proposition R1 proves (and `NormalityChecker.SignedBorrowClosure.vacca_harmonic_identity` kernel-verifies) the exact identity *R*ₘ = *V*(2^{m+1} − 1) + (*m* + 2)/2^{m+1}, where *V* is the partial sum of Vacca's series. Consequently **no novelty is claimed for *R*ₘ itself**; the new verified results of Section F3 are the all-*m* 2-adic valuation law (F3.2, resolving the *m* ≡ 2 mod 4 case left open in `W1-M-Sonnet`), the prime-shell exactness theorem (F3.3), and the top-shell denominator obstruction (F3.4). Related classical items: Vacca's series, Euler–Maclaurin for *H*ₙ, Richardson extrapolation of harmonic numbers, and *v*₂(*H*ₙ) = −⌊log₂ *n*⌋.

## F4. Apéry-like families and classical series

Strict separation of computational speed from Diophantine grade. "Aux." is the number of auxiliary irrational basis elements besides 1 and γ; ν = bits(accuracy)/bits(height) (finite measurements except where noted).

| Family | Approximates / form | Aux. | Sign | Accuracy | Height | ν |
| --- | --- | --- | --- | --- | --- | --- |
| Vacca partial sums *V*_N, *N* = 2ʲ | γ | 0 | not recorded | 4…10 bits (*j* = 2…12) | 2…5915 bits | 0.002 at *j* = 12 |
| *R*ₘ / Romberg | γ | 0 | + | roughly linear in *m* | ≈ 1.44·2^{*m*+*J*} | → 0 (proved for *R*ₘ) |
| Brent–McMillan, *n* = 2ᵐ | γ + *m* ln 2 | 1 | + | 4*n*/ln 2 | ≈ 45*n* (*n* = 32) | ≤ 0.144, → 0 like 1/log *n* |
| Sondow *S*ₙ | 1, γ, ln *p* (*p* ≤ 2*n*) | π(2*n*) | + | (4 ln 2 − 2)*n*/ln 2 | (2 ln 2 + 2)*n*/ln 2 | 0.228 |
| SZ, *m* = 2ⁿ⁺¹ | 1, γ, ln 2, ln₂(1+*k*/2ⁿ), *k* < *m* | ≈ 2ⁿ⁺¹ | + | 2ⁿ(4 ln 2 − 1)/ln 2 | 2ⁿ(1 + 2 ln 2)/ln 2 | 0.743 (threshold exponent 0.726) |
| Aptekarev (external) | *N*γ + ℤ | 0 | — | does not tend to 0 | — | — |
| Rivoal (external) | γ, Gompertz δ | — | — | quantitative "at least one" | — | — |
| Kalisch et al. 2026 | Meijer-G / Conservative Matrix Field | ? | ? | **not retrieved** | **not retrieved** | — |

The SZ ν follows from Lemma 7 of SZ (ρ(1) = 1/4) and PNT: ln(1/δ) = 2ⁿ(4 ln 2 − 1), ln *M* = 2ⁿ(1 + 2 ln 2) (**External input** + **Paper proof**). **Prime cancellation:** F3.3–F3.4 (dyadic family) show none; the Sondow and SZ integer forms are integral by construction (*d*₂ₙ, resp. *d*_{2ⁿ}, clear all denominators). **Sign changes:** none in any explicit family above. **Rates:** only the logarithm-bearing forms have ν bounded away from 0 and none has a bounded auxiliary basis, so no Nesterenko-type criterion applies. No family gives a form in {1, γ} or a fixed finite basis with value below height⁻¹. Kalisch et al.: **not retrievable beyond the abstract**; nothing is concluded about their recurrences.

## F5. Divisor summatory function

*D*(*N*) = Σ_{n≤N} τ(*n*) = Σ_{k≤N} ⌊*N*/*k*⌋ is an integer, and the hyperbola identity *D*(*N*) = 2Σ_{k≤√N}⌊*N*/*k*⌋ − ⌊√*N*⌋² (exact for *N* < 400). With Δ(*N*) = *D*(*N*) − *N* ln *N* − (2γ−1)*N*:

- At squares, *D*(*s*²) = 2*s*²*H*ₛ − 2Σ_{k≤s}{*s*²/*k*} − *s*² (exact, E2). Euler–Maclaurin for *H*ₛ turns this into Δ(*s*²) = *s* − 1/6 + θ/(60*s*²) − 2Σ_{k≤s}{*s*²/*k*}. So the constant 2γ − 1 is exactly the **mean value ½ of {*x*}** in the fractional-part sum: it is the classical γ = 1 − ∫₁^∞ {*x*}*x*⁻² d*x* in disguise.
- Δ(*N*) = *O*(*N*^{131/416}) (Huxley, **External input**) and Ω(*N*^{1/4}) (Hardy). Finite measurement: Δ(2ʲ)/2^{j/4} = 1.58, 1.97, 1.73, 1.21, 2.23, 2.77, 2.23, 2.00, 1.85, 2.45, 3.55, 2.54 for *j* = 4, 6,…, 26 (all |Δ| < 2√*N* + 1 verified).

**Barrier.** {2γ*N*} = {−*N* ln *N* + *N* − Δ(*N*)} is a tautology; reading γ out of *D*(*N*) mod 1 requires Δ(*N*) to accuracy ≪ 1, but |Δ| ≫ *N*^{1/4} infinitely often. For *N* = 2ᵐ the harmonic route F2.1 has error 2^{−m}/12 against ≥ 2^{m/4} here, so the divisor route is strictly weaker as a source of fine information about γ. **Paper proof** (reduction) + **External input** (exponents).

## F6. Inventory of expansions and irrationality criteria for γ

| # | Item | Kind | Label | Status for γ |
| --- | --- | --- | --- | --- |
| 1 | γ = lim(*H*ₙ − ln *n*) = lim(*H*₂ᵐ − *m* ln 2); Euler–Maclaurin series | expansion | External input | classical |
| 2 | Σ(1/*n* − ln(1+1/*n*)); γ = 1 − ∫{*x*}*x*⁻²; Catalan integral γ = ∫₀¹ (1+*x*)⁻¹Σ_{ℓ≥1}*x*^{2^ℓ−1} d*x*; Vacca Σ(−1)ᵏ⌊log₂ *k*⌋/*k*; Gosper acceleration | expansions | External input (D6 partial sums exact) | classical, slow |
| 3 | Sondow: γ ∈ ℚ ⟺ {ln *S*ₙ} = *d*₂ₙ*I*ₙ for all large *n*; sufficient escape {ln *S*ₙ} > 2⁻ⁿ i.o.; Cor. 8 | rationality criterion | External input + Finite certificate | **Open** (holds to *n* = 200 here) |
| 4 | Sondow–Zudilin base 2 (Thm 2/3), base 3 (Thm 7) | rationality criteria | External input + Finite certificate (base 2) | **Open** |
| 5 | Sondow 2003 (arXiv:math/0307308): irrationality *bases* under linear-form-in-logarithms hypotheses | conditional | External input | not used |
| 6 | Rivoal: one of γ, Gompertz δ irrational; Aptekarev forms | partial | External input (summary only) | **Open** |
| 7 | Continued fraction: Brent–McMillan, Papanikolaou: denominator > 10¹⁵⁰⁰⁰, > 10²⁴⁴⁶⁶³ if rational | finite exclusion | External input (summary only) | finite |
| 8 | Diophantine reformulation F1.2, dyadic coupling F2.1–F2.3, valuation F3.2, shells F3.3–F3.4 | calibration | Paper proof + Finite certificate | this note |
| 9 | Digit-theoretic criteria (below) | structural | Paper proof | γ: **Open** |

**Digit criteria (Paper proof).** For a real ξ and a base *b* ≥ 2: ξ rational ⟺ expansion eventually periodic ⟺ factor complexity *p*(*n*) bounded (Morse–Hedlund). A rational has finite-state dimension 0 and is not disjunctive. Therefore each of the following implies ξ irrational: (a) normality in base *b* (every word length *L*); (b) disjunctivity; (c) positive lower finite-state dimension; (d) unbounded complexity *p*(*n*); (e) exclusion of every eventual period by a restricted-denominator bound (the GF-183 mechanism). **Simple normality does not, and neither does *L*-normality for any fixed *L***: 123456789/9999999999 = 0.(0123456789) has all ten digit frequencies equal to 1/10 but only 10 of the 100 two-digit words occur, and 1/5 = 0.(0011)₂ has all four binary 2-words with frequency 1/4 (a de Bruijn cycle of order 2); the general rational with period equal to a de Bruijn cycle of order *L* is *L*-normal (F6 replay). For γ none of (a)–(e), not even simple normality in any base, is known. **Open** (digits computed are finite measurements only).

## G. Cahen's constant (BC-44) and Sylvester arithmetic

Notation: *s*₀ = 2, *s*ₖ₊₁ = *s*ₖ² − *s*ₖ + 1; *D*₀ = 1, *D*ₖ = Π_{i<k, k−i odd} *s*ᵢ; *C*ₖ = Σ_{j≤k}(−1)ʲ/(*s*ⱼ−1) = *N*ₖ/*D*ₖ in lowest terms (Phase 22 / Phase 36); *C* = lim *C*ₖ.

**Lemma G.0 (structure).** For *k* ≥ 1:

1. *D*ₖ₋₁*D*ₖ = *s*ₖ − 1.
2. *D*ₖ = *D*ₖ₋₂ *s*ₖ₋₁ = *D*ₖ₋₂(*D*ₖ₋₁*D*ₖ₋₂ + 1) (*k* ≥ 2).
3. *N*ₖ*D*ₖ₋₁ − *N*ₖ₋₁*D*ₖ = (−1)ᵏ: consecutive partial sums are Farey neighbours.
4. *N*ₖ*D*ᵢ ≡ (−1)^{i+1} (mod *s*ᵢ) for all *i* < *k* with *k* − *i* odd.

*Paper proof.* (1) The indices of *D*ₖ and *D*ₖ₋₁ partition {0,…,*k*−1} and Π_{i<k}*s*ᵢ = *s*ₖ − 1. (2) *D*ₖ is *s*ₖ₋₁ times the product over indices of the other parity below *k*−1, i.e. *D*ₖ₋₂, and *s*ₖ₋₁ − 1 = *D*ₖ₋₁*D*ₖ₋₂ by (1). (3) *N*ₖ*D*ₖ₋₁ − *N*ₖ₋₁*D*ₖ = *D*ₖ*D*ₖ₋₁(*C*ₖ − *C*ₖ₋₁) = *D*ₖ*D*ₖ₋₁(−1)ᵏ/(*s*ₖ − 1) = (−1)ᵏ by (1). (4) Phase 22 Proposition 4.1(b): the unreduced numerator *P*ₖ over *s*ₖ − 1 satisfies *P*ₖ ≡ Σ_{j=i+1}^{k}(−1)ʲ = (−1)^{i+1} (mod *s*ᵢ) for *k* − *i* odd, and *N*ₖ = *P*ₖ/*g* with *g* = ∏_{k−i′ even}*s*ᵢ′ ≡ *A*ᵢ := ∏_{j<i, k−j even}*s*ⱼ (mod *s*ᵢ), since *s*ᵢ′ ≡ 1 (mod *s*ᵢ) for *i*′ > *i*. The complementary product over *j* < *i* is *E*ᵢ = (*s*ᵢ − 1)/*D*ᵢ ≡ −*D*ᵢ⁻¹ and *A*ᵢ*E*ᵢ = *s*ᵢ − 1 ≡ −1, so *A*ᵢ⁻¹ ≡ −*E*ᵢ ≡ *D*ᵢ⁻¹ and *N*ₖ ≡ (−1)^{i+1}*D*ᵢ⁻¹ (mod *s*ᵢ). ∎ **Finite certificate** for *k* ≤ 12 (G1); the penultimate convergent of *C*ₖ has denominator *D*ₖ₋₁ for 3 ≤ *k* ≤ 10 (G1; consistent with (3), not used below).

**Theorem G.1 (resonance-refined restricted-denominator bound).** Let *b* ≥ 2, *d* ≥ 1, *u* ≥ 0, *X* = (*b*ᵈ−1)*b*ᵘ, and let *k* ≥ 1 be minimal with *D*ₖ₊₁ ≥ 2*X*; assume *D*ₖ ∤ *X*. Suppose the base-*b* digits of *C* at positions *u*+1,…,*u*+*t* are periodic with period *d*, and let *a* be the integer with *a*/*X* the periodic real having that block. Put *j* = |*aD*ₖ − *N*ₖ*X*| ≥ 1. Then

~~~math
(2j-1)\,b^{t}\ <\ 2\,(b^d-1)\,D_k.
~~~

In particular *t* < log_b(2(*b*ᵈ−1)*D*ₖ₍ᵤ₎). For *k* ≥ 2 this is < *u* + 2 log_b(2(*b*ᵈ−1)) (Phase 36's envelope, recovered). Moreover *k*(*u*) = *k* exactly for *u* in (log_b(*D*ₖ/(2(*b*ᵈ−1))), log_b(*D*ₖ₊₁/(2(*b*ᵈ−1)))], an interval on which the cap log_b *D*ₖ + *O*(1) is constant: it is about *u* at the bottom of the interval and about *u*/2 at the top (since log_b *D*ₖ₊₁ = 2 log_b *D*ₖ + *O*(1)).

*Paper proof.* The two reals share *t* digits after position *u*, so |*C* − *a*/*X*| < *b*^{−(u+t)}. Since *D*ₖ ∤ *X*, *a*/*X* ≠ *C*ₖ and |*aD*ₖ − *N*ₖ*X*| = *j* ≥ 1, so |*C*ₖ − *a*/*X*| = *j*/(*D*ₖ*X*). By the alternating series |*C* − *C*ₖ| < 1/(*D*ₖ*D*ₖ₊₁) ≤ 1/(2*D*ₖ*X*). Hence |*C* − *a*/*X*| ≥ (*j* − ½)/(*D*ₖ*X*), and combining gives *b*^{u+t}(2*j*−1) < 2*D*ₖ*X*. Minimality of *k* gives *D*ₖ < 2*X*. ∎ **Finite certificate:** for *b* = 2, 3, 10 and every shift in the available precision (4940, 2940, 1440 shifts; 9319 pairs with *D*ₖ ∤ *X*), the inequality holds with the actual *j*; the longest constant runs seen have lengths 13, 9, 4 (G2). For *d* = 1 only the constant-digit case was replayed.

**Proposition G.2 (exact near-resonance equation).** For any integer *X* ≥ 1, let *j* = *D*ₖ‖*XC*ₖ‖. Then *X* ≡ ±*jD*ₖ₋₁ (mod *D*ₖ), and conversely *X* = *qD*ₖ ± *jD*ₖ₋₁ with 0 ≤ *j* < *D*ₖ/2 gives ‖*XC*ₖ‖ = *j*/*D*ₖ. If moreover 2*jD*ₖ₋₁ < *D*ₖ, the congruence is an equality: *X* = *qD*ₖ + ε*jD*ₖ₋₁ with ε = ±1 and *q* ∈ ℤ.

*Paper proof.* By Lemma G.0(3), *N*ₖ*D*ₖ₋₁ ≡ (−1)ᵏ (mod *D*ₖ). If *N*ₖ*X* ≡ *J* (mod *D*ₖ) then *X* ≡ (−1)ᵏ*JD*ₖ₋₁. ∎ **Finite certificate:** verified for every *X* = (*b*−1)*b*ᵘ in the window [*D*ₖ/64, 64*D*ₖ], *k* = 4,…,12, *b* = 2, 3, 10 (G2).

**Corollary G.3 (long blocks force the equation).** In the setting of Theorem G.1, if the periodic block has length *t* ≥ log_b(2(*b*ᵈ−1)*D*ₖ) − *s*, then 1 ≤ *j* ≤ (*b*ˢ+1)/2, and once (*b*ˢ+1)*D*ₖ₋₁ < *D*ₖ (so that 2*jD*ₖ₋₁ < *D*ₖ),

~~~math
(b^d-1)\,b^{u}=q\,D_k+\varepsilon\,j\,D_{k-1},\qquad 1\le j\le (b^s+1)/2 .
~~~

*Paper proof.* Theorem G.1 gives 2*j* − 1 < 2(*b*ᵈ−1)*D*ₖ*b*^{−t} ≤ *b*ˢ. The equation is Proposition G.2 applied to *X* = (*b*ᵈ−1)*b*ᵘ, with *j* the determinant of the specific *a*, which is ≥ the minimal *j* of *X*. ∎

*Finite certificate (scan).* For *k* = 4,…,12 and *b* = 2, 3, 10, over *X* in [*D*ₖ/64, 64*D*ₖ] the minimum of *j* has bit length bits(*D*ₖ) − (2…10): no shift has 2*jD*ₖ₋₁ < *D*ₖ, i.e. no near-extremal run is possible in the scanned windows (G2). This is a finite measurement; the windows contain only about 12 (resp. 8, 4) candidate shifts per *k*.

**Proposition G.4 (two-logarithm reduction).** The equation of Corollary G.3 gives

~~~math
\Big|\,u\ln b+\ln(b^d-1)-\ln q-\ln D_k\Big|\ <\ \frac{2jD_{k-1}}{qD_k}\ \le\ 2j\,D_k^{-1/2+o(1)} .
~~~

*Paper proof.* Take logarithms of *X* = *qD*ₖ(1 + ε*jD*ₖ₋₁/(*qD*ₖ)) and use ln *D*ₖ₋₁/ln *D*ₖ → ½. ∎ With Sylvester's asymptotics *s*ₖ = ⌊E^{2^{k+1}} + ½⌋ (E = 1.26408…, Vardi's constant; **External input**), ln *D*ₖ = *c*ₖ ln E + κ_{k mod 2} + *o*(1) with *c*ₖ = (2^{k+2} − 4 or 2)/3 and constants κ₀ ≈ 0.173, κ₁ ≈ 0.296 (an exploratory high-precision check outside the replay). (the *o*(1) is doubly exponentially small). So a near-extremal run at shift *u* forces |*u* ln *b* − *c*ₖ ln E − κ_{k mod 2} − ln(*q*/(*b*ᵈ−1))| < 2*j* *D*ₖ^{−1/2+*o*(1)}, a bound exponentially small in *c*ₖ: an **inhomogeneous approximation of ln E/ln *b* along the doubling sequence *c*ₖ₊₁ ∈ {2*c*ₖ, 2*c*ₖ + 2}**. Nothing is known about the arithmetic of ln E relative to ln *b*. **Barrier (External input, qualitative):** best effective two-logarithm bounds (Laurent) and three-logarithm bounds (Baker–Wüstholz, Matveev) give *D*ₖ^{−C} with *C* of order 10–10⁶ against the needed 1/2, so they cannot exclude the equation.

**Proposition G.5 (doubling barrier: Sylvester spacing is resonant with the run envelope).** Define *T*(*u*) = max{*t* : *b*ᵗ < 2(*b*−1)*D*ₖ₍ᵤ₎} and the chain *u*₀ = 40, *u*_{i+1} = *u*ᵢ + *T*(*u*ᵢ) (the longest runs Theorem G.1 allows, each starting where the previous ended). Then log_b *D*ₖ₊₁ = 2 log_b *D*ₖ + *O*(1) (*R*ₖ = *D*ₖ₊₁/*D*ₖ² is bounded: *R*ₖ*R*ₖ₋₁ = 1 + 1/(*s*ₖ−1)) and the ratio *u*ᵢ₊₁/*u*ᵢ tends to 2 (a chain starting at the bottom of an interval lands at the bottom of the next, e.g. *u* = δ, 2δ, 4δ, …; one starting elsewhere converges geometrically: 40 → 69 → 127 in the replay for *b* = 2, ratios 1.73, 1.84). Since the ratio never exceeds 2 + *o*(1), Theorem G.1 yields at least log₂ *N* − *O*(1) transitions through *N*, **the same rate as Phase 36**, and the chain shows that the theorem cannot give more. Replay (G3): from *u* = 40 the chain reaches 118190 (*b* = 2, 12 steps), 74571 (*b* = 3, 11 steps), 71159 (*b* = 10, 11 steps), with first steps (40, 29), (69, 58), (127, 116) for *b* = 2. **Finite certificate** for the chains; **Paper proof** for the doubling mechanism.

*Interpretation.* The determinant method already sees the Sylvester structure exactly: Lemma G.0 shows *C*ₖ₋₁, *C*ₖ are Farey neighbours, so the only rationals with denominator ≈ *D*ₖ that can approximate *C* better than quality 2 are *a*/(*qD*ₖ ± *jD*ₖ₋₁). The doubly-exponential spacing makes the worst-case run chain double exactly as fast as the denominators, so any strict improvement of the transition rate **requires excluding the exponential Diophantine equation of Corollary G.3** (equivalently, Proposition G.4's two-logarithm problem). By Phase 34 Theorem C, Σ2^{−2^k} satisfies the same restricted-denominator exponent-2 hypothesis in base 2 with about 2 log₂ *N* transitions, so for the *hypothesis alone* log₂ *N* − *O*(1) is sharp up to a factor 2. **Open:** any digit-complexity, recurrence, frequency or finite-state-dimension conclusion for *C* beyond the Phase 36 transition count.

## 7. What is not claimed

- Irrationality or rationality of γ; any digit property of γ; the Kalisch et al. recurrences (text not retrieved).
- Any unconditional improvement of the transition, complexity or frequency bounds for Cahen's constant; BC-44 stays at its Phase 36 status.
- Any statement about {ln *S*ₙ}, {*d*_{2ⁿ}*L*}, or *C*'s digits beyond the stated finite ranges.
- Priority of *R*ₘ, the valuation theorem, or the shell/top-shell results (see §0).
- Registry, benchmark, README or site changes (none made).

## 8. Verification

`python3 -B scripts/phase37_gamma_cahen_sonnet.py` exits 0 locally (Windows, Python 3.13, about 12 s) and on Hail (Linux, Python 3.14.4, `python3 -I -B`, 9 s; same script hash, identical output after normalizing line endings). Section map: B (Sondow: identity vs independent series, Table 1, perfect powers, Lemma 3, ν, Cor. 8 statistics, phase-transfer lemma), C (SZ identity and tests), D (dyadic: algebra, valuation, 2-adic stabilization, prime shells, top-shell, Romberg, Brent–McMillan, Vacca), E (divisor sums), F6 (simple-normality example), G (Sylvester structure, resonance bound, scans, chains). Real numbers are carried as integer-scaled enclosures with explicit rounding error; γ is enclosed by Euler–Maclaurin at *N* = 2¹⁴ with the standard remainder bound (**External input**). No floating-point value is used. The asymptotic statements of this note rest on the written proofs and the identified external inputs.
