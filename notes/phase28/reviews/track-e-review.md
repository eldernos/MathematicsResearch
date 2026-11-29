# Phase 28 Track E adversarial review

**Verdict: REPAIR REQUIRED.** Findings: **0 Critical, 3 Major, 3 Minor**.

The principal M-grid identity, the unique non-Wieferich winning denominator, the torsion obstruction, the carry construction, the ground-index criteria, the displayed determinant formulas, and the signed-weight sandwich survive this review. Repairs are required to the general-D claims, Countermodel C's discrepancy rate, and the height interpretation of the non-unit Padé barrier.

**Cross-model review is not independent human peer review.** This is a mathematical and computational cross-provider review, not kernel verification or a new exhaustive literature audit.

Reviewed sources:

- [Track E note](C:/Users/chaos/.t3/worktrees/MathematicsResearch/research-phase-20-gener-b08235755636abff/notes/phase28/algebraic-pell-dynamics.md).
- [Companion script](C:/Users/chaos/.t3/worktrees/MathematicsResearch/research-phase-20-gener-b08235755636abff/scripts/phase28_algebraic_pell.py).
- Compared the indexing, endpoints, and signed-prefix conventions against [Audit 3](C:/Users/chaos/.t3/worktrees/MathematicsResearch/research-phase-20-gener-b08235755636abff/notes/phase28/reviews/audit-3-gf62-quad.md).

## Findings

### Major 1 — Proposition E1.4 overgeneralizes its successful examples

**Location:** note lines 167–174; script lines 610–628.

Divisibility of D by 7 does not make the prescribed pair q = 21, a = 5 a half-density witness. Two squarefree counterexamples, computed independently with integer orbit enumeration, are:

```math
D=21:\quad \frac{D a^2}{q^2}=\frac{25}{21},\qquad c=\frac13;
\qquad
D=35:\quad \frac{D a^2}{q^2}=\frac{125}{63},\qquad c=\frac16.
```

Thus this is not merely a missing squarefree convention. The listed D = 7 and D = 14 examples are correct, but the universal “7 divides D” bullet is false. With the stated assumption that D is merely nonsquare, the other divisibility bullets also fail: D = 27, q = 3 gives r = 3 and c = 0; D = 50, q = 5 gives r = 2 and c = 0. These examples even lose the required non-dyadic rational value for forcing. In general the cancellation can remove more than one prime factor, and the reduced denominator need not be nonsquare as asserted.

**Repair:** state the verified individual examples, or prove precise conditions on D, its valuations, and the remaining numerator class. Preserve the valid D = 7 witness and its asymptotic consequence. The script currently tests ten selected successful triples and cannot certify the universal divisibility claims.

### Major 2 — Countermodel C has an extra logarithm in its discrepancy gap

**Location:** note line 238, Theorem E2.3.

The assertion `D_N(x_C; 2) = 1 - O((log N)/N)` is too strong. The model does satisfy membership in K₂, logarithmic signed complexity, and the simultaneous linear lower bounds. Its discrepancy gap, however, has order `(log N)^2/N` along N = 2^L.

Here is a counting obstruction to the claimed rate. The binary expansion consists of alternating constant runs with lengths growing geometrically. Before each switching boundary whose preceding run has length at least h, there are h shifts with distance from the circle origin at least 2^(-(h+1)). At N = 2^L there are L - O(log h) such boundaries. Sparse boundaries first give the valid upper bound `1 - D_N = O(L^2/N)` by excluding O(L) shifts per boundary. For large L this gap is smaller than 2^(-(h+1)) with h = floor(L/2). An interval witnessing discrepancy near one must then include all h(L - O(log h)) of these interior points, or have a complement containing them. Both endpoint regimes have positive proportions, so a short non-wrapping interval containing almost all the mass cannot avoid this argument. Consequently `1 - D_N` is at least a positive constant times L²/N on this subsequence.

Independent exact sorted-orbit calculations, with the infinite tail enclosed, give:

- N = 256: `40 < N(1-D_N) < 41`.
- N = 512: `51 < N(1-D_N) < 52`.
- N = 1024: `64 < N(1-D_N) < 65`.
- N = 2048: `79 < N(1-D_N) < 80`.
- N = 4096: `95 < N(1-D_N) < 96`.
- N = 8192: `112 < N(1-D_N) < 113`.

These are finite certificates supporting the preceding counting argument, not an inference of an asymptotic rate from data. Computation used a dyadic truncation through position 2N; the error in `N(1-D_N)` was bounded by `N·2^(-3N+2)`, smaller than the margins in every displayed enclosure.

**Repair:** replace the asserted upper bound on the gap by `O((log N)^2/N)`, or simply retain `D_N → 1`. The countermodel's intended obstruction remains valid.

### Major 3 — Non-unit norm alone does not imply degradation at reduced height

**Location:** note lines 589–595, Theorem E4.2(3).

The exact identities for P_r, Q_r and the unreduced remainder are correct. The conclusion that every non-unit norm strictly degrades the rational approximation exponent needs a reduced-height hypothesis and control of common factors; primitivity of p and q alone is insufficient.

A primitive counterexample with odd q ≥ 3 and z > 1 is p = 10, q = 7, d = 2. Here `alpha = sqrt(2)(1+sqrt(2))^3` and `alpha^(2r) = 2^r(1+sqrt(2))^(6r)`. The common factor 2^r cancels, leaving exactly a subsequence of Pell approximants. Independent checks for r = 1,…,5 found gcd(P_r,Q_r) = 2, 4, 8, 16, 32, with first reduced approximants 140/99 and 27720/19601. Thus a non-unit norm can preserve the Pell convergence exponent even for primitive positive parameters.

For example, take p = q = 3, so d = -9 and alpha = 3(1+sqrt(2)). Write `(1+sqrt(2))^(2r) = A_r + B_r sqrt(2)`. Then:

```math
P_r=3^{2r}A_r,\qquad Q_r=3^{2r}B_r,
\qquad \frac{2Q_r}{P_r}=\frac{2B_r}{A_r}.
```

After cancellation these are exactly the Pell approximants, with no degradation at their reduced denominators. Independent checks at r = 1,…,5 gave common factors 9, 81, 729, 6561, 59049 and reduced approximants 4/3, 24/17, 140/99, 816/577, 4756/3363. If a positive evaluation point z > 1 is intended, the same issue occurs at p = 9, q = 6, d = 9, by scaling the unit 3+2sqrt(2).

The displayed power law in terms of the *unreduced* absolute value of P_r is compatible with this example. What fails is its unconditional interpretation as a barrier at reduced approximation height. The product formula itself does not supply that interpretation or exclude every possible use of rational arcsine perturbations.

**Repair:** establish a bound on gcd(P_r,Q_r) and the reduced-height comparison needed for the claimed exponent (for example, investigate primitive parameters with odd norm), or explicitly restrict the assertion to the displayed unreduced linear forms. Keep the valid fixed-prime denominator obstruction and the explicit unit-norm calculations; limit the universal method-exclusion language to what those statements establish.

### Minor 1 — Countermodel B's “identically” has an N = 1 exception

**Location:** note line 233.

The equality `sigma_1(y_B; N) = floor(sqrt(N))` fails at N = 1. Every irrational has signed prefix weight zero at length one: choose the nearest integer and use a signed tail of magnitude less than 1/2. In particular `sigma_1(y_B; 1) = 0`, whereas the asserted right-hand side is 1. Independent prefix optimization found this sole exception for 1 ≤ N ≤ 2000. The isolated-one carry recurrence establishes the proposed equality for N ≥ 2.

**Repair:** add N ≥ 2. The square-root growth and K₂ counterexample remain unchanged.

### Minor 2 — Normalize the numerator in Proposition E1.3(1)

**Location:** note lines 157 and 165.

The base-4 word statement needs `1 ≤ u < Q` after reduction modulo Q. As written, u is an arbitrary coprime integer. For Q = 63 and u = 88, c = 1/2 and L = 3, but w = 88 has four base-4 digits, while replacing u by 2u modulo 63 gives 50, whose base-4 word is 302. Neither satisfies the stated test. Reducing first to u = 25 gives the correct word 121.

**Repair:** explicitly replace u by its least positive residue before allowing the optional one-step shift. The script already uses this normalization.

### Minor 3 — The shadowing scenario needs its square-residue approximation assumption

**Location:** note line 163, Proposition E1.3(3).

The asserted period/denominator relation alone does not establish the existence of a_k with distance `O(q_k^(-2))` from 1/3 for `2a_k²/q_k²`. That is an additional assertion about quadratic residues in a bounded-length interval of numerators. The shadowing count is correct *if* these representatives exist. The explicit “Conditional / Heuristic” label prevents this from contaminating the unconditional maximum, but the hypothesis should be stated separately.

**Repair:** make the existence of those a_k an explicit additional assumption, or leave this paragraph entirely as a heuristic scenario.

## Reproduction and script/output reconciliation

Ran `python -B scripts/phase28_algebraic_pell.py` directly in Windows PowerShell, without WSL. Exit code **0**; measured child-command runtime **3.835796 seconds**. Its exact summary was:

```text
Phase 28 Track E exact verification summary:
  E1 checks: 5292
  E2 checks: 1015
  E3 checks: 75044
  E4 checks: 313
  E5 checks: 81
  AST check: 1 (39 audited top-level functions, ZERO floats)
  TOTAL [exact] checks: 81746
```

All section totals and all exact numerical readouts agree with the note, including the Wieferich maxima and smallest a, the restricted-a maximum, the four countermodel prefixes, the piecewise DP outputs, the transducer counts, and the four printed coupled norms. The note has **no verbatim stdout transcript**: its tables add thousands separators and its prose summarizes the readouts. Thus numerical/content agreement is established; a literal transcript-to-transcript match is not applicable. The approximate 3.2-second runtime in the note is machine-dependent.

An independent AST traversal found **39** included top-level functions and **zero** forbidden float/complex literals, true divisions, negative literal exponent operations, float-conversion/evaluation calls, or non-integer math calls in the audited scopes. Nested functions and module statements were included. Only `run_isolated_finite_measurements` was excluded, as documented. Inspection confirmed that the remaining power operations and arithmetic call sites use integers or Fraction/exact field values. The final decimal readouts are explicitly isolated.

The reported 81,746 counts are successful calls to the script's `check` function; internal Python `assert` guards are additional and are not included in that counter. All independent review code ran in memory with `python -B`; no auxiliary test files were written.

## Reconstruction by result family

### E1 — M-grid reduction, maximum, and half-density characterization

**E1.1: passes.** Put `2^T0 = 1+kq` modulo q². The kernel of reduction from the doubling subgroup modulo q² to that modulo q has size `M = q/gcd(k,q)`. Each fiber of the orbit is therefore one complete translated M-grid. Writing its phase as tau, the exact half-open interval count is:

```math
N_M(\tau)=
\begin{cases}
M/3,&3\mid M,\\
(M-1)/3+1_{[1/3,2/3)}(\tau),&M\equiv1\pmod3,\\
(M+1)/3-1_{[1/3,2/3)}(\tau),&M\equiv2\pmod3.
\end{cases}
```

Averaging proves the stated character identity. In particular **3 dividing M does force c = 1/3**; no boundary exception is missing. The projected orbit can itself hit 1/3 or 2/3, and the grid count is still exact. Independently checked u = 1, 2, 5, 50 where coprime, with:

- q = 9: `(T0,T,M) = (6,54,9)`.
- q = 27: `(18,486,27)`.
- q = 21: `(6,42,7)`; u = 50 gives `(c(r),c(Mr)) = (5/14,1/2)`.
- q = 63: `(6,378,63)`; u = 50 gives `(1/3,1/2)`, illustrating the zero-character case directly.
- q = 1093: `(364,364,1)`.
- q = 3511: `(1755,1755,1)`.

The strict gap when M > 1 and the Mersenne/Fermat order argument follow. The positivity of the projected nonzero rational cycle justifies the strict inequality in the negative-character case.

**E1.2: passes globally, not merely in the script's bounded sweep.** At the largest prime P, all smaller prime-power order components have zero P-valuation, whether or not those smaller primes are Wieferich. LTE gives the displayed top-prime valuation exactly. A non-Wieferich top prime forces M ≥ P and rules out M = 1.

The maximum proof exhausts the cases: 3 divides M gives 1/3; M congruent to 1 modulo 3 reaches 5/14 only at M = 7; M congruent to 2 modulo 3 and M ≥ 17 gives the strict bound 6/17 < 5/14. M = 7 leaves only q = 7 or 21, and q = 7 fails to attain equality. M = 5 leaves q = 5. M = 11 leaves q = 11 or 55; excluding a 7-factor first, and then a 3-factor, makes that last reduction explicit. Additional prime factors in q = 3·7·… cannot create another equality case. A Wieferich prime below a larger non-Wieferich top prime does not evade the valuation bound.

Independent enumeration of **all unit orbits**, even beyond the square classes needed here, gave maxima 3/10, 1/3, 18/55, 5/14, 15/44 at q = 5, 7, 11, 21, 55 respectively. Direct independent checks give `c(50/441)=5/14` and `c(2·10413²/1093²)=71/182`.

Separate exhaustive implementations found 3,279 relevant orbits at 1093 and 3,511 at 3511; in each case exactly **one** orbit attains the stated maximum. The globally smallest positive a are respectively **10413** and **8971**. An independent CRT/prime-power-order computation also recovered the **43** M = 1 divisors in the stated Wieferich universe.

**E1.3:** the normalized base-4 characterization, unconditional interval for S₂, and necessary Wieferich conditions pass. The no-adjacent-hit property forces exact alternating hit positions when c = 1/2; two-bit grouping then gives digits 1 and 2, with the constant-word boundary orbit handled by the permitted shift. The abc deduction is conditional as labelled: bounding `rad(2mq²)` by `2mq` yields the asserted arbitrarily small exponential bound on q² after adjusting epsilon. The fixed-m finiteness attribution is an external Diophantine input, not a consequence of the finite scan. Apply Minor 2 and Minor 3.

**E1.4:** the coprime-D reduction is valid; the exceptional small-denominator bounds above also hold for all units. The selected ten champion computations pass. The universal non-coprime divisibility assertions require Major 1.

### E2 — Torsion, inert forcing, countermodels, and grid switching

**E2.1: passes, including 3 dividing q.** Pushforward by multiplication by q puts every limit measure on Gamma_q; telescoping gives doubling invariance and hence the unique cycle decomposition. Odd q excludes the actual J₂ boundary points 1/6 and 5/6, even though it may contain the I₂ boundaries 1/3 and 2/3. The half-open identity `J₂ = I₂ disjoint-union T₂^(-1)(I₂)` and invariance give `omega(J₂)=2c(omega)`. Nonzero cycles have at least one hit and lengths dividing ord_q(2), proving both stated bounds. The Fourier converse follows because an average of unit complex numbers equals one only when they equal one almost everywhere. The joint map is injective on Gamma_Q because gcd(Q/q_i over i) = 1. Independent integer enumeration checked **918 nonzero cycles** over all odd 3 ≤ q ≤ 301.

**E2.2: passes.** Expanding the defining quadratic proves the identity. Inertness makes every `2-j²` nonzero modulo q. The uniform constant follows by applying `q z_j²+2j z_j=(2-j²)/q` for **all** j, including j = 0; the separate monic identity improves j = 0. This also avoids needing an unstated general comparison between c(2/q²) and c_*(q). At a split root the primitive quadratic has a q-adically integral conjugate, excluding that forcing mechanism. The q = 3 constants are correct. This excludes a method at split points, not their actual possible complexity growth.

**E2.3:** A passes; B needs only Minor 1. B and its multiple by 3 have zero-density digit support and hence circle empirical limit delta_0. In C and D the two long regimes have proportions bounded away from zero. After subtracting any one grid point, at least one regime follows a nonzero periodic torsion cycle; using J₂ avoids endpoint instability. Only O_q(1) positions per boundary fail to follow the relevant cycle, giving O_q(log N) loss. This proves the simultaneous linear signed-complexity bounds on **every** translate and every one of the finitely many grids. Sparse switching gives K₂ membership and logarithmic signed complexity for x. Major 2 corrects C's stronger rate without changing these conclusions. These are global real countermodels, not examples within a prescribed quadratic field.

**E2.4: passes with the stated constants.** Partitioning at a minimum signed prefix's nonzero positions leaves each quotient block within `(2/q)·2^(-L)` of a torsion point, so all block costs vanish and the switch cost is at most sigma_1(x;N). In the reverse direction multiplication by q costs at most w_±(q); discarding `h_q+2` trailing positions leaves residual less than `(1/4+2/3)·2^(-L'')`. The interval-hit bound supplies exactly `2+ceil(h_q/2)` overhead per block. Summing gives B_q times `(piecewise cost + 1)`, including short blocks. Thus B₃ = 3 and B₅ = 4 are correct. An independent partition DP with boundary-aware signed-prefix optimization checked **1,085** instances at q = 3,5,7,9,11,13,15, including dyadic real inputs; the all-real quantifier was tested rather than silently using the irrational-only two-carry convention.

### E3 — Universal carries, descent, ground returns, and parity

**E3.1: passes.** Reconstructing the suffix bound gives `-2(b_j-1) ≤ u_j b_j+v_j b_(j-1) ≤ b_j-1`. Induction restricts v_j to -1, 0, 1. The potentially dangerous v_j = 1 case comes only from prior carry (1,-1); the crucial digit bound is exactly `d_j ≤ a_step(j)`, giving u_j ≥ -1. Thus variable and large partial quotients do not break the seven carries. This is closure along valid canonical input/output pairs, not closure under arbitrary illegal digit choices. The equal bottom weights in Zeckendorf and sqrt(3) require their separately stated acceptance equations and are handled correctly.

Independent greedy encoders checked **all 340 periodic continued fractions** of periods 1–4 with entries in {1,2,5,10}: **306,340 representation pairs** and **2,631,560 carry positions**, including M = 1,…,800 and powers 2^n through n = 100 for each period. All seven carries occurred; none outside the set occurred. The finite transducer counts and the complete Pell transition table agree with the legality/carry equations. Canonical representation uniqueness supplies unique output. The two witness families obstruct the respective one-pass directions; leading zero padding must be retained as in the script. No mixing claim follows.

**E3.2: passes.** For Pell k ≥ 3, doubling preserves the nearest-integer error sign; the strict geometric error bands allow only k or k-2, with the leading digit 2 forcing descent. The k = 2 interval calculation is valid. The even/odd witness families give all arbitrarily large jumps from k = 1; M = 3 supplies the remaining target k' = 1. A band has width ratio delta² between 4 and 8, giving maximum dwell three, attained by irrational rotation density in the nonempty subinterval. Error doubling until the ground band gives gap `k_1 log_2(delta)+O(1)` with uniform error, hence the stated equivalence between bounded mean excursion height and positive lower return density.

The sqrt(3) ground interval is `(2-sqrt(3),6-3sqrt(3))`; the phi interval is `(phi^(-2),2phi^(-2))`. Odd/even least-index error bands prove both exact characterizations. The apparent closed-endpoint problem in phi's one-step argument is harmless **on the actual positive-integer orbit**: its two endpoints would require M = -1 or -2. The sqrt(3) endpoints likewise require M = -1 or -3; Pell's require M = -2 or -1. Every transition therefore gives a ground hit at the same or next shift. Conversely each ground interval is uniformly separated from the circle origin, giving a bounded-delay transition and the positive-lower-density equivalence. This reproduces Audit 3's rigor rather than inferring density from finite data.

Independent exact quadratic comparisons and encodings checked **34,203** ground/descent instances across the three systems: M = 1,…,10000 and powers through 2^1400. They included **17,102** transition-to-ground checks, all stated power-of-two parity formulas, and maximum Pell dwell three. The Lean material is expressly an unbuilt specification with `sorry`, not kernel-verified evidence.

### E4 — Determinants and the scope of the adelic statement

**E4.1: passes.** Christoffel multiplication uses the monic shifted Chebyshev polynomial; Uvarov uses its reproducing kernel; the Poisson-kernel calculation gives Geronimus monic norms `h_0=1/sqrt(c(c-1))` and `h_k=2^(-(4k-3)) rho`. Their products give the printed determinants, including r = 1. The single and double Christoffel modifications at zero produce the M = 1 formula and the M = 2 Wronskian; the latter's nondyadic polynomial norm is exactly `-(8r²-1)/2^(4r²-4r)`.

Independent implementations used the **Leibniz determinant expansion**, not the companion's elimination routines, with Fraction coefficients in quadratic/biquadratic fields. At every r = 1,…,5 they checked 30 Christoffel/Uvarov instances, 20 Geronimus instances, all 15 shifted M = 0,1,2 cases and their norms, and all five coupled cases. The additional coupled norm at r = 5 is exactly **1/10880332376531662572355584**.

**E4.2(1): passes.** Partial fractions and derivatives of the algebraic arcsine Stieltjes transform put finitely many initial modified moments in a fixed number field. The rational-denominator recurrence then puts every moment in a fixed localization of its integer ring. Determinants and field norms retain a fixed finite denominator-prime set. This excludes a moving denominator prime band; it does not by itself exclude growing numerator factors or all approximation methods.

**E4.2(2): passes.** The explicit M = 0,1 norms have no odd-prime valuations. For fixed M the endpoint derivatives in the Christoffel Wronskian are polynomial in r after the dyadic factors are extracted, so its norm has at most polynomial amplification. The coupled all-r claim can be justified beyond its four finite tests: for r ≥ 2 the monic squared norm is `2^(-4r+5) rho_1 rho_2`, and both rho factors have biquadratic norm one. Hence

```math
N(\det H_r(\mu_{2,3}))=\frac{2^{-8r^2+28r-20}}9\qquad(r\ge2),
```

which proves the stated numerator-one and prime-support conclusions. **E4.2(3)** retains its exact identities but requires Major 3 for the claimed universal height interpretation.

### E5 — Exact sandwich, Audit 3 reconciliation, and honest scope

**E5.1: passes.** With the irrational carry convention `s_m=d_m+c_m-2c_(m-1)`, two zero signed digits force equal adjacent ordinary digits. Each nonzero signed digit touches at most two transitions, proving chi_N ≤ 2 sigma_1. Taking c_m = d_(m+1) and c_N = d_N gives signed prefix differences and last digit zero; the strictly bounded residual extends to a tail, proving sigma_1 ≤ chi_N, including N = 1. Independent exhaustive enumeration over **all 510 binary prefixes of lengths 1–8**, and every signed prefix for each, confirmed the sharp sandwich with a free integer part and admissible terminal residual.

Combining that sandwich with the stated Bugeaud–Evertse external input gives coefficient C/2 for signed weight, coefficient C for K_J up to O(1), and C/2 for the discrepancy gap. Audit 3's corrected sqrt(2)/3 and 3^(-1/3) targets, the Pell indexing, and the sharper ground criterion are consistently incorporated. The frontier keeps ordinary Hamming weight separate from transitions and signed weight. Reading labels and the unrefereed-preprint warning are explicit; comparative priority/strongest-known claims remain literature-dependent and were not independently established by these computations.

The note correctly leaves normality, simple normality, nonnormality, disjunctivity, strict discrepancy bounds, and polynomial transition growth open for sqrt(2), sqrt(3), and phi themselves. No benchmark-status change follows. Generic countermodels exclude generic transfer arguments; they do not prove that an algebra-specific transfer argument can never work.

## Integrity and required disposition

Audited source SHA-256 values:

- Script: `c9b61a1bdc8a2e71e546d7b2ee8da3cf71a78518f852b4441c56d312bfe4dc77`.
- Note: `9d54720a5bf152b542c6ca8756dc44f740cc0c714c103ad39a9ae16fdf3f2d0b`.

Only this review report was written. No source, registry, benchmark, Lean file, or git state was edited; no build, commit, or WSL invocation was made. The successful certificate run does not resolve the paper-level failures above. Apply the three Major repairs and the three small precision fixes, then reconcile the note's summary and scope language with those repairs before accepting Track E.


## Post-Repair Verification

**Verdict: ACCEPT. Remaining findings: 0 Critical, 0 Major, 0 Minor.** All three Major and three Minor findings above are resolved in the repaired note and companion script. This appended disposition supersedes the original repair-required verdict for the source hashes below; the original report remains unchanged as a historical record.

**Cross-model review is not independent human peer review.** This verification checks the paper arguments and exact finite certificates; it does not confer kernel verification or independently establish literature/priority claims.

### Windows reproduction and reconciliation

Ran `python -B scripts/phase28_algebraic_pell.py` directly on Windows, without WSL. Exit code **0**. Verbatim exact-summary stdout:

```text
Phase 28 Track E exact verification summary:
  E1 checks: 5402
  E2 checks: 1529
  E3 checks: 75044
  E4 checks: 610
  E5 checks: 81
  AST check: 1 (40 audited top-level functions, ZERO floats)
  TOTAL [exact] checks: 82667
```

The note's headline table, Section 9 certificate table, and repair log agree exactly on these section counts, **82,667** total checks, **40** audited functions, and zero floats in the audited scopes. All printed finite readouts also agree with the note: the Wieferich maxima and representatives, restricted-a maximum, countermodel prefixes, six discrepancy enclosures, piecewise DP values, transducer counts, and five coupled norms. A literal full-stdout-to-note match cannot be asserted: the note contains no verbatim stdout transcript and formats its numerical tables with thousands separators. This is exact numerical/content agreement, with the actual summary transcribed verbatim above. The note's approximate runtime is machine-dependent.

An independent AST traversal confirmed **40** included top-level functions and **zero** forbidden float/complex literals, true divisions, negative literal exponents, float/complex conversions, two-argument `pow` calls, evaluation calls, or non-integer math attributes. Nested functions and module statements were included. The documented isolated decimal-readout function alone was excluded. The total counts successful `check` calls; internal `assert` guards are additional.

### Verification of each repair

- **M1 ? Proposition E1.4: resolved.** The general reduced denominator is correctly `q^2/gcd(D,q^2)` under `gcd(a,q)=1`. The repaired 3- and 5-families require exact valuation one; the stated odd-valuation extensions reduce to denominator 3 or 5 at the larger q and are valid. The 7-family requires `v_7(D)=1` and `3` not dividing D, so `D=7m` has `gcd(m,63)=1` and denominator 63. Independent orbit enumeration confirms exactly the two listed half-density orbits, the fixed-a=5 iff condition `m in +/-<2>`, and an adapted a from the displayed seven-element set for every one of the 36 unit classes. Each of the four square cosets meets the half-density set in three elements. The D=21,35,27,50 counterexamples and the repaired witnesses are explicitly retained and pass. The coprime-D extension uses all-unit bounds at the exceptional denominators rather than extrapolating from square-class examples. The D=7 witness and its asymptotic consequence remain intact.

- **M2 ? Countermodel C: resolved.** The new order `1-D_N = Theta((log N)^2/N)` has a paper argument for both bounds and for arbitrary sufficiently large N, not merely powers of two. For the upper bound, a run contributes at most `ceil(log_2 N)-1` interior shifts, and there are at most that many runs. For the lower bound, both endpoint clusters contain more than N/10 points; each of the `L-ceil(log_2 h)` completed runs contributes h interior points, where `L=floor(log_2 N)` and `h=floor(L/2)`. The positive- and negative-discrepancy interval cases give exactly the displayed minimum. Its interior-count term eventually dominates the minimum and has the claimed leading coefficient 1/2; this proves the asymptotic lower bound without inferring it from measurements. An independent 160-bit integer enclosure computation checked the upper bound for every `4<=N<=4096` and the lower bound for every `256<=N<=4096`, including non-powers of two. The six exact open brackets at N=256,...,8192 match the note. The script's +/-N error allowance for the scaled sorted-orbit discrepancy is valid because every exact orbit point lies within one common dyadic cell of its truncation.

- **M3 ? Theorem E4.2(3): resolved.** The gcd formula is valid for every positive p,q and `r>=1`. After removing g, primitive odd p gives odd norm; primitive even p forces odd q and exactly one factor of 2 in the norm. In the latter case division by sqrt(2) gives `beta=q_0+(p_0/2)sqrt(2)` with coprime coefficients and odd constant coefficient. Thus both cases reduce to primitive beta of odd norm. An odd prime cannot divide both coefficients of `beta^(2r)`: the quotient by that prime is reduced, since `X^2-2` has nonzero discriminant modulo every odd prime, including primes dividing the norm. A vanishing power would force both coefficients of beta to vanish. Odd norm excludes the remaining common factor 2 and forces A_r odd. This establishes `gcd(P_r,Q_r)=g^(2r) 2^(epsilon_2 r)` and `gcd(A_r,2B_r)=1`. The argument covers either sign of the norm, p or q equal to one, arbitrary common g, and the primitive even-p exception. An independent direct integer-power sweep verified the formula, beta-power identity, and lowest-terms property in **76,800** cases (`1<=p,q<=80`, `1<=r<=12`). The three former counterexamples now correctly collapse to Pell subsequences. For odd reduced norm greater than one, the stated exponent describes the reduced linear-form remainder; dividing by A_r adds one to the rational-error exponent and preserves the same strict-degradation dichotomy. The scope language is appropriately restricted to the stated families. The added all-r coupled norm formula also follows from the displayed degree-2 orthogonality and product of squared norms, with r=2 as base case; its five finite values agree with the script.

- **m1 ? Countermodel B: resolved.** The equality is restricted to `N>=2`, and the exceptional value at N=1 is explicitly zero. The isolated-one carry recurrence gives weight k at `N=k^2` for k>=2 and preserves it up to the next square; the initial N=2,3 cases have weight one. The script explicitly checks every `1<=N<=500`.

- **m2 ? Proposition E1.3(1): resolved.** The numerator is reduced to the least positive residue u_0 before either optional shift is tested. The `u=88,Q=63` regression correctly gives `u_0=25=121_4`; the raw numerator and its raw shifted alternative fail as documented. Coprimality excludes a zero normalized residue, and the boundary orbit is handled by the permitted shift.

- **m3 ? Proposition E1.3(3): resolved.** Existence of the approximating coprime square-residue representatives is now a separate explicit hypothesis (b), and the shadowing deduction explicitly requires both (a) and (b). Its Conditional / Heuristic evidence label remains intact.

### Append-only integrity

The original report comprised **24,987 bytes**, with SHA-256:

```text
12197c3dc5ab0f87cffdbe14a5f03c96b4e1adba0a893fa07f8dec5eeab8e25f
```

After this append, the SHA-256 of the first 24,987 bytes was checked against that value and matched; a direct byte comparison also confirmed that every original byte was preserved.

Reviewed repaired sources (SHA-256):

- Script: `80f12ad81929fbe93a03ce090d8854b2e2c6000e740bee5ae971e1ecd1d2b6d6`.
- Note: `20debfbe165c0e50dfa5473ce8b3ed4d574842b051042ca69c1810f4378a77eb`.

Only this section was appended. No source, other note, script, registry, benchmark, or git state was edited; no commit or WSL invocation was made. All auxiliary verification ran in memory with `python -B`.
