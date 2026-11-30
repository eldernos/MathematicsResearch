# Phase 28 Track D adversarial review

**Verdict: REPAIR REQUIRED.** Findings: **0 Critical, 9 Major, 5 Minor**.

Reviewed on 2026-11-28: [the Track D note](C:/Users/chaos/.t3/worktrees/MathematicsResearch/research-phase-20-gener-b08235755636abff/notes/phase28/classical-expansion-exploitation.md) and [the certificate script](C:/Users/chaos/.t3/worktrees/MathematicsResearch/research-phase-20-gener-b08235755636abff/scripts/phase28_classical_exploitation.py). This review reconstructs the mathematics as well as checking the finite certificate. **Cross-model review is not independent human peer review.** The surviving results are paper arguments with finite certificates and the stated external inputs, not kernel-verified theorems. This review authorizes no benchmark status change.

The central D1 quiet-band argument and the headline D3 bounds survive scrutiny. In particular, I found **no denominator obstruction invalidating the full-L_M bound 3.527898 or the bare/partial-translate bound 3.377684**. However, the general cancellation theorems, adaptive-family barriers, several D4 statements, and atlas comparisons need repairs before accepting the track as written.

## 1. Reproduction and certificate audit

Ran exactly the requested command directly on Windows, without WSL:

```powershell
python -B scripts/phase28_classical_exploitation.py
```

- Exit code: **0**.
- Elapsed time measured around the Python process with PowerShell `Stopwatch`: **1.4594677 seconds**, consistent with the note's approximately 1.4 seconds.
- Final output, matching the note's section 6.3 **verbatim**:

```text
ALL PHASE 28 TRACK D CHECKS PASSED: 7407 [exact] + 1061 [encl] + 1 [consistency] = 8469 zero-float assertions (AST verified).
```

An independent `sys.settrace` run counted calls to the three check functions: **7,407 exact, 1,061 enclosure, 1 consistency; total 8,469**. All returned successfully. These counts include utility preconditions and repeated arithmetic checks; they are not 8,469 distinct mathematical propositions.

An independent AST scan, separate from the script's self-audit, found:

- No float or complex literals; no `float`, `complex`, `eval`, `exec`, or `__import__` calls.
- Only these `math` calls: `comb`, `factorial`, `gcd`, `isqrt`, `lcm`, all integer-valued here.
- No negative exponent expressions and no integer-literal/integer-literal true divisions.
- Only the documented standard-library imports. Inspection of every true division found a `Fraction` operand or `Fraction`-valued intermediate on the executed paths. Modular inverses using three-argument `pow` remain integers.

The logarithm remainder bounds, square-root brackets, alternating Machin bounds, directed rational rounding, saddle-root brackets, and periodic prime-density tail bound are valid. Passing these checks does **not** certify statements that the code never tests: see especially M3–M7 below.

The displayed finite values reproduce the script output. There is nevertheless a substantive mismatch between D2's *specified construction* and the construction actually used to produce its table (M3).

## 2. Major findings

### M1 — D1.4 needs the hypothesis that the content prime does not divide c

**Location:** note lines 165–168; script lines 840–859 test only the canonical kernels.

The integration-by-parts and symmetry identities are correct. Their claimed general consequence for `den(S_M)` is false without controlling the factor `c^{-(n+1)}`. An extra factor of a prime in every integral can disappear on division by this factor.

An unbounded counterexample is

```math
P(t)=5t(t-1),\qquad a=2,\qquad c=10,\qquad Q(t)=5(t+1).
```

Take `u=1`, `v=0`, and prime 5. The stated content criterion holds, and the symmetry content is also divisible by 5. But `P/c=t(t-1)/2`, so all its partial sums are exactly those of the unscaled quadratic kernel. For every positive integer h,

```math
v_5(S_{5^h})=-h=-v_5(L_{2\cdot5^h}).
```

There is no extra cancellation, however large the proposed threshold `M_0(5)` is. This follows by applying Frobenius modulo 5 at exponent `5^h`: `5^h S_{5^h}` reduces to `S_1=3/4`, a 5-adic unit. Independent exact evaluations at M = 5, 25, 125 gave valuations -1, -2, -3.

**Repair:** require `p ∤ c` in both general cancellation statements, or state the valuation bound with the powers of c included. The canonical perpetual cancellations at 3, 7, and 3 remain valid because their c values are powers of 2.

### M2 — D1.5 degree drop modulo p does not exclude higher prime-power denominators

**Location:** note line 176; script lines 861–869 cover only cases with no such collision.

Degree drop controls coefficients modulo p, but a coefficient divisible once by p can still leave a pole after division by `p^2`. The theorem omitted the prime-power restriction used in D1.1.

For example, take

```math
P(t)=3t^{10}+t,\qquad a=2,\qquad c=3074,\qquad p=3,\qquad M=1.
```

This is contracting: its norm on `[0,1]` is 4. Its degree drops from 10 to 1 modulo 3, and `p/d ≤ M < p/d'` holds. Nevertheless, exact quotient integration gives

```math
S_1=\frac{422}{609},
```

whose denominator is divisible by 3. The coefficient of `t^8` in the quotient is 6; integration divides it by 9.

**Repair:** add `p^2 > dM`, or supply stronger prime-power coefficient bounds. The specific windows at 11 for the cubic and 29 for the symmetric quartic satisfy the missing restriction and survive.

### M3 — D2's certificate implements a different parameter recipe from Theorem D2.2

**Location:** note lines 239–241, 257–267; script lines 994–1007.

The theorem defines a conservative `J_max` by a logarithmic ceiling and then chooses k from that bound. The script instead uses `J_est = N // floor(log2(4A)) + 6`, chooses k from `J_est`, and reports the *actual* maximum degree as `Jmax`.

Examples, independently recomputed:

- `(N,A)=(40,4)`: the theorem's `J_max` is **15**, whereas the table reports **13**.
- `(100,32)`: the theorem specifies `(J_max,k-N)=(19,18)`; the script uses/reports **(17,19)**.
- `(160,64)`: the theorem specifies **(24,20)**; the script uses/reports **(22,21)**.

The latter examples change the binary target and can change the approximation itself. Thus the rows are not certificates of the stated recipe, even though they are valid approximations of the same general kind.

**Repair:** align the theorem and implementation, distinguish the conservative degree bound from the actual degree, regenerate the table, and check the specified degree-existence claim. This does not undermine the asymptotic construction in principle.

### M4 — D2.3 does not establish its advertised impossibility barriers

**Location:** note lines 271–280, particularly 276 and 279; script lines 1060–1071.

The necessary consequence of CC-50 is correct: `(H2)` forces `log q_N = O(log N)`. But the next step asserts `log q_N = Θ(N/log N)` for the adaptive construction using only an **upper bound on reduced denominators** and the size of a **clearing factor**. Neither a large clearing factor nor a lower bound on that clearing factor supplies a lower bound on the reduced denominator. This is precisely the distinction the note correctly insists on in section 0.2.

The AM-GM expression is a cost of the chosen clearing recipe. Størmer's norm obstruction alone also does not force coefficient norm proportional to A, or a universal `ln A` overhang. No lower bound excluding cancellation in the actual adaptive sums is proved.

The remaining purported barriers also overreach:

- The finite step difference at 60→61 is correct and demonstrates failure of that BBP recurrence in that example. It does not prove a general absence of useful shift relations.
- Freezing an unshifted rational approximation makes its error grow by powers of 2, but its **full reduced denominator need not remain constant**: its power-of-2 part decreases under shifting. The asserted `O(log q)` window does not follow from CC-50 when `log q=o(N)`; CC-50 gives `O(N+log q)` without an additional argument.
- The nearest-integer conclusion at precision greater than `log2(q)+1` is a correct arithmetic identity. It is **not a computational oracle obstruction**. An algorithm can prove that an integer is the nearest integer using certified approximations or exact arithmetic without consulting an external digit oracle.

**Repair:** retain the necessary CC-50 condition, the clearing-cost optimization, the finite recurrence witness, and the rounding identity with their proper scopes. Withdraw the unconditional claim that these three statements prove the adaptive family cannot satisfy `(H2)`, unless an actual reduced-denominator/error lower bound is added.

### M5 — D4.1B(1) does not prove the claimed Gaussian-pole obstruction

**Location:** note line 396; script lines 1510–1549.

The script checks Gaussian coefficients after a dyadic normalization: its recurrence is `S_n=(1+i)S_{n-1}+2^n/n`, and the weights `2^{b-j}(1+i)^{M_0+j}` incorporate a factor `2^p` relative to the raw integral displayed in the note. The quoted saddle quantity therefore cannot be used as the raw integral's decay exponent without accounting for that normalization.

At `A=B=5/6`, `C=2/3`, the raw saddle has the additional `ln 2` in its decay exponent. Independent exact Gaussian coefficient evaluation with rational Machin enclosures gave these **upper bounds on the raw** `L_p |I|/Phi`:

- p=101, `(a,b,c)=(84,84,67)`: less than `3.146 × 10^-7`.
- p=251, `(209,209,167)`: less than `1.160 × 10^-15`.
- p=307, `(255,255,203)`: less than `4.852 × 10^-19`.

The corresponding values after multiplying by `2^p` are enormous. This exposes the normalization issue; these finite values alone are not an asymptotic theorem.

Moreover, the code certifies `g_I+Delta ≤ 0.430009` at **one tuple**, not a universal maximum over all admissible proportions. A failing absolute-value upper bound is not a lower bound proving divergence of an oscillatory integral, and a sufficient Lucas-content lower bound alone does not establish an upper bound on all usable savings.

**Repair:** state the normalized form and its exact clearing costs, prove the proposed parameter-uniform optimization and required asymptotic estimates, or restrict the conclusion to failure of the particular certified estimate. The current evidence is not a general exclusion of the method for pi.

### M6 — D4.1B(2)'s symmetric parameters violate prime-centering by a factor of two

**Location:** note lines 398–402; script lines 1551–1601.

The displayed constraint is `2(a+b-c)-1=p`. Substituting the asserted `a=b=c=(p+1)/4` gives `(p-1)/2`, not p. At p=19, the asserted exponents are all 5, and the largest relevant odd index is **9**, not 19.

For these written exponents, the decay exponent per p is also **half** the stated `g_I(m)`. The script evaluates the proposed closed formula directly, without checking that it is the decay rate of those exponents. Its finite integrality checks use a different, nonsymmetric parameter recipe.

**Repair:** the centered symmetric choice is `a=b=c=(p+1)/2`. For that choice the stated formula `g_I(m)=ln((sqrt(m^2+1)+m)/2)` is consistent, so the symmetric m=3 threshold appears repairable. Verify the actual integral coefficients, dyadic clearing, endpoint conditions and p-pole for that family. The evidence for one symmetric family also should not be described as excluding all parameter choices at m=1,2.

### M7 — D4.2A's claim that every quiet prime has denominator depth 3 is false

**Location:** note line 409; script lines 1615–1625 test the congruence, not this nonvanishing assertion.

The cubic self-similarity congruence is correct. The stronger valuation assertion repeats exactly the numerator-exception issue that D1.2 handled correctly.

For the unary quadratic kernel, `S_1^(3)=15/16`. At `M=5`, `p=5`, the hypotheses hold (`25>10`, remainder zero), but the right-hand side is zero modulo 5. Exact evaluation gives

```math
S_5^{(3)}=\frac{1923658171}{2133734400},\qquad v_5(S_5^{(3)})=-2,
```

not -3. Quiet primes with `floor(M/p)=0` likewise do not have depth 3.

**Repair:** say that for each fixed positive quotient m, all sufficiently large primes outside the finite numerator/denominator exceptional set have depth 3. Then apply the same finite-band argument as D1.2. The claimed positive asymptotic rate and numerical CC-50 ceiling survive this correction.

### M8 — D4.5 identifies the wrong rational approximation for sqrt(3)

**Location:** note lines 455–457; script lines 1756–1804 check the integral identity and Pell norm, not the continued-fraction identification.

The integral identity and norm identity are correct. But at a=4 they read `2 A_n + B_n sqrt(3)`, so the approximation to sqrt(3) is **`-2 A_n/B_n`**, not `-B_n/A_n`.

Already at n=1, the prefactor is `4/3`, `U=13`, `V=15`, `A=52/3`, `B=-20`. The note's ratio is **15/13**; the sqrt(3) Pell approximation is **26/15**. The latter is continued-fraction index 5, using index 0 for the initial convergent, rather than an even-index convergent. In general this family selects indices `4n+1` for sqrt(3); for sqrt(2) it selects indices `2n`.

**Repair:** distinguish the two coefficient-to-value maps and the two subsequences. Retain the valid conclusion that the common rational prefactor cancels in the approximation ratio, so this construction supplies Pell approximants rather than a new independent family.

### M9 — The atlas comparisons use numerous incorrect permanent identifiers

**Location:** note lines 457, 478–490; checked against the actual `docs/atlas/expansions.toml`.

The anti-duplication/novelty comparisons do not describe the entries actually assigned those IDs:

- `EA-30` is **Shallit folding continued fraction of the Kempner number**, not ordinary Rukhadze/Padé for ln 2. The related Alladi–Robinson entry is `EA-14`.
- `EA-02` is **factorial series for e**; BBP pi is `EA-04` and Bellard pi is `EA-05`, not `EA-02` and `EA-03`.
- `EA-38` is **sign-change split of the Thue–Morse product**, not Machin Taylor.
- `EA-10` is **central binomial series for sqrt(2)**, not a Catalan-constant BBP formula.
- `EA-21` and `EA-22` are **theta and squared-theta values**, not the two Pell continued fractions.
- `EA-08` is **Ramanujan's series for 1/pi**, not the factorial series for e.

**Repair:** check each comparison against the actual atlas and reassess novelty/equivalence before assigning candidate IDs. `EA-07` and `EA-31` are correctly identified. The candidate formulas themselves can remain proposals; the cited comparisons presently do not establish their novelty.

## 3. Minor findings

### m1 — D1.3 needs a short continuous-recurrence and boundary argument

**Location:** note lines 151–159.

The multipole conclusion is sound, but standard simultaneous Dirichlet approximation provides proximity to integers, with potentially mixed signs, rather than immediately giving all fractional parts in `(0,epsilon)`. Since every alpha is positive and u is real, repair this by taking an arbitrarily late near-return on the torus and adding a small positive real displacement which makes all coordinates strictly positive and still below the quiet thresholds. Then choose an interval strictly inside the resulting cell. A point with fractional part exactly zero need not have an open neighborhood with constant floors, contrary to the literal wording of part (2).

This repair also gives a compact inner interval on which the `O(log N/N)` perturbation in the schedules is uniformly harmless. The explicit rational intervals in the script already avoid the difficulty.

### m2 — D1.2's exact O(1) ceiling and remainder notation need adjustment

**Location:** note lines 120, 124, 128.

A liminf denominator rate yields `(C+o(1)) log2(q)`, as the proof correctly writes, or `(C+eta) log2(q)+O_eta(1)`. It does not by itself yield the exact symbolic coefficient C with an `O(1)` remainder. The rounded numerical ceilings have slack and can be retained with that slack explained.

Also, the `I_M` defined in section 0 is an unnormalized polynomial moment. Its size involves `norm(P)^M`, not `2^(-R M)`. The latter is the size of the normalized remainder integral. Correct the notation in the minimal-cutoff discussion; the Laplace argument for the four unique-dominant-extremum kernels still works.

### m3 — D3.2's general boundary is a valuation condition, not exactly q=M

**Location:** note lines 365–370.

The correct condition, already derived in the proof, is

```math
v_q(A_n)\ge 1+v_q(L_M)-v_q(L_{N_n}).
```

The blanket headline and executive summary should retain the equal-LCM-depth qualification. For example, `M=8`, `N_n=19`, `p=17`, `A_n=1`, `B_n=1/17`, `q=3` meet the setup, yet `L_19/3` still clears every translate with denominator dividing `L_8`. A q≤M denominator-only saving need not fail when the larger LCM has an extra q-power.

Even at equal depths, shrinking to `M'<q` is sufficient, not the only repair: lowering the permitted q-adic depth by one can suffice while retaining `M'≥q`. The concrete p=17, M=16, q=5 witness is valid.

### m4 — Add the missing EA-07 asymptotic argument and correct scope labels

**Location:** note lines 350, 416–419; script lines 28, 1280, 1641–1643.

The EA-07 sandwich is reconstructible, but the displayed top half-band alone proves `3M/2`, which becomes **3N/4** under `M=N/2+O(log N)`. To obtain the claimed **3N/2**, use all fixed quotient bands via D4.2B(1), exclude their finite numerator-prime exceptions, then let the number of bands increase. All positive-index partial sums are nonzero by the decreasing alternating series.

For the upper bound, state the clearing argument: primes above `sqrt(2M)` have depth at most 3 up to M and at most 1 between M and 2M; smaller primes contribute `o(M)`. This gives `log den(A_M)≤4M+o(M)`, hence the upper rate 2. Exclude the small exceptional primes from literal top-band statements. Change **“4 bits/term”** to **“2 bits/term”**, consistent with `2^(-2M)`.

Other label corrections: for rational x with denominator dividing `L_M`, `x/2^M` need not have a pure-power-of-2 denominator (note line 350). The script's bare-bound introductory value **3.3767** is stale; the certified upper bound is **3.377684**. Its finite bare examples use `M=floor(p/0.925)`, not the asymptotic flagship lambda=0.9167; label that distinction explicitly.

### m5 — The additional sqrt(3) 3-adic rate needs a proof

**Location:** note line 454; script lines 1743–1748.

The exact 2-adic formula is proved by the uniquely smallest last-term valuation. That argument does not apply unchanged at prime 3: successive central-binomial terms can have tied 3-adic valuations and cancel. The script checks smooth support and the exact 2-adic depth, but does not establish the claimed additional asymptotic rate `(ln 2)(ln 3)/ln 48`. Supply a bound such as `v_3(den(S_M))=M+o(M)` or narrow the rate statement to the proved 2-adic part.

## 4. Theorem-by-theorem reconstruction and surviving conclusions

### D1

**D1.1 — passes.** Starting from `H=(c^M-P^M)/(a-t)`, only integration indices `r+1=jp` survive multiplication by p modulo p. The strict `p^2>dM` hypothesis ensures no denominator has p-depth 2 and gives `j<p`, so every resulting `1/j` is valid. With `M=mp+r_0` and `d r_0<p`, Frobenius gives `P^M=P(t^p)^m P^r_0`; coefficient extraction at `jp-1` yields `c^r_0 h_(j-1)^(m)`. Division by `c^M ≡ c^(m+r_0)` gives exactly `p S_M ≡ S_m`. There is no off-by-one at remainder zero or at m=0. The active-block formula follows from the same coefficient extraction with zero coefficients outside the polynomial's support.

I independently implemented exact quotient integration rather than using the certificate's series builder and checked **2,042 additional quiet-band cases** for degrees 1–6, poles -3, 2, 3, shifts up to 20, and primes up to 43, including admissible prime 2 cases. All passed.

**D1.2 — passes apart from m2.** Contraction and the constant sign of `a-t` imply `S_m≠0` for every positive m. For a fixed K, the union of the prime supports of c and all numerators/denominators of `S_1,...,S_K` is finite. Primes in each fixed quiet interval tend to infinity with M, so eventually none belongs to that union. Thus the right-hand side of D1.1 is a unit, and the denominator has exact depth 1. PNT followed by K→infinity proves the stated `C_quiet(d)` lower bound.

In particular, **the feared numerator-prime problem does not invalidate this theorem**. At m=1 the fixed rational sums for the four kernels are respectively `3/4`, `133/192`, `355/512`, `533/768`. Their numerator primes are finite exceptions, not an asymptotic family of bad primes. The degree-107 Chebyshev kernel is contracting by its certified norm bound, so its `S_m` is likewise nonzero. The closed constants and numerical lower rates for all five kernels check out. The arbitrary minimal-cutoff fallback using the irrationality measure gives a positive rate, but should not be confused with the sharper standard-schedule number in the table.

**D1.3 — conclusion passes with m1 repaired.** On any fixed simultaneous quiet cell the reduced weighted sum is a fixed nonzero rational, so its bad primes are finite. For general nonzero theta, use sufficiently large quotient indices to make that sum close to theta. For two-stride ln 2 and telescoping A=2,4,8, the weighted terms are nonnegative and at least one is positive. The reported rational-interval sums therefore give valid positive lower rates for the schedules used in the script. Cross-pole cancellation does not invalidate those examples.

**D1.4–D1.5 — canonical computations pass; general statements fail as in M1–M2.** The derivative/symmetry identities, the displayed persistent cancellations, leading-coefficient data, and numerator-divisor dead zones for the named kernels are correct.

**D1.6 — passes.** The Cartier operator sends logarithmic differentials to logarithmic differentials, with the p-th root on the scalar. Reindexing the roots by Frobenius gives the displayed denominator `t-alpha_i^p`. Complete splitting makes the correction vanish. For the symmetric quartic, the inert roots of `29t^2-29t+6` are exchanged, and the correction is exactly `-841 t(t-1)/128`. Its integral gives `841/768`; at m=2 the additional integral is `-1/140`, giving the stated `841/2293760` correction. At 29 the polynomial drops degree and the correction coefficient vanishes, so the unified formula remains valid despite the Legendre symbol being zero. Prime 5 must remain excluded from the squarefree claim.

Independent exact quotient integration checked **38 symmetric-quartic cases with m=1,...,4 and primes 7,...,43** satisfying the prime-power restriction, including p=29. All passed.

### D2

**D2.1 — passes.** Apply an irrationality-measure exponent `mu'+epsilon` to the reduced unshifted approximation, compare with `2^-N`, divide by N, then let epsilon tend to zero. The floor `ln 2 / mu'` and the numerical 0.193911 are valid.

**D2.2 — asymptotic construction passes; align the recipe/certificate as in M3.** A common binary target makes the sum of quotient integrals lie in `1/L_Jmax` times the integers; shifting leaves the clearing denominator `2^(k-N)L_Jmax`. The telescoping integral identity proves the error bound without an oracle. For polynomial A the total arithmetic has polynomial bit complexity and the clearing bound is `O(N/log N)`. For `ln(4A)~sqrt(N ln 2)`, the two clearing costs sum to `(2 sqrt(ln 2)+o(1))sqrt N`, with subexponential pole count. These are upper bounds and a cost-functional optimization, not lower bounds on actual reduced denominators.

**D2.3 — only its necessary CC-50 condition, rounding identity, and finite witness pass; the advertised theorem requires M4.**

### D3: detailed denominator and exponent audit

**D3.1 — passes.** The exact integral is still

```math
I(a,b,c)=\int_0^1\frac{t^a(1-t)^b}{(2-t)^{c+1}}\,dt,
\qquad a+b-c=p,\qquad M_0=a-c=p-b.
```

Integration by parts has vanishing boundary terms because a,b≥c. Its coefficients are the integer products `c_j=(-1)^j binom(b,j) binom(a+j,c)`. Dividing **each coefficient** by their gcd Phi gives integer `tilde c_j`. Consequently `tilde A_0` is an integer and `tilde B` has denominator dividing the **full L_p**. This is stronger information than merely observing `Phi | L_p B` for an arbitrary form.

The endpoint coefficient `c_b ≡ (-1)^b mod p` makes p coprime to Phi and gives `v_p(tilde B)=-1`. Multiplication by the integer `2^(M-M_0)` preserves that valuation at odd p. For the full class, choosing the next prime strictly above M ensures both `L_M | L_p` and `p ∤ L_M`; for the partial class, the same holds with `L_floor(alpha M)` because alpha<lambda. Hence `L_p Lambda(x)` is an integer and a p-adic unit for **every allowed translate**, not just the tested translates.

For clarity, the proof does **not** replace its clearing denominator by `L_p/Phi`. That replacement would need the lcm/valuation audit suggested in the review brief. The proof keeps L_p and gains by reducing the coefficient and the tail instead:

- At q≤sqrt(M), including all higher powers, `v_q(L_p)≥v_q(L_M)` and the reduced coefficient remains integral.
- At sqrt(M)<q≤M the same statement applies, with depth 1 in `L_M`.
- At M<q≤p the translate introduces no q-denominator; at p itself the rational term has depth exactly -1 and the translate is p-integral, proving nonvanishing.

Thus primes q dividing both Phi and `L_M` do not undo the argument. No coprimality assumption between Phi and `L_M` is needed.

I independently expanded the numerator after `y=2-t` and integrated its Laurent monomials, separating the logarithmic coefficient from the rational constant. This reproduced the integral identity in **16 cases**: four parameter tuples at p=13,17,31,101. I also checked the integer multiplier of an arbitrary numerator `u/L_M` directly, which establishes integrality for the entire translate grid in these cases, and checked all prime regimes up to p.

The exact shift is `2^(M-M_0)`, not `2^M` or `2^(M_0)`. With `M_0=(1-B)p+O(1)` it contributes `(M-(1-B)p)ln 2`. The saddle quadratic follows by differentiating the logarithm of the integrand. The outside root t_2 gives a valid elementary Cauchy upper bound for the derivative at 2. The coefficient is nonzero: after changing `(1-t)^b` to `(-1)^b(t-1)^b`, its Leibniz derivative at 2 is a sum of positive terms up to that common sign.

The Lucas criterion is sufficient for divisibility of **every** c_j. For rational proportions its limiting active set is periodic; integer partition points are necessary because the inequality can change there, and the implementation correctly includes them. Floors in a,b,c change only boundary errors in any fixed compact partition; truncation and then a limit justify the PNT integral. The code's positive upper tail enclosure is valid.

Independent exact interval summation through 1,000 periods gave:

- `(45,45,28;62)`: `0.322853010319 < Delta < 0.322857044601`.
- `(3,3,2;4)`: `0.350161823371 < Delta < 0.350224358044`.

An independent 60-digit saddle calculation gave `g_A≈1.265106142133194` and `g_I≈1.181250206792122` for the first tuple; for the second, `g_A≈1.321231077631388` and `g_I≈1.232893800889100`. These agree with the audited outward rational calculation. In particular the source's conservative bounds retain positive margins at least **0.001003** and **0.000134** and yield the stated upper exponents **3.527898** and **3.377684**. The other two tuples and their positive margins also check out.

Combining `L_p exp-tail/Phi < 1/2` with the nonzero integer gives precisely `1/(2 L_p |tilde A_0|)`. Its exponent is the displayed `mu_2-1`. PNT next-prime gaps are `o(M)`, so the strict margins make the result uniform for **all sufficiently large M**, rather than a subsequence. The reset/transition constants follow by the stated geometric iteration in the prior framework. These restricted approximation bounds do not prove normality or a positive distributional gap.

**D3.2 — numerator-dividing argument and concrete witness pass; general denominator-only wording needs m3.** The integer-coefficient reduction used in D3.1 is legitimate. It should be kept distinct from claiming arbitrary additional savings in L_p itself.

### D4

**D4.1A — passes.** After multiplying by p, only odd integration denominators `(2k+1)p` survive. The strict quiet condition ensures that the residual block has degree at most `(p-1)/2`; coefficient extraction supplies `(-a^2)^((p-1)/2)=(-1/p)` when p∤a. The sign is a nonzero common factor across poles. Positivity proves nonvanishing for CC-12, and the displayed dominance bounds prove it for Machin even with one negative weight. Fixed-cell prime exceptions are finite. The stated positive rates and rounded CC-50 ceilings are supported.

**D4.1B — requires M5–M6.** The finite Gaussian coefficient checks and numerical evaluations of the arctan closed formula pass; they do not prove the broader obstruction claims as written.

**D4.2A — congruence and asymptotic rate pass with M7 corrected.** Cubing the integration denominators changes the surviving scale from p to `p^3`; it does not remove the requirement that the reduced sum be a p-adic unit. Multiplying by the fixed factor 4/3 needed for zeta(3) changes only finitely many local exceptions and no asymptotic rate.

**D4.2B — all-band congruence passes; add the asymptotic proof in m4.** For p>5 and `p^2>2M`, a nonmultiple n of p has at most one carry in its central binomial denominator, so multiplication by `p^3` kills it modulo p. At n=kp, Lucas reduces `binom(2kp,kp)` to `binom(2k,k)`, which is a unit because `2k<p`. The alternating sign reduces correctly because p is odd. There is no remainder-band restriction. The nonzero fixed-band sums and the clearing argument described above give the claimed denominator sandwich and hence the rounded 7.60 ceiling. The EA-31 Lucas congruence and approximation-rate comparison are correct.

**D4.3 — passes.** Wilson's theorem gives `p/(p+j)! ≡ -1/j!`, proving the factorial top-band law. The integer numerator recurrence resets to 1 at each multiple of p and gives the stabilization law. For Hermite's form, endpoint derivatives divided by n! are integers: the endpoint-zero factors leave factorial quotients divisible by n!. This proves integrality beyond the finite tests. The recorded n=10 heights agree.

**D4.4 — passes.** The same odd-index coefficient extraction as D4.1A, with squared denominators, gives `p^2` and the same quadratic character. The integrals defining every positive-index partial sum are positive; excluding their finite prime exceptions and summing fixed quiet intervals proves the double-weight lower rate. Both numerical lower bounds check out. No irrationality-measure consequence for Catalan's constant is available from this argument.

**D4.5 — exact identities and the three 2-adic rates pass; repair the Pell identification in M8.** In each binomial partial sum the last term has uniquely smallest 2-adic valuation: `k n-s_2(n)` increases strictly, since its successive increment is `k-1+v_2(n)>0`. This proves the exact denominator formulas and the normalized rates, not merely their first 30 cases. The substitution proof of the Jacobi identity is valid for every a≥2 and n≥1, and cancels the common prefactor from the correct rational ratio. The separate claimed 3-adic rate requires m5.

## 5. Acceptance conditions

Preserve the validated Frobenius, Cartier, fixed-kernel lower-rate, adaptive upper-bound, and D3 arguments. Repair M1–M9, narrow the unsupported obstruction language, align the stated and executed adaptive schedules, and correct the identifiers and minor scope issues. Re-run the finite certificate after any implementation changes and update its exact count and documented output if they change.

No existing source, note, registry, script, or git state was modified for this review. The only written artifact is this review file.


## Post-Repair Verification

Verified on 2026-11-28 against the repaired Track D note and certificate script.

**Final disposition: REPAIR REQUIRED. Remaining findings: 0 Critical, 0 Major, 2 Minor.** All nine original Major findings are resolved. The substantive mathematical repairs for the five Minor findings are present, but two local errors in the repaired prose prevent zero-finding acceptance: PR-m3 and PR-m4 below. The surviving D1/D3 headline conclusions and their certified numerical bounds are preserved.

**Cross-model review is not independent human peer review.** These remain paper arguments, finite certificates, and explicitly stated external inputs; this verification does not turn them into kernel-verified theorems and authorizes no benchmark-status change.

### Original review preservation and reviewed inputs

The original review prefix is **32,187 bytes**, with SHA-256:

```text
42f56f555e2d7e6b9d593bb41df71d9ce4e8e94bf9958192cb181bb61867b571
```

The original bytes were captured before writing. After appending this section, the first 32,187 bytes were compared byte-for-byte with that capture; their length and SHA-256 were unchanged. The earlier verdict and reproduction counts are historical review evidence and are deliberately preserved.

The note and script were inspected without modification. Their SHA-256 values at verification were:

- `notes/phase28/classical-expansion-exploitation.md` (124,279 bytes): `159d0558765b098ae309e7f42654375baaec5e3f869c5185c6a37cd9cf8eea08`.
- `scripts/phase28_classical_exploitation.py` (103,257 bytes): `a575a1d53a0a2054b12476f45674134d51cb319c10d238871a223495f1491a8d`.

Their bytes were checked again after the append. No note, script, atlas, registry, or other repository file was edited by this verification; no commit was made.

### Windows reproduction and independent arithmetic audit

Ran directly on Windows, without WSL:

```powershell
python -B scripts/phase28_classical_exploitation.py
```

Exit code: **0**. PowerShell Stopwatch elapsed time around the Python process: **1.3723844 seconds**.

The final output agrees with the note's section 6.3 **verbatim**:

```text
ALL PHASE 28 TRACK D CHECKS PASSED: 8410 [exact] + 1121 [encl] + 1 [consistency] = 9532 zero-float assertions (AST verified).
```

An independent in-memory instrumented execution counted successful returns from the check functions: **8,410 exact, 1,121 enclosure, 1 consistency; total 9,532**. It also checked all **21,504 executed true divisions**: every division had a `Fraction` operand and returned a `Fraction`. This instrumentation did not change the script on disk. These counts include repeated utility/precondition checks and do not represent 9,532 distinct mathematical propositions.

An independent AST scan found no float/complex literals, no `float`, `complex`, `eval`, `exec`, or `__import__` calls, no negative constant exponents, and no integer-literal/integer-literal true divisions. The only used `math` attributes were `comb`, `factorial`, `gcd`, `isqrt`, and `lcm`. Imports remain the documented standard-library imports. The script's own AST audit also passed.

### Disposition of every original finding

- **M1 — RESOLVED.** D1.4 now requires p not dividing c in both derivative-content and odd-prime symmetry statements and includes the factor c in the first coprimality condition. The termwise valuation proof gives the stated one-factor saving. The scaled quadratic counterexample has Q = 5(t+1), P/c = t(t-1)/2, and exact valuations -1 and -2 at M = 5 and 25; the unbounded prime-power explanation correctly identifies why the omitted hypothesis mattered. Canonical c values remain powers of 2.
- **M2 — RESOLVED.** D1.5(1) now requires p² > dM. Degree drop controls the coefficients modulo p, while this added restriction limits every integration denominator to p-depth at most one. The canonical 11- and 29-windows satisfy the restriction. The exact counterexample with P = 3t¹⁰+t has Q[8] = 6 and S₁ = 422/609 with v₃ = -1, as checked by the script.
- **M3 — RESOLVED.** D2.2 and `adaptive_degree_bound` use the same least-positive-integer inequality and the same binary scale. The existence argument and Chebyshev lower bound imply J_a ≤ J_bound for every pole; realized J_max is separately defined. All seven rows of Table 2.1 agree with the executed output, including the binary overhangs and denominator enclosures. The regenerated 60 → 61 witness has denominator 246,005,760, with q₆₀ = 123,002,880.
- **M4 — RESOLVED.** D2.3 retains the necessary logarithmic denominator condition for (H2), the clearing-recipe AM-GM cost, the finite recurrence witness, the O(N₀ + log q) frozen-shift bound, and the nearest-integer identity. It explicitly withdraws an unconditional exclusion of adaptive (H2), distinguishes clearing factors from reduced-denominator lower bounds, accounts for the decreasing power-of-2 denominator under frozen shifts, and treats rounding as an arithmetic identity rather than an oracle obstruction.
- **M5 — RESOLVED.** D4.1B(1) distinguishes the raw Gaussian integral, the 2^p normalization, and the 2^((p+1)/2)-cleared bare-π form. The p = 101 magnitude contrast reproduces. Independent exact Gaussian coefficient reconstruction at p = 11, 23, 47, 101 also confirmed integrality of the stated bare-π rational term after the half-power and L_p clearing. The reported saddle-plus-Lucas bounds are expressly restricted to the single tuple (5/6,5/6,2/3); no parameter-uniform optimization or universal exclusion of Gaussian-pole methods is asserted.
- **M6 — RESOLVED.** D4.1B(2) uses a = b = c = (p+1)/2, so 2(a+b-c)-1 = p. The integration-by-parts endpoint orders, integer coefficients after the 4^n normalization, endpoint coefficient not divisible by p, and positive integral formula support the stated one-shot pole and decay rate. All 12 actual symmetric cases at m = 3,5 and p = 17,19,23,29,31,43 pass the coefficient, translate, sign, saddle, and cleared-tail checks. The m = 1,2 scope is restricted to the symmetric-family estimate.
- **M7 — RESOLVED.** D4.2A now fixes m ≥ 1 and excludes the finite numerator/denominator support of its nonzero fixed partial sum before asserting depth 3. It distinguishes m = 0. The M = 5, p = 5 exception is explicitly stated and exactly checked: S₁ = 15/16, S₅ = 1923658171/2133734400, and v₅(S₅) = -2. All 51 nonexceptional cases among the 56 finite quiet checks have depth 3. The fixed-band/PNT asymptotic argument survives.
- **M8 — RESOLVED.** D4.5(2) identifies -B_n/A_n at continued-fraction index 2n for √2 and -2A_n/B_n at index 4n+1 for √3. The initial examples are 7/5 and 26/15. The script checks both maps against independently generated exact continued-fraction convergents for n = 1,…,8; the common prefactor cancels as claimed.
- **M9 — RESOLVED.** Every existing EA identifier referenced in sections 4.5 and 5 was checked directly against the parsed `docs/atlas/expansions.toml`, including names, formulas, and relevant denominator descriptions. The repaired identifications of EA-02/03/04/05/08/10/14/21/22/30/38 are correct. EA-11 is correctly explained as the Catalan-number series for 4-2√2, rather than Catalan's constant. EA-27 is used as an analogy to a periodic continued fraction, not as an atlas entry for √2 or √3. EA-41 through EA-45 remain proposals, not registered existing entries; no atlas entry targets Catalan's constant G.
- **m1 — RESOLVED.** The continuous recurrence proof permits mixed-sign near-returns, adds a positive real displacement, and selects a compact inner interval with a uniform positive margin. That margin absorbs the O(log N/N) schedule perturbation without relying on a boundary point having a constant-floor neighborhood.
- **m2 — RESOLVED.** D1.2 uses the symbolic coefficient plus o(1), or a coefficient with arbitrary positive slack and O_eta(1). Strict upward rounding justifies the published numerical O(1) ceilings. The minimal-cutoff discussion now uses the normalized remainder E_M rather than the unnormalized polynomial moment I_M.
- **m3 — PARTIALLY RESOLVED; one Minor remains (PR-m3).** The exact valuation boundary, unequal-LCM-depth survival, equal-depth failure, and repair by lowering permitted q-adic translate depth are correct. The added next-prime parenthesis still asserts a false automatic equal-depth case; see below.
- **m4 — PARTIALLY RESOLVED; one Minor remains (PR-m4).** D4.2B now supplies the all-fixed-band lower-bound argument and prime-regime upper clearing proof, correctly giving rates 3/2 and 2 under M = N/2 + O(log N). The 2-bits/term label, rational-denominator distinction, script header value 3.377684, and finite 0.925 versus asymptotic 0.9167 schedule labels are repaired. One newly written strict positivity bound fails at m = 2; see below.
- **m5 — RESOLVED.** D4.5(1) proves the exact 2-adic depths by the unique final-term valuation and states only a {2,3}-smooth upper bound for the additional 3-adic contribution. The M = 3 cancellation witness is correct. The shifted 2-adic rate [0.051510,0.051511] and total upper bound [0.248219,0.248220] reproduce without claiming an unproved 3-adic lower rate.

### Remaining Minor findings

**PR-m3 — D3.2's next-prime parenthesis still needs the actual equal-depth condition.**

Location: note line 393, D3.2(2), the phrase “and whenever N_n = p is the next prime above M”.

Taking N_n to be the next prime above M does not guarantee equal q-adic LCM depths: the interval may contain a composite prime power. A concrete exact counterexample satisfying the setup is M = 8, N_n = p = 11, q = 3, A_n = 1, B_n = 1/11. Here L₈ = 840, L₁₁ = 27,720, v₃(L₈) = 1 and v₃(L₁₁) = 2. Every allowed translate is x = u/840 for an integer u, and

```math
(L_{11}/3)(u/L_8 - 1/11) = 11u - 840
```

is an integer. Thus the denominator-only saving survives on the entire translate class, despite N_n = p being the next prime above M. Remove that automatic next-prime assertion, or require explicitly that no extra q-power occurs between M and p. Keep the correct valuation criterion and the equal-depth p = 17, M = 16, q = 5 witness. This is a local corollary error and does not invalidate D3.1 or its headline bounds.

**PR-m4 — D4.2B's uniform strict lower bound has equality at m = 2.**

Location: note line 455, D4.2B(2), the assertion A_m > 115/96 for every m ≥ 1.

Exact arithmetic gives A₂ = 5/4 - 5/96 = 115/96. Replace the bound by A_m ≥ 115/96 > 0, or state merely A_m > 0. The nonvanishing argument and the resulting asymptotic denominator sandwich remain valid.

Acceptance requires correcting these two local statements. No Critical or Major finding remains; a zero-Minor, zero-regression acceptance cannot yet be issued.

### Final Post-Repair Confirmation

Checked on 2026-11-28 against the two remaining Minor repairs. The note and the certificate script were not edited.

- **PR-m3 — RESOLVED.** At note lines 390-397 (D3.2(2), line 393), the false automatic phrase "and whenever N_n = p is the next prime above M" is absent. The equal-depth clause now states the exact condition: "and for any q <= M when no prime power q^k lies in (M, N_n]".
- **PR-m4 — RESOLVED.** At note lines 452-460 (D4.2B(2), line 455), the bound is A_m >= 115/96 > 0, with equality at m = 2.

`scripts/phase28_classical_exploitation.py` is byte-unchanged: SHA-256 `a575a1d53a0a2054b12476f45674134d51cb319c10d238871a223495f1491a8d`. Ran on Windows, without WSL, via `python -B scripts/phase28_classical_exploitation.py`. Exit code **0**. Final line: `8410 [exact] + 1121 [encl] + 1 [consistency] = 9532` zero-float assertions.

**Final disposition: ACCEPT — 0 Critical, 0 Major, 0 Minor remain.**

**Cross-model review is not independent human peer review.**

The preexisting 43,005 bytes of this file (SHA-256 `07df4ae52f3ee73574e4793d9a85f5e6f8c09330912b0342e6e755829788f753`) were left unchanged. No commit was made.
