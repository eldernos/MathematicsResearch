# Phase 51 Wave II — R1-A12-Opus adversarial review of W1-A1 (Sol) and W1-A2 (Astra)

**Verdicts.**

- **W1-A1 (Sol), quadratic extremal self-convolution: Accept with minor fixes.** Every step of the `1103/1000` mixed-frequency certificate passes, both by exact replay and by an independent floating-point recomputation. So do the degree-11 Bernstein certificate, the Sonine proof for nonincreasing densities with an atom at 0, the two-sided finite approximation (3), the discrete–continuous equivalence, the cross-scale rigidity (4)–(5), the residue-class equidistribution and the complement identity (6). I found no mathematical error. The fixes concern encoding damage, citation labelling and evidence labels.
- **W1-A2 (Astra), words, radices and higher degree: Accept with minor fixes.** The degree-*D* localization, case-1 positivity with the variable margin *g*<sub>*R*</sub>, case-2 signed unit residues, the cut sum and the factorial cycle weights all pass. The cubic constants (κ = 3, (49/16)<sup>1/3</sup>, 3<sup>1/3</sup>/Γ(4/3)) and quartic constant (κ = 12) are correct, with no sign, off-by-one or multiplicity error. The base-*b* interior-digit shift, the ternary-1 conditional, the 1/√5 transition and equal-pair bounds, and the two ordinary zero carries also pass. The fixes concern one overstated verifier description, the citation evidence for the Kaneko comparison, and missing explicit quartic numbers.

**Scope disclaimer.** This is a cross-provider AI review: Anthropic Claude Opus 5.5 reviewing OpenAI Codex Sol and Astra. It is **not** independent human peer review. No conclusion here changes a benchmark status. I wrote no file other than this one, ran no `lake build`, did not touch Hail, and ran no git write commands.

**Revision reviewed.** Branch `research/phase-51-global-arithmetic-constraints`, HEAD `e1c35de9375dceb15171bb92bacfbbf40539c2d4`. The four targets are untracked working-tree files:

| File | SHA-256 |
|---|---|
| `scripts/phase51_a1_quadratics_extremal_sol.py` | `68416d175bde9d1e7d8625cdfbc1e4a191ed68ee5f05d75ae49035089edfe5ff` |
| `scripts/phase51_a2_quadratics_words_deg_astra.py` | `7137bb6ff66162a1d4b5ac25a57a9ed0859e55e6b7dc570e592f3c61dfac7e49` |

Both script hashes match the receipts in the notes.

## 1. Replay receipts

Windows 11, CPython 3.13.13, run from the repository root.

| Command | Exit | stderr | stdout bytes | stdout SHA-256 |
|---|---|---|---|---|
| `python -B scripts/phase51_a1_quadratics_extremal_sol.py` | 0 | empty | 329 | `eab2701430146c51546e21a3abfc461fbbc3e8079b13e6b39b7ed0937e0c81d2` |
| `python -B -O scripts/phase51_a1_quadratics_extremal_sol.py` | 0 | empty | 329 | `eab2701430146c51546e21a3abfc461fbbc3e8079b13e6b39b7ed0937e0c81d2` |
| `python -B scripts/phase51_a2_quadratics_words_deg_astra.py` | 0 | empty | 385 | `efb49112af8eb39b753e9605bf137f303535a7b13f8bc1136f98df51ee2dfeb0` |
| `python -B -O scripts/phase51_a2_quadratics_words_deg_astra.py` | 0 | empty | 385 | `efb49112af8eb39b753e9605bf137f303535a7b13f8bc1136f98df51ee2dfeb0` |

Under both flags, `cmp` confirms that the stdout streams are byte-identical for each script. Both hashes match the notes.

**AST scan** (independent scratch script). Both verifiers have zero `assert` statements, zero float or complex literals, and zero `float(...)` or `complex(...)` calls. A1 has six true divisions, at lines 112, 114, 131, 160, 166 and 182. Each has a `Fraction` operand, so each is exact. A2 has zero true divisions. Neither script imports `math.sqrt` or `math.pi`. The checks are `require(...)` calls that raise, so they survive `-O`.

**Independent recomputation.** The scratch scripts are in `C:\Users\chaos\AppData\Local\Temp\claude\dd2668bf9699e17b\fe4856c2-9a45-48bd-b311-f75135dd4999\scratchpad\`: `recheck_a1.py`, `recheck_a2.py`, `sturm11.py` and `ast_scan.py`. They use mpmath, sympy and floats on 400 001-point grids, independently of the verifiers' code paths.

| Quantity | Independent value | Note's claim / verifier margin |
|---|---|---|
| min *W* on [0,1], mixed certificate | 53.64 at *t* ≈ 0.3521 | verifier allowance 23.95 (curvature) + 10<sup>−14</sup>·Σ\|*w*\| |
| min (*L* − *R*) on [0,2] | 143.46 at *t* ≈ 1.1214 | allowance 11.97 |
| ∫<sub>0</sub><sup>1</sup>*G*, closed form / quadrature | 239073.05305 / 239073.05307 | — |
| (∫*G* − *a*)/*L* | 0.1034524 | > 0.103; absolute slack 452.4 |
| Abel check, *L*·(4/π − 1) vs ∫*G* − *a* | 273294 ≥ 103473 | consistent with the dual |
| Random atomic μ (3000 trials): min of (*a m*² + Σ*p*\|μ̂\|² − Σ*w*\|μ̂\|²)/*m*² | 71.8 > 0 | independent test of *W* ≥ 0 |
| Degree-11: real roots in [−1,1] of Σ*a*<sub>*k*</sub>*T*<sub>*k*</sub> and of cap² − (1 − *x*²)*Q*² (Sturm, sympy) | 0 and 0; endpoint values 53 and 1.52·10<sup>11</sup> | Bernstein cells 8 and 14 |
| Degree-11: max \|*G*\| | 390274.55 | cap 390330 (0.014% slack) |
| Degree-11 bound with π < 355/113 | 5633642896/5168950875 ≈ 1.0899006 | > 10899/10000 |
| π − 3141592653589793·10<sup>−15</sup> | 2.38·10<sup>−16</sup> | < 10<sup>−15</sup> |
| 2<sup>22</sup>/22! | 3.73·10<sup>−15</sup> | sum < 10<sup>−14</sup> |
| √(1103/500), √(2*H*), *H* | 1.4852609, 1.4277354, 1.0192142 | match |
| *t*<sub>2</sub>, *H* − 1 | 0.0192142198, 0.0192142198 | equal, as claimed |
| *t*<sub>3</sub> | 0.0234768 > 1/48 | — |
| (3(1 + *t*<sub>3</sub>))<sup>1/3</sup> vs (49/16)<sup>1/3</sup> | 1.4534489 vs 1.4521964 | strict |
| 3<sup>1/3</sup>/Γ(4/3) | 1.6150982 | — |
| *t*<sub>4</sub>; (12(1 + *t*<sub>4</sub>))<sup>1/4</sup>; 12<sup>1/4</sup>/Γ(5/4) | 0.0220478; 1.8713849; 2.0534032 | not stated in the note (Finding 13) |
| √(3*H*/5), √(12/(5π)), 1/√2 | 0.7820, 0.8740, 0.7071 | "strictly exceeds" is correct |
| Cycle minima (independent code) | mod 6 → 3; mod 24 → 12; ternary centered mod 8 → 2; base-4 centered mod 18 → 14/3; 1/√5 mod 10 → 3; ternary 2s, positive mod 8 → 2 | all match |
| Endpoint κ, *b* = 2…7 | 2, 1/2, 2/3, 1/4, 2/5, 1/6 | = gcd(2,*b*)/(*b* − 1) |
| Interior κ: *b* = 3, *e* = 1; *b* = 4, *e* = 1, 2 | 1; 7/18, 7/18 | match |
| 192-bit pair counts (00, 01, 10, 11), via `isqrt` | √2: (39, 51, 50, 51); φ: (53, 43, 43, 52); ∛2: 87 ones | match |
| 192-digit ternary counts of 1 | √2: 59; φ: 71 | match |
| Signed run-end carries, own convolution | √2: *U*<sub>17</sub> = 0, 17 ∉ *E*, 17 odd; φ: *U*<sub>5</sub> = 0, 5 ∉ *E*, 5 odd | match (both ordinary) |

**Citation probes.** The doiserbia (Dubickas PDF) and Liverpool (Kaneko 2012) hosts refused connections during this review.

- **Dubickas.** The DOI's CSL metadata confirms *Applicable Analysis and Discrete Mathematics* **13**(2) (2019), 346–360, author Artūras Dubickas. The abstract confirms three points:
  - *U*(*A*,*N*) and *V*(*A*,*N*), with multiplicities.
  - ω(*A*)² ≥ 4σ(*A*)/π for the upper limits.
  - For square-free *d* > 1, infinitely many *N* have at least (√(8/π) − ε)√*N* ones.

  I could **not** re-verify the effective bound √(2*N*) − 2, the equation numbers (4) and (24)–(30), or *V*(*A*,*N*+1) > 2(*N* − √(3*N*)) − 1/2.
- **Kaneko 2012.** I could not re-verify the constants 1/√2 and 1/(6√2) (Finding 9).
- **Other journal metadata.** Crossref confirms Kaneko (2010) *J. Aust. Math. Soc.* 89(2) 233–244, Rivoal (2008) *J. Aust. Math. Soc.* 85(1) 95–111, so "p. 97" lies in range, and Ridout (1957) *Mathematika* 4(2) 125–131.
- **arXiv.** The arXiv API confirms 1711.01722 (Vandehey), 2605.19449 (Weltge–Zyhalko) and 2510.17177 (Bugeaud–Kaneko–Kim).
- **Kruer–Kohlmeyer.** The Hexagon PDF `hexagon:2611.00761v1` is Kruer–Kohlmeyer, Theorem 1.1: *E*<sub>*A*</sub>(*N*) > √*N*/12000 for every *A* ⊆ ℕ<sub>0</sub> and every *N* ≥ 2·10<sup>24</sup>, with unordered pairs including the diagonal. A1 quotes this correctly. However, the arXiv identifier 2611.00761 belongs to an unrelated materials-science paper (Finding 6).
- **Lean declarations.** A grep confirms that all six Phase 50 declarations named in A1 exist in `NormalityChecker/ClassicalDigitBounds.lean`, together with `RidoutDyadic`.

## 2. W1-A1 step audit (all pass unless a finding is cited)

**Dual inequality (2).**

- ∫cos(π*ft*) d*D* = \|μ̂(π*f*)\|² = \|ν̂(π*f*)\| holds.
- For nonzero even *f*, ∫<sub>0</sub><sup>1</sup>*e*<sup>*iπft*</sup>*dt* = 0, so \|ν̂\| ≤ ρ([0,2]) = δ.
- For any phase *h* and sign ε, ∫ε cos(π[*f*(*t* − 1/2) + *h*]) dν = ε Re(*e*<sup>*iπ*(*h*−*f*/2)</sup> ν̂(π*f*)) ≤ \|ν̂\|.
- Integrating *W* ≥ 0 against *D* (mass 1 + δ) gives *a*(1 + δ) + δΣ*p* − ∫*G* dν. Splitting ν = σ + ρ gives *a* − ∫<sub>0</sub><sup>1</sup>*G* + ∫*R* dρ, and ∫*R* dρ ≤ *L*δ needs only *R* ≤ *L* on [0,2] = supp ρ.

The algebra and signs are correct. The weights *p*<sub>*f*</sub> sit only on the even frequencies 2, …, 12, as required. The half-integer frequencies appear only with weight −*w*<sub>*j*</sub>, which is allowed.

**Verifier encoding.**

- The table stores twice each frequency, so the code's `Q(f,2)` is *f*<sub>*j*</sub>. The phase `phase - Q(f,4)` is *h*<sub>*j*</sub> − *f*<sub>*j*</sub>/2, which is correct.
- The integral term `4*w*sin*cos/(PI_HI*f)` equals 2*w* sin(π*f*<sub>*j*</sub>/2) cos(π*h*<sub>*j*</sub>)/(π*f*<sub>*j*</sub>). That is the exact integral of the centred mode, because the odd part vanishes on [−1/2, 1/2].
- Each factor is lower-bounded and checked positive, and π is upper-bounded in the denominator. The resulting lower bound is valid.

**Cosine and π.**

- Reduction modulo 2 is exact in rational units of π. The reflection cos(π*r*) = −cos(π(1 − *r*)) is correct for *r* > 1/2.
- The Taylor polynomial runs through *x*<sup>20</sup> with *x* ≤ *P*/2 < 2, so the alternating remainder is bounded by 2<sup>22</sup>/22!. The argument error is (π − *P*)*u* ≤ (π − *P*)/2.
- Machin's two-sided truncations bracket π within 2.1·10<sup>−18</sup>.

**Secant–curvature bound.** Compare the true *Q* with its secant line on [*u*,*v*]. The difference is dominated by ‖*Q*″‖(*x* − *u*)(*v* − *x*)/2, which is at most *s*²‖*Q*″‖/8. ‖*Q*″‖ ≤ π²Σ\|*c*\|*f*², and the verifier uses `PI_HI**2`. The node test `value >= deviation + curvature` is the correct logic. Independently, the grid minima exceed the allowances by factors of about 2.2 and 12.

**Degree-11 certificate.**

- With *x* = −cos π*t*, *W* = Σ*a*<sub>*k*</sub>*T*<sub>*k*</sub>(*x*). The term sin(*kπt*) is a legal *G*-mode with *f* = *k*, *h* = (*k* − 1)/2 and ε = 1.
- *R* ≤ *L* is equivalent to *G* ≥ −390330. Since *G*(*t* + 1) = −*G*(*t*) for odd harmonics, this is the same as \|*G*\| ≤ cap, so checking (1 − *x*²)*Q*² ≤ cap² loses nothing.
- The Bernstein conversion b<sub>*i*</sub> = Σ<sub>*j*≤*i*</sub> C(*i*,*j*)/C(*n*,*j*)·a<sub>*j*</sub> and the de Casteljau midpoint split are implemented correctly.
- Sturm counts independently confirm that neither polynomial has a root in [−1,1]. *W*(0) = 53 is the tight point.

**Abel witness and atom family.**

- μ<sub>0</sub> has mass 2/√π and self-convolution density 1 on (0,1).
- I verified each displayed identity by differentiation:
  - √(*a*² + 1/*s*) − *a* = (2*a*)<sup>−1</sup>∫<sub>0</sub><sup>1</sup>*du*/√(*s*(*s* + *u*/*a*²)).
  - (√(*a*² + 1/*s*) − *s*<sup>−1/2</sup>)/*s* = ∫<sub>0</sub><sup>*a*</sup>*dz*/√(*s*(*s* + 1/*z*²)).
- The local uniqueness argument (weighted total-variation norm, ‖*h*‖<sub>*s*</sub> → \|*h*\|({0}) = 0) is correct.
- An optimizer has no atom at 1, because σ({1}) = 0.

**Sonine proof for nonincreasing densities with an atom at 0.**

- *H* = μ + μ<sub>0</sub>, extended by 0 past 1, has a nonincreasing density, so Π = −*dg* ≥ 0. The jump at 1 gives Π({1}) ≥ 1/√π > 0, which keeps ψ<sub>*d*</sub>(1) bounded away from 0.
- ψ(*s*) = *as* + ∫(1 − *e*<sup>−*su*</sup>)Π(*du*) holds, and the Neumann series ratio Π̂<sub>*d*</sub>(*s*)/(*as* + ℓ<sub>*d*</sub>) is less than 1.
- The weak limit on the compactification, with the atom at ∞ discarded, gives *K̂* = 1/ψ for *s* > 1. The tests *e*<sup>−(*s*−1)*t*</sup> vanish at ∞.
- *K* ∗ τ has transform (μ̂ − μ̂<sub>0</sub>)/*s*, which is the transform of the cumulative difference. Its absolute convergence holds, since *K̂*(*s*)·\|τ\|^(*s*) < ∞.
- Positivity of *K* ∗ τ on [0,1] uses only τ\|<sub>[0,1]</sub> ≥ 0 and supp *K* ⊂ [0,∞), and both hold.
- The cumulative difference is continuous on (0,1], so the conclusion holds pointwise. The conclusion 4/π is exact for this class.

**Finite approximation (3).** Both directions pass, including the binning (the closed final bin gives *i* + *j* ≥ *a* − 1) and the choice *a* = ⌊*nu*⌋ + 2, *b* = ⌈*nv*⌉. The tent layer-cake also passes: superlevel sets lie in (0,1) for *z* ∈ [2*h*, 1], and ∫<sub>0</sub><sup>1/*h*</sup>(2*h* − 2*ch*²)*dc* = 1. Truncation does not affect sums ≤ 1, and the Abel patch covers (0, 2*h*]. With *h* = *n*<sup>−2/3</sup> and *n* > 8 the error is O(*n*<sup>−1/3</sup>). See Finding 7 on the word "certified".

**Discrete–continuous equivalence.** This passes. ⌊√*N* μ(*I*)⌋ ≪ *N*/*J* ~ *N*<sup>3/4</sup>, and the mesh argument yields a single o(*N*) error.

**Cross-scale results (4)–(5).** These pass. The lower envelope uses the global lim inf at continuity points. The monotone quantile coupling with the measure ξ (cumulative min(*M*, Λ√*t*), of equal mass *M*) gives ν([0,1]) ≤ (ξ⊗ξ)(*x* + *y* ≤ 1). The case *b* < 1 is strict. In the sharpness construction, *s*<sub>*j*</sub> = ⌈(*j*/*c*)²⌉ are distinct once 2*j* + 1 ≥ *c*², and the lattice-point error is O(√*N*).

**Monic equality case and residue equidistribution.** These pass.

- *T*<sub>*k*</sub> is even and positive at good cuts, so it is at least 2.
- Σ(*T*<sub>*k*</sub> − 2) = o(*N*) forces *T*<sub>*k*</sub> = 2 off an o(*N*) set, so *r*<sub>*k*</sub> = 2 there. Σ\|*r*<sub>*k*</sub> − 2\| = o(*N*) follows from the signed sum together with (*r*<sub>*k*</sub> − 2)<sub>−</sub> ≤ 2.
- Abel summation gives Σ\|*r*<sub>*k*</sub> − 2\|*e*<sup>−λ*k*/*N*</sup> = o(*N*). For ζ ≠ 1, 2*z*/(1 − *z*) stays bounded, so *F*(*z*) = o(√*N*). Finite Fourier inversion and Laplace uniqueness against the Abel limit then give *S*<sub>*r*</sub>(*N*)/√*N* → √(8/π)/*m*.

**Complement identity (6).** I re-derived it by hand: the bracket is *A*(*j* − 3) − 2*AS*(*j* − 1) + 2*Aa*<sub>*j*</sub> − *B*. Using Σ<sub>*j*>*k*</sub>(*j* − 3)2<sup>*k*−*j*</sup> = *k* − 1 and the *S*(*j* − 1) tail identity, the digit tails cancel. The base case *T*′<sub>0</sub> − *T*<sub>0</sub> = −*A* − *B* agrees. In the verifier, the geometric closure term for *j* > 16, with coefficient *A*(17 − 2*s*) + *B*′, is correct.

**Split-bit model.** This passes. Every 0 ≤ *n* < 4096 has exactly one decomposition *p* + 2*q*. There are 982 same-side columns, within the bound 2·3<sup>6</sup> = 1458.

**S0.2 and the Phase 50 reconstruction.** These pass.

- In the gap witness, *A*2<sup>*b*−*a*−*i*</sup> > 2max(−*B*, 0) because *b* − *a* − *i* ≥ *m*.
- The congruence *T*<sub>*k*</sub> ≡ 2*T*<sub>*k*−1</sub> (mod 2*A*) and the division by 2<sup>*r*+1</sup> give doubling modulo *q*. The constant *A*κ(*q*) = 2<sup>*r*+1</sup>·(minimum mean) agrees with A2's modulus-2*A* formula.
- The *h* = ⌈log<sub>2</sub>(*A*(*N* + 2) + *B*<sub>+</sub>)⌉ tail bound and the derivation of sparsity from bounded *V*(*N*)/*N* are correct.
- Dubickas's tail recurrence *Q*<sub>*R*+1</sub> = 2*Q*<sub>*R*</sub> − 2<sup>2*p*+1</sup>*r*(*R*) and *Q*<sub>0</sub> = *d* check algebraically.

## 3. W1-A2 step audit (all pass unless a finding is cited)

**Carries and ordinary columns.** *U*<sub>0</sub> = −*A*<sub>0</sub> and *U*<sub>*k*</sub> = *bU*<sub>*k*−1</sub> − *c*<sub>*k*</sub>. At an ordinary column the top-power coefficient is *A*·*D*!·Σ<sub>sets</sub>Π*w*, so *L* = *A*·*D*! divides *c*<sub>*k*</sub>. In case 2, *c*<sub>*j*</sub> ≡ 0 (mod *q*) for *j* ≥ 1, so *U*<sub>*k*</sub> ≡ −*b*<sup>*k*</sup>*A*<sub>0</sub> (mod *q*) at every cut, and *q* \| *A* \| *L*.

**Localization.**

- A deficit forces *V*<sub>*D*</sub>(*I*) ≤ κ*N*.
- The *h*-tuple extension by entries of *E* ∩ [1, η*N*/*D*] adds less than η*N*, stays inside *I*, and is injective. The number of extensions *S*(η*N*/*D*)<sup>*D*−*h*</sup> tends to ∞.
- In the repeated-slot replacement inside fixed-width cells, inversion copies slot *s* back into slot *t*, so the map is injective. The cells have fixed positive relative width, so Ridout spacing makes their occupancy tend to ∞.
- This argument removes A1's global sparsity hypothesis, legitimately (Finding 12).

**Case-1 positivity.**

- Consecutive cut points *a* < *R* inside *I*<sub>2</sub> leave no lower-power column in (*a*, *R*). Hence for *k* ≥ *a* the negative lower terms are at most *b*<sup>*k*−*R*</sup>*B*<sub>*R*</sub>.
- The witness column *a* + *p* + *i* ≤ *R* − *g*<sub>*R*</sub> contributes at least *A b*<sup>*k*−*R*+*g*<sub>*R*</sub></sup> > *b*<sup>*k*−*R*</sup>*B*<sub>*R*</sub>. Padding with copies of min *E* is harmless, because positivity does not need ordinariness.
- Σ*B*<sub>*R*</sub> = o(*N*), from the *b*/(*b* − 1) geometric weight inside *I*<sub>1</sub> and the *b*<sup>−η*N*</sup> buffer above it. The per-gap loss is θ(*R* − *a*) + O<sub>θ</sub>(1 + *p* + *g*<sub>*R*</sub>). Both are correct.

**Cut sum and upper bound.**

- Runs between excluded cuts follow ×*b* mod *L*, since only the current column must be ordinary. The loss is at most 2*L* per run, with o(*N*) runs.
- Each column receives weight at most 1/(*b* − 1). The top terms are at most *AM*<sup>*D*</sup>·*V*<sub>*D*</sub>(*I*<sub>1</sub>), and no column lies below *I*<sub>1</sub>.
- In the contradiction the deficit term carries the factor *AM*<sup>*D*</sup>ε, which beats 4η*m*(*b* − 1) for small η. Correct.

**Fourier liminf (2).**

- \|*U*′(2π)\| = κ/(2π), \|*R*′\| ≤ *D*δ/2 and \|*F*′\| ≤ *K*/2 give κ/(π*D*) ≤ *K*δ<sup>1−1/*D*</sup> + δ.
- *D* = 2 reproduces *H*.
- *D* = 3: (49<sup>1/3</sup> + 1)/48 < 5/48 < 7/66 < 1/(3π), with π < 22/7, so *K*³ > 3·49/48 = 49/16.

**Limsup.** The volume of {*x* ≥ 0 : Σ*x*<sub>*h*</sub><sup>*D*</sup> ≤ *R*} is *R*Γ(1 + 1/*D*)<sup>*D*</sup>. The boxes below the lattice points are inside the region. Exceptional tuples number O(*S*<sup>*D*−1</sup>) = o(*N*).

**Cubic and quartic.**

- Modulo 6, doubling has cycles (0) with weight 6 and (2,4) with mean 3, so κ = 3.
- Modulo 24, the cycles are (0) and (8,16): CRT with residue 0 mod 8 and {1,2} mod 3. So κ = 12.
- *x* = ∛2 − 1 satisfies *x*³ + 3*x*² + 3*x* − 1 = 0, and 1 − *x* satisfies *Y*³ − 6*Y*² + 12*Y* − 6 = 0.
- The plastic number *x* = ρ − 1 and BC-07 = √2 + √3 (*x*⁴ − 10*x*² + 1, shifted by 3) are monic. The complement is monic after normalizing the sign (−1)<sup>*D*</sup>.
- Case 1 tolerates negative lower coefficients. There is no multiplicity or off-by-one error: ordered *D*-tuples with repeats are counted in *V*<sub>*D*</sub>, and repeats are only excluded from the ordinary set.

**Base *b*.**

- The endpoint *L* = 2 cycles give κ = gcd(2,*b*)/(*b* − 1).
- Interior digits: Σ*e b*<sup>−*i*</sup> = *p*/*q*, and *q*<sup>*D*</sup>*P*(*Y* + *p*/*q*) has *q* dividing every nonconstant coefficient and constant ≡ *p*<sup>*D*</sup> (mod *q*). Also *q* \| *b* − 1, so gcd(*q*,*b*) = 1.
- Ternary, modulo 8: (1,3) and (5,7) each have centered mean 2, so κ = 1. Base 4, modulo 18: the cycles (2,8,14) and (4,16,10) have mean 14/3, so κ = 3·(14/3)/(9·4) = 7/18.
- Binary grouping gives κ = 1 in base 4.

**Ternary-1 conditional.** Columns touched by a digit 1 number at most 2*C*<sub>1</sub>*S* = o(*N*). The remaining ordinary columns are 2·2·2 = 8-divisible. The positive cycles of ×3 modulo 8 have minimum mean 2, so κ = 2·2/4 = 1. The restriction to scales realizing a finite lim inf of *C*<sub>2</sub>/√*N* is correctly used to get *S* = O(√*N*).

**Transitions and equal pairs.**

- The endpoint identities pass, and the run-end expansion *x* = *a*<sub>1</sub> + Σ(*a*<sub>*i*+1</sub> − *a*<sub>*i*</sub>)2<sup>−*i*</sup> holds.
- For 1/√5, *P* = 5*Y*² − 1 satisfies case 2 with *q* = 5. Modulo 10, the cycle (2,4,8,6) has centered mean 3, so κ = 3/5.
- In the equal-pair stream, *y* = 3*x* − *a*<sub>1</sub> − 1 satisfies 5(*y* + *c*)² − 9 = 0, whose constant is ≡ 1 (mod 5).
- The 3*x* carry argument for *C*<sub>00</sub> + *C*<sub>11</sub> passes: the tail is in [0,2), and a pair of coefficients equal to 1 propagates equal bits.
- The Gauss-lemma argument that no multiple of a monic polynomial admits case 2 passes.

**Ordinary zero carries.** These are reproduced independently, as listed in §1. In this reproduction √2 also has other zero carries at non-ordinary cuts, for example *U*<sub>1</sub>, *U*<sub>3</sub> and *U*<sub>4</sub>, so 17 is simply a valid ordinary example.

**Isolated-zero construction.** This passes. There are finitely many duplications, since (*n* − *n*′)(*n* + *n*′) = *h*′ − *h* is bounded. The pair count is π*J*²*N*/8.

## 4. Findings

### Critical

None.

### Major

None.

### Minor

1. **A1, lines 66 and 179: encoding damage in mathematical text.** "the end of ?7" should read "§7". In "pushing the weighted finite measures forward under t ? e?? and using polynomial approximation", the map *t* ↦ *e*<sup>−*t*</sup> was lost. Line 179 is the Laplace-uniqueness step of the Sonine proof, so a reader cannot reconstruct the map from the page. Restore *t* ↦ *e*<sup>−*t*</sup>.

2. **A2, Finite certificate paragraph, against verifier lines 121–138: the "guarded rational polynomial evaluation" does not compare carries independently.** In `certificate`, `tails[k]` is −Σ<sub>*j*≤*k*</sub>*c*<sub>*j*</sub>*b*<sup>*k*−*j*</sup> by construction, and `prefix` is the same sum. Hence `numerator - tails[k]*scale**d` equals *b*<sup>*k*</sup>·`full` identically. The test therefore reduces to \|*P*(*y*<sub>*L*</sub>)\| ≤ deriv·bound/((*b* − 1)*b*<sup>*L*</sup>), a root-closeness check repeated *n* + 1 times.

   The carries are still correct. The columns are independently cross-checked by tuple enumeration, the digits by root bracketing, and I reproduced the zero carries with separate code. But "compares carries with guarded rational polynomial evaluations" overstates the independence. Reword it as "checks that each finite prefix is within the guard of a root". Alternatively, compare `tails[k]` with an independently rounded *b*<sup>*k*</sup>·(tail of *P*(*y*<sub>*L*</sub>)).

3. **A1 lead (lines 3–12): evidence label.** The headline digit theorem is labelled **Paper proof**, but it depends on Ridout (**External input**) and on the rational certificate (**Finite certificate**). Line 249 says this correctly. Add a parenthetical to the lead label, for example "Paper proof using External input (Ridout) and the Finite certificate below", in line with the strict-label rule in `AGENTS.md`.

4. **A1: no explicit benchmark statement.** A2 says "No benchmark status change follows". A1 says only that frequencies and normality remain open. Add the same sentence for BC-01 through BC-04, and for any affected BF entries, so the registry editor cannot misread the strict lim inf improvement.

5. **A1, Sonine citation (line 179).** The link label reads "Generalized Sonine correspondence, Definition 5.3 and Proposition 5.4". DOI 10.1007/s00020-026-02879-1 resolves to Dermitzakis, *Hardy-Space Multipliers for Integral Operators with Sonine Kernels*, *Integral Equations Operator Theory* **98** (2026). I could not check the cited definition or proposition numbers. The proof is self-contained ("needs only a positive measure kernel"), so nothing depends on the citation. Still, give author, title and journal in the label, and either confirm the theorem numbers or drop them.

6. **A1, lines 68 and 238: Hexagon identifiers collide with arXiv identifiers.** Both `hexagonmath.org/pdf/2611.00761v1` (Kruer–Kohlmeyer) and `2611.00395v1` (Tomar, the "2026 supremum update") use arXiv-format numbers. On arXiv, 2611.00761 is a materials-science paper and 2611.00395 is a dose-allocation paper. The PDFs carry the stamp `hexagon:2611.00761v1`. Cite them as "Hexagon preprint hexagon:2611.00761v1", with authors and titles, so nobody resolves them on arXiv. The Kruer–Kohlmeyer statement in A1 is accurate. The second link is Tomar's lower bound *C*<sub>1</sub> ≥ 1.337 for the first autocorrelation constant, which matches A1's description of a neighbouring constant.

7. **A1, line 198: "certified two-sided approximation scheme".** The upper side (rounding upward a feasible rational point of (3)) is certifiable. The lower side *m*<sub>*n*</sub> ≤ √β needs the **global** minimum of a nonconvex quadratically constrained program. Quantifier elimination gives this in principle, but the note computes no *m*<sub>*n*</sub>. Say "convergent, certifiable in principle" and add that no value of *m*<sub>*n*</sub> is computed in this lane.

8. **Cross-lane consistency, the constant *H*.** A2's quadratic consequences still use *H*: base-*b* departures, transitions and equal pairs of 1/√5, the ternary-1 conditional, and the monic transition alternatives. A1's bound β > 1103/1000 applies to every one of them. The weak-limit argument needs only (1) with constant κ and *D* = 2, and A1's dual uses only that the limit measure is positive and its convolution square dominates. So each lim inf constant √(κ*H*) in A2 can become √(1103κ/1000). For example, the 1/√5 transitions become √(3309/5000) ≈ 0.8135 instead of 0.7820. Either A2 or the Wave III synthesis should state this explicitly. Neither note does. A *D*-fold analogue of A1's dual is a natural target for improving the cubic and quartic lim inf constants.

9. **A2: the Kaneko (2012) comparison constants are unverified in this review.** The host was unreachable, and the note gives only "pp. 145–149". The claims "1/√2 for changes" and "1/(6√2) for the equal-pair sum" support the sentence "strictly exceeds the former example constant". Quote the theorem or equation number, and the displayed constant, from the paper. A1's comparison quotes the per-digit and transition constants of the 2010 theorem for 9*X*² − 2. Applying A2's formula (*p*/(*A*<sub>*D*</sub> ord<sub>*p*</sub>2))<sup>1/*D*</sup> from Kaneko 2010 to 5*X*² − 1 gives 1/2, not 1/√2. That is consistent only if the 2012 example improves on the 2010 theorem. State which result produces 1/√2.

10. **A1/A2: the Dubickas effective constants are only partly verified.** The DOI metadata and abstract confirm the journal, volume, pages, *U* and *V* with multiplicities, ω² ≥ 4σ/π, square-free *d* > 1, and the limsup √(8/π). The effective "√(2*N*) − 2", the equation numbers (4) and (24)–(30), and *V*(*A*,*N*+1) > 2(*N* − √(3*N*)) − 1/2 could not be re-checked, because doiserbia refused connections. I recommend a human spot-check of Theorem 3 before registry entry. Both notes agree with each other on these values.

### Nit

11. **A1, line 32:** "r<sub>*j*</sub> ≤ *j*" can be sharpened to *r*<sub>*j*</sub> ≤ *j* − 1. It is harmless.
12. **A1, line 54:** "The same argument need not give (1) at dense scales." A2's localization proves (1) at **all** scales, without sparsity, for any degree. Cross-reference A2, or note that the restriction is an artefact of this proof. A1's conclusions are unaffected.
13. **A2, "Radix and degree specializations":** κ = 12 is stated for BC-07, but the resulting numbers are not. Add them: lim inf *S*(*N*)/*N*<sup>1/4</sup> ≥ (12(1 + *t*<sub>4</sub>))<sup>1/4</sup> > (306/25)<sup>1/4</sup> ≈ 1.8704, and lim sup ≥ 12<sup>1/4</sup>/Γ(5/4) ≈ 2.0534. The rational step is *t*<sub>4</sub> > 1/50, because (51<sup>1/4</sup> + 1)/50 < 3.7/50 < 7/88 < 1/(4π). I checked it exactly, with 51 < 2.7⁴.
14. **A2, case-1 positivity:** "*g*<sub>*R*</sub> = O(1 + *B*<sub>*R*</sub>)" is true but loose. In fact *g*<sub>*R*</sub> = O(1 + log(1 + *B*<sub>*R*</sub>)). Nothing changes.
15. **A1/A2 Vandehey numbering:** A1 cites the *Integers* version as "Theorems 1 and 2". A2 cites arXiv v1 as "Theorems 1.1–1.2". Harmonize, or note that the numbering differs between versions.
16. **A1, line 222:** `\operatorname{area}` and, at line 66, `\operatorname{ord}`. The README rules in `AGENTS.md` forbid `\operatorname`. These are notes, not the README, so this matters only if the text is promoted.
17. **A1, degree-11 certificate:** the slack is tight. *W*(0) = 53 against a scale of about 10⁵, and max \|*G*\| = 390274.55 against a cap of 390330. A Lean port should keep exact rational arithmetic and avoid any rounding of the coefficients.

## 5. Adversarial attempts that failed

These are recorded so that the next reviewer need not repeat them.

- **Breaking *W* ≥ 0 or *R* ≤ *L* between nodes.** Dense 400 001-point grids and random atomic measures found no violation. The minima are 53.6 and 143.5, against allowances of 24.0 and 12.0.
- **Sign or phase error in the centred modes.** The closed-form integral matches quadrature to 10<sup>−5</sup>. The code's halving of the frequency and quartering of the phase is consistent with the table.
- **An even-frequency weight on a nonzero-transform frequency.** None. Every *p*<sub>*f*</sub> sits at *f* ∈ {2, …, 12}.
- **Dual inconsistent with the Abel measure.** *L*·(4/π − 1) = 273294 ≥ 103473, as the dual requires.
- **Sonine: positivity of *K* ∗ τ outside [0,1] needed?** No. Only *t* ∈ [0,1] is used, and the identity of measures holds on [0,∞).
- **Sonine: ψ<sub>*d*</sub>(1) could degenerate when *a* = 0.** No. Π({1}) ≥ 1/√π.
- **Off-by-one in (3) at the closed final bin.** None.
- **A2: a repeat-index column miscounted as ordinary in the verifier** (`len(set(indices)) < h`). None. The sparse divisibility fixtures pass for *D* = 2, 3, 4.
- **A2 cubic: a hidden cycle modulo 6 or 24 with smaller mean.** None. Independent enumeration gives 3 and 12.
- **A2 interior digits: the *q*<sup>*D*</sup>*P*(*Y* + *p*/*q*) constant not a unit.** It is ≡ *p*<sup>*D*</sup> (mod *q*), and gcd(*p*,*q*) = 1.
- **A2: the zero carries at 17 and 5 might sit on non-ordinary columns.** Both are odd and outside the support. Independently reproduced.

**Overall.** Both lanes are mathematically sound as written. They are ready for Wave III synthesis after the minor fixes above, chiefly Findings 1–4 and 8–10. This is a cross-provider AI review, not independent human peer review.
