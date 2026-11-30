# Phase 28 Track B adversarial review

**Verdict: REPAIR REQUIRED.** Findings: **0 Critical, 2 Major, 3 Minor**. I found no fatal defect in the B1–B2 construction or in the computable normality and uniform Diophantine conclusions of Theorem B3.1. Two substantive assertions outside those construction proofs require correction: periodic continued fractions are not known to be nonnormal in integer bases, and the literature audit conflates constants not extracted here with non-effective constants.

This is an AI adversarial review. **Cross-model review is not independent human peer review.** The mathematical conclusions below are paper-proof checks, not kernel verification.

## Scope and execution evidence

Reviewed `notes/phase28/effective-algebraic-normality.md` and all of `scripts/phase28_algebraic_normality.py`, together with the relevant referenced GF-63 argument and audit. Line references below refer to the audited note. Only this review file was intentionally written; no source, registry, manuscript, or git-state changes or commits were made.

Audited input SHA-256 digests:

```text
effective-algebraic-normality.md
45bf567a91439858a5d9d84a546142f96f8224254cef08959aed42ef86e13920
phase28_algebraic_normality.py
f2539b52f26a2f365b0d30aea32c5d9411fcc32f1cc60010af7f5a6dad750063
```

Ran the requested command directly in native Windows PowerShell, using Python **3.13.13**, with no WSL:

```powershell
python -B scripts/phase28_algebraic_normality.py
```

- First execution: exit **0**, full process wall time **6.676 seconds**; prototype measurement `elapsed_ms=1459 peak_traced_bytes=1440377`.
- A second execution captured stdout in memory and mechanically compared its deterministic prefix against the note's final transcript: **37 actual lines, 37 expected lines, exact string equality True**. Exit **0**, empty stderr, full process wall time **6.589 seconds**; prototype measurement `elapsed_ms=1367 peak_traced_bytes=1440377`.
- The final measurement line is deliberately nondeterministic. Its difference from the note's `1418 / 1440187` measurement is not a failure.
- The script's AST audit passed. An independent AST traversal found **zero float/complex constants and zero forbidden-name references**. Inspection also confirms rational rather than integer/integer true division in the certificate calculations; timing and traced-memory calls occur only in `main()`.
- Additional in-memory exact checks verified the three-state transfer/word identities at orders `2s=1`, lengths **2, 3, 4**, for **all M=4,7,11**; the period-four quadratic identities for both extremal tails at each cap; and the small prime-power square-root counts and exponent inequalities, including the prime two. These are supporting finite checks; the general arguments are assessed below.

## Major findings

### Major 1 — Unsupported nonnormality assertion for periodic continued fractions

**Location:** B4.1, line 355; related parenthesis in B3.2, line 238.

The sentence “No periodic continued fraction is normal” is not an established theorem about integer-base normality. Periodic simple continued fractions represent quadratic irrationals. Their base normality is a classical open problem; continued-fraction periodicity does not imply base-digit periodicity. Likewise, “in particular every normal” cannot be inferred from nonperiodicity in line 238.

This does not undermine the finite prototype or the proved strict bound for nonperiodic points. It does invalidate the stated reason for dismissing the periodic extension of the selected prefix. A finite prefix also admits many different infinite continuations, so it cannot decide normality at all.

**Repair:** replace the line-355 conclusion with the precise statement that the prototype certifies only finitely many local moments and establishes no infinite-base normality or nonnormality. The all-4 infinite continuation is quadratic, and its integer-base normality is not settled by this calculation. At line 238, retain the statement for nonperiodic continued fractions and replace the parenthetical with “in particular the transcendental points constructed in B1–B2,” or delete it.

For context, [Queffélec's primary survey](https://arxiv.org/pdf/math/0608249), introduction, and [Hochman–Shmerkin's primary paper](https://math.huji.ac.il/~mhochman/preprints/normality.pdf), introduction, explicitly discuss the unresolved normality of familiar quadratic irrationals.

### Major 2 — The literature audit overstates non-effectivity

**Location:** B3.3, line 338; B5.1, especially line 392 and the categorical “Non-effective” descriptions.

The note repeatedly moves from “we have not obtained explicit rational constants” to an assertion that the cited methods are non-effective and require replacing non-effective steps. Those are different mathematical claims. In particular, the [Baker–Banaji primary text, section 1.2, immediately after Corollary 1.5](https://arxiv.org/html/2401.01241v2#S1.SS2) expressly says that its exponent can be made explicit for a particular CIFS by following the proof, although it does not supply a general formula. That statement directly conflicts with a blanket portrayal of that paper's estimates as non-effective.

The passage concerns Theorem 1.4/Corollary 1.5; it does not by itself supply all constants for the analytic self-conformal theorem, all algebraic branches, or this repository's selection algorithm. Thus this finding neither proves a computable cap of 2 nor refutes the B1–B2 results. It does require a narrower and better-supported description of the remaining work.

**Repair:** use “explicit computable rational constants have not been extracted and verified in this work” unless a primary-proof audit identifies an actual obstruction to computability. Separate a missing formula, a quantitative bound with unspecified constants, and a genuinely non-effective existence argument. Identify exactly which theorem and dependency need effectivizing before making a stronger claim. Keep the priority statement provisional.

The corresponding [Algom–Rodriguez Hertz–Wang primary text](https://arxiv.org/html/2306.01275v2) also proves quantitative spectral/renewal estimates and an effective equidistribution theorem in the quantitative sense. That terminology alone establishes neither computable constants nor their impossibility; the distinction must be preserved.

## Minor findings

### Minor 1 — The claimed no-41/no-14 dimension exclusion lacks its certificate

**Location:** Theorem B3.1 opening, line 250.

The assertion that forbidding `41` or `14` drops dimension below `3/4` has no supplied two-state upper certificate, derivation, or published source in the audited pair of files. The certificates for `no-44` and the three-state palindrome shifts do not establish it. I found no counterexample: a separate floating-point transfer iteration for `no-41` suggested pressure below one at `s=3/4`, approximately `0.9983775`, but this diagnostic is **not a certificate**.

**Repair:** add an exact upper certificate for the appropriate two-state operator and explain the reversal deduction for the other forbidden pair, or remove this preliminary assertion. The positive three-state construction does not depend on it.

### Minor 2 — Spell out joint coefficient elimination in real-root enumeration

**Location:** B2.1, final part of line 188.

The field-operation construction is sound, but “eliminate finitely many algebraic coefficients” needs a joint-extension qualification. Taking norms in a tensor product of independently presented coefficient fields can give the identically zero polynomial through an inconsistent conjugate component. For example, if the actual coefficients involve `a=sqrt(2)` and `b=-sqrt(2)`, the polynomial `(a-b)(Z+1)` is nonzero at the actual embedding, but an independent tensor product also has components with `a=b`.

**Repair:** state that elimination is performed in the finite field extension containing the actual coefficient tuple, with its embedding selected using exact equality and value isolation. An alternative elementary completion is to use Sturm arithmetic over the already computably ordered field to determine the number of distinct real roots, then enumerate valid element codes and test polynomial vanishing until that number of distinct roots has been found. Real closedness guarantees termination. This supplies the claimed enumeration without a zero-resultant shortcut.

### Minor 3 — Sample complexity constants do not fix the first enumerated test

**Location:** B4.2, line 372.

The reported bit lengths are verified for the five displayed branches and the specified majorants. They do not, without an enumeration convention or a universal minimization argument, imply that “the very first active test i=1” has the same lower-bound scale. The note's independent-certificate enumeration does not specify which description occupies that index; different affine slopes and descriptions change the constants.

**Repair:** phrase the numerical horizon as an example for the displayed affine test, or explicitly choose that test first and derive its cutoff from its actual `C_g`, `eta_g`, and `K_i`. The conclusion that the given infinite algorithm is impractical remains supported.

## B1 reconstruction and checks

### B1.1 — Block measure, Frostman bound, transfer certificates

The even-word determinant sign and `p q' = -1 mod q` are correct. Matrix multiplication gives `q(au)=q(a)q(u)+q'(a)p(u)`, hence the asserted denominator upper bound. The integer-root floor construction gives strictly positive rational block probabilities below `(q+p)^(-2s)`; its search halts from `Sigma>1`. Multiplying these inequalities proves `w(a)<=q(a)^(-2s)` for block prefixes.

Stopping at the first block denominator at least `R` gives `R<=q<B_*R`. The interval-length lower bound and disjoint interiors give both the partition-size bound and the Frostman constant **`C_F=2 B_*^2+2`**. At most two stopping intervals cross the endpoints of a tested interval. Rational endpoints have zero mass. Conditioning on a stopping word leaves the same unread block law.

The transfer-operator reversal identity is correct. The first and second Chebyshev derivative bounds have the right scaling from `[-1,1]` to `[0,1]`. The displayed derivative of `y^(2s)h(y)` and the `a^(-3)` majorant are correct for `1/2<=s<1`. The grid chord error includes both the transfer term and `lambda h`.

`weight_interval()` brackets the power by adjacent scaled integers using integer `Q`-th powers; `transfer_grid()` rounds in the safe direction at every summand. The successful rational margins establish the caps **M=11, s=93/100, L=220** and **M=7, s=22/25, L=84**. These certify block sums and the resulting measure, not an execution of the infinite selector.

The convergent/best-approximation argument includes `q=1` and the repeated initial denominator by selecting the last eligible convergent. In the unimodular basis, nonzero coefficients must have opposite signs under `0<q<q_(n+1)`, except for a positive multiple of the first basis vector; the two errors then cannot cancel. Thus the strict `1/(M+2)` bounds hold for every positive integer denominator.

### B1.2–B1.3 — Algebraic branches and resultants

The finite factor search by mixed-radix substitution is effective: a true factor has bounded coordinate degrees, its encoding has no collisions, and candidate divisors are checked after decoding. The leading-coefficient/discriminant certificates really are on **closed** cylinders, so ordered real roots persist through the endpoints. The rational nonroot subdivision handles rational roots.

The two-denominator transport argument preserves irreducibility: the highest original active-degree term rules out an introduced denominator factor, and the leading transported active coefficient cannot vanish identically without a vertical factor. The discriminant/product-of-root-differences formula gives exactly the stated exponent `|a|^(2-d)` and the denominator power `binom(d-1,2)`.

All three implicit derivative formulas are correct, including

```math
G_Y g'''=-[G_{ttt}+3G_{ttY}g'+3G_{tYY}(g')^2+G_{YYY}(g')^3
                 +3(G_{tY}+G_{YY}g')g''].
```

Their absolute-value recursion supplies rational uniform upper bounds. No nonvanishing second derivative is assumed.

`E=Res_Y(G,G_t)` is nonzero by irreducibility and the strict active-degree drop. Its product formula gives `D_0` as stated. Complex factorization yields the real sublevel cover; using `D_1>=1` and `s<1` gives the precise excised-mass constant. The degree-zero case is covered by `D_1=max(1,D_0/|E|)` and `k_g=1`.

Padding the second resultant argument to formal degree `e_*` gives `R(t,0)=a^(e_*-e_A)E(t)`, including degree drops. The selected coefficient and its `delta_g` stay nonzero at both signs of the small level. The Sylvester determinant bounds the active degree by `(d+e_*) deg_t G`, hence **`r_g=1+(d+e_*)deg_t G`**, including isolated components.

### B1.4 — Elementary Kloosterman bound and tangent strips

I reconstructed the elementary bound rather than treating the finite script as its proof. At an odd prime, the fourth moment counts equal sums and reciprocal sums; zero sum contributes `(p-1)^2`, and a nonzero sum determines the product, allowing at most two ordered pairs. Unit-rescaling orbits then give the claimed `2p^(3/4)` bound. The degenerate coefficient cases and `p=2` are harmless.

For primitive modulus `p^k`, `k>=2`, writing a unit as `x_0+p^(k-m)y`, `m=floor(k/2)`, kills the higher inverse terms modulo `p^k`. Orthogonality forces `v x_0^2=w mod p^m`. If exactly one coefficient is a unit, there are no solutions; otherwise there are at most two roots at odd primes and four at two. Lifting gives the stated `2p^(k-m)` or `4p^(k-m)`. The inequality `k-m<=3k/4` holds already at `k=2,3`. Removing a common valuation gives exactly `gcd(v,w,q)^(1/4)`. The extra factor at two is allowed once by `2 tau(q)` after CRT. The all-zero reduced case is bounded trivially. I found no prime-two or low-prime-power exception.

The sinc majorant, support of its triangular transform, completion with a real slope twist, and the divisor sum over nonzero vertical frequencies yield the displayed slanted-strip count and constants. The zero-slope inverse-residue bijection gives `H_0+1` directly.

The restricted-measure large-sieve estimate is valid: its quadratic integral is bounded using Frostman and the compactly supported transform, and the derivative integral uses the second-cylinder diameter. Cauchy–Schwarz in the second-word sum cancels the required `Delta^(-1/2)` factor. The stated constant is conservative.

The frequency displacement and the three bin thresholds follow from the stated `D` terms. Twice differentiating the inverse-square-root boundary uses `g'''` and `(g'')^2`, giving exactly the displayed **`|F_q''|<=S_2/q`**. Tiling sign components into windows of length `ceil(q^((2+rho)/3))` includes singleton and zero-curvature cases. Even expansion parity gives injectivity from words into allowed arithmetic pairs.

Prime by prime, `(j+1)^2<=binom(j+3,3)` proves `tau(q)^2<=d_4(q)`. Counting quadruple products bounds its sum by `U(1+log U)^3`. The fourth logarithmic power and its absorption with epsilon `m_B/8` are valid; no logarithm is silently dropped.

After multiplying by `T^(1-s)`, the two exponents are **`-m_A`** and **`-m_B`**. The verified margins are `(1/200,11/5000,13/30000)` at M=11 and `(1/100,7/2000,1/750)` at M=7, ordered as `(m_lin,m_A,m_B)`. Log absorption followed by the square root explains `m_B/4` in `eta_g`. The rational `X_0` and `C_g` cover both small and large frequencies. The optional affine/horizontal argument is consistent and is not required for recognizing arbitrary algebraic branches.

### B1.5 — Effective selection and the two limits

Expansion of the Weyl square gives the stated `K_i/N`; its geometric-series majorant is safe. Both conditional tail cutoffs divide by the actual positive rational conditioning weight. Finite quadrature aligns test prefixes before using their active/inactive definitions, so a rational shared endpoint cannot accidentally activate a different branch. Root-isolation and trigonometric errors fit the stated budgets.

The child-expectation search terminates from the weighted-average identity and the strict budget gap. Crucially, the limit is taken **first for a fixed finite subsum**, continuous at the selected irrational point, and only then through increasing subsums. This proves `Psi(x)<=1` without interchanging an infinite potential with a point limit. Square-subsequence interpolation proves all Weyl tests. The polynomial tests first establish transcendence, after which minimal-polynomial localization covers all claimed algebraic branches. I found no circular regularity assumption.

## B2 reconstruction and checks

### B2.1 — Computably presented real closed fields

The real algebraic closure inside R is a field, and transitivity of algebraicity makes it closed under real roots of nonzero polynomials over it. Countability, density, inclusion of the real algebraic numbers, and the stated transcendence degrees follow.

Transcendence/algebraic independence makes evaluation of the rational function field injective. Distinct normalized primitive irreducible relations cannot share a specialized root. Equal relations can be compared by ordered root indices on a common safe prefix box. Rational value enclosures then decide ordering once equality has been excluded. Constant algebraic codes are included, and their classification is correct because irreducibility of a rational algebraic minimal polynomial persists under a purely transcendental extension.

For `+`, `-`, and `*`, Cayley–Hamilton in the finite tensor algebra supplies a nonzero monic relation even when the two inputs are algebraically dependent. A nonzero irreducible input has nonzero constant coefficient unless it is `Y`, so the reciprocal relation handles `/` after exact denominator testing. Factoring, square-free reduction, and isolating the actual output give effective operation codes. Real-root enumeration is valid with the joint-extension/Sturm clarification in Minor 2. Equality allows removal of duplicate codes and an ordinary computable presentation.

### B2.2 — Product measure and every-fiber uniformity

The countable product is determined by finite rational cylinder masses. All integrals used by a finite retained sum are finite-coordinate integrals. Candidate resolutions are dovetailed, so a box containing a zero cannot stall enumeration.

Condition 1 gives common root, discriminant, and `G_Y` bounds over the **entire closed box**. Condition 2 prevents the leading active-resultant coefficient from degenerating at any parameter fiber and supplies a common `D_1`, degree, and sublevel exponent. Condition 3 supplies a common nonzero level-resultant coefficient and hence common `delta_g`. The formal degree bound supplies common `r_g`. Consequently `M_g`, `L_g`, `L_g^(3)`, `D_1`, `delta_g`, `r_g`, `C_g`, and `eta_g` are uniform over every parameter in the box, including fibers where factorization or affine/nonlinear character changes. Specialized irreducibility is never needed.

Fubini/Tonelli then integrates the identical active-fiber moment bound. The unnormalized product-box mass is at most one, so no exponent or cap is lost. Parameter derivatives supply the multivariate quadrature bounds.

### B2.3 — Schedule, independence, and coverage

The triangular schedule extends every coordinate indefinitely. For each fixed finite subsum, all coordinates it uses therefore have shrinking conditioning cylinders. Rational product weights, finite-coordinate quadrature, and the same strict-budget argument give a uniformly computable sequence. No infinite-dimensional quadrature or convergence-rate assumption is used.

**The proposed objection to line 210 does not hold.** Write

```math
P(t,v)=c_d(v)t^d+...+c_0(v), \qquad d>=1, \quad c_d\ne0.
```

For the empty active word and `F=Y-P`, both `E` and `R(t,v,0)` are `-P_t`. Their highest t-power coefficient is **`-d c_d(v)`**, a nonzero polynomial in strictly lower-indexed variables. It is the coefficient, not the entire derivative polynomial, that must exclude the active variable. The examples `t^2+X_1` and `X_1 t^2+...` give `-2` and `-2X_1`. The induction hypothesis makes that coefficient nonzero at the selected lower tuple. Shrinking only parameter prefixes certifies conditions 2 and 3; condition 1 is automatic. The active value P is then tested for absolute normality and cannot be zero. This is a well-founded induction, including the degree-one and constant-resultant cases.

Once independence is proved, the regularity polynomials of an arbitrary algebraic element do not vanish at the selected tuple. Fixing a safe active word and then shrinking parameter boxes makes all three conditions pass. Every algebraic element over a field generated by the countable sequence uses only finitely many generators in its defining relation. Taking any subfamily preserves the field property; the note correctly restricts effective enumeration to computably enumerable lists of indices.

## B3 reconstruction and checks

The architectural thresholds follow by eliminating beta: the linearization and main-term inequalities force `alpha<s-1/2`; the tangent error forces `alpha>3(1-s)/(2(1-rho))`. This gives `13/14`, `7/8`, and `4/5`, while the horizontal bijection gives `3/4`. The exact upper transfer certificates establish the stated full-shift exclusions. A strict spectral upper bound also persists for a slightly smaller s, justifying the strict dimension bound where asserted. These exclusions concern the specified counting architecture, not arbitrary Fourier methods; “any completion” should be read as the per-modulus, termwise uniform-estimate mechanism actually analyzed.

The no-44 two-state operator, terminal reset, positive-vector lower bound, and even length 272 are consistent. It cannot improve the full-shift Diophantine infima because both displayed extremizers remain allowed.

For the three-state shifts, every transition matches the longest forbidden-prefix suffix. Starting in state 2 forces the first digit at least 2. Ending in state 0 excludes both a final 1 and a final pair `(1,M)`. Across a block boundary the only two mixed triples are `...1 | M,1...` and `...1,M | 1...`; the terminal and initial constraints exclude them. Triples wholly inside a block are excluded by the automaton. This exhausts the possibilities.

The transfer composition reverses the Möbius product, and transposition changes `q+q'` into `q+p`. The forbidden word is a palindrome, so interior avoidance is also preserved by reversal. One must retain the stated start/terminal restrictions in operator order; there is no need to assume that the whole constrained block alphabet is reversal invariant. The exact short-word identities and the written induction agree.

The three vector transfer inequalities are certified with positive functions and ratios below one. The one-step lower bound `25/144>1/6` applies to every state. Positivity gives the claimed even lengths **394, 638, 1598**. Restricting the block alphabet preserves every ingredient of B1.1: positive rational weights, `w(a)<=q(a)^(-2s)`, `B_*`, disjoint stopping cylinders, `C_F`, and the unread-tail law. The arithmetic counts and large sieve were upper bounds over a larger set and remain valid after restriction. Thus the restrictions introduce no hidden cap loss.

For the uniform Diophantine estimates, the tail bound and reversed-prefix bound have the correct strict/weak distinctions. The possibly equal finite-prefix case at n=3 is accompanied by a strict infinite-tail inequality. When the central digit is M, forbidding `(1,M,1)` prevents both neighboring directions from starting with 1. Therefore

```math
alpha_(n+1)+beta_n < M+1/2+(2M+1)/(2M+3).
```

For n=0, the condition `a_1>=2` gives `x<1/2` and validates nearest-integer approximation at q=1. For n=1, the reversed prefix is at most 1/2. The general best-approximation reduction then applies to **all q>=1**, not just convergent denominators. Substitution gives **22/117, 34/285, 50/621**, with the comparisons to the full-shift limiting constants established by the displayed positive integer polynomial.

For limiting constants, alternating lexicographic maximization forces the two extremal directions `1,M,2,M,...` and `2,M,1,M,...` when the central digit is M. Digits below M give a smaller sum: their total is below `M+1`, while the displayed extremal sum exceeds `M+1` for these caps. Finite reversed prefixes have the same limiting upper bounds because truncation errors vanish uniformly. The two period-four monodromy quadratics and their root sum are correct. The periodic word `(1,M,2,M)` realizes the limiting constant; a rotation beginning with 2 also satisfies the initial-digit restriction. This proves the limiting bounds without relying on the incorrect normality assertion in Major 1.

The general Cantor-aware error calculation gives `kappa<1-(1-s)/(s-1/2)`. Substitution yields `sigma>1/2` at s=7/10 and `kappa<11/18` at s=43/50. With a full-hyperbola main term, an O(1) error still requires s>2/3. Replacing that main term by the stated Cantor-density term gives feasible inequalities for every s>1/2. These are conditional requirements, correctly not certificates of normality at M=3,6,2.

## B4–B5 calibration

The finite prototype's measure, all 256 local leaves, rigorous cosine-bin upper bounds, Lipschitz enlargement, quantization, and exact two-step conditional-expectation inequalities are consistent. The four windows are Gauss-shifted local windows with the product-block law. Linearity genuinely compresses their expectation calculation; it does not turn them into the globally coupled infinite potential. The printed prefix, scores, initial expectation, mass, DP width, and cosine-bin count match exactly. The sample branch constants are also reproduced. The finite/infinite distinction is otherwise candid, subject to Major 1 and Minor 3.

The literature audit makes **no invented MathSciNet or zbMATH retrieval claims**: it explicitly says neither was searched and labels priority provisional. I performed no such database search in this review. Checked primary/author records support the Kaufman and Queffélec–Ramaré bibliographic data, the Queffélec quotation on published page 233, the Hochman–Shmerkin normality/diffeomorphism scope, the Sahlsten–Stevens 2020/2022 preprint and 2024 journal timeline, the Baker–Banaji 2025 journal record, and the Figueira–Nies result and its omission from Paper XVI's bibliography. [Algom's author publication list](https://sites.google.com/view/amir-algom/home/research) supports the Cambridge Journal of Mathematics 2026 attribution despite the arXiv abstract's missing journal metadata.

However, bibliographic/abstract inspection is not a proof of non-effectivity; Major 2 must be fixed. Also, “primary-text inspection not yet done” should be distinguished from “paywall-blocked”: [Ramaré's own publication page](https://ramare-olivier.github.io/Maths/contenu.html) offers access to the 2003 paper. Accessible primary texts should be inspected before assigning intrinsic effectiveness barriers. This review is not an exhaustive literature or priority audit and leaves the explicitly disclosed specialist/database checks outstanding.

**Release recommendation:** repair both Major findings before accepting Track B as written. The remaining findings are localized certificate/presentation clarifications. The reviewed B1–B2 and three-state normality constructions survive this adversarial check, with the M=7 Weil–Estermann dependence and all finite-versus-infinite evidence distinctions retained.


## Post-Repair Verification

**Verdict: ACCEPT. Remaining findings: 0 Critical, 0 Major, 0 Minor.** All five original findings (M1-M2 and m1-m3) are resolved. No regressions were found in this targeted post-repair check of the revised passages, their adjacent arguments, and the complete deterministic certificate transcript. This verdict concerns the five repairs; the disclosed literature/priority and human-review work remains outstanding. **Cross-model review is not independent human peer review.** These are paper-proof and finite-certificate checks, not kernel verification.

### Resolution of the original findings

- **M1 resolved (lines 238, 355):** The strict Diophantine statement now singles out the transcendental points constructed in B1-B2. The prototype certifies only finite local moments, with no conclusion about infinite integer-base normality or nonnormality. The all-4 quadratic continuation is explicitly left open. Continued-fraction periodicity is no longer used to infer integer-base nonnormality.
- **M2 resolved (lines 338, 385-392, 406, 409):** The analytic gap is now extraction and verification of explicit computable rational constants in this work, rather than a claimed impossibility of effectivization. The bibliography distinguishes unspecified quantitative constants from non-effectivity, includes Baker-Banaji's particular-CIFS exponent clarification and Algom-Rodriguez Hertz-Wang's quantitative estimates, and retains provisional priority. The accessible Queffelec-Ramare text is correctly described as unread rather than paywall-blocked. No fresh exhaustive primary-proof or database audit is claimed here.
- **m1 resolved (line 250):** The unsupported dimension exclusion for forbidden `41`/`14` is withdrawn explicitly. The positive three-state construction and its certified exponents are unaffected.
- **m2 resolved (line 188):** Elimination is restricted to a single finite extension containing the actual coefficient tuple with the actual embedding selected. The independent alternative uses Sturm arithmetic over the computably ordered field to count distinct real roots, then enumerates valid codes and tests vanishing, removing duplicates by exact equality. Real closedness ensures termination; no independent-conjugate norm shortcut is needed. Previously established field operations supply the Sturm arithmetic.
- **m3 resolved (line 372):** The horizon is explicitly an example for the displayed transported affine branch, conditionally placed at index 1; enumeration order and slope dependence are acknowledged. The conservative bound `N > 2^8146` is consistent with the 4073-bit sample constant and the actual formulas `K_i = 1 + 2 C_g (1 + 3/(2 eta_g))^2` and `J_1 = floor(16 K_1) + 1`, so it does not rely solely on the bit length or on an unspecified first test.

### Reproduction and unchanged-input evidence

Executed `python -B scripts/phase28_algebraic_normality.py` directly on Windows 11 using native Python **3.13.13** (`C:/Users/chaos/miniconda3/python.exe`), with no WSL. The process exited **0**, stderr was empty, and full wall time was **7.124 seconds**. Mechanically extracted the note's final `~~~text` transcript and compared complete strings: **37 actual deterministic lines / 37 expected lines, verbatim equality True**. The AST audit, transfer barriers, Markov/subshift certificates, branch majorants, and finite prototype all passed. The sole excluded line was the explicitly host-dependent final measurement: `elapsed_ms=1547 peak_traced_bytes=1440377`.

The script hash equals the original audit's recorded hash both before and after execution; the repaired note was also checked unchanged immediately before this append:

```text
scripts/phase28_algebraic_normality.py
f2539b52f26a2f365b0d30aea32c5d9411fcc32f1cc60010af7f5a6dad750063
notes/phase28/effective-algebraic-normality.md
f46e79f037fe4ad37b45df9623503a879e4af01ea174803e6535f4ff2b2a5add
```

Only this section was appended, using binary append mode. The original review is exactly **27,956 bytes**; its SHA-256 before the append and of the same-length prefix after the append is:

```text
05d9f2d96c48bb157f727d89ae305195434de01785955ba4159fb9def1e10294
```

The post-append check also compared that prefix byte-for-byte with the original in-memory bytes. No source, note, script, registry, or git-state edits or commits were made by this verification other than this authorized review append.
