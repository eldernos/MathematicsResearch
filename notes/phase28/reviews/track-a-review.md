# Phase 28 Track A — adversarial review

**Verdict: REPAIR REQUIRED. Critical: 0. Major: 1. Minor: 3.**

A1–A4 and A6 survive this review. A5's elementary divided-difference argument supports the claimed self-contained square-divisor threshold of 6/25, with Shiu as the separately identified forward-tail input. The written Filaseta–Trifonov application below 2/9 omits a hypothesis on part of its stated range. The explicit repair below preserves the claimed threshold 1/5; it must be incorporated before calling the present proof complete.

**Cross-model review is not independent human peer review.** This is a mathematical and finite-certificate audit, not kernel verification or verification of the proofs of the imported analytic theorems.

Audited files: [proof note](C:/Users/chaos/.t3/worktrees/MathematicsResearch/research-phase-20-gener-b08235755636abff/notes/phase28/lambert-intrinsic-classifications.md) and [certificate script](C:/Users/chaos/.t3/worktrees/MathematicsResearch/research-phase-20-gener-b08235755636abff/scripts/phase28_lambert_intrinsic.py). Line references below refer to these versions:

- Note SHA-256: `baeb88c1aa4bc6c32e24248e6235d9f0ebf61db75dd4e7ea612e15466c86ee8c`.
- Script SHA-256: `2510af01a616e63705de23dda8faa386ea78d796deadde43962f7e19a2cad1e6`.

## Reproduction and evidence scope

Ran `python -B scripts/phase28_lambert_intrinsic.py` directly on Windows, using CPython 3.13.13. Exit code **0**, elapsed **25.064 seconds**, empty stderr. The output contains **87 lines** and matches the note's fenced transcript verbatim, apart from the final line terminator: **21,209 [exact] + 104 [encl] = 21,313**. The transcript, the A3 displayed enclosures, every A4 parameter/threshold/frequency row, and the A6 individual and grouped numerical bounds agree. The older 92/98 and 168/176 comparison thresholds agree with GF-65.

The script's AST and tokenizer audits pass for both Phase 28 and its imported Phase 27 source. An additional independent AST/tokenizer inspection of the Phase 28 file found no floating or complex literals or floating number tokens. Numerical certificate operations inspected here use integers, `Fraction`, and directed fixed-grid arithmetic. The count includes source-hygiene assertions; it is not a count of 21,313 independent mathematical propositions.

Additional checks were executed in memory with `python -B`, without writing helper files:

- 531,441 local column modifications: maximum loss of the actual cap-one prize functional is exactly **5**.
- 2,048 odd integers through 4095: independent NAF reconstruction, bottom-unit preservation, and displacement at least two for every detached digit.
- All 15 combinations of bases 3, 5, 7 with prime discriminants arising from q = 3, 5, 7, 11, 13 satisfy the strict k = 2 simple-nonnormality criterion.
- Coprime costs p, q through 8, in every base 2 through 8: finite-state closure, state count p + q + 1, and stationary equations pass.
- The five A5 test boxes also satisfy the **unrounded** displayed bounds, checked using rational lower enclosures for their roots. Their actual pair counts are respectively 2, 4, 7, 3, 15. The supplied script itself tests upward-rounded versions of these bounds.

These finite checks corroborate the paper arguments; they do not replace them. No Lean statements or existing project files were edited, and no build or commit was attempted.

## Major finding

### Major 1 — A5 applies Filaseta–Trifonov outside its stated thin-strip hypothesis

**Location:** note line 286; script lines 514–527.

The cited general result is **Theorem 7**, rather than Theorems 1–2, in Filaseta–Trifonov's 1996 paper. It assumes, in its notation, `delta <= c_3 N^{-(r-1)}` for a sufficiently small fixed constant c_3. For the square-divisor application, take r = s = 2, N = D, X = U_1, and delta = 2V/D². Besides D² <= U_1, this requires

```math
2V/D \le c_3.
```

The note applies the result to the whole interval B <= D <= D_*, with B = X^{theta-eta}. But V = X^{theta-o(1)}, so V/B = X^{eta-o(1)} tends to infinity. The displayed conditions VD²/U_1 -> 0 and VD/U_1^{3/5} -> 0 do **not** imply the required V/D bound. In particular they both hold at D = B in the troublesome range. The script verifies only these other conditions and does not check the missing hypothesis. The 1992 proof likewise starts its corresponding large-divisor argument above the interval length, not below it.

**Repair preserving a > 1/5.** Choose a sufficiently large fixed C, and split the remaining range at D = CV.

1. On B <= D <= min(CV,D_*), apply the already proved cubic bound of Lemma A5.2. Since D <= CV <= X^{theta+o(1)}, its terms have exponents bounded by

   ```math
   \eta,\quad (1+\theta)/6,\quad 2\theta/3,\quad
   3\theta/2-1/6,\quad 2\theta-1/3,\quad
   4\theta/3-1/3,\quad 0.
   ```

   They are all strictly below theta for 1/5 < theta <= 1/4 + eta with the stipulated sufficiently small eta. The V/D term uses the lower endpoint B. Thus this range has a fixed power saving, including the entire part where the external theorem's hypothesis fails.

2. On max(B,CV) <= D <= D_*, the thin-strip condition holds after choosing C. Also D² <= U_1 eventually. Theorem 7 with r = s = 2 gives

   ```math
   S(U_1,V;D) \ll U_1^{1/5}+VU_1^{1/15}D^{-1/3}.
   ```

   Summing the dyadic blocks, and using D >= CV, gives

   ```math
   \sum_D S(U_1,V;D)
   \ll U_1^{1/5}\log X+V^{2/3}U_1^{1/15}
   \le X^{1/5+o(1)}+X^{2\theta/3+1/15+o(1)}.
   ```

   Both exponents are strictly below theta exactly when theta > 1/5. The already valid quadratic/hyperbola argument covers D >= D_*.

This yields a genuine power saving before division by M' = X^{o(1)}, uniformly with theta >= a > 1/5, and applies equally to every primitive neighbor used in the squarefull peeling. Add this split, cite Theorem 7 explicitly, and update the certificate to check the low-range exponents and the actual external-input hypothesis. The conclusion need not be weakened.

Primary source: [Filaseta–Trifonov, 1996 author-hosted text, Theorem 7 and Section 4](https://people.math.sc.edu/filaseta/papers/distribpaper.pdf). The PDF's printed pages 15–16 contain the hypothesis and bound; page 22 gives precisely the square-divisor specialization. The [1992 author-hosted text](https://people.math.sc.edu/filaseta/papers/squarefreepaper.pdf) introduces its large-divisor range on printed pages 2–3. The author labels these hosted copies as potentially differing from the published versions; the published references themselves are correctly identified in the note.

## Minor findings

### Minor 1 — The short-window prime-count mean has a growing correction

**Location:** note line 233.

For a primitive progression of step q_j, the CRT model is centered at the sum of 1/p over p <= Y with p not dividing q_j. The modulus contains almost all primes through Z_0 = L², so the statement `mu_Y = L + O_a(1)` is false. At the central cofactor, for example, the excluded reciprocal-prime mass grows like log log Z_0. The appropriate uniform statement is

```math
\mu_Y=L+O_{a,k,w}(\log\log L).
```

The reciprocal mass of the planted primes is O(1/log L), and the small-prime mass is O(log log L). This correction is o(delta L). Center the fourth moment at the actual model mean and absorb it into a slightly smaller fixed deviation allowance. The O(L²) fourth moment, O(T/L²) exceptional probability, and all stated thresholds survive. This is an incorrect intermediate estimate, not a lost power saving.

### Minor 2 — Valuation notation in A6 uses the input instead of its coefficient

**Location:** note line 316.

Replace `a_{b,D}(n) = b^{v_b(n)} u_b(n)` by `a_{b,D}(n) = b^{v_b(a_{b,D}(n))} u_b(n)`, or define a separate coefficient-valuation function. The ordinary valuation of n does not give this identity. The script correctly strips powers of b from the coefficient, so the numerical conclusions are unaffected.

### Minor 3 — The pentagonal example has limiting frequency one-half

**Location:** note line 357.

The phrase `f_1(E_2;2) = 1/2 identically` must refer to its limiting frequency, not to every finite prefix. Finite prefixes of odd length cannot have one-half of their digits equal to one. State the limit explicitly. The example still proves the advertised obstruction to inferring single-digit bias from an upper signed-weight bound.

## A1 — Tao–Teravainen, local limits, and carry transfer

**Validated with the stated unrefereed External input.** I checked the actual [Theorem 3.1(ii) and Section 4.1 of arXiv:2512.01739v2](https://arxiv.org/html/2512.01739v2#S3), rather than treating an ordinary-correlation theorem as interchangeable with a logarithmic one.

- Both functions are multiplicative and 1-bounded. Set delta_N = 0. The theorem permits 1 <= mathcal L <= log X. Taking mathcal L = L_0^A satisfies this eventually for every fixed A.
- The quantity M in (3.3) minimizes the reciprocal-prime real-part deficit over characters of conductor at most (log X)^{1/125} and |t| <= X². The three cases in line 22 cover those ranges. For small t, primes between (log X)^{1/125} and exp((log X)^{1/4}) miss the conductor, have phase perturbation o(L_0^{-1/3}), and contribute at least a fixed multiple of theta² L_0. Thus M is bounded below by a positive multiple of L_0^{1/3}. Consequently exp(M) dominates L_0^A. The prime-value condition (3.2) belongs to alternative (i); it is **not** an additional hypothesis of alternative (ii).
- The theorem supplies one exceptional set for all shifts in its allowed range. Taking Ac > 30 covers 100L_0 without paying a separate union bound over shifts. A mesh with O(L_0^{10}) points and the O(L_0) frequency Lipschitz constant gives interpolation error O(L_0^{-9}). Endpoint interpolation on disjoint logarithmic intervals of length L_0^{-5} converts the exceptional measure into O(log X L_0^{15-Ac}) bad dyadic endpoints. Summing exponent bands gives natural density one; logarithmic density of a set of real scales alone would not have done so.
- The low-frequency truncation omits reciprocal-prime mass O(log L_0). Its characteristic-function error integrates to O(L_0^{-2/3} log L_0). With r = ceil(10L_0), the ordered product-expansion remainder is controlled by its degree-r elementary symmetric sum, and the CRT counting error is X^{-1/2+o(1)} because z^r = X^{O(1/L_0)}. The Gaussian variance and all removed primes dividing d incur the stated smaller integrated error.
- Summing the inversion error over sqrt(L) shifts really gives O(L^{-1/6} log L), which tends to zero. The Riemann sum gives c_* in [0.210675,0.210676], consistent with the independent rational enclosure and c_* > 1/6.
- The second-moment sieve bound converts the positive shift expectation to positive density of sources with a partner. Removing the largest source at each collision column charges at most r_q - 1; floor(r_q/2) >= (r_q - 1)/2 handles arbitrary multiplicity. With |I| = x/2 and prefix length 2x, the factor 1/8 in the displayed deficit is correct. The conclusion concerns a good subsequence of prefixes, which suffices for failure of simple normality.

**All-prefix bound validated separately.** In the repaired GF-65 E3.1 construction, successive CRT parameters have source tuples separated by more than 150. Selecting one pair per successful tuple therefore gives disjoint source pairs. If s selected pairs hit the same column, that column has at least 2s arrivals and creates at least s carry units. No factor for overlapping pairs is lost. Restricting the sources to a fixed subinterval of [1,N/2] keeps their displaced columns in [1,N]. The O(log N/N) boundary term is smaller than (log N)^{-6}. This establishes the asserted all-prefix deficit but, by itself, does not establish simple nonnormality. Its sieve dependencies are distinct from the preprint input. The note respects that distinction.

## A2 — Marked pair laws

**Validated with the same External input.** For f(n) = chi(U(n)), the convolution h_0 = f * mu has h_0(p) = 0 and h_0(p^e) = f(p^e) - f(p^{e-1}), hence absolute value at most two. The weighted double Euler product for the squared divisor tail converges: the first nonconstant local terms are O(p^{-3/2}). For a single endpoint's squared mean, lcm(a,b) divides that endpoint, justifying the O(y/lcm(a,b)) bound even before summing the tails. At D_0 = L^{40}, the squared error is O(L^{-10}), more than sufficient after Cauchy–Schwarz.

On a compatible divisor-pair progression, deleting primes dividing ab changes the prime count by O(log L). The absolute lcm-weight sum is bounded, so this deletion does not introduce a factor D_0² in the principal error. Different characters require their respective h_0 coefficients, as the text specifies. Character orthogonality then gives the p-adic joint mark density, not independent marks at a fixed source shift.

The summed local error through L^{3/5} is O(L^{-1/15} log L). The eighth-moment tail is O(L^{4-21/5}) = O(L^{-1/5}). Truncation at y^{1/20} permits the eighth CRT expansion with a power-saving counting error. The squarefull correction has bounded eighth moment. Beyond 100L, a valuation exceeding 40L is sufficiently rare by 2^V <= tau, even after multiplying by O(log y) potential partners.

For fixed mark truncations, averaging a Gaussian Riemann sum over the finite shift period makes the marks independent. Removing the truncation uses an absolutely convergent bound. The diagonal selection of endpoints with increasingly many consecutive good dyadic blocks is justified by density one. The earlier blocks are controlled by the cited uniform lattice second-moment bound; boundary pairs cost O((log N)²). The two source-to-column normalizations give 1/k². The mod-27 values 2/27, 0, and 4/729 are exact. These are order-two factorial laws, and the note correctly refrains from inferring the higher-order E(4)/E(2) criteria.

## A3 — Bonus, bad columns, and good-parent detachment

**Validated.** With a zero predecessor digit and an even predecessor column, the predecessor carry is even. If C = s(4a+1), then the next carry is congruent to -s modulo four. Absolute carry one forces the opposing sign and contributes cancellation slack two; any larger possible absolute carry is at least three and pays the bonus already for run length zero. Nonzero digits are paid with the existing cap-one coefficients, retaining the total coefficient eight. The script enumerates 7,200 local tuples, asserting the new local inequality in the 2,400 zero-center-digit cases; the remaining cases use that nonzero-digit argument.

I independently checked the actual local prize

```math
P_n=1_{C_n\ {\rm odd}}\left(1+2\,1_{C_{n+1}=0}
+2\,1_{|C_n|\equiv1\ (4)}1_{C_{n-1}\ {\rm even}}\right).
```

Changing one column affects only three prizes. If its old value is odd, its successor has no even-predecessor bonus to lose. If its old value is even and nonzero, there is no own center prize or left forward continuation. If it is zero, the possible left continuation and right bonus cost only four in total. Thus the maximum is five, including either sign and cancellation to zero. The independent 531,441-case check covers every zero/parity/absolute-residue category and realizes loss five. A purported simultaneous 5 + 2 loss cannot occur.

The active density is exactly 3/4 because only v_2(m) = 1 is inactive; the bonus class is a subset, so delta <= s is legitimate. For every odd U, its NAF bottom digit is a unit, all other digits are at offsets at least two, and U congruent to one modulo four has the same bottom sign as its original coefficient. Keeping only original bonus eligibility therefore preserves every retained parent prize. A detached digit can damage other parents only at the three stated translated lags. Their weighted target densities total 5s + 4delta <= 9s. Bad parents cost five per detached digit. This gives exactly the stated c_det(k).

The recoding leaves the represented real unchanged. Nearest fractional residues determine a'_n independently of its representation, so A_N is unchanged. Comparing absolute mass against the sum of individual masses, rather than claiming that each already-cancelled column shrinks, correctly gives the U - w saving. Finite valuation-pattern conditioning and the large-prime-squarefree approximation are compatible with the inherited pair sieve. Boundary displacements and masses are o(N) after summation.

The certified enclosures are consistent: cost <= 3.240079, saving >= 0.078034, k_req <= 15.954841, and discrepancy gap >= 0.000011882 at k = 16. Monotonicity in the lower bonus density and in the numerator margin for k >= 16 has the correct sign. The conditional k = 3 statements retain their distinct partition hypotheses. No unconditional k = 3 conclusion follows.

## A4 — Word isolation and small-k zero pairs

**Validated.** Once good-source interactions are removed, surviving targets are separated by at least J + 1. An interval of span a + J with J >= a >= 1 contains at most two such targets. The bad-source charge two is therefore valid. For one future arrival, the sum of weights over separated targets is at most 2^{-J-1}/(1-2^{-J-1}); there is no missing factor J + 1. Absolute masses, Markov's inequality, and the terminal boundary estimate give the displayed bracket.

The positive encoding correctly scales the tail tolerance to 2^{-t}, including trailing zeros. The signed encoding uses a bottom guard bit, and both floor outcomes W - 1 and W retain the desired word, including leading zeros. Finite valuation patterns are disjoint. Conditioning squarefreeness above 19 via a finite cutoff and then removing it gives the advertised lower density. The script checks the smooth-product error divided by each actual target-density lower bound and checks positivity of the coefficient of delta at k_0.

In particular, the 010 thresholds 55/65 and 0110 thresholds 123/112, all other displayed thresholds, and their lower frequency bounds reproduce exactly. The elementary inequality for 00 is `liminf frequency(00) >= 1 - 2 limsup f_1`; it gives precisely 0.214973, 1/3, and 0.064149. In the signed case the quarter-interval calculation identifies nonzero nearest digits with binary transitions. Transitions alternate up to a boundary error one, yielding the stated lower frequency 0.000023764 for each transition word from A3's gap.

## A5 — Elementary portions and uniform short-window bookkeeping

**Validated apart from Major 1 and Minor 1.** The quadratic divided difference is the stated positive symmetric rational function. Its integer determinant has error at most (d_3-d_1)V/D². The choices K_2 and L_2 simultaneously force that determinant to lie strictly between zero and one if there are too many points in one half-open interval.

For the cubic identity, the alternating error weights on each sign sum to (u+v)(v+w)(u+w). The determinant factor is uvw(u+v)(v+w)(u+v+w). Taking gaps at least K_3 makes its positive main term dominate the error. The bounds P_3 <= L_3^6/27 and (u+v)(v+w)(u+w) <= 8L_3^3/27 give the opposite strict upper bound one. The partition argument therefore proves both inequalities for arbitrary positive U_1,V and D >= 1; the five finite boxes alone would not prove them.

At the quadratic/cubic handoff D_* = X^{1-3theta+4eta}, the restrictive cubic exponent is 1 - 19theta/6 + 14eta/3. Its comparison with theta gives 6/25, while the other cubic terms give the smaller thresholds 2/9, 1/5, 3/13, and 2/11. The prescribed eta leaves strict slack. The quadratic bound above D_* and hyperbola bound above D_high retain strict slack. The Huxley–Sargos additive derivative bound has exactly the stated three terms after inserting f(t) = U_1/t² and strip width V/D²; its handoff gives 2/9. These strict power margins absorb dyadic logarithms and every X^{o(1)} modulus factor.

The three-tier peeling is valid once the active large-square estimate is justified. Middle primes contribute O(L(T^{4/5}+X^{theta-eta})). For the remaining small-prime-supported squarefull part, a minimal product of prime squares and cubes exceeding W_0 is still squarefull and at most W_0 T^{3/5} < T^{4/5}. The counting and reciprocal-tail estimates give the displayed `L(T/sqrt(W_0)+T^{2/5})`, which is o(T). In a primitive progression a divisor sharing a prime with its modulus contributes no solutions; for coprime divisors the T/d + 1 count applies. Thus no coprimality loss is hidden in this step.

The fourth moment has degree at most four and CRT remainder O(Y^4) = O(T^{1/2}). The corrected centering in Minor 1 leaves the O(L)-neighbor union bound valid. The linear planted modulus costs the asserted leading constant in L² log L. Its planted-prime squaring error is O(T/log L). Guarded placement controls both word containment and distinctness.

For Shiu, the reduced class has x_j = X^{1-o(1)}, y_j >= X^{a-o(1)}, and q_j = X^{o(1)}. Taking fixed beta = a/4 and alpha = 1/4 meets x_j^beta < y_j <= x_j and q_j < y_j^{1-alpha}; the residue is coprime. The retained Euler factor yields T log X times phi(q_j)/q_j, not a growing factor q_j/phi(q_j). The three tail zones consequently have the stated vanishing bounds. In the large-window and global regimes the elementary hyperbola estimate suffices. Almost-all-window averaging gives a separate exceptional set for each H, exactly as quantified. The proof does not claim one common set for all H.

## A6 — Quadratic families and rational-cost automata

**Validated subject to Minor 2–3.** At an inert prime the Euler factor is `(1-x)^(-1)(1-x²)^(-(m-1))`; summing its coefficients gives the displayed binomial formula and strict positivity at every exponent. Split and ramified factors give the other formulas. The even-base variant similarly has a positive factorization. At every unramified prime the odd-base coefficient is 1 or b, and its b-free part is one. At exponent two the b-free part is m for both signs of the character. This starts every unramified mean-factor correction at order p^{-2}.

For prime b, stripping b-powers is multiplicative on the coefficients; digit sum is submultiplicative. The absolutely convergent convolution bounds and the polynomial binomial tail majorant justify the Euler-product enclosures. A ramified factor is at most (1-1/p)^{-(b-1)/2}. Multiplying this correction while leaving in the unramified factor is conservative because that factor is at least one. The fixed inert factor at p = 2 is legitimate for D congruent to five modulo eight. All discriminants in the individual numerical certificates have their ramified primes below the cutoff.

For universal prime-discriminant simple nonnormality, the remaining ranges start at q = 7, 5, 11 for b = 3, 5, 7 respectively. The individual cases fill **all** preceding odd primes. Independently recomputed upper values of `2 C_s/(b-1)` at q = 3,5,7,11,13 are:

- b = 3: 1.67897004, 1.63810446, 1.73313628, 1.59907827, 1.58041920.
- b = 5: 1.36699154, 1.32503097, 1.44780393, 1.25591745, 1.22803643.
- b = 7: 1.67382893, 1.53775657, 1.64246985, 1.40975236, 1.35273128.

Each is strictly below two; there is no omitted q = b ramification exception. The dead-position identity and digit-sum correction have the correct factor b - 1. The stronger D^+ and kernel conclusions correctly retain their published sieve/Dirichlet/Halasz dependencies; the digit-mean simple-nonnormality conclusions do not require those inputs. The displayed discriminant cutoffs for those stronger conclusions are consistent with the certified constants.

For the automata, direct enumeration of `s = d + c_out - b c_in` gives exactly the three stated Bellman updates. The difference maps at the extreme digits are `min(p,Delta+q)` and `max(-q,Delta-p)`, proving closure in the finite integer interval [-q,p]. For coprime p,q, their unsaturated choices implement rotation by q modulo p + q and reach every residue; both interval endpoints are reachable, giving p + q + 1 states. The same reachability establishes irreducibility. The displayed stationary vector for (1,m) satisfies all balance equations and normalizes to one. Its rate is the asserted rational expression; all listed rational examples reproduce.

Binary subadditivity follows by concatenating representations and carrying same-sign duplicates; submultiplicativity for lambda >= 1 follows because the cost of a positive product of two negative digits is at most lambda², while a negative product costs lambda. The geometric avoidance bound uses a union bound with coefficient max(ell_+,ell_-/lambda). The note correctly distinguishes an asymptotic automaton floor from a fixed-block floor, and neither implies an intrinsic single-bit bias. The pentagonal counterexample remains valid after stating its frequency as a limit.

## Required disposition

Incorporate the explicit low-D/high-D split and correct theorem citation in A5, and correct the three minor statements. The reproduced enclosures and the mathematical reconstructions above give no reason to weaken A1–A4 or A6, or the ultimate A5 exponent 1/5 after that repair. Preserve all existing evidence labels: these remain paper deductions and finite certificates with named external inputs, not kernel-verified theorems or independent human peer review.

## Post-Repair Verification

**Final disposition: ACCEPT. Remaining findings: Critical: 0. Major: 0. Minor: 0.** All four original findings are resolved; no regressions were found in this scoped post-repair verification. The original verdict and findings above remain as the historical review.

### Resolution of every finding

- **Major 1 resolved (note lines 286-294; script lines 514-563).** A5 now cites Filaseta-Trifonov (1996), Theorem 7 and Section 4, and explicitly splits at \(D=CV\). On \(B\le D\le\min(CV,D_*)\), Lemma A5.2 supplies the seven cubic exponents \(\eta,(1+\theta)/6,2\theta/3,3\theta/2-1/6,2\theta-1/3,4\theta/3-1/3,0\). Each is strictly below \(\theta\), including at \(\theta=1/4+\eta\). On \(\max(B,CV)\le D\le D_*\), choosing \(C\ge2/c_3\) establishes the actual thin-strip hypothesis \(2V/D\le2/C\le c_3\); separately, \(D^2\le D_*^2\le U_1\) holds eventually because \(2(1-3\theta+4\eta)<1\). With \(r=s=2,N=D,X=U_1,\delta=2V/D^2\), the stated Theorem 7 bound sums to \(U_1^{1/5}\log X+V^{2/3}U_1^{1/15}\). Its exponents \(1/5\) and \(2\theta/3+1/15\) are both strictly below \(\theta\) exactly for \(\theta>1/5\). The quadratic/hyperbola handoff and primitive-neighbor application retain their power savings, preserving the claimed fixed threshold \(a>1/5\).
- **Script coverage for Major 1 verified.** Exact rational assertions cover the low-range cubic exponents at four sample values and at the upper endpoint \(1/4+1/200\), as well as Theorem 7's \(2\beta<1\) domain inequality, both summed exponents, and the quadratic/hyperbola handoff. The thin-strip condition is imposed by the documented choice of \(C\), without assigning a numerical value to the external theorem's unspecified constant. Independently, 52 rational vertex inequalities verify all 13 affine exponent/domain gaps throughout the parameter polygon containing every allowed \((\theta,\eta)\); strictness follows from \(\theta>1/5,\eta>0\). Its vertices are \((1/5,0),(1/4,0),(51/200,1/200),(6/25,1/200)\). The two handoff margins are \(4\eta/3\) and \(2\eta\). Writing \(C=(2/c_3)s,D=CVt\) gives \((2V/D)/c_3=1/(st)\le1\) for \(s,t\ge1\), also checked at 121 exact rational boundary/interior samples. These supplementary checks ran in memory and did not alter the certificate or its reported count.
- **Minor 1 resolved (note line 233).** The fourth moment is centered at the exact primitive-progression model mean \(\mu_{Y,j}=\sum_{p\le Y,\,p\nmid q_j}1/p=L+O_{a,k,w}(\log\log L)\). The small-prime and planted-prime omissions are explicitly accounted for and absorbed as \(o(\delta L)\). The \(O(L^2)\) fourth moment and \(O(T/L)\) neighbor union bound remain valid.
- **Minor 2 resolved (note line 324).** The coefficient decomposition now reads \(a_{b,D}(n)=b^{v_b(a_{b,D}(n))}u_b(n)\), with \(b\nmid u_b(n)\), consistent with the script's coefficient-level power stripping.
- **Minor 3 resolved (note line 365).** The pentagonal example explicitly states the limiting frequency \(\lim_{N\to\infty}f_{1,N}(E_2;2)=1/2\), with no assertion that every finite prefix has frequency one-half.

### Reproduction and regression evidence

Ran "python -B scripts/phase28_lambert_intrinsic.py" directly on Windows (win32, CPython 3.13.13, C:\Users\chaos\miniconda3\python.exe), without WSL. Exit code **0**, elapsed **25.672 seconds**, empty stderr. All **87 output lines** match the note's fenced transcript verbatim, **including the final newline**, after ordinary platform newline decoding. The final line is:

~~~text
ALL CHECKS PASSED: 21329 [exact] + 104 [encl] = 21433 zero-float checks
~~~

Thus **21,329 [exact] + 104 [encl] = 21,433** checks pass. The built-in AST/tokenizer audit passes for Phase 28 and its imported Phase 27 source. A separate AST/tokenizer inspection finds zero float/complex literals and zero floating/complex number tokens in either source (903 integer number tokens in Phase 28; 2,013 in Phase 27). The A1-A6 output, enclosures, thresholds, and automaton values reproduce the repaired note. These checks corroborate the paper arguments and do not prove the imported analytic theorems.

### Append-only integrity and scope

The original review prefix is exactly **25,293 bytes**, with SHA-256 **340bcfccdac2f349c4ec4e15e3ad78be8656565450a8331392aa27a072f50c71**. It was read as bytes before appending; byte-for-byte equality, original length, and SHA-256 of the resulting prefix were verified unchanged after appending this section.

The reviewed repaired note has SHA-256 **4575ad9c46bb141d43857ab530ec34f2a78f4fa2bc83d62b8b32203b0a77a45a**; the script has SHA-256 **d7d0c644fb15d585b690d45dcb20312f83185358db7dd20520e7d6ebe34fc5ff**. Both hashes were verified unchanged across this verification. Only this review addendum was written; no note, script, Lean statement, or other repository file was intentionally modified, and no commit was made.

**Cross-model review is not independent human peer review.** Evidence labels remain Paper proof, Finite certificate, Conditional, and named External input as applicable; this acceptance does not promote any result to kernel verification.
