# Phase 27 Track B — Independent Adversarial Cross-Provider Review

**Reviewed artifacts (read-only):**
- [`notes/phase27/classical-expansion-discovery.md`](../classical-expansion-discovery.md) (459 lines; author: Gemini 4)
- [`scripts/phase27_classical_discovery.py`](../../../scripts/phase27_classical_discovery.py) (1,469 lines)

**Reviewer:** Claude Opus 5.5 (Anthropic), a different provider from the author's. Review date: 2026-11-28.

> **Disclaimer.** This is a cross-model review. It is **not** independent human peer review, and it authorizes **no** benchmark status change in `BC-01`…`BC-50` or `docs/benchmarks/arithmetic-families.toml`. The note itself changes no benchmark status, and I found no place where it implies one.

---

## Verdict: **REPAIR REQUIRED**

There are **no Critical findings**. The core mathematics holds up under adversarial checking: Theorems B2.1, B2.2, B2.3, B2.4(1)–(2), B3.1, B4.1(2)–(3) and B4.2, the identities in B1.2 and the Bellard/Landen identities are correct, and the script passes with zero float leaks. I checked the natural-log versus log₂ normalization throughout and it is correct (§2 below).

However, there are **5 Major findings**:
1. Two explicit "certified" finite rate bounds are false as stated (two-stride ln 2: < 0.275; Machin π: < 0.309).
2. A logical-direction error in the `CC-50` blocking argument: a clearing *upper* bound is used where a *lower* bound is needed.
3. A "Paper proof" label sits on an unproved negative claim (B2.5(3)).
4. The search claims in B1 are not exhaustive or accurate, and the script's own search found better kernels than the ones reported.
5. A novelty claim is attached to the classical Chebyshev extremal inequality.

There are also 18 Minor findings. All repairs are local and mechanical. None requires new mathematics, except Major 3 if the author wants to keep it as a theorem.

---

## 1. Reproduction and float audit

| Check | Result |
|---|---|
| `python -B scripts/phase27_classical_discovery.py` on Windows (native, no WSL) | Exit code **0** |
| Final line | `ALL PHASE 27 TRACK B CHECKS PASSED: 1820 total (1717 [exact], 103 [encl], AST zero-float verified).`: matches note §0 and §6.3 **exactly** |
| Per-section counts | Section 3 contributes 1584 − 1086 = **498 exact** and 90 − 24 = **66 encl**, matching the note's B3 row exactly. The cubic-kernel moment identities number 12 × 2 = **24**, as claimed. |
| Script's self-audit | 40 module-level functions audited, as claimed |
| **Independent static AST audit (mine)** | 136 `check(...)` call sites in audited functions. All have kind `exact`/`encl`. **Zero** float literals, zero calls to `float/log/log2/log10/sqrt/exp/pow` with float arguments, and zero `math.pi/e/tau/inf/nan` inside any assertion or anywhere in the audited functions. The 27 true-division (`/`) sites all have a `Fraction` operand. |
| **Independent runtime float-leak trace (mine)** | Using `sys.settrace` over every audited frame (including nested helpers) during Sections 1–5: **0** float values observed in locals or returns. Runtime counts reproduced: 1820 / 1717 / 103. |

Floats appear only in `run_isolated_finite_measurements()`, which is correctly isolated and labeled `[finite]`.

---

## 2. Natural log versus log₂ audit (B2.1, B3.2; `CC-01`/`CC-02`/`CC-43`/`CC-44` conventions)

- **Repository convention.** `CC-01` states that log *q*<sub>*N*</sub>/*N* → 1/2 with *q*<sub>*N*</sub> | lcm(1,…,⌊*N*/2⌋). So the repository measures *natural* log of the denominator per *binary* shift. `CC-44` uses the same convention: it quotes (ln 2)/(2 ln(1+√2)) ≈ 0.393220. So does the continued-fraction baseline ln 2/2 ≈ 0.3466. The note's ρ := limsup (log *q*<sub>*N*</sub>)/*N* with natural log (§0.1) matches all three.
- **B2.1 two-adic cost.** With *M* ≈ *N*/*R*, the exponent is *kM* − *N* ≈ ((*k* − *R*)/*R*)*N* = (log₂‖*P*‖/*R*)*N*. In natural log this is (*kM* − *N*) ln 2 ≈ (ln‖*P*‖/*R*)*N*. Together with log *L*<sub>*dM*</sub> ≈ *dN*/*R* this gives ρ<sub>clear</sub> = (*d* + ln⁺‖*P*‖)/(*k* − log₂‖*P*‖). **The formula is correct.** It agrees with the `CC-43` unbalanced penalty ((*A* − μ)/(*t* − *A*)) ln 2.
- **B3.2 at radix *b*.** log(*b*<sup>*k*₀*M*−*N*</sup>) = (ln‖*P*‖/(*k*₀ − log<sub>*b*</sub>‖*P*‖))*N*. The limit is ln *b*/ln ρ(*z*) per base-*b* digit, which is ln 2/ln ρ(*z*) per bit. **Correct.**
- **B2.4.** *d*/log₂ *T*<sub>*d*</sub>(3) → 1/log₂(3+2√2) = ln 2/ln(3+2√2). **Correct**, and consistent with `CC-44`.

**No ln 2 factor error was found anywhere.**

---

## 3. Theorem-by-theorem results

| Item | Status | Notes |
|---|---|---|
| **B1.1** *P*₄ | ✅ statement correct | *P*₄(2) = 64. The factorization and *Q*₄ = 15*t*³ − *t*² + 18*t* + 32 check out. The Sturm certificates for 254*P*₄ ∓ 63 are valid: the script checks endpoints, squarefreeness and zero root counts. 63/254 < 1/4. *R* > 8, so *d*/*R* < 1/2. The search claims around it are inaccurate (Major 4). |
| **B1.2** cubic and quartic kernels | ✅ | I re-derived both Beta-integral series and the Dalzell-type series by hand. The script verifies 24 + 10 exact moments and 3 enclosures. *R* = log₂(27/2) is correct. Attribution issues: Minor 3, Minor 4. |
| **B2.1** | ✅ | The identity, the tail bound (ln 2)·2<sup>−*RM*</sup>, the cutoff, complete oddness in the contracting regime (since *v*₂(*L*<sub>*dM*</sub>) = ⌊log₂ *dM*⌋), and the boundary and non-contracting regimes are all correct (§2). |
| **B2.2** prime-band law for *t*(*t*−1) | ✅ | I re-derived every step: Legendre valuations, generalized Wilson, ((*p*−1)/2)!² ≡ (−1)<sup>(*p*+1)/2</sup>, ∏(*u* − ½) = (2*j*)!/(4<sup>*j*</sup>*j*!), the (−1)<sup>*n*</sup>2<sup>−*n*</sup> reduction, Euler's criterion, and the sum of binomial(2*j*,*j*)(−1)<sup>*j*</sup>/32<sup>*j*</sup> ≡ (9/8)<sup>(*p*−1)/2</sup> ≡ (2/*p*). The quiet and active laws are correct. The bound 2(1 − ln 2)/3 is correct; the bands (*M*/(*m*+½), *M*/*m*] are disjoint and give floor(*M*/*p*) = *m*, *r* ≤ (*p*−1)/2. Edge cases: I checked independently that **every** prime *p* ∈ ((2*M*−1)/3, *M*], *p* > 3, divides den(*S*<sub>*M*</sub>) for all 5 ≤ *M* ≤ 100, with 0 violations. The case 3*p* = 2*M* is impossible for odd *p*, and *p*² > 2*M* holds automatically for *M* ≥ 4. The script also checks *p* = 5 and 7. |
| **B2.3** top-band congruence | ✅ | The backward recurrence for *h*<sub>*r*</sub> is correct, and *p* is the unique multiple of *p* in [1, *dM*] because 2*p* > *dM*. |
| **B2.4** | ✅ (1)–(2); ⚠ attribution | The extremal proof (*d*+1 alternation points plus a root at *u* = 3) is correct. The greedy digit bounds \|*c*<sub>*j*</sub>\| ≤ 5 unsigned and ≤ 3 signed hold, as does \|*c*₀\| ≤ 1, and every *T*<sub>*j*</sub>(3) is odd. All five signed *k*₀ values equal ⌊log₂((*w*<sub>*J*+1</sub>−1)/2)⌋. All integer power certificates are correct. **I independently confirmed that *J* = 99, *d* = 107 is the first crossing of 5/12 in the signed family**: I scanned *J* = 1…98 with the same *m* rule; the rate at *J* = 99 is 0.416650. The script itself does not scan (Minor 12). The coordinator instance uses *k*₀ = 507, whereas the unsigned formula gives 510 (Minor 12). See Major 5. |
| **B2.5** Hankel | ✅ (1), (2); ❌ (3) | (1): *p*·*s*\*<sub>*n*₀</sub> ≡ 8<sup>*n*₀</sup>(3/4)(2/*p*) follows from B2.2(2) with *J* = 0, and the anti-triangular structure is correct. (2): the push-forward measure argument is correct. (3): see Major 3 and Minor 1. |
| **B3.1** Størmer | ✅ | Integrality forces *P*(0) = *P*(1) = 0, hence *t*(*t*−1) \| *P*. For *b* = 2 the poles are {2, −1}. For *b* = 6 they are {2,3,4,9}; for *b* = 10, {2,5}. On [−1,1], 3 \| *a*(*a*²−1). |
| **B3.2** | ✅ asymptotics; ❌ two certified finite bounds | See Major 1. The pole decompositions check out: 2 ln(4/3) + ln(9/8) = ln 2, telescoping, 8 arctan(1/3) + 4 arctan(1/7) = π, Machin with 239² = 57121. So do the limits 0.263162, 0.196610, 0.165452, 0.381175 and 0.299747. |
| **B3.3** | ✅ (1); ⚠ (2) | The column-interpolation factorization is correct, and the 2×2 example (*k* = 23) is verified exactly. The "spectral" ceiling is proved only for the row-sum norm (Minor 8). |
| **B3.4** | ✅ mostly | The boundary obstruction is trivial and correct. η(2) = π²/12, *G* and η(3) = (3/4)ζ(3) check out, as do the *s*-fold penalties. The script checks enclosures for π²/12, (3/4)ζ(3) and ∫∫(1+*xy*)<sup>−2</sup> = ln 2, and checks *G* through the enclosure function and the Euler transform. Minor 4 (naming), Minor 7 (Beukers rate), Minor 13 (denominator bound). |
| **B4.1** | ✅ | I re-derived *Z*₁₆ = 8 − 8*t* − 4*t*² − 8*t*³ − 2*t*⁴ − 2*t*⁵ + *t*⁶, *P*<sub>BBP</sub> − *P*<sub>AW</sub> = 4*Z*₁₆, *Z*₆₄ = 32 − 48*t* − 16*t*² − 12*t*³ + 2*t*⁴, and Taylor₆₄ − *Z*₆₄ = 64*t* + 24*t*² + 16*t*³ + *t*⁵, which equals `CC-01` term by term. I checked the weights *W*(*n*) = 4, 3, 4, 1 on *n* ≡ 2, 3, 4, 0 (mod 6). 41(2+*i*)⁴ = *i*(32+*i*)(31+8*i*) holds. Landen at *z* = (1+*i*)/2 gives *G* − (π/8) ln 2 = Im Li₂((1+*i*)/2), and I checked the mod-8 regrouping into the base-4 form. **Bellard's series**, summed exactly to 12 terms, matches π to about 36 digits. |
| **B4.2** Euler π law | ✅ | Same Wilson factorization as B2.2. The completed block gives the sum of binomial(2*j*,*j*)/8<sup>*j*</sup> ≡ 2<sup>−(*p*−1)/2</sup>, which leaves (−1/*p*). The quiet-band mass is 2(1 − ln 2). Minor 14 concerns the definition of *q*<sub>*N*</sub>. |
| **Literature [A]/[S]** | ✅ mostly | Barsky–Muñoz–Pérez-Marco, *Acta Arith.* 198 (2021) 401–426, arXiv:1906.09629: verified by web lookup. BBP *Math. Comp.* 66 (1997); Adamchik–Wagon *AMM* 104 (1997); Beukers *Bull. LMS* 11 (1979); Broadhurst math/9803067; Amdeberhan–Zeilberger *EJC* 4(2) (1997): consistent with standard references. Clausen, Durfee, Brothers and the Pell-binomial expansions: identities verified by the script and by me. Problems: Gosper index (Minor 3), Dalzell and Rhin–Viola naming (Minor 4), novelty of Chebyshev (Major 5). |
| **C-01…C-15** | ⚠ | See Majors 1, 2 and 4, and Minors 5, 6, 7 and 18. |

---

## 4. Findings

### Critical

None.

### Major

**M1. The combined multipole certificates are missing, and two certified bounds are false as stated (B3.2(2), B3.2(3), §0.3, §0.4 B3 row, C-05, C-09).**
The proof of B3.2 correctly puts the combined denominator inside *b*<sup>max<sub>*i*</sub>(*k*<sub>*i*</sub>*M*<sub>*i*</sub>−*N*)</sup>·*L*<sub>max<sub>*i*</sub> *d*<sub>*i*</sub>*M*<sub>*i*</sub></sub>. The combined full-rate bound is therefore max<sub>*i*</sub>(*d*<sub>*i*</sub>/*R*<sub>*i*</sub>) + max<sub>*i*</sub>(ln *S*<sub>*i*</sub>/*R*<sub>*i*</sub>). But the script calls `certify_noncontracting_rate_lt` **once per pole**. It certifies each pole's own (odd + 2-adic) rate, and that is not the rate of the combined expansion: the largest 2-adic cost can come from a different pole than the largest odd cost. I recomputed with high-precision `Decimal`, using the script's own *d*, *k*, *S*:

| Expansion | Odd part (worst pole) | 2-adic part (worst pole) | **Combined bound** | Claimed |
|---|---|---|---|---|
| ln 2 two-stride, *a* = 4 at *J* = 200 (*d* = 200, *k* = 761, *S* = 702) and *a* = −8 at *J* = 150 (*d* = 150, *k* = 766, *S* = 1292) | 0.266118 (*a* = 4) | 0.009480 (*a* = −8) | **0.275599** | "< 0.275" ❌ |
| π Machin, *a* = 5 at *J* = 200 and *a* = 239 at *J* = 60 (*S* = 3,529,456) | 0.301510 (*a* = 5) | 0.014207 (*a* = 239) | **0.315716** | "< 0.309" ❌ |
| ln 2 telescoping, *A* = 8 | 0.198169 | 0.007389 (same pole) | 0.205557 | "< 0.206" ✅ (holds, but not certified as combined) |
| ln 2 telescoping, *A* = 16 | 0.166631 | 0.006782 (same pole) | 0.173413 | "< 0.174" ✅ (same caveat) |
| π `CC-12`, *a* = 3 and *a* = 7 | 0.384201 | 0.007242 (same pole) | 0.391443 | "< 0.392" ✅ (same caveat) |

*Repair.* Add a combined certificate that bounds max odd + max 2-adic in exact `Fraction` arithmetic. Then either:
- re-run with *J* = 200 for the *a* = −8 pole (combined 0.274839 < 0.275) and *J* ≥ 150 for the *a* = 239 pole (combined 0.307958 < 0.309); or
- weaken the claims to < 0.2756 and < 0.3158.

The qualitative claims, below 5/12 and below ln 2/2, survive in every case.

**M2. The `CC-50` blocking argument uses an upper bound on the denominator rate where it needs a lower bound (§2.5(1), (5), (6); §3.4(3); C-02, C-04, C-05, C-07, C-09; the `[finite]` CC-50 table).**
`CC-50` concludes that (H2) fails only for families with **log *q*<sub>*N*</sub> ≥ ρ*N***, ρ > 0. The note plugs in ρ = ρ<sub>clear</sub>, which is an *upper* bound: 2/3 for *P*₂, 0.49905 for *P*₄, 212/516, the limits 0.26316 and 0.19661, and so on. The inequality *N* ≤ log *q*<sub>*N*</sub>/ρ runs in the wrong direction.
- For *P*₂ the only proved lower rate is 2(1 − ln 2)/3 ≈ 0.2046 (B2.2(3)). The correct constant is ≈ **12.30**, not 6.25.
- For *P*₄, the Chebyshev kernels, the multipole kernels, the π kernels and the multivariate kernels, **no positive lower rate is proved**. The note itself lists this as Open in §6.2(1). The repeated claims "still blocked by `CC-50`" are therefore *conditional on an open problem*, not established. Irrationality-measure arguments do not supply the missing bound: they would need *R* > μ′*k*, which fails for every kernel here.
- §2.5(1) says the denominator "retains near 100% of all odd primes ≤ *dM*". This is proved only for a 0.2046/0.6667 ≈ 31% log-mass for *P*₂. Otherwise it rests on finite data. My data for *P*₄: *q*<sub>*N*</sub> = odd(*L*<sub>4*M*</sub>) at *M* = 1, 2, 3, 5, 11 (confirmed), but odd(*L*)/*q* = 15, 7, 45, 15, 95, 11, 39 at *M* = 4, 6, 7, 8, 9, 10, 12.

*Repair.* Restate the blocking claims as "`CC-50` blocks (H2) for any of these families *whose* liminf rate is positive; this is proved only for *P*₂ (constant ≈ 12.30) and for Euler's π series (B4.2)". Relabel the others **Conditional**.

**M3. B2.5(3), "B2/B3 row-difference collapse FAILS", is labeled Paper proof, but no failure statement is proved.**
The "proof" is only the entry formula for the row operation, which also has a factor-2 error (Minor 1), plus the qualitative remark that primes in (*n*, 2*n*+1] enter a "dense triangle". `GF-50`'s B3 is a precise rank-sensitive valuation identity, and no rank or valuation inequality is shown to fail. Nor does the note show that no other row operation produces a collapse.
*Repair.* Either relabel (3) as a heuristic structural diagnosis outside the theorem, or prove a precise statement, for example a lower bound on rk(*q*<sup>*e*</sup>*H* mod *q*) that exceeds `GF-50`'s B3 count for a positive proportion of *q*.

**M4. The B1 search claims are inaccurate (§0.4 "Exhaustive deg ≤ 3 search", §1.1(2), Theorem B1.1 "Searching … yields", the script comment in 1A).**
- The script searches degree 3 only for *k* ≤ 4 and \|*a*\|, \|*b*\| ≤ 12. Even within that range its search **finds 20 kernels**, including *t*(*t*−1)(5*t*−2) (*k* = 4, ‖*P*‖ ≈ 0.32835, *d*/*R* ≈ **0.5351**). This beats the reported *P*₃ᵦ (0.5893), yet the note reports only *P*₃ₐ and *P*₃ᵦ ("Degree 3 (*k* = 2, 3)"). An unrestricted search (*k* ≤ 8, \|*a*\| ≤ 200) gives the best degree-3 kernel *t*(*t*−1)(11*t*−6) with *k* = 5 and *d*/*R* ≈ **0.5261**. *k* = 5 is the maximum possible for degree 3.
- The script **does not search degree 4 at all**: *P*₄ is entered by hand, despite the comment about a "structured deg-4 family". A grid search finds *P*(*t*) = *t*(*t*−1)(29*t*² − 29*t* + 6) with *k* = 7 (*P*(2) = 128). Writing *u* = *t*(*t*−1) ∈ [−1/4, 0], it equals *u*(29*u* + 6), so ‖*P*‖ = **5/16 exactly**, attained at *t* = 1/2 and provable by hand. This gives *d*/*R* = 4/(11 − log₂ 5) ≈ **0.4609**, far below *P*₄'s 0.4991.

*Repair.* Describe the search accurately, or make it genuinely exhaustive over the stated degree, with all *k* admissible. Report the best kernels found. Consider replacing or supplementing *P*₄ with the symmetric kernel *u*(29*u* + 6), whose norm needs no Sturm certificate. Theorem B1.1's statement that *P*₄ works is unaffected.

**M5. Attribution: B2.4(1) is the classical Chebyshev extremal inequality (§0.3 Objective 4, B2.4, C-04 "sharp extremal proof (Thm B2.4): provisionally new", §6.2(5)).**
For |*x*| ≥ 1, |*p*(*x*)| ≤ |*T*<sub>*n*</sub>(*x*)|·‖*p*‖<sub>[−1,1]</sub>. This is a classical result due to Chebyshev; see e.g. Rivlin, *Chebyshev Polynomials*, and Borwein–Erdélyi, *Polynomials and Polynomial Inequalities*. The value ρ<sub>opt</sub> = (ln 2)/(2 ln(1+√2)) as the single-pole Chebyshev rate is already in `CC-44`. The self-contained proof in the note is correct, but it is a textbook proof.
*Repair.* Cite the classical inequality. Claim novelty only, provisionally, for its explicit consequence for this polynomial-kernel clearing functional and for the signed-greedy integer construction.

### Minor

1. **B2.5(3) entry formula is off by a factor of 2.** *s*\*<sub>*n*+1</sub> − 8*s*\*<sub>*n*</sub> = 4<sup>*n*+1</sup>*I*<sub>*n*</sub> = 3(−1)<sup>*n*</sup>2<sup>**2*n*+1**</sup>(*n*!)²/(2*n*+1)!. With *n* = *M*+*i*+*j*−1, the power should be 2<sup>2(*M*+*i*+*j*)−1</sup>, not 2<sup>2(*M*+*i*+*j*−1)</sup>. I verified exactly for *n* = 1…7: the left side is twice the note's formula. Also, the prime interval can be (*M*+*i*+*j*−1, 2(*M*+*i*+*j*)−1].
2. **§6.2(2): "real polynomials already cross at *d* = 5" is false.** *d*/log₂ *T*<sub>*d*</sub>(3) = 0.4268 at *d* = 5 and 0.4208 at *d* = 6. The first crossing below 5/12 is at **d = 7** (0.416623; *T*₇(3) = 114243 > 2<sup>16.8</sup> ≈ 114104).
3. **Gosper formula index (§1.3).** The sum over *m* ≥ 1 of (50*m* − 6)/(2<sup>*m*</sup>·binomial(3*m*, *m*)) equals **π + 6**. The correct formula sums over *m* ≥ 0. I checked with exact partial sums.
4. **Naming.** The kernel *t*²(*t*² − 1) is not Dalzell's *x*⁴(1−*x*)⁴/(1+*x*²), so "Dalzell's π series" and "geometric-kernel iteration of Dalzell's integral" are unsupported; call it "a quartic-kernel series". Likewise ∫∫(1+*xy*)<sup>−2</sup> is not a Rhin–Viola integral in any substantive sense: the Rhin–Viola and Marcovecchio integrals carry *x*<sup>*h*</sup>(1−*x*)<sup>*i*</sup>… weights.
5. **C-12: Apéry "clearing 1.5" is wrong as an upper bound.** By its own description (*L*<sub>*n*</sub>³ plus the top band (*n*, 2*n*]) it is at least 2.0. Exact finite measurement of log *q*<sub>*N*</sub>/*N* for 2<sup>2*M*</sup> times the Apéry partial sum gives 1.69, 1.86, 1.89 at *M* = 40, 80, 120, all above 1.5. The Amdeberhan–Zeilberger value 1.0 is consistent with measurement (0.67–0.78) but is a heuristic leading-order value; label it so.
6. **C-10 and §4.2(2): "Exact rates (`SY-21`): AW₄ = 2" is a misattribution.** `SY-21` covers only BBP (3/2) and Bellard (1). For AW₄, 2 is a clearing upper bound; its exact rate is not proved.
7. **§3.4(3): the Beukers "effective rate 0.589830" omits the Apéry denominator *B*<sub>*n*</sub> ~ (1+√2)<sup>4*n*</sup> and the *d*<sub>*n*</sub>³ error amplification.** Accounting for both, approximants −*A*<sub>*n*</sub>/*B*<sub>*n*</sub> with error ≈ *e*<sup>3*n*</sup>(√2−1)<sup>8*n*</sup> give ≈ 0.603. The ordering against 1.18 is unchanged; label the value heuristic.
8. **B3.3(2) is called a "spectral" ceiling but is proved only for the row-sum norm Λ.** §5.2(3)'s "cannot improve" is therefore broader than what is proved. A spectral-radius version follows easily. Since *M*(*a*<sub>*i*</sub>)*e*<sub>*i*</sub> = 2<sup>*k*</sup>*e*<sub>*i*</sub>, the polynomial (*M*(*t*)<sup>*n*</sup>)<sub>*ii*</sub> has degree ≤ *dn* and equals 2<sup>*kn*</sup> at *a*<sub>*i*</sub>. Apply Chebyshev and use sup<sub>*t*</sub>‖*M*(*t*)<sup>*n*</sup>‖<sup>1/*n*</sup> → sup<sub>*t*</sub> *r*(*M*(*t*)), which holds on compact one-parameter families. Also, B2.4(1) is stated only for the pole *t* = 2; B3.3 needs the general-pole form *T*<sub>*d*</sub>(\|2*a*−1\|).
9. **Count mismatches.** The script tests **54** Hankel matrices (6 primes, Σ *r* = 27, two shift matrices each), not 44. It runs **26** Euler-π quiet-band checks, not 24.
10. **Notation.** The executive summary says "BBP₁₆ − AW₄ = 2·Zero₁₆", while §4.2 and C-10 say 4·*Z*₁₆. The script uses the raw *N*₁ − *N*₃ = 2*Z*₁₆. The script comment "Taylor − 2·Zero₆₄" contradicts its own code, which subtracts *Z*₆₄ once.
11. **Numeric.** ‖*P*₄‖ ≈ 0.2473992 (critical point *t* ≈ 0.1433696), not 0.247377, so *d*/*R* ≈ 0.499059, not 0.499051. Negligible.
12. **Script provenance for B2.4(3).** "First signed crossing at *J* = 99" is not scanned in the script. My scan confirms it, so add a scan certificate. The coordinator's *k*₀ = 507 does not follow B2.4(2)'s unsigned rule (⌊log₂(*w*₂₀₁ − 1)⌋ = 510); label it a given instance.
13. **B3.4(2).** For general *d*, the Rhin–Viola-type denominator is *L*<sub>*dM*+*d*−1</sub>², since deg(*Q*²*P*<sup>*n*</sup>) = *dn* + 2*d* − 2. It is not *L*<sub>*dM*+1</sub>². The two coincide only for *d* = 2, the case the script checks. Asymptotically irrelevant.
14. **B4.2 defines *q*<sub>*N*</sub> from 2<sup>*N*</sup>*E*<sub>*N*</sub>.** The shifted error of Euler's series after *N* terms is of order *N*<sup>−1/2</sup>, not O(1/*N*) as §0.1 requires. Use *M* = *N* + O(log *N*); the rate is unchanged.
15. **Unproved parentheticals.** §4.2(3)'s "combining the real and Gaussian zero relations spans the entire 4-parameter affine family … down to 5/12" is stated without proof. "Proves Bellard's formula in 6 lines" overstates: the note and script verify the ingredients, but the partial-fraction assembly into the base-2¹⁰ series is neither written nor checked. My exact 12-term evaluation matches π to about 36 digits. Either write the assembly or say "verifies the key identities".
16. **Framing.** The *P*₄ series lies outside `CC-02`'s class, which is finite combinations of log(1 − 2<sup>−*k*</sup>), as `CC-02` itself scopes it. Saying it "beats `CC-02`'s optimality bound for real dyadic logarithm identities" can be read as a contradiction. Rephrase it as "outside that class". Similarly, 5/12 is `CC-42`/`CC-43`'s barrier for balanced trace sources of subexponential height. Everywhere the note says "rate" for *P*₄, the Chebyshev kernels or the multipole kernels, it means the clearing upper bound; say so consistently, for example in C-04 "first unrounded fixed series < 5/12".
17. **B2.1(3).** The parenthetical "*O*(log *d*/*d*) → 0 whenever ‖*P*‖ = poly(*d*)" assumes *R* grows linearly in *d*. That holds for the Chebyshev families but not for general *P*; state the assumption.
18. **§2.5(1) and C-02.** The claim "*q*<sub>*N*</sub> = odd(*L*<sub>4*M*</sub>) at *M* = 1, 2, 3, 5, 11" is correct (I confirmed it), but the script prints *M* = 4, 8, 11, 12 and asserts none of these. Add exact checks, and report the counterexample ratios given in M2.

---

## 5. Required repairs before acceptance

1. **M1.** Add an exact combined-pole certificate and fix the two-stride and Machin numbers, either by re-running with larger *J* for the far poles or by weakening the bounds.
2. **M2.** Relabel every "blocked by `CC-50`" claim, except those for *P*₂ and Euler's π series, as **Conditional** on a positive liminf rate. Correct the *P*₂ constant to ≈ 12.30, using the proved liminf 0.2046.
3. **M3.** Downgrade B2.5(3) to a heuristic diagnosis, or prove a precise rank or valuation statement. Fix the factor 2 (Minor 1).
4. **M4.** Correct the search description and results. Report *t*(*t*−1)(5*t*−2), *t*(*t*−1)(11*t*−6) and *t*(*t*−1)(29*t*²−29*t*+6), or make the search exhaustive.
5. **M5.** Credit the classical Chebyshev inequality and narrow the novelty claim.
6. Apply Minors 1–18. The ones that are factual corrections are 2, 3, 5, 6, 9 and 13.

Once these are done, I would expect the note to qualify for **ACCEPT WITH MINOR POLISH**. Its central contributions survive this review:
- the fixed, unrounded polynomial-kernel identity and its clearing theorem (B2.1);
- the exact prime-band laws (B2.2, B2.3, B4.2);
- the signed-greedy Chebyshev construction that crosses 5/12 at *d* = 107 (B2.4(2));
- the Størmer obstruction (B3.1);
- the BBP zero-relation gauge identities (B4.1).

None of them affects any benchmark status.

---

*Reviewer's independent computations:* an AST and runtime float audit, high-precision combined-rate recomputation, signed-greedy and real-polynomial crossing scans, exhaustive degree-3 and grid degree-4 kernel searches, an exact check of the B2.5(3) entry formula, exact denominators for *P*₄, Apéry and Amdeberhan–Zeilberger, an exact evaluation of Bellard's series, and a B2.2 edge-case sweep. These were run as standalone Python scripts outside the repository and are not part of this commit. All figures quoted above come from those runs. **Cross-model review is not independent human peer review.**

---

## Post-Repair Verification

**Reviewer:** Claude Opus 5.5 (Anthropic), the same reviewer as above. Date: 2026-11-28. Files re-examined (read-only): [`notes/phase27/classical-expansion-discovery.md`](../classical-expansion-discovery.md) (now 495 lines) and [`scripts/phase27_classical_discovery.py`](../../../scripts/phase27_classical_discovery.py) (now 1,732 lines). This section is appended; every line above it is unchanged byte for byte (verified by SHA-256 of the original 25,381-byte prefix).

### Verdict: **ACCEPT**

All 5 Major and all 18 Minor findings are resolved, and I found no regressions. **0 Critical and 0 Major findings remain.** I found one new Minor provenance gap (N1 below); it does not block acceptance. No benchmark status in `BC-01`…`BC-50` or `docs/benchmarks/arithmetic-families.toml` changes, and the note claims none.

### V1. Reproduction and float audit

| Check | Result |
|---|---|
| `python -B scripts/phase27_classical_discovery.py`, native Windows (no WSL), Python 3.13.13 | Exit code **0**; wall time **0.74 s** |
| Final line | `ALL PHASE 27 TRACK B CHECKS PASSED: 4608 total (4520 [exact], 88 [encl], AST zero-float verified).`: matches the note's header and §6.3 **verbatim** |
| Per-section counts (cumulative printout) | §1: 2780 exact / 9 encl; §2: +1081 / +24; §3: +502 / +41; §4: +156 / +14; §5 (AST check): +1 / 0. Total 4520 + 88 = 4608. The note's B3 row ("`502` exact + `41` enclosure") matches exactly. |
| Script self-audit | 43 functions audited, as the note states |
| **Independent static AST audit (mine)** | 43 top-level audited functions; 175 `check(...)` call sites. **Zero** float literals, zero calls to `float/log/log2/log10/sqrt/exp`, and zero `math.pi/e/tau/inf/nan`. The only `pow` call is `pow(x, -1, p)` in `mod_p_frac`, an integer modular inverse, so it is not a float operation. |
| **Independent runtime float-leak trace (mine)** | `sys.settrace` over every frame of the script during Sections 1–5: **0** float values in locals or returns. Runtime counts reproduced: 4608 / 4520 / 88. |
| Theorem-level counts | 54 Hankel matrices (asserted `== 54`), 16 step-difference identities, 6 Sylvester minors, 12 exact *P*₄ denominator ratios, 26 Euler-π quiet-band checks (asserted `== 26`): all match the note |

### V2. Major findings

| ID | Status | Verification |
|---|---|---|
| **M1** | ✅ Resolved | The new `certify_combined_multipole_rate_lt` takes max over poles of *d*ᵢ/*R*ᵢ plus max over poles of ln *S*ᵢ/*R*ᵢ, where the two maxima may come from different poles. It uses exact `int`/`Fraction` arithmetic only: log₂ *S*ᵢ is bounded by *S*ᵢ²⁰ < 2^bitlen, and ln *S*ᵢ by an exp-Taylor lower bound. The parameters (*d*, *k*, *S*) are computed by the greedy, not hard-coded. Two-stride now uses *J* = 200 for both poles; Machin uses *J* = 200 for *a* = 5 and *J* = 150 for *a* = 239. **My independent `mpmath` recomputation**, with my own greedy implementation, gives combined bounds of 0.274839 (two-stride; *d*, *k*, *S* = (200, 761, 702) and (200, 1020, 1732)), 0.205557 (*A* = 8), 0.173413 (*A* = 16), 0.391443 (`CC-12`) and 0.307958 (Machin; (400, 1339, 5192) and (300, 2686, 8,634,270)). These certify **< 0.275, < 0.206, < 0.174, < 0.392 and < 0.309** respectively, matching the note and the script exactly. Note that for two-stride the worst 2-adic pole is now *a* = 4, not *a* = −8; the combined certificate handles this correctly. |
| **M2** | ✅ Resolved | §2.5(5) now states the correct direction: blocking needs a *lower* rate ρ_low. It uses that rate to derive *T*_*N* ≤ ((μ′−1) ln 2/ρ_low + μ′) log₂ *q*_*N*. It labels the result **unconditional only** for *P*₂ (ρ_low = 2(1 − ln 2)/3; I recomputed the constant as 12.2980, so ≈ **12.30**) and for Euler's π series (ρ_low = 2(1 − ln 2); I recomputed **13.996 ≈ 14.00** with Zeilberger–Zudilin and **15.068 ≈ 15.07** with Salikhov). The note labels *P*₄, *P*₄,sym, the Chebyshev *P*_*J*, the multipole kernels and the multivariate kernels **Conditional** consistently: in §0.3, §0.4, §2.5(1), (5) and (6), §3.4(3), C-02, C-04, C-05, C-07, C-09, §6.1(3) and §6.2(1). The script's `[finite]` CC-50 table now separates UNCONDITIONAL rows from CONDITIONAL/hypothetical rows. The "near 100% retention" claim has been replaced by the proved 30.69% log-mass and the exact *P*₄ ratios. |
| **M3** | ✅ Resolved | B2.5(3) is now an exact entry identity with the factor 2 corrected: the power is 2^(2(*M*+*i*+*j*)−1). It comes with an exact valuation statement: *v*_*q* = −1 for *q* > 3 in (*M*+*i*+*j*−1, 2(*M*+*i*+*j*)−1]. I re-derived both. The proof is complete and the script asserts both for 0 ≤ *n* ≤ 15. The claim that the `GF-50` B2/B3 obstruction fails has moved out of the theorem into a paragraph explicitly labeled **Heuristic, NOT part of Theorem B2.5**, with the general-row-operation rank bound recorded as **Open**. |
| **M4** | ✅ Resolved | The search is now genuinely exhaustive over boxes that are proved complete. I re-derived the box bounds: Chebyshev gives *k* ≤ 6 for degree ≤ 3 and *k* ≤ 9 for degree 4. Evaluation at *t* = 1/4, 3/4 gives \|*a*\| ≤ 21 and \|*b*\| ≤ 10 for degree ≤ 3. Evaluation at 1/4, 1/2, 3/4 with finite differences gives \|*a*+*b*\| ≤ 21 and \|*a*\| ≤ 149 for degree 4. The extra script prefilters at *t* = 1/8, 7/8 are valid necessary conditions. The script asserts **24** (2 of degree 2 and 22 of degree 3, max *k* = 5) and **602**. **Independent check (mine)**, using sympy `count_roots`, which is independent of the script's Sturm code: 24 in the stated box, and the same 24 in a much wider box (*k* ≤ 10, \|*a*\| ≤ 400). For degree 4: 602 in the stated box, and still 602 in a wider box (*k* ≤ 11, \|*a*\| ≤ 300, \|*a*+*b*\| ≤ 80). The best degree-3 kernel is *P*₃d = *t*(*t*−1)(11*t*−6) (*k* = 5, ‖*P*‖ = 0.614683, *d*/*R* = 0.526123). The best degree-4 kernel is *P*₄,sym = *t*(*t*−1)(29*t*² − 29*t* + 6), with exact norm 5/16 and *d*/*R* = 0.4609319, tied only by 2*P*₄,sym. The next best is 0.47102. I checked the hand proof of ‖*P*₄,sym‖ = 5/16 (9/29 < 5/16) and the certificate 5⁴⁶¹ < 2¹⁰⁷¹ for *d*/*R* < 461/1000. *P*₃c (< 0.536) and *P*₃d (< 0.527) carry Sturm-certified bounds. |
| **M5** | ✅ Resolved | B2.4(1) is now titled and attributed as the **classical** Chebyshev inequality (Rivlin; Borwein–Erdélyi, `[S]`; `CC-44`) with "No novelty is claimed for (1)". Provisional novelty is limited to the integer-kernel realization and the signed-greedy *d* = 107 crossing (B2.4(2)–(3), C-04). The attribution is consistent in §0.2(3), §0.3, §0.4, C-04, §6.1(4) and §6.2(5). |

### V3. Minor findings

1. ✅ The factor 2 is fixed, and the prime interval is now (*M*+*i*+*j*−1, 2(*M*+*i*+*j*)−1].
2. ✅ The first real crossing is now *d* = 7 (*T*₇(3) = 114243). The script certifies non-crossing at *d* = 1…6 and crossing at *d* = 7 via *T*_*d*(3)⁵ versus 2¹²ᵈ (§2G). The values 0.4268 and 0.4208 at *d* = 5, 6 are stated correctly in B2.4(1) and §6.2(2).
3. ✅ The Gosper series is indexed from *m* = 0 (with the *m* ≥ 1 sum = π + 6 caveat) and enclosed exactly in §4B.
4. ✅ The kernel is now called a "quartic-kernel Beta-integral series", with Dalzell cited only for contrast. ∬(1+*xy*)⁻² is explicitly distinguished from genuine Rhin–Viola/Marcovecchio integrals.
5. ✅ The Apéry clearing bound is now 2.0, justified by the Kummer bound *v*_*p*(*k*³ binom(2*k*,*k*)) ≤ 2*v*_*p*(*k*) + ⌊log_*p* 2*k*⌋ (I re-derived it). The finite measurements 1.69/1.86/1.89 are reproduced. Amdeberhan–Zeilberger 1.0 is labeled heuristic leading order.
6. ✅ C-10, §4.1 and §4.2(2) now cite `SY-21` only for BBP (3/2) and Bellard (1). AW₄'s 2 is labeled a clearing upper bound.
7. ✅ The Beukers comparison now includes *b*_*n* ~ (1+√2)⁴ⁿ and 2*L*_*n*³, and is labeled heuristic/leading order. I recomputed the leading-order value (3 + 4 ln(1+√2)) ln 2/(8 ln(1+√2)) = 0.64149, which is correct. My original "≈ 0.603" agrees with the note's finite *n* = 35 measurement (0.604) rather than with the asymptotic value. The ordering against 1.180 is unchanged.
8. ✅ B3.3(2) now proves the ceiling for the spectral radius *r*_sup(*M*). The proof applies general-pole Chebyshev to (*M*(*t*)ⁿ)ᵢᵢ, which has degree ≤ *dn* and equals 2^(*kn*) at *a*ᵢ. It then proves uniform Gelfand convergence sup_*t*‖*M*(*t*)ⁿ‖^(1/*n*) → *r*_sup by compactness and submultiplicativity. I checked each step, including the role of max(1, Λ)^(*N*₀) and the lower bound from *r*(*M*(*t*))ⁿ ≤ ‖*M*(*t*)ⁿ‖. B2.4(1) is now stated for a general pole *a* ∉ [0,1], with *z* = \|2*a*−1\|. B3.3(1)'s convergence now also rests on *r*_sup < 2^*k*.
9. ✅ The counts now read 54 and 26, both asserted in the script.
10. ✅ The note now reads 4·*Z*₁₆ throughout, with *Z*₁₆ = ½(*N*₁ − *N*₃). The script asserts both 4·*Z*₁₆ and 2·`zero16_raw`. The comment now reads "Taylor_64 − Zero_64".
11. ✅ The note now gives 0.247399 at *t* ≈ 0.143370 and *d*/*R* ≈ 0.499059. My recomputation gives 0.2473991575 and 0.4990588.
12. ✅ The §2F scan over *J* = 1…98 is asserted in exact integers with the same minimal-*m* rule. *k*₀ = 507 is labeled the coordinator's given instance, with the unsigned rule giving 510 asserted. The script also asserts *c*₂₀₀ = 0, top index 199, *d* = 211 and Σ*c* = 506.
13. ✅ The denominator is now *L*_(*dM*+*d*−1)², in B3.4(2) and §5.2(4).
14. ✅ The cutoff is now *M*(*N*) = *N* + ⌈log₂(4(*N*+1))⌉ with tail ≤ 4·2^(−*M*), using (2*n*+1) binom(2*n*,*n*) ≥ 4ⁿ. This gives O(1/*N*) error; the rate is unchanged.
15. ✅ The 4-parameter claim is reduced to a "Compare `CC-14`/`CC-23`/`CC-42`" pointer. The Bellard assembly is now written out. I re-derived Part A (the derivative of arctan(8*t*/(32−*t*²)) is 8(32+*t*²)/(1024+*t*⁴)), Part B (substitution *t* = 2*y*, the 256(1−*y*²+*y*⁴−*y*⁶+*y*⁸) − 320*y*⁴ split, and *u* = *y*⁵), and the identity 41(2+*i*)⁴ = *i*(32+*i*)(31+8*i*). Together these give *A* + *B* = π.
16. ✅ The note now says "outside `CC-02`'s class", gives 5/12 as `CC-42`/`CC-43`'s balanced-trace barrier, and uses "clearing upper bound" consistently for the polynomial-kernel rates. C-04 now reads "first unrounded fixed series with clearing upper bound < 5/12".
17. ✅ B2.1(3) now states the assumption *R* = Θ(*d*).
18. ✅ §2D-bis asserts *q*_*N* = odd(*L*₄*M*) at *M* = 1, 2, 3, 5, 11 and ratios 15, 7, 45, 15, 95, 11, 39 at *M* = 4, 6, 7, 8, 9, 10, 12. These match my earlier independent data.

### V4. New observation (non-blocking)

- **N1 (Minor, provenance).** Theorem B1.1 calls *P*₃d the "global degree-3 optimum" and *P*₄,sym the "global degree-4 optimum … tied only by 2*P*₄,sym". The script asserts the counts 24 and 602 and that these kernels are among those found. It does **not** assert that they minimize *d*/*R* among the enumerated kernels, and the written proof does not argue optimality. My independent 50-digit enumeration confirms both claims, with a wide margin (0.46093 versus the next 0.47102). *Suggested polish:* add an exact assertion, for example a Sturm certificate that every other enumerated kernel has 2^*k*/‖*P*‖ below the optimum's value. Alternatively, cite the optimality as a finite computation.

### V5. Scope

Every unconditional claim I checked is either proved in the note, checked by an exact/enclosure certificate, or explicitly labeled Conditional, Heuristic, `[finite]` or Open. My independent computations for this verification were standalone scripts run outside the repository: an AST and runtime float audit, a sympy-exact exhaustive kernel enumeration, and an `mpmath` combined-multipole recomputation. They are not part of the repository.

**Cross-model review is not independent human peer review**, and this verification authorizes no benchmark status change.
