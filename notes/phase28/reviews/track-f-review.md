# Phase 28 Track F adversarial review

**Verdict: REPAIR REQUIRED.** The arithmetic certificate reproduces, and several of the proposed barriers are sound in their stated restricted models. However, seven Major findings affect the purported self-contained Euler-square argument, the theta-cube conclusions, the correlation barrier, and the scope of the reciprocal-product conclusion. No Critical finding was established. Five Minor findings require narrower wording or explicit conventions.

This is an independent cross-provider model review of the Antigravity Gemini 4 deliverable. **Cross-model review is not independent human peer review.** Passing finite assertions does not establish the unbounded paper claims.

Reviewed files:

- `notes/phase28/modular-reciprocal-boundaries.md`, SHA-256 `8d15a7027d19b3fb96c4dce7ba1682db3da5d3bceb2479a7902356962eeb2f37`.
- `scripts/phase28_modular_reciprocal.py`, SHA-256 `00badfa54daa3030945906549935671b7930c1ca65234ccd782ad4538211c9d4`.

## Reproduction and independent checks

Ran `python -B scripts/phase28_modular_reciprocal.py` directly on Windows, without WSL. Exit code was **0**, stderr was empty, and the final line was:

```text
ALL CHECKS PASSED: 27966 [exact] + 69140 [encl] = 97106 assertions (elapsed ~13230 ms)
```

Measured subprocess wall time was **13.3969381 seconds**. Thus the advertised approximately 11–12 seconds was not reproduced literally on this run; the difference is ordinary timing variability. Comparing the complete stdout to the note's reproduction fence produced exactly one changed line: `elapsed ~11712 ms` in the note versus `elapsed ~13230 ms` here. All other stdout, including every enclosure, count, period, continued-fraction prefix, and witness, matched verbatim. A strictly verbatim comparison including elapsed time therefore fails; a comparison excluding only that timing field passes.

An independent `ast.parse`/`ast.walk` audit found **51 function definitions, 139 `ex`/`en` call sites, zero float/complex constants, and zero `ast.Div` operations**. Imports are `__future__`, `ast`, `Fraction`, `factorial/gcd/isqrt`, `Path`, `time`, and `NamedTuple`. Inspection of powers, arithmetic, and the interval routines found no numerical floating-point path. The fixed-scale interval operations round outwards; the Taylor remainders, Machin formula, Euler–Maclaurin bound, and gamma integral are consistent with the certificate. The counters count successful calls, not independent mathematical propositions.

Additional checks were run as in-memory Windows `python -B` programs, without creating helper files:

- Recomputed the genus–Pall product by integer factorization for **every `1 <= m <= 100000`**: no violation of `G(m)^12 < 3^12 m^5`.
- Proved periodic partial sums for each of the **30 isometric and 18 signed-power-of-3 factors** by exact polynomial identities, rather than checking two repeated finite prefixes alone. For period `P` and `A(u) = sum_{j<P} S_j u^j`, verified `(1-u^P) N(u) = (1-u) D(u) A(u)` for all 48.
- Computed the actual one-dimensional **full Wasserstein distances**, using sorted defect distributions, for both displayed schedules. The iterated example gives `W_1 = 0.005015085780065921`, below `E_2/l_2 = 0.02962962962962963`; the mixed example gives `0.01612421870794498`, below `0.037037037037037035`. These decimal displays summarize comparisons made with exact fractions. The submitted script itself checks only the mean-defect inequality at lines 1105 and 1123, not the full Wasserstein distance.
- Independently summed unordered cube triples with permutation multiplicities and propagated residues through **`M = 570807`**. All **531414** plateau positions for `a = 1,2,3` passed. The jump sites are `81, 2187, 59049`, with pole/depth `3,6,9` and scaled coefficient `1 mod 9`. The maximum coefficient pole before each jump is `1,4,7`. The first drops are `783, 21141, 570807`, with depths **`2,5,8`**, respectively.
- Independently reconstructed the full rational prefixes and tails of the `(124,127,7)` witness: fractional parts `22/27` and `4/27`, innovation `I_{1,2}=3`, both single tests fail, and the joint interval has both endpoints strictly between 6 and 7. Its displayed endpoints are `6.031828703703703` and `6.052377823444894`.
- Integrated the first 30 exact affine branches of the doubling-map construction. Survival has measure `2^(1-j)`, the current scaled gap is uniform on `[0,1]` on each surviving branch, and its unnormalized integral is half the survival measure.

## Major findings

### Major 1 — F1.1's arithmetic reduction contradicts Stage 0.2 and GF-43

**Location:** note lines 47–49; compare Stage 0.2 sections 3–4 and GF-53 lines 35–41.

The displayed coefficient sequence of `E(q)^2` is not valued in `{-1,0,1}`: its coefficient at `q` is **`-2`**. Nor is support confined to shifted integers with every prime factor `1 mod 12`: the coefficient at `q^4` is **1**, while `12*4+1 = 49 = 7^2`. The correct support permits square factors at the excluded primes. The support density is proportional to **`(log X)^(-3/4)`**, not `(log X)^(-1/4)`.

More substantially, Stage 0.2 applies the remainder estimate to the **selected signed endpoint measure `B_v` and a sifted predecessor**. It explicitly does not supply a general two-point CM remainder. Lines 48–49 replace this with simultaneous sifting of both shifted integers, without constructing the sequence or proving its remainder and dimension. That is not the audited argument.

**Repair:** restore the square-part decomposition, sign/coefficient distinction, density exponent, selected measures, small-prime classes, and order of limits from Stage 0.2. The inherited frequency theorem and the new numerical enclosure survive; this purported self-contained proof does not presently justify them.

### Major 2 — F2.2 does not prove unconditional sharpness of exponent 1/3

**Location:** note lines 188–192 and 198.

The upper bounds `G(m) <<_epsilon m^(1/3+epsilon)` and `G(m) < 3m^(5/12)` check out. But the asserted sharpness is justified only by cubes of Mersenne primes. To make that an asymptotic lower-bound sequence requires unbounded Mersenne primes, or another proved family with comparable 2-adic valuations of `p+1`. Neither is supplied. Products of the finitely many known Mersenne primes do not give an unbounded sequence here: each prime occurs to exponent three in that proposed construction.

**Repair:** retain the unconditional upper bound and label the proposed sharpness construction Conditional on an appropriate infinite prime family, or supply an unconditional construction. The local exponent `alpha_3` really is sharp at `(p,e)=(3,1)`; that does not establish sharpness of the global asymptotic exponent.

### Major 3 — F2.2(3) drops the uncontrolled class-group excess from the quantitative lower bound

**Location:** note lines 193 and 199.

Writing `H(m)` for the excess 2-adic class-number valuation beyond genus, the stated ingredients give, up to fixed exceptional factors,

```math
\eta_3(m) \gg_{k,\varepsilon} m^{1/6-\varepsilon} 2^{-H(m)}.
```

The condition that `H(m)` does not reach approximately `(1/6) log_2 m` does not imply the displayed `m^(1/6-epsilon)` lower bound. For example, an allowed excess of `(1/12) log_2 m` consumes a factor `m^(1/12)` in this argument. Even divergence needs a quantified margin below the threshold; merely excluding the threshold with an unspecified `o(1)` does not give that margin.

**Repair:** retain the factor `2^(-H(m))`. State the advertised exponent under `H(m)=o(log m)`, or state a lower exponent under `H(m) <= (1/6-delta) log_2 m` with fixed positive `delta`. Define `eta_3` explicitly, including the convention at unrepresented indices.

### Major 4 — F2.2(4)'s zero-Siegel density assertion needs a proof not present in its cited source

**Location:** note lines 194 and 200; GF-43 lines 155–176.

GF-43 proves an `L^2` periodic approximation on squarefree `n = 1 mod 8` and obtains anti-concentration on a **positive-density selected subset**. It does not state the claimed all-represented-residue, density-one result or an all-support bound for bounded odd part of the class number.

The step “can only match ... when `odd(r_3(m)) = O_{k,C}(1)`” also does not follow pointwise from `r_3(m) <<_epsilon m^(1/2+epsilon)` and a neighboring coefficient of square-root size: those estimates allow an unbounded ratio. A density argument could instead truncate that ratio using tightness, but it must be proved. Finally, a continuous distribution for `r_3(m)/sqrt(m)` alone does not exclude a thin set of *unnormalized* class numbers: the normalization varies with `m`. GF-43 addresses a related moving-scale issue with a specific finite-period approximation and a derivative estimate, not continuity alone.

**Repair:** provide the extension through square parts and represented residue classes, a cutoff argument for the neighboring coefficient ratio, and the moving-scale thin-set estimate. Otherwise withdraw F2.2(4) and its unconditional summary claim. This finding is an unfilled proof obligation, not a counterexample to the proposed density statement.

### Major 5 — F2.3's universal asymptotic-correlation barrier is false at its stated precision

**Location:** note lines 209–211; script lines 779–789.

An `O(X^(-1/2))` relative perturbation estimate does not preserve a theorem having a smaller error. The claim includes `d=1, h_1=0`. Take exactly the script's perturbation `delta_n = 4` on represented indices. Legendre's theorem gives a support count `(5/6)X + O(log X)`, so this changes the summatory function by

```math
\frac{10}{3}X + O(\log X).
```

But the known three-dimensional sphere estimate gives

```math
\sum_{1\le n\le X} r_3(n)
= \frac{4\pi}{3}X^{3/2} + O_\varepsilon(X^{21/32+\varepsilon}),
```

whose error is `o(X)` for small fixed `epsilon`. Thus this allowed perturbation is distinguishable by an already known fixed-order asymptotic. See Heath-Brown, *Lattice points in the sphere*, [author's institutional record and paper](https://ora.ox.ac.uk/objects/uuid%3A4b17126d-c3a0-4827-8fa2-0ad82872d17e), 1999, pp. 883–892. The search-indexed paper states the bound in radius notation `O_epsilon(R^(21/16+epsilon))`; direct fetching of the PDF returned HTTP 403.

The finite script checks only `0 < difference < base` at one cutoff and four two-point shifts. It proves neither the universal fixed-order estimate nor its comparison with published errors.

**Repair:** specify exactly which leading terms and error thresholds a perturbation preserves. Supply moment bounds and positive main-term hypotheses for arbitrary shifts/order. Withdraw the assertion that no fixed-order asymptotic theorem can distinguish the values; the weak relative comparison does not establish it.

### Major 6 — F2.3 asserts an unsupported transcendence result for the dual nome

**Location:** note line 215.

The prefactor's transcendence can be justified by Gelfond–Schneider. The same argument does **not** prove transcendence of `exp(-pi^2/(k log 2))`. Already for `k=1`, the usual four-exponentials setup with `(x_1,x_2)=(log 2,i*pi)` and `(y_1,y_2)=(1,i*pi/log 2)` yields exponentials `2,-1,-1,exp(-pi^2/log 2)`. Invoking that setup as a proof would invoke the **four exponentials conjecture**, not the six exponentials theorem. See [Waldschmidt's primary lecture notes, slide 40](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/AWSBeamer3.pdf).

No applicable unconditional theorem establishing this special transcendence statement is supplied. Moreover, transcendental parameters do not by themselves rule out useful rational approximations of a value.

**Repair:** retain the exact inversion identity and certified numerical interval; remove the asserted nome transcendence and universal obstruction, or supply a valid named theorem with its hypotheses checked.

### Major 7 — F3.2's conditional conservation theorem is advertised as an unconditional refutation of all schedules

**Location:** note lines 227, 250, 264, 273, and 278.

The one-step coupling is sound: on each full old-period block, multiplication by a signed power of `b` preserves the symmetrized old orbit law, and the geometric tail gives exactly the stated `E_k/l_k` estimate. The complete 48-factor classification and both finite examples also check out.

However, the non-realization conclusion requires the explicit additional condition

```math
\Delta(y_1) > \sum_{k\ge2} E_k/l_k.
```

Neither the factor classification nor period divisibility establishes this strict inequality for every schedule. A summable upper bound on successive changes is not itself a positive lower bound on their limiting mean. Without the displayed inequality it permits the defect to decrease to zero. The broad abstract hypotheses even allow identity factors with `y_0=1/2`, which plainly realize the point mass; that example is outside the finite nontrivial roster, but illustrates why the positivity condition cannot simply disappear.

**Repair:** state “all 48 factors, and mixtures, **under the stated summable-loss/positive-defect condition**” everywhere, including the title and scope remark, or prove a separate positive lower bound for every claimed admissible schedule. The conditional theorem does not close the entire class as presently advertised.

## Minor findings

### Minor 1 — F1.3 needs the precise local, averaged model scope

**Location:** note lines 100–110, 121, 135, and 137–139.

The renewal construction passes in its continuous Palm-mean interpretation. Its pair densities are measures/averages, not samplewise deterministic identities. The higher-order vanishing is for configurations of diameter **at most `1/(K*rho)`**, with endpoint equalities interpreted measure-theoretically; it is not a verification of arbitrary configurations on every scale. Its signs also model sign correlations, whereas line 100 writes a correlation of the actual, non-unit Fourier coefficients.

Use that precise scope in the introduction and summary. “Exactly two routes remain” is not a consequence of constructing one adversarial model; it identifies two proposed inputs, not an exhaustive classification of all possible methods. Also replace `W_+/N = 1/(4K)` for a sample prefix by the appropriate limiting mass fraction.

### Minor 2 — F2.1's consequence overstates what a sparse exceptional set excludes

**Location:** note line 172.

The proof excludes positive-density bounded-tail isolation, and a scheme requiring an entire progression of `X^epsilon` successful sites is incompatible with `X^o(1)` total sites. It does not exclude a scheme using only a sparse selected subset of a progression. Specify that success-count requirement instead of “every” CRT scheme. The prime families `2^r d-1` are also not generally Proth primes, whose defining form has a plus sign.

### Minor 3 — F3.3 needs a normalized positive rational parameter and a small-denominator case

**Location:** note lines 286–295.

State `1 <= r < D` explicitly. The zero-carry proof uses precisely that assumption; it is not implied by `gcd(r,D)=1`. With arbitrary signed `r`, even the positivity implicit in the reciprocal and the proposed positive partial-quotient cap can fail. In the reciprocal Diophantine argument, handle a nearest integer `p=0` separately: then `q||qx||=q^2 x >= x`, which suffices for the proposed bound. The `p>=1` argument covers the other case.

### Minor 4 — F4.3(2) cannot make an exact exclusion test depend exclusively on finitely many top digits without a margin

**Location:** note line 366.

The qualitative distinction between bottom residues and real-circle position is useful. The claimed exact finite top-digit dependence needs a distance from the threshold. For example, take `Q=1`, `tau=1/4`, `e=12`, and reduced numerators `A=398579` and `A'=398581`. Both have the same first six ternary digits (`floor(A/3^6)=floor(A'/3^6)=546`), and neither is divisible by three. Yet `{-A/3^12}>1/4` and `{-A'/3^12}<1/4`. For any fixed number of leading digits, the same construction works at sufficiently large `e`.

This is a counterexample to the general digit-dependence justification, not an assertion that these two numerators occur in the actual cube sequence. Add a quantitative separation margin or describe a sufficient leading-digit test with an undecided boundary case. No such margin for the actual sequence is proved here.

### Minor 5 — A natural boundary does not establish nonmodularity

**Location:** note line 371.

Fabry's theorem supports the unit-circle natural boundary of the sparse cubic series and hence its nonrationality. It does not establish “nor modular”: modular `q`-series can also have the unit circle as a natural boundary because singularities accumulate at rational boundary points. Specify a modular class and give a separate argument, or remove that conclusion. The term-test divergence statements themselves are correct.

## Theorem-by-theorem disposition

- **F1.1:** numerical certificate **passes**, including the tightened strip bound; inherited Stage 0.2 frequency conclusion survives. The rewritten arithmetic proof requires Major 1.
- **F1.2:** **passes**. With `z=KL>3`, the uniform count bound is `1+2m <= 3m < mz`. Keeping the exact `-mL` term gives the displayed triangular identity and positive deficit `(2z-1)(z-2)/(4K)`. Negative endpoints satisfy the older, easier bounds; GF-53 supplies the remaining renewal/discretization argument.
- **F1.3:** **passes in the local Palm-mean model**, subject to Minor 1. The surviving branches have probability `2^(1-r)` and uniform current gap, giving a geometric cluster of mean two, mean cycle length four, and positive-gap length `1/K` per cycle. The two nonzero local pair densities are both `K/4`; the two densities ending at minus vanish. Thus all four listed cancellation combinations vanish. Two-step spans are at least `1/K`, eliminating all local configurations of order at least three. The reverse recurrence gives the stated Jacobsthal intervals and density `1/J_r <= 1`; their interiors tile the positive half-line. For `H<L` this bounds the within-cluster predecessor mean by `KH`; for `H>=L`, bounding the number of accessible renewal cycles using the long gaps gives the stated `2+2m-(m mod 2) <= 3m <= KH` bound, including the local contribution. Minus endpoints obey the analogous, smaller count bound. Integration gives the triangular bound. Bounded gaps and a positive mass of long gaps give all fixed gap moments. This supports a local sign-model barrier, not the broader claims identified in Minor 1.
- **F2.1:** the **stated theorem passes**. It explicitly assumes **`e>=2`** at lines 154–155 and in the script at line 616. The suggested `e=1` Mersenne counterexample is therefore excluded in this version; it would indeed fail at `p=3,7,31,127`. The parity/LTE argument for `e>=2`, the two-term tail floor, and the squarefull/rest/Mersenne counting decomposition are valid. The 14 finite subset products reproduce. Narrow the consequence as in Minor 2.
- **F2.2:** the Pall parity formula, `alpha_3`, its unique local equality, the global `5/12` bound, and the `1/3+epsilon` upper bound **pass**. The local ratios above one occur only at primes 3, 5, and 7 for exponent `5/12`, and their product is below three by the displayed integer comparison. The neighboring Siegel lower floor is valid. Global sharpness and the subsequent pointwise/density conclusions require Majors 2–4.
- **F2.3:** the Jacobi inversion, Lambert/Eisenstein coefficient identity, and `K_2` factorization **pass**. The universal correlation-method conclusion and asserted dual-nome transcendence require Majors 5–6. The script's finite correlation inequalities should not be described as certification of arbitrary-order asymptotics.
- **F3.1:** **passes**. Small run errors force coherent rounded numerators and approximations of accuracy `O(b^(-M-L))`. If the product defect vanishes, prime-power factorization puts the rational approximation in the discrete positive set `{D p^j}`; an irrational fixed `x` stays a positive distance from that set. Otherwise the nonzero integer defect gives `L<=M+O_x(1)`. Consecutive maximal runs yield the escape lower bound, counting a long inter-run gap as multiple escapes. Expanding the two numerator transitions gives the exact congruence. The stated length margins make `|R_2-uv|<b^(L_1+g)`, hence force equality. The script certifies the algebraic identity, not genuine irrational runs.
- **F3.2:** the one-step `W_1` bound and the **conditional** limit theorem **pass**. Invariance supplies the reference law on each complete old-period block, the first `a` positions cost at most `a/2`, and the remainder is a geometric tail. Summing finite losses gives convergence; complete blocks covering more than half of an arbitrary prefix give the liminf factor `1/2`. The optional `P_{y_{k-1}}=o(l_k)` condition controls incomplete blocks. The unconditional class-wide headline requires Major 7.
- **F3.3:** **passes after the conventions in Minor 3**. Shallit's primary paper confirms the needed bound: its folding recursion is Theorem 1, and its explicit finite alphabet is Theorem 8. See [Shallit's author-hosted paper](https://cs.uwaterloo.ca/~shallit/Papers/scf.pdf), pp. 3–7; its positive partial quotients belong to `{b-2,b-1,b,b+2}`. Rational translation and reciprocal preserve a positive Diophantine constant with the stated coarse cap. Summing the sparse positive digit perturbations by dyadic intervals gives the claimed `b/(b-1)^2 * (ceil(log_2 N)+1)/N` upper bound. This is an upper rate estimate, not an exact equality.
- **F4.1:** **passes for the displayed family and leading quadratic exponents**. The coefficient valuation gives the stated forced divisibility of `P`; it does not assert exact valuation of the full sum. Independently expanded `3(q-e_P)-4(ell+e_P)`, checked additional non-grid rational instances, and verified both regimes of its nonnegativity proof. The equality constraints really force `(alpha,beta,gamma)=(0,1,0)`. The finite ledger correctly has 252 forms and 356 admissible grid points. This does not exclude other Padé families or additional common factors not represented by this forced divisibility.
- **F4.2:** **passes**, including all three requested scales. AM–GM plus orbit multiplicity gives the two-order jump. For fixed valuation sum, the smallest cube sum is attained by the balanced valuations; this justifies the minima used at `10*3^(3a)` and `29*3^(3a)`. Only the second diagonal intervenes before the latter threshold. The independent full computations above establish the requested finite cases beyond the submitted cutoff 2500.
- **F4.3:** the multi-packet witness and real-circle interval argument **pass**; dividing the prefix recurrence by `4^Delta` retains information lost by a single fractional-part packet. The all-prime term-test obstruction for the original `C_1(3)` series **passes**: 2-adic valuations go to minus infinity, 3-adic valuations do so along `i=3^k`, and every other prime sees unit terms. These are obstructions to directly evaluating that series, not to every possible transformed method. The stronger leading-digit and nonmodularity wording requires Minors 4–5.

## The strip-bound question, explicitly resolved

There is **no failed `M=8` strip bound in the reviewed version**. The exact strip half-width is **`r=1/2`**, with real `s` in `[3/8,1/2]`, matching the Cauchy disks of radius `1/2`. For `u=a+ib`, put `R=|u^2|=a^2+b^2`. The lower bound `Re Ein(u^2)>-1/3` is valid over the whole strip. For `R>1`, `Re(u^2)=R-2b^2 >= R-1/2>0`, so splitting the integral gives `Re Ein(u^2)<4/3+2 log R`. Crucially, positivity of that real part also permits

```math
e^{-s\operatorname{Re}(u^2)}
\le e^{3/16}e^{-3R/8}.
```

Consequently the three global majorants in the note are, with outward-rounded independent interval evaluation:

- `|f_J| <= 2 exp(9/8) < 6.1604336979` when `R<=1`;
- `|f_J| <= 4(e+1) exp(-5/16)/sqrt(3) < 6.2823863750` when `R>1`;
- `|f_p| <= 3 exp(3/8) < 4.3649742439` everywhere on the strip.

Each is strictly below eight, including the boundary `|Im u|=1/2` and negative real parts. The Boole remainder uses `4h=(2h)/(1/2)` correctly. Stage 0.2's valid but coarse bound 256 does not preclude this sharper bound. The narrow numerical enclosure is therefore not undermined by the suspected strip error.

Only this review file was written. The audited note, script, registry, benchmark files, and git state were not edited by the reviewer; no commit was made.

## Post-Repair Verification

**Verdict: ACCEPT. Remaining findings: 0 Critical, 0 Major, 0 Minor.** All seven Major findings and all five Minor findings above, together with the reproduction timing note, are resolved in the repaired note. The companion script is byte-identical to the script reviewed above. This appended disposition supersedes the original repair-required verdict for the source hashes below; the original report remains unchanged as a historical record.

**Cross-model review is not independent human peer review.** This verification checks the repaired paper arguments against the findings above and re-runs the exact finite certificate. It does not confer kernel verification, and it does not independently re-establish the cited literature beyond the corrections already recorded in the original review.

### Windows reproduction and reconciliation

Ran `python -B scripts/phase28_modular_reciprocal.py` directly on Windows, without WSL. Exit code **0**. The final line was:

```text
ALL CHECKS PASSED: 27966 [exact] + 69140 [encl] = 97106 assertions (elapsed ~11730 ms)
```

The opening line was the script's own AST audit: `51 functions, 139 ex/en sites, 0 floats, 0 '/' operators`. An independent `ast.parse` / `ast.walk` of the same file reproduced those four counts: 51 `FunctionDef` nodes, 139 `ex` / `en` call sites, zero float or complex constants, and zero `ast.Div` nodes. No error text was emitted.

Every deterministic stdout line matches the note's reproduction fence verbatim. The single difference is the timing field: this run printed `elapsed ~11730 ms`, while the fence records `elapsed ~11712 ms` and the original review recorded `elapsed ~13230 ms`. That is the host variability the repaired note now states explicitly. SHA-256 of `scripts/phase28_modular_reciprocal.py` is `00badfa54daa3030945906549935671b7930c1ca65234ccd782ad4538211c9d4`, identical to the hash recorded in the original review.

### Verification of each repair

- **M1 — F1.1: resolved.** The simultaneous two-point sifting claim is gone. The repaired reduction restores Stage 0.2 §§3–4 and GF-43: square-part decomposition \(l = 12m + 1 = v^2 u\), with \(v\) supported on primes \(5, 7, 11 \pmod{12}\) and \(u\) on primes \(1 \pmod{12}\); non-unit coefficients are distinguished from signs (\(a(1) = -2\), and \(a(4) = 1\) at \(49 = 7^2\)); the support density is \((\log N)^{-3/4}\), with the operative formula \(\rho \sim \mathcal W \prod_{p \le N,\, p \in \mathcal P}(1 - 1/p)\) and GF-43's constant \(\mathcal W = 4 e^{3\gamma_E/4} \prod(1 - p^{-2})^{-1} / \Gamma(1/4)\). The argument uses the selected signed endpoint measure \(B_v\) and predecessor sifting on \(\mathcal C_{v,h}\) with \(g_h(p) = 1/(p - 1)\), level \(z = D = X^{1/2 - \varepsilon}\), \(s = 1\), and \(F_{3/4}(1) = A_{3/4}\). The order of limits fixes \(t\), \(\varepsilon\), \(V\), \(T\), \(J_0\), and the band before \(N \to \infty\), then sends \(J_0 \to \infty\), then \(T, V \to \infty\) and the selection loss to zero, and only afterwards \(\varepsilon \downarrow 0\). The displayed constant identities agree with Stage 0.2: \(2^{1/4}/2 = 2^{-3/4}\), and \((1 - 1/(p - 1))(1 + 1/(p(p - 2))) = 1 - 1/p\). No general two-point CM remainder is asserted.

- **M2 — F2.2(2): resolved.** The unconditional bounds \(G(m) < 3 m^{5/12}\) and \(G(m) \ll_\varepsilon m^{1/3 + \varepsilon}\) remain, as does sharpness of the local exponent \(\alpha_3\) at \((p, e) = (3, 1)\). Global exponent-\(1/3\) sharpness is labeled `Conditional` on infinitely many Mersenne primes, with the stated extension to primes satisfying \(v_2(p + 1) = (1 - o(1))\log_2 p\). For a Mersenne prime the note records \(G(p^3) = 2(p + 1) > 2 m^{1/3}\), and products of distinct such cubes satisfy \(G(m) = \prod_i 2(p_i + 1) > 2^t m^{1/3}\). Unconditional global sharpness is marked `Open`, including the observation that products of cubes of the finitely many known Mersenne primes give only finitely many values.

- **M3 — F2.2(3): resolved.** \(\eta_3(m)\) is defined for represented indices and set to \(+\infty\) when \(r_3(m) = 0\). \(H(m) = v_2(r_3(d)) - \omega_{\mathrm{odd}}(d)\) is defined from the decomposition \(m = 4^a s^2 d\), and \(2^{v_2(r_3(m))} = 2^{H(m)} G(m)\) follows from that definition together with Pall's product. The factor \(2^{-H(m)}\) is retained in \(\eta_3(m) \gg_{k,\varepsilon} m^{1/6 - \varepsilon} 2^{-H(m)}\). The exponent \(1/6 - \varepsilon\) is stated only under \(H(m) = o(\log m)\), and \(m^{\delta - \varepsilon}\) only under the fixed margin \(H(m) \le (1/6 - \delta)\log_2 m\). The note records that an excess of about \((1/12)\log_2 m\) consumes a factor \(m^{1/12}\).

- **M4 — F2.2(4): resolved.** The all-represented-residue, density-one zero-Siegel claim is withdrawn. The inherited statement is restricted to what GF-43 Theorem 2 proves: an \(L^2\) periodic approximation of \(L(1, \chi_{-4n})\) on squarefree \(n \equiv 1 \pmod 8\), moving-scale anti-concentration on a positive-density selected subset of that set, and consequently \(X^{-1} \sum_{n \le X} w(r_3(n)) \to \infty\). The all-support extension is marked `Open`, with the missing square-part extension, the five represented classes modulo 8, the neighboring-ratio cutoff, and the moving-scale thin-set estimate named as open obligations. The same restriction appears in the executive summary, the external-input ledger, and the open-problem list.

- **M5 — F2.3(1): resolved.** Universal fixed-order indistinguishability is withdrawn. The repaired statement gives elementary discrepancy bounds \(O(X)\) at \(d = 1\), \(O(X^{3/2})\) at \(d = 2\), and \(O_\varepsilon(X^{(d+1)/2 + \varepsilon})\) for \(d \ge 3\) for \(r_3\), and \(O(X^d)\) for \(r_4\). A leading term is preserved only under an explicit positive main-term hypothesis (\(\gg X^{1 + d/2}\) for \(r_3\); proved \(\gg X^{d+1}\) for every shift of \(r_4\)). Heath-Brown (1999) is cited for \(\sum_{n \le X} r_3(n) = (4\pi/3) X^{3/2} + O_\varepsilon(X^{21/32 + \varepsilon})\). The radius exponent \(21/16\) converts to \(21/32\) under \(X = R^2\). The perturbation \(\delta_n = 4\) on the Legendre support \((5/6)X + O(\log X)\) shifts the sum by \((10/3)X + O(\log X)\), which exceeds that error. Script lines 779–789 are described as finite two-point checks \(0 < \mathrm{diff} < \mathrm{base}\) at cutoff \(N = 400\) and shifts \(h \in \{1, 2, 3, 5\}\); inspection of those lines confirms that description.

- **M6 — F2.3(2): resolved.** The Jacobi inversion identity and the certified interval \(q'(k = 1) \in [0.00000065486984,\ 0.00000065486985]\) are retained. Transcendence of \(e^{-\pi^2/(k \ln 2)}\) is marked `Open`. Prefactor transcendence is limited to the Gelfond–Schneider argument from \(2^{i\pi/\ln 2} = -1\). The four-exponentials setup with values \(\{2, -1, -1, e^{-\pi^2/\ln 2}\}\) is identified as the four-exponentials conjecture, not the six-exponentials theorem. The unsupported universal approximation obstruction is withdrawn. The open-problem list records the same nome question.

- **M7 — F3.2: resolved.** The hypothesis \(\Delta(y_1) > \sum_{k \ge 2} E_k / l_k\) is attached in the executive summary, the Section F3 introduction, the subsection title, Theorem F3.2(2), the finite-certificate paragraph, the scope remark, and the open-problem list. The theorem states that the inequality is essential and that identity factors with \(y_0 = 1/2\) give mean defect zero inside the abstract hypotheses. The one-step coupling bound remains. The note describes the script checks at lines 1105 and 1123 as the mean-defect inequality \(|\Delta(y_2) - \Delta(y_1)| \le E_2 / l_2\), and states that those checks do not compute the full one-dimensional \(W_1\) distance. Those lines perform exactly that absolute comparison of cycle means.

- **m1 — F1.3: resolved.** The theorem is scoped as a continuous Palm-mean sign model. Pair relations are Palm densities, with endpoint equalities measure-theoretic. Higher-order vanishing is limited to configurations of diameter at most \(1/(K\rho)\). Signs \(s(m) = \operatorname{sgn} a(m)\) are distinguished from the non-unit coefficients \(a(m)\). The positive-gap conclusion is the limiting mass fraction \(\lim W_+/N = 1/(4K)\) almost surely, equivalently the Palm cycle ratio. The exhaustive slogan is replaced by two named candidate inputs, with an explicit statement that they are not a classification of all methods.

- **m2 — F2.1: resolved.** The consequence excludes positive-density bounded-tail isolation and arithmetic-progression CRT schemes with \(M_0 \le X^{1 - \varepsilon}\) that require \(\gg X^\varepsilon\) bounded-tail sites. It states that an \(X^{o(1)}\) sparsity bound does not exclude a scheme using only a sparse selected subset of a progression. The exceptional primes \(2^r d - 1\) are called Riesel-type primes. The word Proth does not appear.

- **m3 — F3.3: resolved.** The hypothesis \(1 \le r < D\) is explicit in the summary and the theorem, and the zero-carry digit argument uses it. The case \(p = 0\) is handled by \(q \|qx\| = q^2 x \ge x\), which exceeds the stated reciprocal constant because \(D \ge 2\) and \(b \ge 3\). Shallit (1979, Theorems 1 and 8) is cited for the alphabet \(\{b - 2, b - 1, b, b + 2\}\). The Wasserstein bound is an upper estimate \(W_1 \le \frac{b}{(b - 1)^2} \cdot \frac{\lceil \log_2 N \rceil + 1}{N}\), not an equality of the rate.

- **m4 — F4.3(2): resolved.** The repaired test succeeds when \(d_+(Q A_M^{\mathrm{top}} / 3^t) > Q\tau + Q \cdot 3^{-t}\), and it fails outright when \(Q \cdot 3^{-t} < d_+(Q A_M^{\mathrm{top}} / 3^t) \le Q\tau\), with an undecided boundary band on the complementary ranges. The note states that no positive separation margin is proved for the actual \(C_1(3)^3\) numerators. The margin-free counterexample checks: for \(Q = 1\), \(\tau = 1/4\), \(e = 12\), both \(A = 398579\) and \(A' = 398581\) have \(\lfloor A / 3^6 \rfloor = 546\) and are not divisible by 3, while \(\{-A / 3^{12}\} = 132862/531441 > 1/4\) and \(\{-A' / 3^{12}\} = 132860/531441 < 1/4\).

- **m5 — F4.3(3): resolved.** Fabry's theorem is used for the unit-circle natural boundary and hence nonrationality of \(U_3(z)\). The conclusion "nor modular" is absent from the theorem. The note states that a natural boundary on \(|z| = 1\) does not by itself exclude modularity. The all-places divergence statements remain scoped as obstructions to direct evaluation of the series \(C_1(3)\) and \(C_1(3)^3\).

- **Timing note: resolved.** The reproduction ledger states that `elapsed ~... ms` varies with host load and quotes both `~11712 ms` and the original review's `~13230 ms`. This run's `~11730 ms` is a third value of that same field. All deterministic assertion counts, enclosures, periods, continued-fraction prefixes, and witnesses agreed with the fence.

### Append-only integrity

The original report comprised **24,666 bytes**, with SHA-256:

```text
b6627859082bfed7d3a04576ae93ed168c77a999dbd1a3b0692260cf2419985d
```

After this append, the SHA-256 of the first 24,666 bytes was checked against that value and matched; a direct byte comparison also confirmed that every original byte was preserved.

Reviewed repaired sources (SHA-256):

- Script: `00badfa54daa3030945906549935671b7930c1ca65234ccd782ad4538211c9d4` (unchanged).
- Note: `54beeefee86b10c42af04778706cf8233470b4d63fb797bef6bedadcf62becfd`.

Only this section was appended. The note, script, registry, benchmark files, and git state were not edited; no commit or WSL invocation was made.

