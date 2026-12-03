# Principal results

This page holds the full statements of the research's principal results, with their evidence labels and exact scopes. It carries the text that used to sit on the front page of the [README](../README.md), moved here unchanged so that the README can stay a short entry point. The [research site](https://eldernos.github.io/MathematicsResearch/results/) presents the six Phase 34 flagships in a more compact form, and the [curated result index](results.md) gives the registry entry of every result.

**Contents.** [Phase 34 results](#phase-34-results) · [Results through Phase 33](#results-through-phase-33) · [Flagship statements](#flagship-statements) · [Principal theorems](#principal-theorems) · [Classical targets status](#classical-targets-status) · [Results by topic](#results-by-topic) · [Open problems and limitations](#open-problems-and-limitations) · [Reading paths](#reading-paths)

## Phase 42 results

For any sufficiently large prime *p* and any nonzero residue *B*, every residue modulo *p* is a subset sum of the residues *B*ᵐ/*m* with *H* ≤ *m* < 2*H*, where *H* = ⌈(log *p*)⁴(log log *p*)²⁰⌉. This is the uniformity in *B* needed to group the actual Taylor terms of ln 2 as successive odd primes are removed. The resulting closing deadline and the limitations on further improvements are described below. [Scalar and simultaneous bank proofs](../notes/phase42/w1-partitions-astra.md)

| Result | Statement and evidence |
| --- | --- |
| GF-264, GF-265 · Logarithm identities | *Kernel-verified* products, moments and rate inequalities. The 24-node ln 2 identity has full odd rate 1/14 and shifted binary depth 4/7, giving a combined rate below 0.467513. A 13-node crossing gives 1/12 and 3/5. *Paper proof* identifies the asymptotic rates. BA-126 excludes the entire two-group (24,10,120) alphabet through clearing budget 191. [Proof](../notes/phase42/w1-rep-search-sol.md) · [`band191_infeasible`](../NormalityChecker/ArithmeticOptimization.lean#L373) |
| GF-266–GF-268 · Actual orbits | *Paper proof.* With depth *a* greater than precision *P*, each length-*P* prefix can have the same post-clearing orbit (BA-127). Full binary and native ternary logarithm heads are uniformly distributed up to *c* log *N* log log *N* / log log log *N*. BA-128 bounds the reach of global-period completion. In every base *b* the first *N* digits of π/(3√3) have ≥ 0.4722 ln *N* − *O*<sub>*b*</sub>(1) transitions. [Proofs](../notes/phase42/w1-intrinsic-transfer-gemini.md) |
| GF-269–GF-271 · Positive partitions | *Paper proof.* The bank gives closing time *O*(*N*(log *N*)⁴(log log *N*)²⁰) for dyadic groups of positive Taylor terms. Their reduced depth can undershoot the largest index by an unbounded amount. Localization at 2 and 3 admits Li₃(2/3) and Li₄(3/4). BA-129 gives the doubled logarithmic floor for unsplit native pairs, BA-130 the squared-log floor for at most two open groups, and BA-131 the selective-retention transfer obstructions. [Banks](../notes/phase42/w1-partitions-astra.md) · [Packets and localization](../notes/phase42/w1-partitions-gemini.md) · [Squared-log floor](../notes/phase42/w3-cross-track-exploitation-astra.md) |
| GF-272 · Quadratic series | *Paper proof.* Finite rational sums of unary quadratic clocks with rational quasipolynomial coefficients at 1/*b* have algebraic word frequencies. Examples realize degree 2ʳ for every *r*. In the dilated binary Jacobi family the least odd denominator for exact order four is 255 with free numerator, 527 with numerator one. BA-134 gives the fixed-theta and small-denominator exclusions. [Algorithm, hypotheses and examples](../notes/phase42/w1-automata-astra.md) |
| GF-273, GF-274 · Lambert carries | *Paper proof* with *Finite certificate* for numerical enclosures. Critical squarefree binary discrepancy is ≤ 0.994447110. The ordinary and squarefree signed binary one-frequency ceilings at stretches 15 and 14 are 0.502541799 and 0.506904887. Coupled recoding saves > 9.1243 × 10⁻²⁶ per octal digit. BA-132 proves individual price minimality for arbitrarily wide recodings in its congruence class. [Lambert proofs](../notes/phase42/w1-lambert-astra.md) · [Pricing proof](../notes/phase42/w3-cross-track-exploitation-astra.md) |
| GF-275, GF-276 · Rays and classical applications | *Paper proof.* A mixed four-tuple with normal marginals has joint lower and upper dimensions 2+1/28 and 2+5/32 bits per binary position. For odd *b*, rational polynomials of degree 130 or 4·178481ʳ preserve normality at α(*b*,2). The mixed product α(2,3)α(2,5) has binary upper discrepancy ≤ 4/11 + 2.85 × 10⁻⁴⁵. [Ranks, Stoneham, reciprocal and continued-fraction applications](../notes/phase42/w1-joint-crossapp-sol.md) |
| GF-277, GF-278 · Stern and Kempner clocks | *Paper proof.* Stern partial sums are uniformly distributed modulo *d* exactly for gcd(*d*,6) = 1. Kempner quotient word laws trace explicit polygons. Two binary clocks realize every finite order, whereas BA-133 bounds the order by two for a single even-base zero-free prime primitive-root clock. [Stern](../notes/phase42/w1-wildcard-astra.md) · [Mahler](../notes/phase42/w1-wildcard-sonnet.md) · [Clock constructions](../notes/phase42/w3-cross-track-exploitation-astra.md) |
| GF-279, GF-280 · Automatic and morphic discrepancies | *Paper proof.* A cylinder mass floor reduces the limiting discrepancy of a uniquely ergodic digit shift to finitely many endpoint evaluations. The Fibonacci word attains 1−1/*b*. For the binary Mahler reciprocal *Y*₂ the discrepancy equals *Y*₂. Coprime divisions give infimum zero and supremum one at strong dimension zero (BA-135). [Endpoint and rational-scaling proofs](../notes/phase42/w1-wildcard-gemini.md) |
| GF-281 · Exact synthesis | *Finite certificate.* Eight actions extend the toolbox to 32, covering logarithm identities, Pareto comparisons and duals, dyadic packets, quadratic word laws, coupled recoding, Stern residues and Kempner quotients. [Implementation](../scripts/representation_synthesis.py) · [Regression cases](../scripts/test_representation_synthesis.py) |

The [Phase 42 checkpoint](../notes/phase42/README.md) gives the proof scope for each family. The module adds 67 public Lean theorems. Their statements include the exact three packet counterexamples, the unpruned logarithm exclusion and the finite flux bounds used in the analytic arguments. [Formal statements](../NormalityChecker/ArithmeticOptimization.lean) · [Registry](registry/GF.toml) · [Barrier atlas](atlas/barriers.toml)

The historical statements retain their original bounds. **Phase 41 headline synthesis, frontiers and new discoveries (`GF-245`–`GF-263`, `BA-118`–`BA-125`, 61 new kernel-verified public theorems / 107 audited declarations in `ArithmeticSynthesis.lean`, 24 exact CLI actions, 384 unit tests):** (1) **Near-linear positive partitions** — a uniform subpower subset-sum bank lowers the global positive dyadic partition deadline for Σ 1/(*n* 2<sup>*n*</sup>) from *M*<sub>*N*</sub> ≤ 16 *N*<sup>2</sup> (kernel-verified, zero external inputs) and *M*<sub>*N*</sub> ≤ 384 *N*<sup>3/2</sup> / < 64 *N*<sup>3/2</sup> + 64 *N* (External input: Dias da Silva–Hamidoune, against the counting-only 3/2 barrier `BA-119`) all the way to ***M*<sub>*N*</sub> ≤ *N* exp((2 log 2 + *o*(1)) log *N* / log log *N*) = *N*<sup>1+*o*(1)</sup>** ([GF-245](results.md#gf-245), [GF-246](results.md#gf-246)), against universal lower bound *M*<sub>*N*</sub> ≥ *N*(log<sub>2</sub> *N* − 2 log<sub>2</sub> log<sub>2</sub> *N* − *O*(1)), factorial impossibility in every radix (`BA-120`, [GF-247](results.md#gf-247)), and the kernel-supported 0.72 *N* unfinished-denominator conservation barrier (`BA-121`, [GF-248](results.md#gf-248)); (2) **Twelve-node ln 2 & quadratic *L*-values** — kernel-verified twelve-node dyadic ln 2 identity cancelling 12*n* < *p* ≤ 24*n* achieves full odd rate **1/10 nat/bit** and shifted depth **3/5 bit/bit** (fixed-node optimal, bypassing fixed-*S* barrier `BA-122`; [GF-249](results.md#gf-249), [GF-250](results.md#gf-250)), while native prime-band cancellation cuts log denominators outside {2, 3, 7} to *X*/3 + *o*(*X*) for `BC-24` and `BC-25` ([GF-251](results.md#gf-251)); (3) **Unbounded finite-order normality in quadratic-exponent *q*-series & Euler automata** — sharp kernel-verified ceiling *b*<sup>*k*</sup> ≤ *d* + 1 (`BA-124`) attained at *d* = *b*<sup>*k*</sup> − 1 with every finite normality order *k* ≥ 1 realized inside one Jacobi φ family (order-2 φ(−2<sup>−4</sup>)/5, order-3 φ(−2<sup>−4</sup>)/15; [GF-254](results.md#gf-254), [GF-255](results.md#gf-255)), complete odd-denominator Euler-derivative classification with order-2 *D*<sup>*j*</sup>*E*(2<sup>−*k*</sup>)/17, primitive-root barrier `BA-125`, irrational one-frequency 5/12 + √3/72 ([GF-256](results.md#gf-256)), and same-*q* coupled joint laws with rectangle discrepancies 9/16 and 5/9 ([GF-257](results.md#gf-257)); (4) **Lambert frontiers** — *D*<sup>+</sup>(*E*\*(2); 2) ≤ **0.996864033**, 10<sup>*g*</sup>1 narrowed to *g* < 476, growing-width dither TV → 1 ([GF-253](results.md#gf-253)), all-period 98% octal separate-source obstruction (`BA-118`) with matching saving > 2.01 × 10<sup>−28</sup> and binary ceilings 0.502700256 / 0.507045813 ([GF-252](results.md#gf-252)); (5) **Exact (*T*<sub>1</sub>, *T*<sub>2</sub>) joint law, Stoneham & unpaired cap-*M*** — cellwise annihilator lattices resolve (dim<sub>*J*</sub>, Dim<sub>*J*</sub>) = (1, 1), mutual-information rate 1, and exact scalar dimensions (1/2, 3/4), (1/4, 1/2), (7/10, 7/8) reconciling [GF-233](results.md#gf-233)/[GF-234](results.md#gf-234) ([GF-258](results.md#gf-258)), natural resets for `BC-01`–`BC-05` with doubling-block barrier `BA-123` ([GF-259](results.md#gf-259)), Stoneham infinite degree families 3·2731<sup>*r*</sup>, 4·43691<sup>*r*</sup>, 4·262657<sup>*r*</sup> with mixed-product cluster set [0, *D*<sup>+</sup>] and almost-all-scale unweighted cubic cancellation (External input: Tao–Teräväinen *ANT* 2019 Cor. 1.8; [GF-260](results.md#gf-260)), four prime bands for π<sup>2</sup> and order-three ζ(3) band ([GF-261](results.md#gf-261)), and unpaired cap-*M* continued-fraction Fourier decay via Li Theorem 1.5 (External input, non-effective; [GF-262](results.md#gf-262)). **Phase 40 headline classifications and frontiers (`GF-228`–`GF-244`, `BA-105`–`BA-117`, 42 kernel-verified theorems in `JointArithmeticFrontiers.lean`):** (1) **Signed Lambert base 16 settled** — ordinary *E*<sub>+</sub>(8) is unconditionally simply nonnormal in **every power-of-two base 2<sup>ℓ</sup> for ℓ ≥ 4** via asymmetric sign pricing (`33/16` vs ≤ `2.026393745`, TV ≥ `0.009026563`, [GF-231](results.md#gf-231); bases 2, 4, 8 and binary *E*<sub>+</sub>(2<sup>*k*</sup>) for *k* ≤ 15, *E*<sub>+</sub>\*(2<sup>*k*</sup>) for *k* ≤ 14 remain open, with period-3 base-8 barrier `BA-117` and all-period barrier `BA-118`); (2) **Critical & ordinary Lambert discrepancy** — *D*<sup>+</sup>(*E*\*(2); 2) ≤ 0.998422979 (sharpened to 0.996864033 in [GF-253](results.md#gf-253)), carry recovery width 297,500 (sharpened to 134,400), 10<sup>*g*</sup>1 narrowed to *g* < 1,400 (sharpened to *g* < 476; *κ* vs 1/2 open under Dither Barrier `BA-105`), and ordinary *E*(4), *E*(8), *E*(16) ≤ 0.873994322, 0.815649906, 0.797087899 with *E*(4) carry floor ≥ 6.637 × 10<sup>−12</sup> ([GF-230](results.md#gf-230), `BA-107`); (3) **Positive partitions, multicutoff logarithms & consecutive blocks** — **kernel-verified quadratic *M*<sub>*N*</sub> ≤ 16 *N*<sup>2</sup>** (zero external inputs) and **subquadratic *M*<sub>*N*</sub> ≤ 384 *N*<sup>3/2</sup>** (External input: Dias da Silva–Hamidoune 1994) positive dyadic partitions of Σ 1/(*n* 2<sup>*n*</sup>) ([GF-232](results.md#gf-232); sharpened to *N*<sup>1+*o*(1)</sup> in [GF-245](results.md#gf-245)), four-node dyadic ln 2 schedule (`< 5/32` nats/bit, depth `< 3/4`, height 41; [GF-235](results.md#gf-235); sharpened to 1/10 and 3/5 in [GF-250](results.md#gf-250)), complete consecutive `CR-07` & native ternary block normality ([GF-236](results.md#gf-236)), and natural cyclotomic Teichmüller resets giving Dim<sub>FS</sub> < 1 on `CR-07` sub-sums ([GF-233](results.md#gf-233), exact dimensions resolved in [GF-258](results.md#gf-258); ln 2 itself remains open); (4) **Infinite Euler-derivative & theta-square laws** — exact finite residue-automaton classification for all *D*(*E*)(1/*b*)/*d* and *D*(*E*<sup>3</sup>)(1/*b*)/*d* (gcd(*d*, *b*) = 1), proving binary 7<sup>*a*</sup> (*a* ≥ 1) simply normal yet order-2 nonnormal and 5<sup>*a*</sup> opposite biases 1/2 ∓ 1/(8 · 5<sup>*a*</sup>), plus exact extreme discrepancy 1/2 vs 1/4 for *θ*<sub>3</sub>(1/*b*)<sup>2</sup>/8 for all odd *b* ≥ 3 ([GF-238](results.md#gf-238); *E*<sub>2</sub><sup>2</sup> simple normality and complete higher powers *E*<sub>*b*</sub><sup>*r*</sup> for *r* ≥ 4 remain open under `BA-114`, `BA-115`); (5) **Multi-prime cyclotomic, Stoneham & cap-two** — arbitrary finite off-radix prime cyclotomic laws on the actual log-phase subgroup ([GF-240](results.md#gf-240)), Stoneham degree 129 & *D*<sup>+</sup>(*α*(2, 3)*α*(2, 5); 2) ≤ 4/11 + 285/10<sup>32</sup> ([GF-241](results.md#gf-241)), and cap-two individual-window lower bounds through *M* ≤ *T*/4 ([GF-242](results.md#gf-242)). Each result carries a single evidence label, separating new theorems from external inputs (Dias da Silva–Hamidoune 1994, Serre 1985, Halász 1968 / Granville–Soundararajan 1999, Iwaniec 1980, Dusart, Zsigmondy, Mahler 1933, Størmer 1897 / Lehmer 1964, Li 2022, Tao–Teräväinen 2019 are cited explicitly). Cross-provider AI review is not independent human peer review. [Phase 41 checkpoint](../notes/phase41/README.md) · [Phase 40 checkpoint](../notes/phase40/README.md) · [Phase 39 checkpoint](../notes/phase39/README.md) · [Phase 38 checkpoint](../notes/phase38/README.md)

## Phase 34 results

Let *E*(4) be the sum of 1/(4<sup>*n*</sup> − 1) over positive integers *n*. Its upper binary interval discrepancy is at most 9724401/10240000 < 0.94965, and each of the binary words 01 and 10 has lower frequency at least 71/10000. Binary simple normality remains open. [Weighted occupancy proof](../notes/phase34/lambert-discrepancy.md)

- **Lambert word frequencies.** Ordinary, signed and odd-index Lambert series at every fixed dyadic stretch have positive lower frequency for every fixed word in every power-of-two radix. The estimates hold uniformly for complete occurrences on the stated short windows. The prime-incidence proof is written. Lean verifies the finite alignment transfer. [Arithmetic proof](../notes/phase34/marked-lambert.md) · [Lean transfer](../NormalityChecker/PositivePowerRadix.lean)
- **Cap-two fields.** A computably presented real closed field can be selected so that every fixed tuple rational-linearly independent modulo the real algebraic numbers has joint rectangle discrepancy of order at most √((1 + log log(4*N*))/*N*) in each integer radix. The rate is pointwise and the proof uses Li's published estimate. [Direct rectangle proof](../notes/phase34/rectangle-followup.md)
- **Actual factorial and classical results.** The two original factorial schedules in any fixed radices *b* and *b*<sup>*r*</sup>, *r* ≥ 2, produce at least logarithmically many strictly internal mixed pairs combined. Separately, *e* and 1/*e* have upper limiting normalized subword complexity at least 4/3 in every integer radix by published theorems. [Paired factorial arithmetic](../notes/phase34/factorial-coupling.md) · [Complexity deduction](../notes/phase34/external-inputs.md)

The checkpoint records the remaining research, precise scopes, independent reviews and reproducibility. [Phase 34 checkpoint](../notes/phase34/README.md)

## Results through Phase 33

- **A fixed binary digit deficit.** In the squarefree-index series *E*\*(4) = Σ μ(*m*)²/(4<sup>*m*</sup> − 1), the upper frequency of the binary digit 1 is strictly below 1/2. The same counting makes a weighted ternary series simply nonnormal in base 3. *Lean-supported paper proof.* [Statement](#a-fixed-binary-digit-deficit)
- **A cap-two joint rate.** A computable real closed field of infinite transcendence degree, generated by continued fractions with digits 1 and 2, has a square-root joint rectangle discrepancy, up to a power of log *N*, for every eligible tuple. *Paper proof.* [Statement](#joint-discrepancy-in-a-cap-two-field)
- **Ordinary and signed Lambert words.** Every fixed binary word has positive lower frequency in the Erdős–Borwein constant *E*(2) and in the signed series *E*<sub>+</sub>(8), on windows *N*<sup>*a*</sup> ≤ *H* ≤ *N* for each fixed 7/12 < *a* ≤ 1. The ordinary argument reconstructs Mira Cult's public claim 0002. *Paper proof.* [Statement](#word-frequencies-for-an-ordinary-and-a-signed-lambert-series)
- **Ordinary *E*(4).** The upper binary discrepancy of Σ 1/(4<sup>*n*</sup> − 1) is at most 1989/2000. *Lean-supported paper proof.* [Statement](#a-sharper-binary-bound-for-an-ordinary-lambert-value)
- **Convergence, factorial digits and collisions.** Two calibrated frontiers can force the binary word 100 to have frequency 1/5. Factorial carries preserve both finite-state dimensions of the actual rational source of *e*, and an exceptional set costs only its mass in the square root of collision probability. *Kernel-verified steps; written arithmetic sources.* [Convergence](#convergence-frontiers) · [Factorial and collisions](#factorial-carries-and-collision-transfer)

## Flagship statements

**Notation.** For a real number *x* and an integer radix *b* ≥ 2, *D*<sub>*N*</sub>(*x*; *b*) is the extreme interval discrepancy of the first *N* fractional parts {*b*<sup>*n*</sup>*x*}, 0 ≤ *n* < *N*. Write *D*<sup>+</sup>(*x*; *b*) for the limit superior of *D*<sub>*N*</sub>(*x*; *b*). Then *x* is normal in base *b* exactly when *D*<sup>+</sup>(*x*; *b*) = 0. Simple normality means that each digit 0, …, *b* − 1 has limiting frequency 1/*b*. **Kernel-verified** means that the stated theorem is a Lean declaration checked by the kernel replay. **Lean-supported paper proof** means a written proof in which the named steps are Lean declarations. **Paper proof** means a written argument. The proofs remain in the linked notes. Priority is provisional.

### A fixed binary digit deficit

*Evidence: **Lean-supported paper proof** ([GF-116](results.md#gf-116), [GF-117](results.md#gf-117)). The arithmetic counting theorem has a paper proof.* Let μ be the Möbius function, and let ω(*n*) be the number of distinct prime factors of *n*. Define

```math
E^*(4) = \sum_{m=1}^{\infty} \frac{\mu(m)^2}{4^m - 1}.
```

The term of index *s* in the equivalent binary series is 2 to the power −(2*s* − ω(*s*)). There is an absolute constant *c* > 0 such that, for every sufficiently large *X*, the interval (*X*/2, *X*] contains at least *cX* pairwise source-disjoint pairs, separated by at most the square root of log log *X*, at which the arrivals 2*n* − ω(*n*) coincide. The upper frequency of the binary digit 1 in *E*\*(4) is therefore strictly below 1/2, and *E*\*(4) is simply nonnormal in base 2. No numerical value of the deficit is claimed.

The same counting applies at every fixed positive stretch *k* and every multiplicity *r* ≥ 2: a positive proportion of the sources in each large interval (*X*/2, *X*] can be grouped into disjoint *r*-tuples with common arrival *kn* − ω(*n*). For the series

```math
S_3 = \sum_{n=1}^{\infty} 3^{\omega(n) - n},
```

the mean ternary digit is eventually bounded strictly below 1, so *S*<sub>3</sub> is simply nonnormal in base 3.

*Scope.* The count is a written argument from classical reciprocal-prime Mertens estimates, exact Chinese-remainder hit patterns and an elementary two-sided sieve. Lean checks the finite carry-cost inequality: disjoint groups of radix-many raw arrivals each cost one unit of carry, including when several groups land in the same column. An earlier collision constant on good dyadic scales is a separate statement and depends on an unrefereed preprint. Both digit-mean bounds imply nonnormality in the specified radix.

[Lean: `grouped_arrivals_add_digits_le_raw_add_carry`](../NormalityChecker/LambertTransitionWindows.lean#L656) · [Proof](../notes/phase33/e-star.md) · [GF-116](results.md#gf-116) · [GF-117](results.md#gf-117)

### Joint discrepancy in a cap-two field

*Evidence: **Paper proof** ([GF-126](results.md#gf-126)).* There is a computably presented real closed field of countably infinite transcendence degree, generated by computable continued fractions with every partial quotient in {1, 2}. Fix *d* ≥ 1, an integer radix *b* ≥ 2, and a *d*-tuple of field elements linearly independent over the rationals modulo the real algebraic numbers. Take the first *N* fractional-part vectors obtained by multiplying the tuple by successive powers of *b*, starting with *b*⁰. The supremum of the absolute difference between the fraction of visits to an axis-aligned box and its volume is, for every ε > 0,

```math
o(N^{-1/2}(\log(2N))^{d + 3/2 + \varepsilon}).
```

*Scope.* The rate uses a growing vector cutoff and separate effective candidate tails, and the selected field has finite linear-form type. The analytic inputs are Li's uniform oscillatory-integral theorem for projective stationary measures (Annales scientifiques de l'École normale supérieure 55, 2022), the Erdős–Turán–Koksma inequality, and the effective field presentation of [GF-101](results.md#gf-101). Numerical Fourier exponents and a uniform effective onset remain open. Absolute normality of every transcendental element of the tower is the earlier paper proof [GF-101](results.md#gf-101), from the Fourier-decay theorem of Baker and Banaji; the one-generator case is [GF-94](results.md#gf-94). The paired-code construction gives the universal continued-fraction approximation bounds of GF-102, with sharpness on the class. The recurrence tests in that proof also allow selection with equality in the stated limit infimum. [Paired approximation bounds](../notes/phase31/cap-two-fields.md#d4-sharp-constants-for-the-paired-shift) Lean checks a Weyl-transfer implication that applies to monomials when its scalar hypotheses hold. The selected-field rate is pointwise in the fixed tuple and radix.

[Proof](../notes/phase33/cap-two.md) · [Lean: `jointUniform_monomials`](../NormalityChecker/CapTwoJointWeyl.lean#L75) · [GF-126](results.md#gf-126) · [GF-101](results.md#gf-101) · [GF-94](results.md#gf-94)

### Word frequencies for an ordinary and a signed Lambert series

*Evidence: **Paper proof** ([GF-127](results.md#gf-127), [GF-128](results.md#gf-128)).* Define

```math
E(2) = \sum_{n=1}^{\infty} \frac{1}{2^n - 1}
```

and

```math
E_+(8) = \sum_{n=1}^{\infty} \frac{1}{8^n + 1}.
```

*E*(2) is the Erdős–Borwein constant, and the coefficient of 2<sup>−*r*</sup> in its binary series is the number of positive divisors of *r*. Fix a binary word and a real 7/12 < *a* ≤ 1. In the binary expansion of *E*(2), every sufficiently late window of length *H* with *N*<sup>*a*</sup> ≤ *H* ≤ *N* contains a positive proportion of complete occurrences of that word. The same window law holds for *E*<sub>+</sub>(8). Each binary digit therefore has positive lower frequency. For every fixed integer *s* ≥ 1, both *D*<sup>+</sup>(*E*(2); 2<sup>*s*</sup>) and *D*<sup>+</sup>(*E*<sub>+</sub>(8); 2<sup>*s*</sup>) are strictly less than 1.

*Attribution and scope.* The ordinary window law is Mira Cult's public unrefereed claim 0002, pinned at commit [`1498319`](https://github.com/Mira-Cult/math/tree/149831943806a656c9efaa14cacbd9c915b2a2ba/notes/number-theory/normal-numbers/erdos-borwein-positive-word-density). The note reconstructs that argument, with a different backward prime-bank cutoff, from the Huxley–Iwaniec short-interval prime-progression theorem as printed by Perelli–Pintz–Salerno and from an upper-bound sieve. The signed law uses a subfamily of the same affine prime incidences. Signed magnitudes and 2-adic valuations control both signs of the deficit on one retained event. The positive proportion depends on the fixed word. Ordinary *E*(2) remains open for binary simple and full normality. Signed *E*₊(8) is kernel-verified nonnormal in every power-of-two radix and simply nonnormal in base 256. Its binary simple normality remains open. A lower bound uniform in the word length remains open. Captain Sude had established base-2 disjunctivity of *E*(2), and the repository formalizes disjunctivity in every power-of-two radix. [Formal classifications](results.md#gf-57) · [Base 256](results.md#gf-66) The independent review of the reconstruction is recorded with the proof. Cross-model review is not independent human peer review.

[Ordinary reconstruction](../notes/phase33/mira-audit.md) · [Signed proof](../notes/phase33/signed-isolation.md) · [Independent AI review](../notes/phase33/reviews/mira-signed.md) · [GF-127](results.md#gf-127) · [GF-128](results.md#gf-128) · [Benchmark BC-37](benchmarks/progress.md)

### A sharper binary bound for an ordinary Lambert value

*Evidence: **Lean-supported paper proof** ([GF-118](results.md#gf-118)).* For

```math
E(4) = \sum_{n=1}^{\infty} \frac{1}{4^n - 1},
```

the upper binary discrepancy satisfies *D*<sup>+</sup>(*E*(4); 2) ≤ 1989/2000. A charged zero run certifies several distinct shifts away from zero, with a count that can be used at different tested arc lengths.

*Scope.* Lean verifies the short lifted-orbit confinement: through a sufficiently short interval of lifts, a consecutive radix orbit stays on one integer branch. The all-prefix occupancy and the charged-run counts come from written arguments in [GF-113](results.md#gf-113), with the bound 1.339116 for the coefficient mean from a finite enclosure. Binary simple and full normality of *E*(4) remain open.

[Lean: `radix_short_arc_lift_bound`](../NormalityChecker/BinaryDiscrepancy.lean#L340) · [Proof](../notes/phase33/ordinary-lambert.md) · [GF-118](results.md#gf-118) · [GF-113](results.md#gf-113)

### Convergence frontiers

*Evidence: **Kernel-verified** for the decoding and the two-frontier certificate ([GF-84](results.md#gf-84), [GF-87](results.md#gf-87)); **Lean-supported paper proof** for the transition count ([GF-85](results.md#gf-85)); **Paper proof** for the arithmetic sources ([GF-86](results.md#gf-86), [GF-88](results.md#gf-88), [GF-89](results.md#gf-89), [GF-90](results.md#gf-90), [GF-91](results.md#gf-91), [GF-92](results.md#gf-92)).* Consider a monotone lower rational frontier in radix *b* whose scaled error is at most 1/*b*. Each innovation is an integer from 0 through *b*. Neutral labels carry the state backwards, and a resolving anchor determines the preceding word. Forced and allowed counts bound the intrinsic word count on every finite prefix, and the corresponding window laws imply normality.

One coupling is exact. Suppose two monotone half-place binary lower frontiers converge to the same real. On the first, innovation 2 has lower frequency at least 2/5. On the second, the four raw triples 020, 021, 100 and 101 have combined upper frequency at most 1/5. Then the binary word 100 has frequency 1/5 and the digit 1 has frequency 2/5. Either frequency hypothesis alone permits the word 100 to be absent.

| Result | What is proved | Evidence | Proof |
| --- | --- | --- | --- |
| [GF-84](results.md#gf-84) | Anchors and window laws decode intrinsic words and imply normality | Kernel-verified | [note](../notes/phase30/convergence-dynamics.md) |
| [GF-85](results.md#gf-85) | Transitions are at most twice the zero innovations, plus two | Lean-supported paper proof | [note](../notes/phase30/binary-low-innovations.md) |
| [GF-86](results.md#gf-86) | Exact innovation frequencies for three explicit binary sources | Paper proof | [note](../notes/phase30/binary-low-innovations.md) |
| [GF-87](results.md#gf-87) | Two frontiers force frequency 1/5 for the word 100 | Kernel-verified | [note](../notes/phase30/convergence-dynamics.md) |
| [GF-88](results.md#gf-88) | Taylor residuals of ln 2 lie between 1/8 and 4/15 from stage 8 onward | Paper proof | [note](../notes/phase30/log-two-innovations.md) |
| [GF-89](results.md#gf-89) | A refined logarithm comparison has a logarithmic-square disagreement count | Paper proof | [note](../notes/phase30/coupled-frontiers.md) |
| [GF-90](results.md#gf-90) | BBP tails and factorial blocks have explicit phase laws | Paper proof | [note](../notes/phase30/pi-factorial-algebraic.md) |
| [GF-91](results.md#gf-91) | Integer defects control ground-return gaps for √2, √3 and φ | Paper proof | [note](../notes/phase30/pi-factorial-algebraic.md) |
| [GF-92](results.md#gf-92) | A native Stoneham probe has no next-term integer-prefix crossing | Paper proof | [note](../notes/phase30/probe-and-controls.md) |

*Open scope.* A lower nonneutral density of 1/10000 on the offset-two Taylor frontier would give *D*<sup>+</sup>(ln 2; 2) ≤ 0.9999. That density estimate remains open. The phase laws of [GF-90](results.md#gf-90) leave the digit frequencies of π and *e* open. Bounded mean jump height on the doubling orbit of √2 remains open.

[Lean: `anchored_word`](../NormalityChecker/ConvergenceDynamics.lean#L327) · [Lean: `frequencies_of_calibrated_frontiers`](../NormalityChecker/CoupledInnovationCertificate.lean#L264) · [Lean: `transition_count_le_twice_low_add_two`](../NormalityChecker/ConvergenceRuns.lean#L177)

### Factorial carries and collision transfer

*Evidence: **Lean-supported paper proof** ([GF-110](results.md#gf-110), [GF-122](results.md#gf-122)).* In every integer radix, the rational factorial-stage string of *e* and the canonical digit string have equal lower finite-state dimension and equal strong finite-state dimension. At every simultaneous empirical limit, and at each fixed word length, the Shannon entropies differ by at most log 2, and the collision probabilities differ by at most a factor of two in either direction.

Write *Q* for the probability that two independent draws of a word agree, and write *Q*<sub>*A*</sub> for that probability on an arithmetic reading of the word. If each true word admits at most *K* arithmetic readings off an exceptional event of mass ε, then

```math
\sqrt{Q} \le \sqrt{K} \sqrt{Q_A} + \varepsilon.
```

The same bound holds for the probability-weighted conditional collision norms that share a clock mark. With subexponential list size in the word length, the bound transfers a collision exponent at least the minimum of the source exponent and twice the exceptional exponent. The conditional version additionally uses a subexponential number of marks in the word length. The coefficient two is sharp.

*Scope.* Lean proves the finite entropy split, the two-word collision comparison and the exceptional-mass inequality. The factorial application uses a sublinear number of exceptional boundaries and allows a linear corrected suffix. A positive lower information rate for the rational blocks of *e* remains open, and with it any digit law for *e* coming from this transfer. A separate written count, [GF-121](results.md#gf-121), finds logarithmically many mixed factorial witnesses and leaves strict within-stage frequencies open.

[Lean: `shannon_two_word_split`](../NormalityChecker/InnovationInformation.lean#L1111) · [Lean: `collision_two_word_redistribution`](../NormalityChecker/InnovationInformation.lean#L1125) · [Lean: `collision_sqrt_add_exception`](../NormalityChecker/InnovationInformation.lean#L1153) · [Factorial proof](../notes/phase32/factorial-information.md) · [Collision proof](../notes/phase33/collision-tail.md) · [GF-110](results.md#gf-110) · [GF-122](results.md#gf-122)

**New in manuscripts-v2.0.0.** Ten preprints by Christopher Anderson (Independent Researcher), each with a verification map, a claim-to-source ledger and independent AI review records: four new papers, on [multiplicative Lambert series](../papers/06-multiplicative-lambert/paper.pdf), [synthetic arithmetic expansions](../papers/07-synthetic-expansions/paper.pdf), [the arithmetic of extreme discrepancy](../papers/10-discrepancy-arithmetic/paper.pdf) and [exceptional orbits of Stoneham products](../papers/08-stoneham-product-orbits/paper.pdf); revised Papers [I](../papers/01-stoneham-polynomials-v2/paper.pdf), [II](../papers/02-localized-normality-v2/paper.pdf), [IV](../papers/04-arithmetic-certificates-v2/paper.pdf) and [V](../papers/05-classical-denominators-v2/paper.pdf); a named-author edition of Paper [III](../papers/03-signed-resonance-v1.2/paper.pdf); and a [research note on the Erdős–Borwein constant](../papers/09-erdos-borwein-note/paper.pdf) that invites collaboration (no external researcher has collaborated on or endorsed it). Four are published on alphaXiv's AI Track: [VI](https://www.alphaxiv.org/abs/2611.disjunctive-nonnormal-multiplicative-lambert-series), [I](https://www.alphaxiv.org/abs/2611.polynomial-images-of-stoneham-numbers), [VII](https://www.alphaxiv.org/abs/2611.synthetic-arithmetic-expansions-prescribed-discrepancy) and [X](https://www.alphaxiv.org/abs/2611.arithmetic-of-extreme-discrepancy) ([author profile](https://www.alphaxiv.org/@christopher-anderson)); alphaXiv screens submissions, which is not peer review. [Manuscripts](../README.md#research-papers) · [Release record](../papers/RELEASES.md) · [Publishing pipeline](publishing-pipeline.md)

## Principal theorems

These five theorems are the earlier selection. Each statement remains in force, with the scope written under it.

**Notation.** For a real number *x* and an integer radix *b* ≥ 2, *D*<sub>*N*</sub>(*x*) is the extreme interval discrepancy of the first *N* fractional parts {*b*ⁿ*x*}, 0 ≤ *n* < *N*: the supremum, over half-open intervals [*u*, *v*) ⊆ [0, 1), of the absolute difference between the proportion of those points in [*u*, *v*) and *v* − *u*. Then *x* is normal in base *b* exactly when *D*<sub>*N*</sub>(*x*) → 0. The value *D*<sub>*N*</sub> → 1 is the opposite extreme. [Full terminology](survey.md#distribution-terminology)

Each result carries one evidence label. **Kernel-verified**: the complete stated theorem is a Lean declaration that passed the kernel replay and axiom audit. **Lean-supported paper proof**: a written proof in which named steps are Lean declarations. **Paper proof**: a written argument only. **Finite certificate**: an exact computation of a finite statement. **Conditional**: depends on an unproved hypothesis (none of the five below). **External input**: a published theorem used as a black box, always named in the result's entry. Priority is provisional: we have not located these exact statements in the sources examined, and a failed search does not prove novelty. [Literature comparisons](../notes/reviewers.md#relation-to-prior-work)

### Theorem I. Polynomial images of Stoneham numbers

*Evidence: **Kernel-verified** (ST-11).* Let *b* ≥ 2 and *c* > 2 be coprime integers and put

```math
\alpha(b,c) = \sum_{j=1}^{\infty} \frac{1}{c^j \, b^{c^j}}.
```

For every nonconstant polynomial *P* with rational coefficients, the number *P*(α(*b*, *c*)) is normal in base *b*. The radix orbits of any finite list of distinct positive powers of α(*b*, *c*) are jointly uniformly distributed.

*Scope and prior work.* Bailey and Crandall proved normality of the generators α(*b*, *c*) themselves, which is the case *P*(*x*) = *x*. Mira Cult's public notes of 7 October 2026 state a more general polynomial-normality theorem with a power-saving discrepancy bound, which contains this theorem as the special case of equal parameters; their proof also uses a nonintegral algebraic tail. The contribution here is the complete kernel-checked proof of the stated case, together with the parameter-two results in Paper I. No priority is claimed. [Mira Cult, S08 Theorem 1.1](https://gist.github.com/Mira-acc/79be9a5d4aa54a9df41e702c4f3113ea/41b5a780f79f7bdd275cd96e7e310b000a897d35). For products of different generators the stronger hypotheses are stated in ST-11. [Lean: `coprime_polynomial_statement_checked`](../NormalityChecker/PeriodicPolynomialNormal.lean#L166) · [Joint powers](../NormalityChecker/PeriodicPolynomialNormal.lean#L170) · [Proof and hypotheses](../notes/phase13/composite-polynomials.md) · [ST-11](results.md#st-11) · Paper [I (v2.0)](../papers/01-stoneham-polynomials-v2/paper.pdf), whose predecessor [v1.1](../papers/01-stoneham-polynomials/paper.pdf) treats odd prime powers *c*

### Theorem II. A normality switch for valuation-weighted series

*Evidence: **Kernel-verified** switch (SY-02) and shifted-prefix denominators (SY-01); **Paper proof** for the rate (SY-16).* Let *b* ≥ 2 be a radix, *p* an odd prime not dividing *b*, and *t* the multiplicative order of *b* modulo *p*. Let *n*₁ < *n*₂ < … be positions that are multiples of *t* with *n*ₖ ≥ *k*², let *v*(*k*) be the exponent of *p* in *k*, and for an integer *s* ≥ 0 put

```math
X_s = \sum_{k=1}^{\infty} \frac{1}{p^{s \, v(k)} \, b^{n_k}}.
```

Then *D*<sub>*N*</sub>(*X*<sub>0</sub>) → 1, while *D*<sub>*N*</sub>(*X*<sub>*s*</sub>) → 0 for every integer *s* ≥ 1. The limits hold along every sequence of prefix lengths, with no upper bound on the growth of the positions.

*Binary cubic example.* Take *b* = 2, *p* = 3 and positions 2*k*³, so the coefficient of 2<sup>−2*k*³</sup> is 3<sup>−*v*(*k*)</sup>. The number *X*₁ is binary normal, and among its first *N* fractional parts the frequency in any half-open interval differs from its length by *O*(*N*<sup>−1/3</sup>). Lean verifies normality and the reduced denominator of every shifted rational prefix; the rate comes from a written complete-period argument. The same schedules give positive rational expansions whose limiting discrepancy is any prescribed number in [0, 1], at the uniform rate *O*(*N*<sup>−1/3</sup>) with explicit small coefficient denominators; the existence of numbers with prescribed limiting discrepancy is classical (Colebrook, Sigmund), and the rate and the arithmetic schedule are the contribution.

*The square.* *Evidence: **Paper proof** (OP-14), checked by independent AI reviews only.* For a fixed odd prime *p* not dividing *b* and positions *t k*<sup>*d*</sup> with *d* ≥ 3, every nonconstant rational polynomial of total degree at most two in the numbers *X*<sub>*s*</sub> of distinct positive orders *s* is normal. In particular the binary cubic example and its square are jointly normal. The proof shows that the limiting *p*-adic mass has no level set of positive measure and gives no effective discrepancy rate; it replaces the earlier explicit upper bound for the square, and the analogous statement for higher powers is open. Normal polynomial images of generators also occur in the normal-number rings of Kano–Shiokawa and Wagner, and Mira Cult's public notes treat polynomial images on exponential schedules; the valuation-weighted polynomial schedule is the new setting. [OP-14](results.md#op-14) · [Proof](../notes/phase19/nonlinear.md) · [Independent AI review](../notes/phase19/reviews/nonlinear.md) · Paper [VII](../papers/07-synthetic-expansions/paper.pdf), Section 7

[Lean: `discrepancy_switch`](../NormalityChecker/RetirementDenominator.lean#L436) · [Denominators](../NormalityChecker/RetirementDenominator.lean#L157) · [Proof](../notes/phase18/principal.md) · [SY-02](results.md#sy-02) · [SY-01](results.md#sy-01) · [SY-16](results.md#sy-16) · [SY-03](results.md#sy-03) · Paper [VII](../papers/07-synthetic-expansions/paper.pdf)

### Theorem III. Disjunctive but nonnormal multiplicative Lambert series

*Evidence: **Lean-supported paper proof** (CC-48).* Let χ be a nonprincipal real Dirichlet character and define *c*(*n*) as the sum of χ(*d*) over the divisors *d* of *n*. Put

```math
L_\chi = \sum_{n=1}^{\infty} \frac{c(n)}{2^n} = \sum_{m=1}^{\infty} \frac{\chi(m)}{2^m - 1}.
```

Then *L*<sub>χ</sub> is irrational, every finite binary word occurs in its binary expansion, and yet *D*<sub>*N*</sub>(*L*<sub>χ</sub>) → 1, so it is not normal. The gap is sharp: with δ = 1/2,

```math
1 - D_N(L_\chi) \asymp \frac{\log\log N}{(\log N)^{1-\delta}},
```

where *f* ≍ *g* means that each is bounded by a constant multiple of the other. For each fixed binary word containing a one, the number of occurrences in every window [*N*, *N* + *H*) with *N*<sup>*a*</sup> ≤ *H* ≤ *N* and *a* > 7/12 has order *H*/(log *N*)<sup>1−δ</sup> (the lower bounds extend to *a* > 0.53 using Kumchev's prime estimate). The paper proves the same for the general family of multiplicative functions supported on a set of primes of reciprocal-sum density δ in (0, 1), and *L*<sub>χ</sub> is transcendental when χ is odd.

*Scope and prior work.* For χ₄ and the digit one, Bailey, Borwein, Crandall and Pomerance (2004, Theorem 9.4) had already proved a stronger prefix asymptotic; the new content is short windows, all words, the exact gap order and the general multiplicative class. Lean verifies both directions of the finite binary discrepancy transfer and the arrival reindexing. The window counts and the transcendence are written deductions from published theorems (Shiu, Perelli–Pintz–Salerno, Montgomery–Vaughan, the Selberg sieve, Hamieh–Murty), listed in the registry entry and the manuscript's ledger. [CC-48](results.md#cc-48) · [Proof](../notes/phase17/multiplicative-lambert.md) · [Lean transfer](../NormalityChecker/Phase17DiscrepancyBounds.lean#L98) · Paper [VI](../papers/06-multiplicative-lambert/paper.pdf)

### Theorem IV. Zero or one on a finite prime support

*Evidence: **Kernel-verified** (LS-01).* Let *b* ≥ 2 and *s* ≥ 1 be integers, let *P* be a finite set of primes, and let *M*(*P*) be the set of positive integers all of whose prime factors lie in *P*, including 1. Put

```math
X = \sum_{m \in M(P)} \frac{1}{m^s \, b^m}.
```

If some prime in *P* does not divide *b*, then *D*<sub>*N*</sub>(*X*) → 0 and *X* is normal in base *b*. If every prime in *P* divides *b*, then *D*<sub>*N*</sub>(*X*) → 1. Thus *s* = 1 gives restricted logarithms, and *s* ≥ 2 restricted polylogarithms, with no intermediate behaviour.

*Scope.* The series has numerator 1 on the full support; rational polynomial weights are classified separately in MW-01 and can give intermediate limits. The limits hold along all cutoffs *N*, with no rate and no uniformity as *P* grows. The unrestricted series for ln 2, whose support is every prime, is not covered. [Lean: `unsigned_discrepancy_limit`](../NormalityChecker/UnsignedNormality.lean#L198) · [Proof](../notes/unsigned-finite-support.md) · [LS-01](results.md#ls-01) · [MW-01](results.md#mw-01) · Paper [II (v2.0)](../papers/02-localized-normality-v2/paper.pdf)

### Theorem V. Discrepancy under translation and addition

*Evidence: **Kernel-verified** (SY-04 for the translation identity, OP-01 for the addition spectrum); **Paper proof** for the quantitative realization (OP-02).* For every real *z*, every integer radix *b* ≥ 2 and every *N* ≥ 1,

```math
\max_{x} \left| D_N(x+z) - D_N(x) \right| = 1 - D_N(z),
```

where the maximum is over all real *x* and is attained at *x* = 0. Consequently the translations that preserve both limiting discrepancies for every *x* are exactly those *z* whose own discrepancy tends to 1.

For addition, three numbers α, β, γ in [0, 1] are the limiting discrepancies of *x*, *y* and *x* + *y* in radix *b* exactly when

```math
\max(0, \alpha + \beta - 1) \le \gamma \le 1 - |\alpha - \beta|.
```

Lean proves both necessity and sufficiency in every radix. Positive rational coefficients at cubic insertion positions realize every permitted triple, with error *O*(*N*<sup>−1/3</sup>) in all three coordinates at every prefix, uniformly in the triple for a fixed radix and retained prime; this rate is a written proof.

*Scope.* *D*<sub>*N*</sub> is the extreme discrepancy over half-open intervals. Complementation and rotation on the circle allow both signs of displacement and atoms at zero. The addition inequalities hold at every positive finite prefix, and the discrepancy is unanchored. [Lean: `sharp_translation`](../NormalityChecker/SharpTranslation.lean#L343) · [Proof](../notes/phase18/translations.md#the-exact-worst-case-change) · [SY-04](results.md#sy-04) · [Lean: `exact_addition_spectrum`](../NormalityChecker/AdditionSpectrum.lean#L1486) · [Proof and realization](../notes/phase19/addition.md) · [OP-01](results.md#op-01) · [OP-02](results.md#op-02) · Paper [X](../papers/10-discrepancy-arithmetic/paper.pdf)

More results, with their figures: the [detailed survey](survey.md#principal-theorems) (exact discrepancy of signed Stoneham expansions, resonance and the attainable spectrum) and the [curated result index](results.md).

## Classical targets status

None of the results in this repository, and none of the literature we know of, proves normality of ln 2, π, *e*, √2, φ or the Erdős–Borwein constant *E*. In the table, *μ* is the irrationality exponent and "transitions" are changes between adjacent binary digits.

| Constant | What is known | Where the methods stop | What is open |
| --- | --- | --- | --- |
| **ln 2** | Transcendental; the first *N* binary digits contain at least a constant times log *N* transitions. Shifted prefixes of the standard series have reduced denominators of exponential growth rate 1, and an exact two-stride identity lowers the rate to 1/2, which is optimal among finite dyadic logarithm identities. | Rational-orbit certificates need denominators of polynomial size. Every balanced algebraic trace source has denominator rate at least 5/12 ([CC-43](results.md#cc-43)), and a window–denominator barrier excludes the incomplete-orbit hypothesis ([CC-50](results.md#cc-50)). For the actual Taylor prefixes, the order of 2 modulo the surviving odd denominator grows faster than every polynomial in the cutoff ([OP-11](results.md#op-11)). | Normality; any bound *D*⁺ < 1, such as ≤ 0.9999. |
| **π** | Transcendental; at least a constant times log *N* binary transitions. BBP and Bellard shifts have exact denominator rates of 3/2 and 1. Legendre rounding gives odd-denominator rational models with linear windows at every large shift. | BBP extraction is position-local rather than low-denominator, and the same window–denominator barrier applies. | Normality; any bound *D*⁺ < 1. A distribution estimate for the orbits of the rational models. |
| ***e*** | Irrational and transcendental, with *μ* = 2. | Even *μ* = 2 with an explicit continued fraction forces only *O*(log *N*) transitions, which is sharp by Kempner's examples. | Normality; any bound *D*⁺ < 1. |
| **√2** | Algebraic of degree 2. At least order √*N* ones among the first *N* binary digits (Bailey–Borwein–Crandall–Pomerance, 2004), which is still density zero. | Closing the gap from density zero to positive density needs control of digit runs on a set of positive density. | Normality; any bound *D*⁺ < 1. |
| **φ** | Algebraic of degree 2, with the same √*N* limitation. *D*⁺(φ) < 1 exactly when a positive lower density of powers of two have a bounded least Zeckendorf index. | Bounding that index on a positive-density set. | Normality; that bounded-index property. |
| **Erdős–Borwein *E*** | Irrational (Erdős, 1948). Base-2 disjunctive (Captain Sude). For each fixed binary word and each *a* > 7/12, late windows *N*<sup>*a*</sup> ≤ *H* ≤ *N* contain a positive proportion of that word ([GF-127](results.md#gf-127), paper proof). The argument reconstructs Mira Cult's public claim 0002. Hence each binary digit has positive lower frequency, and *D*<sup>+</sup>(*E*; 2<sup>*s*</sup>) < 1 for each fixed *s* ≥ 1. Recorded on [BC-37](benchmarks/progress.md). | The proportion depends on the word. Column truncation at 16, column subsets of size ≤ 4, trigonometric certificates of degree ≤ 110 ([CC-49](results.md#cc-49)) and correlation orders ≤ 6 ([GF-28](results.md#gf-28)) still cannot certify normality. | Full normality and simple normality in base 2. |

*E*\*(4) is simply nonnormal in base 2 by the Lean-supported paper proof [GF-116](results.md#gf-116); that deficit belongs to the squarefree-index series. The ordinary value *E*(4) satisfies *D*<sup>+</sup>(*E*(4); 2) ≤ 1989/2000 by [GF-118](results.md#gf-118), and its binary simple normality remains open. The signed series *E*<sub>+</sub>(8) has the window law of [GF-128](results.md#gf-128), a paper proof, and its binary simple normality remains open. It is nonnormal in every power-of-two radix and simply nonnormal in base 256. The convergence statements [GF-88](results.md#gf-88), [GF-90](results.md#gf-90) and [GF-91](results.md#gf-91) give residual, phase and defect laws for the Taylor orbit of ln 2, the BBP series, the factorial series of *e* and the orbits of √2, √3 and φ. Normality of ln 2, π, *e*, √2 and φ, and every bound *D*<sup>+</sup> < 1 for them, remains open. Finite digit counts are finite measurements.

The later results on individual Taylor rows of ln 2 ([OP-13](results.md#op-13)) compute their discrepancies exactly but give no strict upper discrepancy bound for the whole orbit of ln 2. Finite computations cover initial segments only and are not asymptotic progress. The [50-constant benchmark progress table](benchmarks/progress.md), the [complete matrix](survey.md#classical-targets-status) and the [list of open problems](open-problems.md) give the sources and exact scopes. Normality of a logarithm restricted to finitely many primes (Theorem IV) does not imply normality of the unrestricted logarithm.

## Results by topic

The survey has five layers. A later layer uses earlier layers as hypotheses and keeps their scopes. Proofs stay in the linked notes, and each statement below carries the evidence label of its registry entry. The [flagship statements](#flagship-statements) are the sharpest conclusions now on the front page. The family table and the one-sentence list that follow keep every earlier family.

### Arithmetic representations

An arithmetic representation fixes the series, the source sites and the corrections that can change a digit. Stoneham numbers, localized logarithms, multiplicative Lambert series and synthetic insertions are Theorems [I](#theorem-i-polynomial-images-of-stoneham-numbers)–[V](#theorem-v-discrepancy-under-translation-and-addition). The Lambert values in the flagship statements are *E*(2), *E*(4), *E*\*(4) and *E*<sub>+</sub>(8). Summing the reciprocals of 4<sup>*n*</sup> − 1 gives *E*(4): its binary expansion has positive lower frequency of both 01 and 10, and Lean checks the passage from the sieve and the coefficient mean to those digits ([GF-113](results.md#gf-113)). [Phase 31 sieve](../notes/phase31/lambert-reciprocal.md) · [Lean carry](../NormalityChecker/LambertTransitionWindows.lean)

Continued fractions with partial quotients in {1, 2} are the cap-two representation. There is a computable transcendental *x* of this form such that every real algebraic over ℚ(*x*) and transcendental over ℚ is normal in every integer base. The paper proof uses the Fourier-decay theorem of Baker and Banaji and a computable choice of one path through the cylinders ([GF-94](results.md#gf-94)). [Proof and analytic input](../notes/phase30/arithmetic-applications.md) · [Independent reconstruction](../notes/phase30/reviews/cap-two-normality.md)

### Convergence dynamics

Two lower rational expansions of one real can force a binary pattern. Either expansion alone allows that pattern to be absent. A lower frequency from one frontier and an upper frequency from the other force the word 100 to occur with limiting frequency 1/5. The finite decoder states how far to look ahead and how unresolved positions are counted. This is the kernel-verified coupling [GF-87](results.md#gf-87). The block [GF-84](results.md#gf-84)–[GF-92](results.md#gf-92) contains the innovation bounds, the Taylor residuals of ln 2, the BBP and factorial phase laws, the quadratic ground-return defects, and a correction-free Stoneham control. Those phase laws leave the digit distributions of ln 2, π, *e*, √2 and φ open. [Statements](#convergence-frontiers) · [Proof and examples](../notes/phase30/convergence-dynamics.md) · [Lean theorem](../NormalityChecker/CoupledInnovationCertificate.lean) · [Convergence atlas](atlas/CONVERGENCE_SCHEMA.md)

### Information and distribution transfer

For each observation radix, collisions of long innovation words bound intrinsic digit entropy when the correction information per digit tends to zero. The maximal collision exponent then gives normality in that radix. [Proof, arithmetic controls and counterexamples](../notes/phase31/entropy-transfer.md) · [Finite information bounds in Lean](../NormalityChecker/InnovationInformation.lean)

For *e*, factorial carries change Shannon entropy by at most log 2 and collision probability by at most a factor two ([GF-110](results.md#gf-110), Lean-supported paper proof). An exceptional set of mass ε adds at most ε to the square root of collision probability, and the coefficient two on the exceptional exponent is sharp ([GF-122](results.md#gf-122)). A positive collision exponent for the rational factorial blocks remains open, and with it any digit law for *e* from this transfer. [Statements](#factorial-carries-and-collision-transfer)

### Constraint synthesis

Two observations of one binary expansion can force a pattern that either observation permits the expansion to avoid. A lower bound on the frequency of the digit 1 and an upper bound on visits to a central interval together force a positive lower frequency of 1111. The proof gives the finite-prefix error and a counterexample for each hypothesis alone ([GF-77](results.md#gf-77), kernel-verified). [Proof and sharp examples](../notes/phase29/distributional-constraint-synthesis.md) · [Lean statement](../NormalityChecker/ConstraintSynthesis.lean) · [Phase 29 checkpoint](../notes/phase29/README.md)

### Intrinsic classification

The classification step turns a carry inequality or a sieve bound into a property of the number.

- *E*\*(4) is simply nonnormal in base 2, and the ternary series *S*<sub>3</sub> is simply nonnormal in base 3. Lean checks the carry cost. The count is a written Mertens argument ([GF-116](results.md#gf-116), [GF-117](results.md#gf-117)).
- *D*<sup>+</sup>(*E*(4); 2) ≤ 1989/2000. Binary simple normality remains open ([GF-118](results.md#gf-118)).
- Every fixed binary word has positive lower frequency in *E*(2) and in *E*<sub>+</sub>(8) on the windows of [GF-127](results.md#gf-127) and [GF-128](results.md#gf-128). The ordinary proof reconstructs Mira Cult's public claim from published short-interval inputs. Simple normality remains open. The benchmark row is [BC-37](benchmarks/progress.md).
- A uniformly computable sequence of algebraically independent cap-two continued fractions generates a computably presented real closed field of countably infinite transcendence degree, and every transcendental element of that field is absolutely normal. The construction is a paper proof from published Fourier decay ([GF-101](results.md#gf-101)). Eligible tuples in a selected field of this kind have the joint rate of [GF-126](results.md#gf-126). A kernel theorem gives joint equidistribution for suitable field tuples, including distinct nonconstant monomials in the generators. [Field construction](../notes/phase31/cap-two-fields.md) · [Rate](../notes/phase33/cap-two.md) · [Lean: `jointUniform_monomials`](../NormalityChecker/CapTwoJointWeyl.lean#L75) · [Phase 33 checkpoint](../notes/phase33/README.md) · [Phase 31 checkpoint](../notes/phase31/README.md)

The table that counts the registered results of each family by evidence label is on the [README](../README.md#results-by-topic); the family survey links lead to the full proofs and notes.


The families in one sentence each:

- **Stoneham polynomial images and products.** Polynomials, powers and products of Stoneham numbers are normal under stated coprimality hypotheses; products on different prime axes have an upper discrepancy of at most 4/11 + 2.85 × 10⁻¹⁰, with ordinary normality open ([ST-32](results.md#st-32), [ST-35](results.md#st-35)). [Proofs and notes](survey.md#stoneham-polynomial-images-and-products)
- **Localized logarithms and polylogarithms.** Theorem IV, joint uniformity on a full support, and the exact discrepancy formula when one prime is off the radix ([LS-02](results.md#ls-02), [LS-03](results.md#ls-03)). [Proofs and notes](survey.md#localized-logarithms-and-polylogarithms)
- **Polynomial weights and masked supports.** A complete classification of rational polynomial weights on the full support, and bounds for masked supports ([MW-01](results.md#mw-01)). [Proofs and notes](survey.md#polynomial-weights-and-masked-supports)
- **Cyclotomic resonance.** A cyclotomic test decides normality of finite rational combinations of Stoneham-type components and yields nonnormal sums of normal numbers in every radix ([CR-01](results.md#cr-01)). [Proofs and notes](survey.md#cyclotomic-resonance-and-signed-expansions)
- **Exact discrepancy and spectra.** For signed Stoneham expansions the asymptotic discrepancy is the upper density of zero-phase shells; rational translation multiplies it by the discrepancy of the rational orbit; the attainable values are the radix values of suffix-maximal binary words ([DS-01](results.md#ds-01), [DS-03](results.md#ds-03), [DS-04](results.md#ds-04)). [Proofs and notes](survey.md#iii-exact-discrepancy-and-resonance)
- **Rational-orbit certificates, coverage and rigidity.** Normality from rational orbit models on most blocks, discrepancy bounds from partial coverage, rigidity of overlapping smooth models, and undecidability of recognizing binary normality for digit-oracle programs ([AC-01](results.md#ac-01), [AC-02](results.md#ac-02), [AC-03](results.md#ac-03), [AC-11](results.md#ac-11)). [Proofs and notes](survey.md#rational-orbit-certificates)
- **Classical constant arithmetic.** Reduced denominators of shifted series for ln 2, π, *e* and arctangents, with no normality claim ([CC-01](results.md#cc-01), [CC-02](results.md#cc-02)); Theorem III and the Erdős–Borwein limits ([CC-48](results.md#cc-48), [CC-49](results.md#cc-49)). [Proofs and notes](survey.md#classical-constant-arithmetic)
- **Synthetic expansions and translations.** Theorems II and V, cubic expansions with prescribed limiting discrepancy, and Liouville numbers with any prescribed limit ([SY-03](results.md#sy-03), [SY-05](results.md#sy-05)). [Proofs and notes](survey.md#iv-designing-the-distribution-through-rational-insertions)
- **Arithmetic of discrepancy and unrestricted prime support.** The addition spectrum and the discrepancy pseudometric ([OP-01](results.md#op-01), [OP-05](results.md#op-05)); an exact prime-power grid in a complete rational orbit ([OP-08](results.md#op-08)); a binary series retaining every odd prime that is normal and Liouville with *D*<sub>*N*</sub> = *O*(1/log *N*) ([OP-09](results.md#op-09), paper proof); and normality of the cubic number and its square (Theorem II). [Proofs and notes](survey.md#v-arithmetic-operations-and-all-prime-support)
- **Arithmetic generating functions and transfer.** Sparse linear-, polynomial- and logarithmic-mass coefficient transfer into *K*<sub>*b*</sub> ([GF-01](results.md#gf-01), [GF-13](results.md#gf-13)); universal simple-nonnormality dichotomy in *K*<sub>*b*</sub> (*b* ≥ 3), non-2-normality in *K*<sub>2</sub>, oriented-tail digit-frequency laws, explicit lower binary digit frequency 1/40000 for *E*<sub>2</sub><sup>2</sup>, and rational-scaling symmetry including (*a*/*d*)Θ<sub>3</sub>(1/2), (1/7)Θ<sub>3</sub>(1/3), (*a*/113)*E*<sub>10</sub> and (*a*/2)*E*<sub>*b*</sub><sup>2</sup> ([GF-19](results.md#gf-19), [GF-20](results.md#gf-20), [GF-29](results.md#gf-29), [GF-30](results.md#gf-30)); exact base-*b* digits, iterated derivatives *D*<sup>*j*</sup> and sharp discrepancy gaps for Euler's powers *E*<sub>*b*</sub>, *E*<sub>*b*</sub><sup>2</sup>, *E*<sub>*b*</sub><sup>3</sup> ([GF-03](results.md#gf-03), [GF-04](results.md#gf-04), [GF-16](results.md#gf-16), [GF-17](results.md#gf-17)); exact radix-dependent leading constants across all bases *b* ≥ 2 for *L*<sub>χ</sub>(*b*), *E*<sub>*b*</sub><sup>2</sup> and **every** positive definite integral binary quadratic form Θ<sub>*Q*</sub>(1/*b*), including all non-fundamental and imprimitive forms ([GF-05](results.md#gf-05), [GF-06](results.md#gf-06), [GF-12](results.md#gf-12), [GF-21](results.md#gf-21), [GF-31](results.md#gf-31)); universal base-*b* disjunctivity of character Lambert series and simple nonnormality with *D*<sup>−</sup> > 0 for dense cubic-character *L*<sub>±</sub>(2<sup>*k*</sup>) in dyadic construction radices ([GF-22](results.md#gf-22), [GF-31](results.md#gf-31)); the kernel-verified higher-order radix-power tower *K*<sub>*b*<sup>*k*</sup></sub> \ *K*<sub>*b*</sub> (*L*-normality iff *b*<sup>*L*</sup> ∣ *k*, universal bound *D*<sup>+</sup> ≤ 2/*b*<sup>*L*</sup>) and reciprocal laws including all-base *L*-normal nonnormal reciprocals, dense convergent reciprocal discrepancies and anchored non-tetration normal reciprocals with *O*((ln *N*)<sup>−*A*</sup>) ([GF-23](results.md#gf-23), [GF-26](results.md#gf-26), [GF-29](results.md#gf-29), [GF-34](results.md#gf-34)); Mahler's *X*<sub>*b*</sub> (2-automaticity mod 2<sup>*L*</sup>, signed Thue–Morse reciprocal 1/*X*<sub>*b*</sub> ∉ *K*<sub>*b*</sub>), carry-cancellation gauge complexity, partition/NAF walls, and *E*/*E*<sub>+</sub>/ln 2 correlation and BBP-band laws ([GF-08](results.md#gf-08), [GF-27](results.md#gf-27), [GF-28](results.md#gf-28), [GF-32](results.md#gf-32), [GF-35](results.md#gf-35)); and irrationality of *C*<sub>*s*</sub>(2)<sup>2</sup>, full-range multivariate effective rates (*d* ≥ *r* + 1), and explicit optimal μ = 2 all-prime polynomial-normal series at *n*<sub>*j*</sub> ≍ *j* √(log *j*) ([GF-10](results.md#gf-10), [GF-11](results.md#gf-11), [GF-14](results.md#gf-14), [GF-15](results.md#gf-15), [GF-24](results.md#gf-24), [GF-25](results.md#gf-25), [GF-33](results.md#gf-33)). The front-page flagships in this family are the fixed deficit for *E*\*(4) ([GF-116](results.md#gf-116), [GF-117](results.md#gf-117)), the joint cap-two rate ([GF-126](results.md#gf-126)), the word laws for *E*(2) and *E*<sub>+</sub>(8) ([GF-127](results.md#gf-127), [GF-128](results.md#gf-128)), the bound 1989/2000 for *E*(4) ([GF-118](results.md#gf-118)), the convergence block [GF-84](results.md#gf-84)–[GF-92](results.md#gf-92), and the factorial and collision transfers ([GF-110](results.md#gf-110), [GF-122](results.md#gf-122)). [Flagship statements](#flagship-statements) · [Proofs and notes](survey.md#vi-arithmetic-generating-functions-and-coefficient-transfer)

## Open problems and limitations

The following are **not** proved here. [Full list with partial results](open-problems.md)

- Normality of ln 2, π and *e* in any base, and any asymptotic discrepancy bound strictly below one for them.
- Full normality of the product of the binary Stoneham numbers with parameters 3 and 5; its upper discrepancy is at most 4/11 + 2.85 × 10⁻¹⁰.
- Ternary normality of the standard binary Stoneham constant; only superlinear word complexity is known.
- Rational functions of Stoneham numbers, and polynomials in several independent Stoneham numbers beyond a unique leading monomial.
- Historical novelty of the results and independent expert review of every written proof.
- Simple normality of *E*(2), *E*(4) and *E*<sub>+</sub>(8). The convergence and factorial certificates likewise leave open every digit-frequency law for ln 2, π, *e*, √2 and φ ([GF-88](results.md#gf-88), [GF-90](results.md#gf-90), [GF-91](results.md#gf-91), [GF-110](results.md#gf-110)).

## Reading paths

- **New to normal numbers:** [a guided tour](guide-newcomers.md) of normal numbers, Stoneham numbers and what the theorems add.
- **Flagship digit laws and the five layers:** the [flagship statements](#flagship-statements), the [layer survey](#results-by-topic) and the [Phase 33 checkpoint](../notes/phase33/README.md). The [50-constant benchmark](benchmarks/progress.md) records which classical statuses those laws change.
- **Checking a theorem:** [how to check a theorem](guide-mathematicians.md), from its statement through the written proof, literature and manuscript. Each v2 manuscript has a `VERIFICATION.md`, a `LEDGER.md` and a reviewer packet under `submission/`.
- **Stoneham numbers and polynomial images:** Theorem I, Paper [I](../papers/01-stoneham-polynomials-v2/paper.pdf), Paper [VIII](../papers/08-stoneham-product-orbits/paper.pdf) on products, and the [ST survey](survey.md#stoneham-polynomial-images-and-products).
- **Localized logarithms and weights:** Theorem IV, Paper [II](../papers/02-localized-normality-v2/paper.pdf) and the [LS and MW surveys](survey.md#localized-logarithms-and-polylogarithms).
- **Discrepancy, signed expansions and prescribed limits:** Theorems II and V, Paper [VII](../papers/07-synthetic-expansions/paper.pdf) on synthetic expansions and the quadratic images, Paper [X](../papers/10-discrepancy-arithmetic/paper.pdf) on translation, addition and rational operations, and Paper [III](../papers/03-signed-resonance-v1.2/paper.pdf) on signed expansions.
- **Analytic number theory and Lambert series:** Theorem III and Paper [VI](../papers/06-multiplicative-lambert/paper.pdf).
- **Classical constants and limitations:** Papers [IV](../papers/04-arithmetic-certificates-v2/paper.pdf), [V](../papers/05-classical-denominators-v2/paper.pdf) and [IX](../papers/09-erdos-borwein-note/paper.pdf), and [open problems](open-problems.md).
- **Lean reviewers:** [how to audit a formal statement](guide-formal-review.md), its definitions, axioms and correspondence with the mathematics, and the [declaration directory](theorems.md).

[Documentation hub](README.md) · [Purpose and applications](RESEARCH_PURPOSE_AND_APPLICATIONS.md) · [Standing objectives](research-objectives.md) · [Benchmark progress](benchmarks/progress.md) · [Diagnostic corpus](benchmarks/diagnostic-corpus.md) · [Curated result index](results.md) · [Detailed survey](survey.md) · [Figures](figures.md) · [Framework and proof dependencies](framework.md) · [Research notes](../notes/results.md) · [Research history](history.md) · [Publication roadmap](publication-roadmap.md)
