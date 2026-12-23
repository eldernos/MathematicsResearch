# Phase 85 A · Independent review of the deterministic block selection

*Reviewer: Anthropic Claude Opus 5.5, an independent challenge to an OpenAI Astra build. **Cross-model review is not independent human peer review.** Finite computations establish only finite facts.*

| Item | Value |
| --- | --- |
| Reviewed commit | `88ea2dba451de0e032d1fc8272bbb58ce3eeadde` (tree `078e0d385c1c2071e55e21058e6b465341afa6ed`), clean before this review was written |
| Builder base | `dcde1c9b03b48c7392775475128fd01a527c7ad1` |
| Reviewed files | [README.md](../../notes/phase85/Efficient/README.md) · [checker.py](../../notes/phase85/Efficient/checker.py) · [inputs.json](../../notes/phase85/Efficient/inputs.json) · [expected_output.txt](../../notes/phase85/Efficient/expected_output.txt) |
| Instructions | [AGENTS.md](../../AGENTS.md) · [dispatch A and review prompt](../../docs/phase85-dispatch.md#a--blockwise-conditional-potentials) · [A packet](../../docs/phase85-potentials.md) |
| Compared with | [LS-39](../../notes/phase84/Computable/README.md) · [Phase 84 A review](../phase84/A-review.md) · [normal_of_fourier](../../NormalityChecker/Correlations.lean#L113) |
| Write scope | This file only |

## 0. Verdict

**Method: ACCEPT WITH MINOR REVISIONS (Paper proof).** I reconstructed each implication in §§1–3 and §§5–7, including the adaptive quantifiers, the analytic constants, descent and rational images. I found no failed implication. The local forecast, the eight-block disclosure bound, the per-test count of 8*K* changed starts, the quadratic identity and the stage-216 budget all hold as written. Restoration of the true means, the Fourier modulus, the word discrepancy, least-degree descent and the rational images apply to the one computed partition. Columns may be chosen afterwards and adaptively, and no probability-one event is involved. The required corrections are one mislabelled finite value in §8 and some strengthening of the checker. Neither affects a theorem.

**Bit complexity: no counting defect found, verdict deferred.** My recount of §4 agrees with the table. I counted the visits as *N*<sup>2+*o*(1)</sup> and the observations at each visit as (*w*!)<sup>8</sup>+1. Each observation takes *O*(*N P<sub>r</sub>*) operations on *O*(*N*²*P<sub>r</sub>*)-bit integers. This gives the loose bounds *N*<sup>7+*o*(1)</sup> for each shell and *m*<sup>7+*o*(1)</sup> from a cold start. As the dispatch requires, the final bit-cost claim stays **pending** until the separate complexity review returns. The note already labels it this way.

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Schedule, widths, births at [3(*i*+1)]³, counts Θ(*X*/(log *X*)<sup>1/3</sup>) with a common upper bound (§1) | ACCEPT | Paper proof |
| 2 | Cuts, retained interval, *O<sub>r</sub>* omissions in any prefix, fresh full block *J<sub>n</sub>* (§1) | ACCEPT | Paper proof |
| 3 | Test family and its log size *O*(*r*<sup>2/3</sup> log *r*) (§1) | ACCEPT | Paper proof |
| 4 | Surrogate phase: error at most 13/*D*, \|*Z<sub>n</sub>*\| ≤ 2, Hermite seam, negative turns (§2) | ACCEPT | Paper proof, finite checks |
| 5 | Forecast table, exposure rules, *t<sub>n</sub>*−*s<sub>n</sub>* ≤ 8, local averages over at most (*w*!)<sup>8</sup> completions (§2) | ACCEPT | Paper proof, exhaustive miniatures |
| 6 | At most 8*K* changed starts per test, \|Δ*M*\| ≤ 32*K*, quadratic identity, greedy bound Φ<sub>*q*</sub> ≤ 5120*T*′*NK* (§3) | ACCEPT | Paper proof, exhaustive miniatures |
| 7 | Every prefix *e<sub>r</sub>* < 2/*r* for *r* ≥ 216; vacuous for 32 ≤ *r* < 216 (§3) | ACCEPT | Paper proof, exact integer check at 216 |
| 8 | Polynomial bit cost in the numerical index, and the width tradeoff (§4) | **Deferred** (no defect found) | Paper proof pending complexity review |
| 9 | Restoration of the true means, finite population, real-frequency mesh *C<sub>M</sub>K*<sup>−1/8</sup> (§5) | ACCEPT | Paper proof |
| 10 | Every prefix *E<sub>r</sub>*, Fourier and word moduli, adaptive columns, backgrounds (§6) | ACCEPT | Paper proof, Weyl step kernel-verified |
| 11 | Descent, rational images, controls, prefix paths (§7); mixed series stays Conditional | ACCEPT | Paper proof |
| 12 | Finite certificate (§8) | **MINOR REVISION** | Finite certificate, replayed on Hail |

## 1. Hail replay

I ran the commands below on Hail (Linux 7.0.0-43, Python 3.14.4) over SSH, from `git archive 88ea2dba notes/phase85/Efficient`, in a private `mktemp -d /tmp/p85_Arev.XXXXXX` directory. An exit trap removed the directory, and afterwards no `/tmp/p85_A*` directory remained.

~~~sh
python3 -I -B checker.py >plain & a=$!
python3 -I -B -O checker.py >opt & b=$!
wait $a; wait $b          # exit 0 0
cmp plain opt && cmp plain expected_output.txt
sha256sum plain opt
~~~

| Item | Result |
|---|---|
| Inputs (SHA-256) | `checker.py` `4905eae1…3b681` · `inputs.json` `67cb23e6…a22e4` · `expected_output.txt` `2adabc10…e890f` |
| Ordinary and `-O` modes | Both exit 0. The outputs are byte-identical to each other and to the expected output: 685 bytes, SHA-256 `2adabc107887a94813c20623a19c0f18194f635233e6d65217c12783198e890f`, matching §8 |
| Time | 7.2 s and 7.5 s |
| `-O` sensitivity | None, because the checker uses `check()` rather than `assert` |

## 2. Reconstruction by section

### 2.1 Schedule and counts (§1)

* Here *K* = max(3,⌊∛*r*⌋) and *w* = ⌊*K*/3⌋. So *w* = 1 exactly for *r* < 216. For every 3 ≤ *K* < 10⁵ I confirmed *K*/5 ≤ *w* ≤ *K*/3, 2*w*−1 ≤ *K* and ⌈3*K*/(2*w*)⌉ ≤ 8 (the maximum is 8). For *K* ≥ 5, ⌊*K*/3⌋ ≥ *K*/3 − 2/3 ≥ *K*/5. The bound ∛*r* ≤ *r*/4 holds for *r* ≥ 8, and *K* = 3 ≤ *r*/4 holds from 12.
* Label *i* is born when ⌊*K*/3⌋ ≥ *i*+1, that is, at *r* ≥ [3(*i*+1)]³. Remainder labels are below *s* < *w*, so no label appears early.
* Each shell contributes at most *q<sub>j</sub>*+1 ≤ 3<sup>*j*</sup>/*w<sub>j</sub>*+1 to each class. Splitting at *z* = ⌊*r*/2⌋ gives (3/2)√*X*₀ + 3*X*₀/(2*w*<sub>*z*+1</sub>). The lower bound ⌊3<sup>*r*−1</sup>/*w*<sub>*r*−1</sub>⌋ with 3<sup>*r*−1</sup> > *X*₀/9 is correct. Both are of order *X*/(log *X*)<sup>1/3</sup>.
* Cuts: *l<sub>n</sub>* is even, so it is never a slot. The first slot index (*l<sub>n</sub>*+1−*N*)/2 is an integer. Rounding up skips at most *w*−1 slots, and 2*w*−1 ≤ *K* leaves the block inside (*l<sub>n</sub>*,*B<sub>n</sub>*]. Since *B<sub>n</sub>* < *u<sub>n</sub>* < *E*, *J<sub>n</sub>* is a complete block. Its start exceeds *l<sub>n</sub>*, so it is **fresh**, with index above *s<sub>n</sub>*. The omission count *O<sub>r</sub>* = 2(*r*+3*K*+2*w*+2)+2 follows from interval lengths *r*+2*K*+2 and 2*s*+*K* at spacing α > 1/2.
* *T<sub>r</sub>* counts the bases 2..*r*, the 2*r* frequencies, *m<sub>r</sub>* centers, *r* templates and (2*K*+1)<sup>*dw*</sup> restrictions. The restrictions cover only labels below *w*, and only those labels occur through shell *r* because *w* is nondecreasing. So every column the shell can read is covered.

### 2.2 Surrogate and exposure (§2)

* The derivative-triple calculus is correct. The sum of absolute second partials of a degree-*k* monomial is Σ<sub>*i*,*j*</sub>*e<sub>i</sub>e<sub>j</sub>* − Σ*e<sub>i</sub>* = *k*(*k*−1). Composition with *g<sub>a</sub>* and the product rule are also correct. The bounds 7/*a*, 17/*a*², 38/*a*³ follow termwise. The jets (±1,−1,±2) at *v* = ±1 match those of 1/*t* at *t* = ±*a*.
* The ℓ tail after *t* is at most 3<sup>−*t*</sup>/(*t*+1), so the turn moves by at most 1/(*D*(*t*+1)). The mean value theorem along the segment is valid across the seam because *f* is *C*². The error budget is 2π/*D* < 8/*D*, plus *D*⁻¹ each for π, the radian floor and the Taylor remainder, plus √2/*D* ≤ 2/*D* for the component floors. That totals 13/*D*. The surrogate is deterministic in the labels, so the centered error is at most 26/*D*.
* Forecasts: on the auxiliary product, *E*[*Y<sub>n</sub>* \| ℱ<sub>*j*</sub>] is 0 for *j* ≤ *s<sub>n</sub>*, *E*[*Z<sub>n</sub>* \| ℱ<sub>*j*</sub>] − *A<sub>n</sub>* for *s<sub>n</sub>* < *j* < *t<sub>n</sub>*, and *Z<sub>n</sub>* − *A<sub>n</sub>* for *j* ≥ *t<sub>n</sub>*. These are exact because *Z<sub>n</sub>* depends only on blocks 1..*t<sub>n</sub>* and the frozen past. Blocks after *t<sub>n</sub>* integrate out with equal multiplicity. The lower field always has *s<sub>n</sub>* ≥ 1, since *l<sub>n</sub>* ≥ *N* = *m*₁, so Φ₀ = 0. At most ⌈3*K*/(2*w*)⌉ ≤ 8 fresh blocks start in (*l<sub>n</sub>*,*u<sub>n</sub>*]. Every completion count therefore divides (*w*!)<sup>8</sup>.

### 2.3 Potential and prefixes (§3)

* A change at step *j* requires *s<sub>n</sub>* < *j* ≤ *t<sub>n</sub>*, which is equivalent to *l<sub>n</sub>* < *m<sub>j</sub>* ≤ *u<sub>n</sub>* because the starts increase. That is equivalent to *m<sub>j</sub>*−*K*+*r* ≤ α*n* < *m<sub>j</sub>*+2*K*+*r*+2. This is a half-open interval of length 3*K*+2 at spacing α ≥ log₃2. It holds at most 6*K*+5 ≤ 8*K* starts for each test, whatever the prefix or clipping. Each change has modulus at most 4, so \|Δ*M*\| ≤ 32*K*.
* Expanding the squared complex norm, the cross term vanishes because *E*[Δ*M* \| ℱ<sub>*j*−1</sub>] = 0. The minimizing child is at most the child average. Then Φ<sub>*q*</sub> ≤ *q*·1024*T*′*K*² ≤ 5120*T*′*NK*, using *q* ≤ *N*/*w* ≤ 5*N*/*K*. This needs no independence between tests. The square potential pays for each test separately. The leaf forecast equals *S<sub>t</sub>* because no retained observation reads the remainder.
* Stage-216 budget: *T*′ ≤ (32*r*+1)·2*r*³*m<sub>r</sub>K*(2*K*+1)<sup>*Kw*</sup>. With *K*² ≤ *r* and (32*r*+1)(*r*+1) ≤ 66*r*², the product 5120*T*′*Kr*² is at most 5120·132*r*⁹(2*K*+1)<sup>*Kw*</sup>. Also *Kw* log(2*K*+1) ≤ *K*³/6 ≤ *r*/6. I checked log(2*K*+1) ≤ *K*/2 for 6 ≤ *K* < 10⁵ and 14+9 log *r* < *r*/2 for 216 ≤ *r* < 10⁶. In addition, I verified the **exact** integer inequality 5120(32*r*+1)*T<sub>r</sub>Kr*² < 3<sup>*r*</sup> with *m<sub>r</sub>* = *r*+1 for every 216 ≤ *r* ≤ 400, with no failures. At *r* = 216, 300, 1000 and 5000, *r*·*e<sub>r</sub>* ≈ 0.65 < 2. The interpolation term 5/(8*r*) dominates.
* For 32 ≤ *r* < 216 the bound is vacuous but true, because *w* = 1. The note says that no nonconstant restriction is nontrivial before 216. That is accurate.

### 2.4 Restoration (§5) and every prefix (§6)

* All tail estimates come from 3<sup>*x*−*l<sub>n</sub>*</sup> = *N*3<sup>θ</sup>9<sup>*K*</sup>, 3<sup>*x*−*u<sub>n</sub>*</sup> = *N*3<sup>θ−*K*</sup> and denominators above *N*. They give ‖*L*−*R*‖+‖*D<sub>n</sub>*‖ and ‖*X*−*R*‖ ≤ 3*B*3<sup>−*N*</sup>/*N*. The linearization error is at most *T*‖*D*‖(‖*D*‖+‖*L*−*R*‖)*b<sup>n</sup>* ≤ 27*TB*²3<sup>−*N*</sup>9<sup>*K*</sup>/*N*. Because the intercept *f*(*L*) is exact and ℱ<sub>*s<sub>n</sub>*</sub>-measurable, no shell-start tail is amplified. The slope gap loss is at most *T*·‖*X*−*R*‖·2*B*.
* Factorization: *g*·*D<sub>n</sub>* is linear in the fresh blocks, and *J<sub>n</sub>* is fresh. The witness/mode conditioning is valid. The witness column differs from *c*, so the witness is not a mode copy. I verified the second-moment identity independently: *E*\|avg<sub>*S*</sub>\|² = \|*M*\|² + (*w*−*k*)(1−\|*M*\|²)/(*k*(*w*−1)). Hence the loss is at most √((2*H*+1)<sup>*d*</sup>/*w*).
* Mesh: the turns are 6ξ9<sup>*i*</sup>*t′<sub>n</sub>*. The 1/*m* → 1/*x* error stays far below 1080*D*<sub>\*</sub>*K*<sup>−1/8</sup>, using 9<sup>*K*</sup> ≤ √*N* and *r*² ≤ √*N*. Orthogonality gives ∫\|*P<sub>I</sub>*(ξ*t*)\|² ≤ *CK* on intervals in [1/3,9]. The Dirichlet residue classes give the slope *A*′ and Δ(1+\|*A*′\|) ≤ (*b*+4)/√*N*. Both cases, \|*A*′\| ≥ 2 and \|*A*′\| < 2, the Riemann-sum error (*b*+4)(3000*D*<sub>\*</sub>+10)*K*, the bound *NUK*<sup>3/2</sup>, grid rounding at 100*K*<sup>−1/8</sup> and Cauchy–Schwarz at 15√(5*U*)*K*<sup>−1/8</sup> all reproduce. The frequency ξ depends on the shell but is fixed inside each sum, as required.
* §6: the terms of *E<sub>r</sub>* match the omissions, the centered sum, the mean bound and the transfer costs (2π < 8, at most 5*N* starts). The majorants decrease weakly. The onset requires *r*₀ ≥ [3(1+max(*u*,*v*))]³ ≥ 216, so replacing *e<sub>r</sub>* by 2/*r* is legitimate. The shell sums total at most 3α*M*/2, and *M* ≥ ⌈4·3<sup>*r*₀</sup>/γ⌉ gives modulus at most γ. In the Fejér step, 2τ + 1/(2τ√*L*) + 2*L*γ ≤ (1/4+1/8+1/4)ε. The second moment is at most 1/(4*L*). The final Weyl step is the kernel-verified `normal_of_fourier` at [Correlations.lean#L113](../../NormalityChecker/Correlations.lean#L113). I checked that the link names that theorem at this SHA.

### 2.5 Adaptive quantifiers

The algorithm never reads a column or a chosen test. For every stage *r* and every test in the stage-*r* family, the potential bound is a **deterministic** statement about the selected leaf, simultaneously for all those tests. Take columns chosen after the partition and depending on it, even noncomputably. Their restriction to the labels below *w* is one member of the family once *K* ≥ max(*d*,*H*). The mean bound in §5 uses only the fixed gap η at the actual *X* and a mode fixed for the shell. The onset *r*₀ therefore depends on the pattern, and the note correctly says there is no uniform onset. The only late choices are columns, template and frequency. None of them alters any stage computation, so there is no hidden union over uncountably many events. A translate chosen afterwards can defeat the result: −*W*₀ does so. The note records this.

### 2.6 Descent and rational images (§7)

* *X*−*p* = Σ(*v<sub>i</sub>*−*v*₀)*W<sub>i</sub>* lies in *V*. Take a minimal-degree vanishing *R*. It has a partial that is nonzero at *t*. Its lift φ(*x*) = *R*(*B*₀(*x*−*p*)) has coefficients in *F*. On *A* it satisfies *B*₀*U* = *I*, so its derivative along *v*<sub>*i<sub>k</sub>*</sub>−*v*₀ at *X* is ∂<sub>*k*</sub>*R*(*t*) ≠ 0. Write φ = *P*(ℓ,*x*)/*Q*(ℓ) with *Q* ∈ ℤ[*z*] and *Q*(ℓ) ≠ 0. For *a* < \|*Q*(ℓ)\| the template equals φ everywhere at *z* = ℓ. Then §6 with *u* = *i<sub>k</sub>*, *v* = 0, *b* = 2 and *h* = 1 contradicts φ(*X*) = 0. The partition does not change.
* Rational images: the restriction *Q*\|<sub>*A*</sub> ≢ 0 is a nonzero polynomial in *s*, so *Q*(*X*) ≠ 0 by independence. The argument *a′b* = *ab′* with gcd 1 gives *a* \| *a′*, so *a′* = 0. Applying it in one variable after another shows that a nonconstant reduced fraction has a nonzero partial. The template agrees with *P*/*Q* near *X* once the cutoff is below \|*Q*(*X*)\|. The controls (a complementary sum, the product, the denominator *x*₁+*x*₂−ℓ, repeated coordinates, *x*−*W*₀) are correct. In the prefix-path control, label 0 is the empty string, so *v*₀ = (1,…,1). The differences *e<sub>j</sub>*−**1** and −**1** span ℝ<sup>*k*</sup>. The all-zero path selects the labels *i* with *i*+1 a power of two.
* The mixed-series paragraph is correctly labelled **Conditional**. It claims nothing jointly.

### 2.7 Width tradeoff (§4, separate algorithm)

The log of the family is *O*(*L<sub>r</sub>w* log(2*L<sub>r</sub>*+1)) = *o*(*r*) and log(*w*!) = *O*(*r*/*L<sub>r</sub>*). Since *K* = Θ(*r*/*L<sub>r</sub>*²) ≤ *r*/4 eventually, 9<sup>*K*</sup> ≤ √*N*. The eight-block and 8*K* bounds depend only on *w* ≥ *K*/5 and the cut geometry. So *e<sub>r</sub>* → 0, and §§5–6 hold eventually. The count of order *X*(log log *X*)²/log *X* follows from the same split. No stage-32 claim is transferred, which is correct.

## 3. Finite certificate probes

These are review-only probes, run on Hail in a private `mktemp` directory that was then removed. Their code is not committed.

**Actual stage (*r* = 216).**

| Completion of blocks 2–5 | Squared surrogate centered norm |
|---|---|
| `tail=(0,0,0,0)`, as printed by the checker | 8220992501565/8796093022208 ≈ 0.934618640 |
| All identity, `tail=(1,1,1,1)` | 8220994596845/8796093022208 ≈ 0.934618879 |
| Minimum over all 16 | ≈ 0.58647 |

I confirmed that *n* = *N*+228 is omitted (*l<sub>n</sub>* = *N*−1) and *N*+229 is retained (*l<sub>n</sub>* = *N*+1). The cuts are *N*+1 and *N*+19. Since *s<sub>n</sub>* = 1 and *t<sub>n</sub>* = 5, every first-step forecast vanishes and the first block is the identity.

**Mutation tests** on the miniatures:

| Mutation | Result |
|---|---|
| Omit the lower mean | Fails `local versus global` |
| Drop the last hidden block | Fails `hidden read` |
| Greedy by maximum | Fails `greedy` |
| Zero rule `j<s` instead of `j<=s` | Passes. The mutant is equivalent: at *j* = *s* the two local means coincide |
| Lower field from `m < lo-2` | Passes |
| Actual-stage read cut lowered by 4 | Passes |

## 4. Findings and minimum corrections

1. **§8 mislabel (finite certificate, correction required).** `phases[0]` in `actual()` is `tail=(0,0,0,0)`. That completion puts label 1 at the **first** slot of each of the four fresh blocks, so each is the transposition (1,0) in slot order. The README calls the printed value "the all-identity local completion", which is wrong. The identity completion gives 8220994596845/8796093022208. The conclusion "true centered norm > 1/10" holds for every one of the 16 completions. *Minimum fix:* call the printed completion "all-transposition". Alternatively, evaluate `phases[-1]`, or assert the bound for all 16 completions, then regenerate `expected_output.txt` and update the hash and byte count in §8.
2. **Checker independence (finite certificate, recommended).** The "independent exhaustive law" reuses the same `fields` (*s<sub>n</sub>*, *t<sub>n</sub>*) as the local forecasts. A consistent misdefinition of the lower field therefore goes undetected: the `m < lo-2` mutant passes. The martingale identities hold for any *s* ≤ *t*. The cut convention is what §5 needs, namely that *L* and the rest of the lower straddler are ℱ<sub>*s<sub>n</sub>*</sub>-measurable and that *J<sub>n</sub>* is fresh. At present the paper alone checks it. *Fix:* recompute *s<sub>n</sub>*, *t<sub>n</sub>* from the slot-level definition (the largest block whose first slot is ≤ the cut). Assert *t<sub>n</sub>*−*s<sub>n</sub>* ≤ ⌈3*K*/(2*w*)⌉ and the freshness of *J<sub>n</sub>* where *w* fits.
3. **Tautological control (nit).** `check(all(sub(z, z) == zero …), "point mass score")` cannot fail. The real negative control is the positive exhaustive maximum together with greedy indices (2,2,2) ≠ 0. *Fix:* compute the potential with each leaf centered at ℱ<sub>*q*</sub> (a point mass) and show that it is zero, or drop the line. The actual-stage check is also insensitive to the cut position (third surviving mutant). §8 already says it checks only one node and completion, which is honest, but it could additionally assert the exact cuts it uses.
4. **Notation (nit).** Several symbols are overloaded. *D* is the dyadic grid, *D<sub>n</sub>* the increment, *D<sub>i</sub>* a class and *D*<sub>\*</sub> a bound. *B* names the cuts *B<sub>n</sub>*, the quantity *Hd* and the matrix *B*₀. *L* is the retained count, *X*<sub>*l<sub>n</sub>*</sub> and the Fejér degree. *C* is the leaf count in §8 and a mesh constant. *T* is the Hessian bound and also appears in *T<sub>r</sub>*, *T*′. Renaming them would help a human referee. None of them causes an error in the reasoning.

No finding affects the theorem, the quantifier order, the stage-216 onset, the moduli, descent or the rational images.

## 5. Scope, labels and next test

* The labels are correct. The selection theorem and moduli are a **Paper proof**. The Weyl-to-words step is **Kernel-verified** (`normal_of_fourier`). The checker outputs are a **Finite certificate**. Mixed series are **Conditional**. The bit cost is a paper proof pending review. No benchmark status is affected. Nothing here bears on the digits of unpartitioned ln 2 (BC-09) or on the all-thin target, as the note states.
* *Strongest defensible version now:* the method theorem exactly as stated in the headline, with every conclusion holding on the one deterministic partition. The polynomial-time claim stays labelled pending.
* **Next test.** The separate complexity review should count four things independently: the starts rescanned for each grid length, the (*w*!)<sup>8</sup>+1 observations at each visit (including the fixed case *j* ≥ *t<sub>n</sub>*, which needs *A<sub>n</sub>*), the denominators of the *O*((*u*+1)²)-bit coordinate sums, and the ℓ truncation *t* = 3*N*+*O*(*P<sub>r</sub>*). It should then confirm that the cold-start sum is geometric. After correction 1, rerun both Python modes on Hail and record the new expected-output hash.
