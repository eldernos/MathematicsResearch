# Phase 27 Stage 0.2 — Independent Deep Mathematical Audit 2: `GF-51` (C4.1–C4.3: explicit *k*<sub>0</sub> = 25 and the exact carry-coupled base-2<sup>*L*</sup> floor)

**Audit date:** 28 November 2026
**Worktree:** `C:\Users\chaos\.t3\worktrees\MathematicsResearch\research-phase-20-gener-b08235755636abff`. The audit was read-only except for this report. No other repository file was modified and nothing was committed. Python ran directly on Windows (CPython 3.13.13), not under WSL. Ad-hoc checks ran from stdin heredocs and left no files in the repository.

**Audited material:**
- [`notes/phase26/mesoscopic-carry-correlations.md`](../../phase26/mesoscopic-carry-correlations.md), §3.1–§3.3 (Theorems C4.1, C4.2, C4.3; lines 352–486) and the Results table (lines 22–24).
- [`scripts/phase26_mesoscopic_carries.py`](../../../scripts/phase26_mesoscopic_carries.py), Section 5 (lines 1661–2218: §5.1–§5.5) and the endpoint audit in `main()`.
- The `GF-51` entry of [`docs/registry/GF.toml`](../../../docs/registry/GF.toml) (line 924 onward). The working copy of `GF.toml` has uncommitted edits by another session, but none of them touch `GF-51`.
- For context only: [`notes/phase26/reviews/track-c-review.md`](../../phase26/reviews/track-c-review.md) (post-repair acceptance, items M1, m6–m8, n1). Lemma B1.2 and Theorem B3.2 in [`notes/phase25/generalized-lambert-and-eplus.md`](../../phase25/generalized-lambert-and-eplus.md) (`GF-42`) were checked as imported inputs.

**Reviewer.** Claude `claude-opus-5-5`, acting as review sub-agent for the Phase 27 Stage 0.2 audit wave. I re-derived every argument below from the note itself, then compared my results with the Phase 26 track review.

> **Cross-model review is not independent human peer review.** This report is a machine reading by a language model. It does not replace refereeing by human specialists in sieve theory, probabilistic number theory or uniform distribution. Nothing in it authorizes a status change for any benchmark constant (`BC-01`…`BC-50`) or any arithmetic-family benchmark.

---

## Verdict: **VALIDATED WITH REFINEMENTS**

| Severity | Count | Nature |
|---|---|---|
| Critical | 0 | — |
| Major | 0 | — |
| Minor | 14 | ε-bookkeeping, unstated one-line lemmas, a citation that could not be checked, wording and over-claims in remarks, presentation of rounded decimals, one script cosmetic, and one registry cross-reference. None changes a stated conclusion. |

Summary of the adversarial checks:

- **C4.1 holds as stated.** This covers signed carry conservation, exponential carry growth with the exact boundary term 2(|*q*<sub>*N*</sub>| − |*q*<sub>0</sub>|), *t*-gap disjointness, the transition link and the discrepancy link. I re-derived every inequality and ran a falsification sweep over 600 random signed, eventually periodic integer series with exact `Fraction` carries and exact extreme discrepancies. There were 0 violations.
- **C4.2(1) holds: *D*<sup>+</sup>(*E*<sub>+</sub>(2<sup>*k*</sup>); 2) < 1 and *E*<sub>+</sub>(2<sup>*k*</sup>) ∉ *K*<sub>2</sub> for every *k* ≥ 25.**
  - The limit order is valid: fix ε (hence *K*, *p*<sub>1</sub>, *S*<sub>0</sub>, *Q*<sub>0</sub>, δ), let *N* → ∞, then let ε → 0.
  - The dyadic-block partition, the disjointness trick, cross-block and tail collisions, the 2-D Selberg step, the tilted Gaussian bound and the Abel summation all hold.
  - Independently recomputed constants confirm *k*<sub>req</sub> ≤ 24.752466 < 25 and 1 − *D*<sup>+</sup>(*E*<sub>+</sub>(2<sup>25</sup>); 2) ≥ 4.366998 × 10<sup>−5</sup> > 4.36 × 10<sup>−5</sup>.
  - Every certified constant is a valid upper bound on the corresponding true value.
  - The margin is thin (multiplicative slack ×1.00999 in the collision term at *k* = 25). Every lossy term, however, either vanishes in the stated limit order or is a genuine upper bound. I found no hidden factor and no invalid exchange of limits.
- **C4.3 holds exactly as stated** (modulo the domain wording, m8):
  - the 2-state carry lemma, the Δ-chain, the closed form *m*<sub>1</sub><sup>(2<sup>*L*</sup>)</sup> = 1/3 − (2 + (−1/2)<sup>*L*−1</sup>)/(9*L*), and the integer form 9·Σ<sub>*w*</sub>*h*<sub>*L*</sub>(*w*) = 3*L*·2<sup>*L*</sup> − 2<sup>*L*+1</sup> + 2(−1)<sup>*L*</sup>;
  - attainment by Eulerian witnesses, independently rebuilt with the *opposite* tie rule for *L* = 2…12;
  - simple nonnormality of *E*<sub>+</sub>(8) in base 256;
  - sharpness of the NAF-weight method at *L* = 8 versus *L* ≤ 7.
- **The periodic zero-sum barrier is correct.** One sentence of its accompanying commentary over-claims (m6).

---

## 1. Findings

### Critical
None.

### Major
None.

### Minor

| # | Location | Issue | Recommended fix |
|---|---|---|---|
| **m1** | C4.2 proof, bad sources (ii)–(iii) (note l. 404) | This is Phase 26 `n1`, carried over. Pr(*s*<sub>≤*p*<sub>1</sub></sub>(*m*) > *S*<sub>0</sub>) < ε is an unconditional density. Conditioned on *m* ≢ 2 (mod 4), which has density 3/4, it can be as large as (4/3)ε, so (iii) costs ε\|*I*<sub>ℓ</sub>\| = (3/4)(4/3)ε\|*I*<sub>ℓ</sub>\|, not (3/4)ε\|*I*<sub>ℓ</sub>\|. The total 6ε becomes (20/3)ε. | Either choose *S*<sub>0</sub> with Pr(*s*<sub>≤*p*<sub>1</sub></sub>(*m*) > *S*<sub>0</sub>) < 3ε/4, or write (20/3)ε. Harmless, because every ε-term vanishes. |
| **m2** | C4.2 proof, final step (l. 439) | Applying C4.1(2) asymptotically needs the boundary term 2(\|*q*<sub>*N*</sub>\| − \|*q*<sub>0</sub>\|)/(2<sup>*t*+1</sup>*N*) → 0, that is \|*q*<sub>*N*</sub>\| = *o*(*N*). The note never states this for the signed series. | Add one line. Column *n* receives *O*((log *n*)/*k*) sources, each with \|*C*\| ≤ *U*<sub>+</sub>(*m*) ≤ τ(*m*) = *n*<sup>*o*(1)</sup>. Hence \|*q*<sub>*N*</sub>\| ≤ \|*Y*<sub>*N*</sub>\| + 1/2 = *N*<sup>*o*(1)</sup>. |
| **m3** | C4.2 sieve step (l. 427); registry `inputs` | I could not confirm offline that *Opera de Cribro* Theorem 7.1 is the statement used. The argument needs two things. (a) The Λ² inequality *S* ≤ *X*/*G*(√*D*, *z*) + Σ<sub>*e*<*D*</sub>3<sup>ν(*e*)</sup>\|*r*<sub>*e*</sub>\|. (b) The bound *G*(√*D*, *z*)·*V*(*z*) ≥ σ<sub>2</sub>(*s*)(1 + *o*(1)), uniformly in the *excluded* primes *p* ∣ *d u*<sub>1</sub>*u*<sub>2</sub>. The note does not say why (b) survives these holes. | Cite the exact theorem or corollary, for example the Ankeny–Onishi form in Halberstam–Richert Ch. 7 or the corresponding Friedlander–Iwaniec Ch. 7 corollary. Add the one-line justification from §3.2(d) below: *G*·*V* = Pr(∏<sub>chosen</sub>*p* < √*D*) when each sifting prime is chosen independently with probability ω(*p*)/*p*, so holes only *increase* *G*·*V*. |
| **m4** | C4.2, within-block tail \|*d*\| > *D*<sub>0</sub> (l. 425) | The stated count *O*(*M*<sub>ℓ</sub>(log *M*<sub>ℓ</sub>)<sup>3 − 10 ln 2</sup>) does not follow literally. Chebyshev with τ<sup>2</sup> ≤ τ<sub>4</sub> gives (log *M*)<sup>3 − 20 ln 2</sup> integers with large τ. Each of them can be the partner of *O*((log *M*)/*k*) sources *m*, a multiplicity factor the note omits. | Write *O*(*M*(log *M*)<sup>4 − 20 ln 2</sup>) = *o*(*M*). The conclusion is unchanged. |
| **m5** | C4.2 display (l. 437) | With the *printed* outward-rounded decimals (1.05623, 0.000659, 0.047083, 1.220322), the displayed fraction evaluates to **24.752675**, which exceeds the stated "≤ 24.75247". The bound 24.752466 holds only for the exact certified fractions. With the printed decimals the gap at *k* = 25 is 4.3633 × 10<sup>−5</sup>, still > 4.36 × 10<sup>−5</sup>. | Say "evaluated with the exact certified fractions", or print ≤ 24.7527. |
| **m6** | C4.2(3), last sentence (l. 397) | "Short-range (*j* ≤ 2) lattice pair-correlation control below the sieve parity barrier *C* = 2 is strictly necessary" is not proved. The barrier proves only this: hypotheses that the periodic zero-sum sequence also satisfies cannot imply *D*<sup>+</sup> < 1. Those hypotheses are large-window arrival counts at *E*<sub>+</sub>(8)'s rates, zero window variance and no empty windows. The label "parity barrier *C* = 2" is heuristic. | Rephrase as a heuristic remark, or state the barrier as a precise implication about window statistics. |
| **m7** | C4.1(3) proof (l. 386) | The parenthetical on {2<sup>*n*−1</sup>*x*} = 3/4 is garbled. That value forces 2<sup>*n*+1</sup>*x* ∈ ℤ, so it never occurs for non-dyadic *x*. "Even for non-dyadic *x* forces *d*<sub>*n*+1</sub> = 1, *d*<sub>*n*+2</sub> = 0" should read "for dyadic *x*". Also, for non-dyadic *x* each *a*′<sub>*n*</sub> ≠ 0 with *n* ≤ *N* − 1 gives a transition at *n* itself, so tr<sub>*N*</sub> ≥ *A*<sub>*N*</sub> − 1, which is stronger than (*A*<sub>*N*</sub> − 2)/2. | Fix the wording. Optionally record the sharper bound. |
| **m8** | C4.3(1) statement (l. 448–451) | The infimum is taken over all non-dyadic *x* ∈ ℝ, but σ<sub>1</sub>(*x*; *N*) is defined only through representations *x* = Σ<sub>*n*≥1</sub>*s*<sub>*n*</sub>2<sup>−*n*</sup>. These exist only for \|*x*\| ≤ 1. The proof treats *x* ∈ (0, 1). | Restrict to *x* ∈ (0, 1), or to (−1, 1) using the digits of {*x*}, where *c*<sub>0</sub> = 1 works verbatim. Alternatively, define σ<sub>1</sub> with an integer part. |
| **m9** | C4.3(1), formula for *h*<sub>*L*</sub> (l. 465–466) | The identity *h*<sub>*L*</sub>(*w*) = min(*w*<sub>±</sub>(*w*), *w*<sub>±</sub>(*w* + 1), *w*<sub>±</sub>(2<sup>*L*</sup> − *w*), *w*<sub>±</sub>(2<sup>*L*</sup> − 1 − *w*)) is asserted for every *L* but proved nowhere; the script checks *L* ≤ 9. The floor does not depend on it, because the Δ-chain proof is independent. | Add the proof in §3.3(b) below: an absorbing-carry lemma plus a top-digit argument. |
| **m10** | C4.3 attainment (l. 484) | The irrationality argument ("non-eventually-periodic gap lengths 2<sup>*r*</sup>") is loose, because the digit 0 also occurs inside *C*. Separately, the infimum is attained for *L* = 1 as well. | Use the phase-shift / Fine–Wilf argument in §3.3(e). Note that *L* = 1 is attained by the run-length witness 0 1 00 11 000 111 … (simply normal in base 2, *w̄*<sub>±</sub> = 0). |
| **m11** | C4.3(2) (l. 454–455) | The transfer *w̄*<sub>±</sub>(*E*<sub>+</sub>(2<sup>*k*</sup>)) ≤ *W*<sub>+</sub>/*k* is used without statement or citation. It is the one-line argument of `GF-42` (proof of Theorem B3.4 and the application of Theorem B3.2). It also relies on the mean *W*<sub>+</sub> existing and equalling the local-density expectation that the script certifies. | State it as a lemma, with the proof sketched in §3.3(f) below, and cite `GF-42`. The zero-external-input status is preserved. |
| **m12** | C4.2(1), C4.3(2): external-input bookkeeping | P. Borwein (1991) is cited for the irrationality of *E*<sub>+</sub>(2<sup>*k*</sup>), but neither theorem needs it. C4.3(2) uses only "simply normal ⇒ non-dyadic". In C4.2, *A*<sub>*N*</sub>/*N* ≥ *c* > 0 itself forces non-dyadicity: for dyadic *x*, ε<sub>*n*</sub> = 0 eventually, so *a*′<sub>*n*</sub> = 0 eventually. | Mark the Borwein citation as "not used". The registry `inputs` field, which does not list Borwein, is then exactly right. |
| **m13** | Script §5.2 l. 1893; §5.1 | (a) `C_Up_hi = Fraction(1220360, 1000000)` is dead code. The self-contained `C_Up_hi_fr` is the value actually used. (b) §5.1 checks C4.1 on the *truncated* series: columns ≤ *N*<sub>tot</sub>, and *q*<sub>*n*</sub>, *a*′<sub>*n*</sub> of the truncated sum. That is a legitimate instance of C4.1, but these are not literally the carries of *E*<sub>+</sub>(2<sup>*k*</sup>). Only the binary digits are certified, via guard bits. | Remove the dead constant. Reword "verified on certified 1200-bit prefixes of *E*<sub>+</sub>(8), …" to "…on the truncated series whose first 1200 binary digits agree with *E*<sub>+</sub>(2<sup>*k*</sup>)". |
| **m14** | `GF-51` registry `related` | The note uses `GF-40` (together with `GF-44`) for *D*<sup>−</sup>(*E*<sub>+</sub>(2<sup>*k*</sup>); 2) > 0 in C4.2(1), but `GF-40` is missing from `related`. | Add `GF-40` to `related`. |

---

## 2. Independent verification of Theorem C4.1

### 2.1 Proof re-derivation

**Setup.** *Y*<sub>*n*−1</sub> = (*C*<sub>*k*</sub>(*n*) + *Y*<sub>*n*</sub>)/2 gives

*a*′<sub>*n*</sub> = 2ε<sub>*n*−1</sub> − ε<sub>*n*</sub> = *C*<sub>*k*</sub>(*n*) + *q*<sub>*n*</sub> − 2*q*<sub>*n*−1</sub> ∈ ℤ ∩ (−3/2, 3/2) = {−1, 0, 1}.

Telescoping gives Σ<sub>*n*≤*N*</sub>*a*′<sub>*n*</sub>2<sup>−*n*</sup> = ε<sub>0</sub> − 2<sup>−*N*</sup>ε<sub>*N*</sub>, so *a*′ is a signed binary expansion of *x* − *q*<sub>0</sub>. ✓

**(1) Signed carry conservation.** The triangle inequality applied to 2*q*<sub>*n*−1</sub> = *C*<sub>*k*</sub>(*n*) + *q*<sub>*n*</sub> − *a*′<sub>*n*</sub> gives \|*q*<sub>*n*−1</sub>\| ≤ \|*C*<sub>*k*</sub>(*n*)\| + \|*a*′<sub>*n*</sub>\| + (\|*q*<sub>*n*</sub>\| − \|*q*<sub>*n*−1</sub>\|). Summing telescopes. ✓

**(2) Exponential carry growth.**
- *Disjointness.* If *n* < *n*′ ≤ *n* + *t* with *n* ∈ 𝓜<sub>*t*</sub>, then *C*<sub>*k*</sub>(*n*′) = 0 is even, so *n*′ ∉ 𝓜<sub>*t*</sub>. ✓
- *Growth on a silent window.* If *a*′ vanishes on [*n*, *n* + *t*], then *q*<sub>*n*</sub> = 2*q*<sub>*n*−1</sub> − *C*<sub>*k*</sub>(*n*) is odd and *q*<sub>*n*+*r*</sub> = 2<sup>*r*</sup>*q*<sub>*n*</sub>. Hence Σ\|*q*\| = (2<sup>*t*+1</sup> − 1)\|*q*<sub>*n*</sub>\| ≥ 2<sup>*t*+1</sup> − 1. ✓
- *Summation.* The intervals [*n*, *n* + *t*] ⊆ [1, *N*] because *n* ≤ *N* − *t*. Summing over them and using Σ<sub>1</sub><sup>*N*</sup>\|*q*<sub>*j*</sub>\| = Σ<sub>0</sub><sup>*N*−1</sup>\|*q*<sub>*j*</sub>\| + \|*q*<sub>*N*</sub>\| − \|*q*<sub>0</sub>\| together with (1) gives

  (2<sup>*t*+1</sup> − 1)\|𝓜<sub>*t*</sub>\| ≤ 2<sup>*t*+1</sup>*A*<sub>*N*</sub> + Σ\|*C*<sub>*k*</sub>\| + 2(\|*q*<sub>*N*</sub>\| − \|*q*<sub>0</sub>\|).

  This is exactly the stated inequality, and the boundary factor 2 (Phase 26 m6) is correct. ✓

**(3) Transition and discrepancy links.**
- *Where nonzero digits sit.* If *a*′<sub>*n*</sub> ≠ 0, then \|ε<sub>*n*−1</sub>\| ≥ 1/4. Because 2<sup>*n*−1</sup>*x* ≡ ε<sub>*n*−1</sub> (mod 1), this puts {2<sup>*n*−1</sup>*x*} in [1/4, 3/4]. For non-dyadic *x* the endpoint 3/4 is excluded (m7), so (*d*<sub>*n*</sub>, *d*<sub>*n*+1</sub>) ∈ {01, 10}. ✓
- *Alternation.* Transitions alternate between 01 and 10, so #01 ≥ (tr<sub>*N*</sub> − 1)/2 ≥ (*A*<sub>*N*</sub> − 4)/4.
- *Discrepancy.* `GF-42` Lemma B1.2(3) is used for 1 − *D*<sub>*N*</sub> ≥ min(1/4, #01/*N*). I re-proved a version of it. If *D*<sub>*N*</sub> > 3/4, some circular arc *J* of length 1 − *D*<sub>*N*</sub> < 1/4 contains all but (1 − *D*<sub>*N*</sub>)*N* points. For *y* ∈ [1/4, 1/2), the points *y* and 2*y* are at circular distance *y* ≥ 1/4, so each 01-pattern contributes a distinct point outside *J*. ✓

### 2.2 Falsification sweep

I ran 600 random eventually periodic signed integer series: magnitudes up to 5, random density, preperiod ≤ 12, period ≤ 14, *N* ∈ [20, 90]. Everything used exact `Fraction` arithmetic: *Y*<sub>*n*</sub> by closed-form geometric tails, *q*<sub>*n*</sub>, *a*′<sub>*n*</sub>, binary digits, and the exact extreme discrepancy of {2<sup>*n*</sup>*x*}<sub>*n*<*N*</sub> via the sorted-point formula.

- I checked (1), the per-interval claim and the global form of (2) for *t* = 0…4, and both links in (3).
- **0 violations.** 531 of the 600 cases had a nontrivial discrepancy bound (*A*<sub>*N*</sub> > 6).
- The script's own §5.1 checks (*t* = 0…3 on three truncated series) pass.

---

## 3. Independent verification of Theorem C4.2

### 3.1 Structure

**(a) Parameters and limit order.** The parameters are *t* = 2, *u* = 12, α = 9/20, *B* = 4. The order is: fix ε, which fixes *K*, *p*<sub>1</sub> ≥ 400/ε, *S*<sub>0</sub>, δ, the finite set of pairs (*s*<sub>1</sub>, *s*<sub>2</sub>) and *Q*<sub>0</sub>; then let *N* → ∞; then let ε → 0.
- The left side, liminf *A*<sub>*N*</sub>/*N*, and hence 1 − *D*<sup>+</sup>, does not depend on ε.
- So the ε-dependent lower bounds pass to their ε → 0 limit. That limit is the certified δ = 0, ε = 0, *p*<sub>1</sub> = ∞ value.
- **Valid.** Uniformity is never needed across ε, because every *O*(·) constant depends only on quantities fixed before *N* → ∞.

**(b) Good sources and the automatic 1 ≤ *W*<sub>ℓ</sub> ≤ 4.**
- For *m* ∈ 𝒢<sup>(ℓ)</sup><sub>+</sub>, condition (ii) makes the (*p*<sub>1</sub>, *z*<sub>ℓ</sub>]-part squarefree and equal to *u*<sub>ℓ</sub>(*m*). So *m*/(*s*·*u*) is exactly the product of the distinct large primes dividing *m*.
- That product is ≥ *M*<sub>ℓ</sub><sup>0.55</sup>/(2*S*<sub>0</sub>) > 1. Hence *W*<sub>ℓ</sub> ≥ 1, and Δ<sub>*W*</sub> ∈ {−3, …, 3} (7 values). ✓
- This is the repaired dyadic version that resolves Phase 26 M1.

**(c) Bad-source accounting.**
- *Bottom tail:* ≤ (3/4)·2<sup>−*K*</sup>*M* + 1. ✓
- *(ii) squarefreeness:* errors *O*(√*M*<sub>ℓ</sub>). ✓
- *(iii) smooth part:* see m1.
- *(iv) Rankin split at M<sub>ℓ</sub><sup>11/12</sup>.* Below the split, the inserted restriction *d* ≤ *M*<sub>ℓ</sub><sup>11/12</sup> keeps the remainder at *O*(e<sup>11*c*</sup>*M*<sub>ℓ</sub><sup>11/12</sup>). Above it, ⌊*M*<sub>ℓ</sub>/*d*⌋ ≤ *M*<sub>ℓ</sub>/*d* removes the remainder entirely. ✓
  - The Mertens/Stieltjes evaluation Σ<sub>*p*≤*z*</sub>(*p*<sup>θ</sup> − 1)/*p* = Ein(*c*) + *O*<sub>*c*</sub>(1/log *z*) is standard, because (e<sup>*cv*</sup> − 1)/*v* is bounded and smooth on [0, 1].
  - Both pieces: *p*<sub>sm</sub> = e<sup>−11.34 + Ein(2.1)</sup> + (8/3)e<sup>−33 + Ein(3)</sup>. ✓
- *(v) five large primes:* a union bound over 5-subsets, using the density 1/*Q* for odd *Q* coprime to 4 and Mertens in the variables *t*<sub>*i*</sub> = log *q*<sub>*i*</sub>/log *M*<sub>ℓ</sub>; this gives *p*<sub>*W*</sub>. ✓
- The script's upper Riemann convolution is a genuine upper bound. Cells with *t*<sub>*j*</sub> ∈ [*i*<sub>*j*</sub>/240, (*i*<sub>*j*</sub>+1)/240) and Σ*t*<sub>*j*</sub> ≤ 1 force Σ*i*<sub>*j*</sub> ≤ 240 and *i*<sub>*j*</sub> ≥ 20. The cell integral ln((*i*+1)/*i*) = 2 artanh(1/(2*i*+1)) ≤ 2/*m* + 2/(3*m*(*m*<sup>2</sup>−1)). ✓

**(d) Disjointness trick and the 2-D sieve.**
- *Disjointness.* For *m* ∈ 𝒢<sup>iso</sup><sub>+</sub>, the windows [*n*(*m*), *n*(*m*)+2] are pairwise disjoint. Each bad source lands in exactly one column, so it hits at most one window. A fully isolated *m* gives *C*<sub>*k*</sub>(*n*(*m*)) = ±*U*<sub>+</sub>(*m*) (odd) and *C*<sub>*k*</sub>(*n*(*m*)+1) = *C*<sub>*k*</sub>(*n*(*m*)+2) = 0.
  - The map *m* ↦ *n*(*m*) is injective on isolated sources.
  - Only *j* = *n*(*m*′) − *n*(*m*) ∈ {0, 1, 2} matters, because sources landing at *n*(*m*) − 1 or *n*(*m*) − 2 do not affect the window. ✓
  - Hence \|𝓜<sub>2</sub>\| ≥ (3/4)*M* − 2\|Bad\| − Col − *O*(log *M*). ✓
- *Cancellation of medium primes dividing d.* Primes in (*p*<sub>1</sub>, *z*<sub>ℓ</sub>] dividing *d* divide both or neither of *m* and *m* + *d*. Both are squarefree at such primes, so these primes cancel exactly in *V*<sub>+</sub>(*m*+*d*) − *V*<sub>+</sub>(*m*). No prime > *z*<sub>ℓ</sub> divides *d* (because *d* ≤ *D*<sub>0</sub> = *O*(log log *M*)). ✓
- *Sieve with holes (m3).* For fixed (*u*<sub>1</sub>, *u*<sub>2</sub>), the residue classes modulo *Q*<sub>0</sub>·*u*<sub>1</sub>*u*<sub>2</sub> are sifted by *p* ∈ 𝒫<sub>*d*</sub> \ {*p* ∣ *u*<sub>1</sub>*u*<sub>2</sub>}, with ω(*p*) = 2 (κ = 2).
  - Selberg's Λ² gives *S* ≤ *X*/*G*(√*D*, *z*) + *R*.
  - Write *h*(*p*) = ω(*p*)/(*p* − ω(*p*)) and 1/*V* = Σ<sub>*e*∣*P*</sub>*h*(*e*). Then *G*·*V* = Pr(*D*<sub>rand</sub> < √*D*), where *D*<sub>rand</sub> includes each sifting prime independently with probability ω(*p*)/*p*.
  - Excluded primes (holes) only remove factors, so by monotone coupling *G*·*V* can only grow. It is therefore bounded below by the hole-free problem on (*p*<sub>1</sub>, *z*].
  - As *z* → ∞, (log *D*<sub>rand</sub>)/log *z* in that problem converges to the compound Poisson law with Lévy measure 2 *dt*/*t* on (0, 1]. That law's CDF at *s*/2 is σ<sub>2</sub>(*s*): it equals e<sup>−2γ</sup>*s*<sup>2</sup>/8 on (0, 2], and the relation *xF*′(*x*) = κ(*F*(*x*) − *F*(*x* − 1)) is exactly the delay equation (*s*<sup>−2</sup>σ<sub>2</sub>)′ = −2*s*<sup>−3</sup>σ<sub>2</sub>(*s* − 2).
  - So the upper multiplier 1/σ<sub>2</sub>(*s*<sub>*i*</sub>) is valid uniformly in the holes. ✓
- *Model identity.* The main-term weights ρ\|*I*\|·(1/(*u*<sub>1</sub>*u*<sub>2</sub>))∏<sub>*p*∣*u*<sub>1</sub>*u*<sub>2</sub></sub>(1 − 2/*p*)<sup>−1</sup>∏<sub>𝒫<sub>*d*</sub></sub>(1 − 2/*p*) are *exactly* the trinomial-model probabilities Pr(ξ = configuration). So the shell sums are exactly ρ\|*I*\|·*f*<sub>*i*</sub>·(*T*<sub>*i*</sub> − *T*<sub>*i*+1</sub>). ✓
- *Remainder.* The total remainder is *O*(*M*<sup>1−δ</sup>(log *M*)<sup>7</sup>). ✓

**(e) Tilted Fourier bound.**
- The Euler factor after the contour shift is 1 − 2/*p* + 2*p*<sup>η</sup>cosh(λ + *it*)/*p*. Its real part is ≤ the stated expression, using *p*<sup>η</sup>cosh λ ≥ 1 in the (1 − cos *t*) term.
- \|1 + *z*\| ≤ exp(Re *z* + \|*z*\|<sup>2</sup>/2) gives the factor exp(*O*(e<sup>2*c*</sup>/*p*<sub>1</sub>)) = 1 + *O*(ε).
- With λ = *h*/(2*E*<sub>*d*</sub>) and \|*h*\| ≤ *E*<sub>*d*</sub><sup>2/3</sup>, the exponent is −*h*<sup>2</sup>/(4*E*<sub>*d*</sub>) + *O*(*E*<sup>−1/3</sup>). The cross term (cosh λ − 1)·2 Ein(*c*<sub>*i*</sub>) = *O*(*E*<sup>−2/3</sup>).
- The *t*-integral is ≤ e<sup>−2*E*</sup>*I*<sub>0</sub>(2*E*) ≤ (1 + *O*(1/*E*))/√(4π*E*).
- The same λ serves every shell. So *T*<sub>*i*</sub> ≤ (1 + *O*(ε) + *o*(1))·*R*<sub>*i*</sub>·Gauss(*h*), where *R*<sub>*i*</sub> = min(1, e<sup>−*u*θ<sub>*i*</sub>*c*<sub>*i*</sub> + 2Ein(*c*<sub>*i*</sub>)</sup>). ✓
- The \|*h*\| > *E*<sup>2/3</sup> range contributes *O*(*L*·e<sup>−*L*<sup>1/3</sup>/4</sup>) = *o*(1). ✓

**(f) Abel summation.** Σ<sub>*i*=0</sub><sup>9</sup>*f*<sub>*i*</sub>(*T*<sub>*i*</sub> − *T*<sub>*i*+1</sub>) ≤ *f*<sub>0</sub>*T*<sub>0</sub> + Σ(*f*<sub>*i*</sub> − *f*<sub>*i*−1</sub>)*T*<sub>*i*</sub>.
- The dropped term −*f*<sub>9</sub>*T*<sub>10</sub> ≤ 0.
- *f*<sub>*i*</sub> − *f*<sub>*i*−1</sub> ≥ 0 because σ<sub>2</sub> increases (it is a CDF).
- After substituting *R*<sub>*i*</sub>·Gauss, the summation by parts Σ*f*<sub>*i*</sub>(*R*<sub>*i*</sub> − *R*<sub>*i*+1</sub>) + *f*<sub>9</sub>*R*<sub>9</sub> needs *R*<sub>*i*</sub> ↓, so that *f*<sub>*i*</sub> may be replaced by upper bounds. The script asserts *R*<sub>*i*</sub> ↓ and I confirmed it: (1, 0.73175, 0.47094, 0.25326, 0.11484, 0.044383, 0.014802, 0.0051808, 0.0013418, 8.0098 × 10<sup>−5</sup>). ✓

**(g) Riemann sum over *d*.**
- For each residue *r* modulo *Q*<sub>0</sub>, Σ<sub>*d*≡*r*</sub>Gauss(*kd* − Δ) ≤ √(*E*<sub>max</sub>/*E*<sub>min</sub>)/(*kQ*<sub>0</sub>) + *O*(*E*<sup>−1/2</sup>). Here *E*<sub>max</sub> − *E*<sub>min</sub> ≤ ω(*d*)/*p*<sub>1</sub>.
- Summing ρ over (*s*<sub>1</sub>, *s*<sub>2</sub>) and averaging over *d* gives at most the average over *d* (mod 4) of dens{*m*, *m* + *d* ≢ 2 (mod 4)}. That average is (3/4 + 1/2 + 1/2 + 1/2)/4 = 9/16. The average is legitimate even though *Q*<sub>0</sub> depends on the pair; take a common period. ✓
- Positive and negative *d* are both included, and the full sum over *d* ∈ ℤ \ {0} is 1/*k*. ✓

**(h) Collision constant.** limsup Col/*M* ≤ 3·7·(9/16)·eff/*k*. Feeding this into C4.1(2) with *t* = 2 gives

*A*<sub>*N*</sub>/*N* ≥ (1/*k*)[(7/8)(3/4)(1 − 2(*p*<sub>sm</sub> + *p*<sub>*W*</sub>)) − (1/8)*C*<sub>*U*,+</sub> − (7/8)·21·(9/16)·eff/*k*].

Then 1 − *D*<sup>+</sup> ≥ liminf *A*<sub>*N*</sub>/(4*N*), and the dyadic case is excluded internally (m12). ✓

### 3.2 Constants: certified vs independent recomputation

I solved σ<sub>2</sub> by an independent float trapezoid integration of the delay equation, with step 10<sup>−5</sup> in *s*. It matches the closed form at *s* = 3 to 2 × 10<sup>−13</sup>. I bracketed *p*<sub>*W*</sub> by lower and upper Riemann convolutions on 120,000 bins, and computed *C*<sub>*U*,+</sub> as an Euler product over *p* ≤ 2 × 10<sup>6</sup> with a tail correction. I extracted the script's exact certified values in memory by instrumenting `run_section_5`; no files were written.

| Quantity | Certified (exact fraction, rounded) | Independent (true value) | Valid upper bound? |
|---|---|---|---|
| γ | [0.577215664902, 0.577215664907] | 0.5772156649015 | encloses ✓ |
| 1/σ<sub>2</sub>(*s*), *s* = 9, 8.4, 7.8, 7.2, 6.6, 6.0, 5.4, 4.8, 3.6, 1.2 | 1.02020, 1.03096, 1.04867, 1.07693, 1.12114, 1.18847, 1.29357, 1.45743, 2.15569, 17.76193 | 1.01663, 1.02797, 1.04612, 1.07466, 1.11895, 1.18716, 1.29223, 1.45572, 2.14982, 17.62344 | all ✓ |
| eff<sub>σ<sub>2</sub></sub> | 1.0562264 | 1.0533915 | ✓ |
| *p*<sub>sm</sub> | 0.00065826 (prints as 0.000659) | 0.00065826 (tail 4.79 × 10<sup>−11</sup>) | ✓ |
| *p*<sub>*W*</sub> | 0.04708208 | [0.0442755, 0.0442847] | ✓ (6% slack) |
| *C*<sub>*U*,+</sub> | [1.2203055, 1.2203218] | 1.2203097 (finite mean over *m* ≤ 10<sup>6</sup>: 1.21750; finite measurement only) | encloses ✓ |
| *k*<sub>req</sub> | **24.752466** | 24.4818 | ✓ < 25 |
| 1 − *D*<sup>+</sup> at *k* = 25 | **≥ 4.366998 × 10<sup>−5</sup>** | ≈ 9.218 × 10<sup>−5</sup> | ✓ > 4.36 × 10<sup>−5</sup> |
| Conditional *C* threshold (84 − 16*C*<sub>*U*,+</sub>)/63 | ≥ 1.02341 | 1.023413 | ✓ |

Further observations:

- **Slack.** With the certified constants, the collision term may grow by at most ×1.00999 at *k* = 25 before *k*<sub>0</sub> becomes 26. This confirms the Phase 26 fragility estimate. It is not a validity defect: §3.1 shows every *o*(1), *O*(ε), *O*(δ) and *O*(1/*p*<sub>1</sub>) term genuinely vanishes in the stated order, and every replaced constant is an upper bound.
- **Method optimum (new, for Objective 4 bookkeeping).** I kept the note's architecture fixed (*t* = 2, *u* = 12, α = 9/20, *B* = 4, the same ten shells) and used exact constants and the *optimal* Rankin parameter in every shell and in *p*<sub>sm</sub> (*c* ≈ 2.770 there, giving *p*<sub>sm</sub> ≈ 3.19 × 10<sup>−4</sup>, and eff ≈ 1.044422). Even then *k*<sub>req</sub> ≈ 24.249. So *k*<sub>0</sub> = 24 cannot be reached by sharpening constants alone. That would need a structural change, for example of (*t*, *u*, α, *B*), more shells, or a better treatment of Δ<sub>*W*</sub>. *k*<sub>0</sub> = 25 is an explicit threshold, not a minimality claim, and the note does not claim otherwise.

### 3.3 Conditional criterion and barrier

- **C4.2(2).** I re-derived the conditional criterion. With 𝒢 = {*m* ≤ *M* : *m* ≢ 2 (mod 4)} there are no bad sources, and Col/*M* ≤ (9/16)*C*. The criterion (7/8)(3/4 − (9/16)*C*) > (1/8)*C*<sub>*U*,+</sub> is equivalent to *C* < (84 − 16*C*<sub>*U*,+</sub>)/63 = 1.02341. ✓ Heuristically the true pair-correlation constant is about 1 (the Gaussian sum gives 1/*k* per *j*), so this conditional statement sits just above the heuristic truth.
- **C4.2(3) barrier.**
  - (−1)·2<sup>−12*m*</sup> + 2·2<sup>−(12*m*+1)</sup> = 0, so *x* = 0 ∈ *K*<sub>2</sub>. ✓
  - Any 12*L* consecutive columns contain exactly *L* positions ≡ 0 and *L* positions ≡ 1 (mod 12). So the window counts are constant (zero variance) and λ<sub>+</sub> = 1/6, λ<sub>−</sub> = 1/12. These match *E*<sub>+</sub>(8): odd *m* (density 1/2) give *a*<sub>+</sub> > 0, and *m* ≡ 0 (mod 4) (density 1/4) give *a*<sub>+</sub> < 0, each spread at rate 1/3 per column. ✓
  - There are no empty windows, so the nonnegative-series dead-block mechanism of `GF-42` B1.2(2) provably cannot transfer to signed series. Only the "strictly necessary" sentence over-claims (m6).

---

## 4. Independent verification of Theorem C4.3

### 4.1 (a) Carry lemma
Take *x* ∈ (0, 1) non-dyadic and any signed representation *s*.
- *Y*<sub>*n*</sub> = {2<sup>*n*</sup>*x*} ∈ (0, 1) strictly.
- *Z*<sub>*n*</sub> ∈ [−1, 1], and *Z*<sub>*n*</sub> = ±1 would force 2<sup>*n*</sup>*x* ∈ ℤ.
- Hence *c*<sub>*n*</sub> = *Y*<sub>*n*</sub> − *Z*<sub>*n*</sub> ∈ ℤ ∩ (−1, 2) = {0, 1}, with *c*<sub>0</sub> = 0 and *s*<sub>*n*</sub> = *b*<sub>*n*</sub> + *c*<sub>*n*</sub> − 2*c*<sub>*n*−1</sub>. ✓
- Equivalently *c*<sub>*n*</sub> = *P*<sub>*n*</sub> − ⌊2<sup>*n*</sup>*x*⌋, where *P*<sub>*n*</sub> = Σ<sub>*i*≤*n*</sub>*s*<sub>*i*</sub>2<sup>*n*−*i*</sup>. This is the form to use in Lean (§5).
- The automaton table in the note matches *s* = *b* + *c*′ − 2*c* ∈ {−1, 0, 1} exactly.

This is where the gain over `GF-42` comes from: GF-42 used a 4-state free-boundary automaton with average *A*<sub>*L*</sub>, and *m*<sub>1</sub> − *A*<sub>*L*</sub> = (1 − (−1/2)<sup>*L*−1</sup>)/(6*L*). The gain is legitimate, because non-dyadicity forces the two-state carry.

### 4.2 (b) The four-option NAF identity, proved for every *L* (m9)
- *Absorbing-carry lemma.* Every *L*-digit signed string representing *w* + *c*<sub>*L*</sub> − 2<sup>*L*</sup>*c*<sub>0</sub> with *c*<sub>0</sub>, *c*<sub>*L*</sub> ∈ {0, 1} induces carries in {0, 1}. From *c*′ = *s* − *b* + 2*c*, the sets {≥ 2} and {≤ −1} are absorbing, so they would contradict *c*<sub>*L*</sub> ∈ {0, 1}. I verified this exhaustively for *L* ≤ 7, all *w*, all 3<sup>*L*</sup> strings.
- *Top-digit argument.* Let *V*\* be a minimizing option. If NAF(*V*\*) used the position 2<sup>*L*</sup>, its top digit is ±1 with the sign of *V*\*, because \|*V*\*\| ≤ 2<sup>*L*</sup> means the NAF has at most *L* + 1 digits. Shifting by ∓2<sup>*L*</sup> gives another of the four options with strictly smaller weight, which is a contradiction.
- Hence *h*<sub>*L*</sub>(*w*) equals the minimum of the four NAF weights for every *L*.
- Checks: brute-force carry-path enumeration over all 2<sup>*L*+1</sup> carry sequences agrees word by word for *L* = 1…10, and the averages agree with the closed form for *L* = 11…18.

### 4.3 (c) Δ-chain and closed form
- I re-derived the transitions of (*v*<sub>0</sub>, *v*<sub>1</sub>). On *b* = 0: *v*<sub>0</sub>′ = *v*<sub>0</sub> and *v*<sub>1</sub>′ = min + 1. On *b* = 1: symmetric. So Δ ∈ {−1, 0, 1} with exactly the stated moves.
- *p*<sub>*n*+1</sub> = (1 − *p*<sub>*n*</sub>)/2, so *p*<sub>*n*</sub> = (1 + 2(−1/2)<sup>*n*</sup>)/3. The cost at step *n* + 1 is *p*<sub>*n*+1</sub> = (1 − (−1/2)<sup>*n*</sup>)/3.
- Summing gives *m*<sub>1</sub><sup>(2<sup>*L*</sup>)</sup> = 1/3 − (2 + (−1/2)<sup>*L*−1</sup>)/(9*L*). ✓
- Exact counting form, the recommended Lean target: let *Z*<sub>*n*</sub> be the number of length-*n* words with Δ = 0, so *Z*<sub>*n*</sub> = (2<sup>*n*</sup> + 2(−1)<sup>*n*</sup>)/3, and *S*<sub>*L*</sub> = Σ<sub>*w*</sub>*h*<sub>*L*</sub>(*w*). Then *S*<sub>*n*+1</sub> = 2*S*<sub>*n*</sub> + *Z*<sub>*n*+1</sub>, so

  9*S*<sub>*L*</sub> = 3*L*·2<sup>*L*</sup> − 2<sup>*L*+1</sup> + 2(−1)<sup>*L*</sup>.

  Checks: *L* = 2 gives *S* = 2; *L* = 8 gives *S* = 626 = 2048 · 313/1024. ✓
- Values: *m*<sub>1</sub> = 0, 1/4, 1/4, 9/32, 23/80, 19/64, 135/448, 313/1024, 79/256 for *L* = 1…9. These match the note and the script exactly.

### 4.4 (d) Lower bound over blocks
For any signed representation, block *r* costs at least *d*<sub>*L*</sub>(*w*<sub>*r*</sub>, *c*<sub>*rL*</sub>, *c*<sub>(*r*+1)*L*</sub>) ≥ *h*<sub>*L*</sub>(*w*<sub>*r*</sub>). So σ<sub>1</sub>(*x*; *LM*) ≥ Σ<sub>*r*<*M*</sub>*h*<sub>*L*</sub>(*w*<sub>*r*</sub>). Simple normality in base 2<sup>*L*</sup> gives liminf σ<sub>1</sub>(*x*; *N*)/*N* ≥ *m*<sub>1</sub> (σ<sub>1</sub> is monotone in *N*). Even liminf < *m*<sub>1</sub>, not only *w̄*<sub>±</sub> = limsup < *m*<sub>1</sub>, would therefore suffice for nonnormality. ✓ The implication "simply nonnormal in base 2<sup>*L*</sup> ⇒ in base 2<sup>*mL*</sup>" holds because simple normality in base *b*<sup>*m*</sup> implies it in base *b*. ✓

### 4.5 (e) Attainment
- *Balance.* Complement symmetry (*b*, *c*, *s*) ↦ (1 − *b*, 1 − *c*, −*s*) preserves cost, and *w* ≠ *w̄* always because 2<sup>*L*</sup> − 1 is odd. So the arcs come in pairs (*a* → *b*), (1 − *a* → 1 − *b*), and the multigraph is balanced. *w* = 1 has an optimal cross arc 0 → 1 (option *w* + 1 = 2, weight 1). ✓
- *Independent rebuild.* I rebuilt the witnesses for *L* = 2…12 using the *opposite* tie rule from the script: prefer self-loops, and force only *w* = 1 onto a cross arc. In every case:
  - the multigraph is balanced and connected;
  - the Hierholzer circuit visits all 2<sup>*L*</sup> digits once and returns to carry 0;
  - the cycle weight is exactly *L*·2<sup>*L*</sup>·*m*<sub>1</sub>;
  - on prefixes of *C*, 0, *C*<sup>2</sup>, 0, *C*<sup>4</sup>, … of up to 737,328 bits, the integer identity Σ*s*<sub>*n*</sub>2<sup>*N*−*n*</sup> = Σ*b*<sub>*n*</sub>2<sup>*N*−*n*</sup> holds exactly (the carry is 0 at every inserted 0);
  - all digits lie in {−1, 0, 1};
  - weight/*N* → *m*<sub>1</sub> and the digit frequencies → 2<sup>−*L*</sup> (finite prefixes only).
- *Irrationality (m10).* Suppose the digit sequence had an eventual period *p*. A long stretch of *C*<sup>∞</sup> has minimal period 2<sup>*L*</sup>, since all its letters are distinct. By Fine–Wilf, 2<sup>*L*</sup> ∣ *p*. The inserted 0 shifts the *C*-phase by 1 between *C*<sup>2<sup>*r*</sup></sup> and *C*<sup>2<sup>*r*+1</sup></sup>, which would force *C* to have period 1. That is impossible. ✓

### 4.6 (f) Base-256 deduction for *E*<sub>+</sub>(8), and sharpness
- *Transfer (m11).* For each *N*, normalize the integer-digit prefix Σ<sub>*n*≤*N*</sub>*D*(*n*)2<sup>*N*−*n*</sup>, where *D* is the overlapped NAF digits of the *a*<sub>+</sub>(*m*). Normalizing an integer-digit string to {−1, 0, 1} never increases Σ\|digit\|, because *d* = 2*q* + *r* costs (\|*d*\| + \|*r*\|)/2 ≤ \|*d*\|. Then absorb the integer part of 2<sup>*N*</sup>·tail, which has size *N*<sup>*o*(1)</sup> and adds *O*(log *N*) weight. Represent the fractional remainder beyond *N*. This gives *w̄*<sub>±</sub>(*E*<sub>+</sub>(2<sup>*k*</sup>)) ≤ *W*<sub>+</sub>/*k*, where *W*<sub>+</sub> = lim (1/*M*)Σ*w*<sub>±</sub>(*U*<sub>+</sub>(*m*)). This mean exists and equals the local-density expectation, because *w*<sub>±</sub>(*U*<sub>+</sub>) ≤ *U*<sub>+</sub> depends only on the 2-adic valuation and the powerful part, and E[*U*<sub>+</sub><sup>2</sup>] < ∞.
- *W*<sub>+</sub> enclosure. I re-derived the script's logic: lower bounds on the pmf; the missing mass charged by *w*<sub>±</sub>(*u*) ≤ *u*; the saving *P*<sub>1</sub>(2*w*<sub>±</sub>(*u*) − *w*<sub>±</sub>(3*u*)) ≥ 0 by submultiplicativity; and the tail factor. It is a valid two-sided enclosure, [0.9080651, 0.9082147].
  - My independent float pmf computation (primes ≤ 3000 exactly, *p*<sup>2</sup>∥*m* correction beyond) gives *W*<sub>+</sub> ≈ **0.908182**.
  - The finite mean over *m* ≤ 10<sup>6</sup> is 0.908104 (finite measurement only).
- *Conclusion.* *W*<sub>+</sub>/3 ≤ 0.3027382 < 313/1024 = 0.3056640…, so *E*<sub>+</sub>(8) is simply nonnormal in base 256 (and in every base 256<sup>*m*</sup>). ✓
- *Sharpness at L = 8.* For *L* ≤ 7, *m*<sub>1</sub> ≤ 135/448 = 0.3013393 < 0.3026883 ≤ *W*<sub>+</sub>/3, and *m*<sub>1</sub> is attained. So no argument that uses only the upper bound *w̄*<sub>±</sub> ≤ *W*<sub>+</sub>/3 can exclude simple normality in bases 2…128. ✓ *m*<sub>1</sub><sup>(2<sup>*L*</sup>)</sup> increases with *L* (from 0 at *L* = 1, constant 1/4 at *L* = 2, 3, strictly increasing from *L* = 3 on). ✓
- *E*<sub>+</sub>(2<sup>*k*</sup>), *k* ≥ 4, in bases 4 and 8: *W*<sub>+</sub><sup>maj</sup>/4 ≤ 0.234105 < 1/4 = *m*<sub>1</sub><sup>(4)</sup> = *m*<sub>1</sub><sup>(8)</sup>. ✓ The two-line base-4 proof (*h*<sub>2</sub>(1) = *h*<sub>2</sub>(2) = 1) is correct.
- *E*<sub>+,odd</sub>(16) in base 64: \|*a*<sub>+,odd</sub>(2<sup>*e*</sup>*u*)\| = τ(*u*), so *W*<sup>maj</sup><sub>+,odd</sub> = *W*<sub>+</sub><sup>maj</sup>/*L*<sub>2</sub>(*w*<sub>±</sub>), and the script bound 0.294084 < 19/64 holds. ✓
- The base-16 claims for *L*<sub>−</sub>(4), *L*<sub>+</sub>(8), *E*<sup>\*</sup><sub>+</sub>(8) and *E*<sup>\*</sup><sub>alt,+</sub>(8) rest on ρ values certified in C5.1. The deduction from the floor *m*<sub>1</sub><sup>(16)</sup> = 9/32 is correct, but those ρ inputs are outside the scope of this audit.

---

## 5. Lean 4 formalization readiness: Track H4 Priority #4 (`GF-51` exact carry-coupled floors)

**Readiness.** The floor theorem is **ready**. Its combinatorial core is integer arithmetic with no analysis. The analytic part is a short floor/tail-sum argument. The application to *E*<sub>+</sub>(8) is **Lean-supported paper proof** grade until the *W*<sub>+</sub> Euler-product enclosure is formalized.

**Reusable infrastructure in the repository:**
- `NormalityChecker.DigitMassTransfer.signedWeight : ℕ → ℕ` (NAF weight).
- `NormalityChecker.NafGeometricTransfer.nafWeight`, `nafWeight_eq_signedWeight`, `signedWeight_natAbs_add_le` (subadditivity), `signedWeight_natAbs_sum_le`, and `nafDigit`/`exists_naf`.
- `NormalityChecker.HigherOrderTower.OrderNormal b L x`. Simple normality in base 2<sup>*L*</sup> is `OrderNormal (2^L) 1 x`.
- `NormalityChecker.SimpleNormalityKernel.wordAt`, `wordFreq`, `digitFreq`.

**Proposed module** `NormalityChecker/CarryCoupledFloor.lean` (declaration names are suggestions):

```lean
namespace NormalityChecker.CarryCoupledFloor

/-! ## Part A — finite automaton (kernel, `decide`/induction only) -/

/-- Signed digit produced by reading bit `b` while the carry moves `c → c'`. -/
def stepDigit (b c c' : Fin 2) : ℤ := (b : ℤ) + (c' : ℤ) - 2 * (c : ℤ)

/-- Minimal-cost pair `(v₀, v₁)` (free start carry) after reading a bit list MSB-first. -/
def costVec : List (Fin 2) → ℕ × ℕ   -- foldl with the two update rules of §4.3

/-- `hL L w` = minimal block weight of the `L`-bit word `w` over both boundary carries. -/
def hL (L w : ℕ) : ℕ := let v := costVec (bitsMSB L w); min v.1 v.2

theorem costVec_diff_le_one (u : List (Fin 2)) :
    (costVec u).1 ≤ (costVec u).2 + 1 ∧ (costVec u).2 ≤ (costVec u).1 + 1

/-- Exact counting identity (the integer form of the floor). -/
theorem nine_mul_sum_hL (L : ℕ) :
    9 * (∑ w ∈ Finset.range (2 ^ L), (hL L w : ℤ))
      = 3 * L * 2 ^ L - 2 ^ (L + 1) + 2 * (-1) ^ L

/-- Rational closed form `m₁^{(2^L)}`. -/
def m1 (L : ℕ) : ℚ := 1 / 3 - (2 + (-1 / 2 : ℚ) ^ (L - 1)) / (9 * L)
theorem avg_hL_eq_m1 {L : ℕ} (hL1 : 1 ≤ L) :
    ((∑ w ∈ Finset.range (2 ^ L), (hL L w : ℚ)) / (L * 2 ^ L)) = m1 L
theorem m1_seven : m1 7 = 135 / 448   -- norm_num
theorem m1_eight : m1 8 = 313 / 1024  -- norm_num

/-- Optional cross-check (all L): the four-option NAF identity (§4.2). -/
theorem hL_eq_min_signedWeight {L w : ℕ} (hw : w < 2 ^ L) :
    hL L w = min (min (signedWeight w) (signedWeight (w + 1)))
                 (min (signedWeight (2 ^ L - w)) (signedWeight (2 ^ L - 1 - w)))

/-! ## Part B — carry lemma (real analysis, short) -/

/-- Admissible signed binary representation of `x` (digits indexed from 1). -/
def Admissible (s : ℕ → ℤ) (x : ℝ) : Prop :=
  (∀ n, |s n| ≤ 1) ∧ HasSum (fun n => (s (n + 1) : ℝ) / 2 ^ (n + 1)) x

def NonDyadic (x : ℝ) : Prop := ∀ (n : ℕ) (a : ℤ), x ≠ a / 2 ^ n

/-- `c n := signedPrefix s n - ⌊2^n x⌋ ∈ {0,1}` for non-dyadic `x ∈ (0,1)`. -/
theorem carry_mem {x : ℝ} (h0 : 0 < x) (h1 : x < 1) (hnd : NonDyadic x)
    {s : ℕ → ℤ} (hs : Admissible s x) (n : ℕ) :
    signedPrefix s n - ⌊(2 : ℝ) ^ n * x⌋ = 0 ∨ signedPrefix s n - ⌊(2 : ℝ) ^ n * x⌋ = 1

/-! ## Part C — block lower bound and the nonnormality criterion -/

theorem blockWeight_ge (…) (M : ℕ) :
    (∑ r ∈ Finset.range M, hL L (wordAt (2 ^ L) 1 x r))
      ≤ ∑ n ∈ Finset.range (L * M), |s (n + 1)|

/-- Main criterion (stated without `limsup` on ℝ to keep it kernel-friendly). -/
theorem not_simplyNormal_of_eventually_light {x : ℝ} {L : ℕ} (hL1 : 1 ≤ L)
    (h0 : 0 < x) (h1 : x < 1) {δ : ℚ} (hδ : 0 < δ)
    (hlight : ∀ᶠ N in Filter.atTop, ∃ s, Admissible s x ∧
        (∑ n ∈ Finset.range N, |s (n + 1)| : ℚ) ≤ (m1 L - δ) * N) :
    ¬ OrderNormal (2 ^ L) 1 x
-- (dyadic `x` is handled separately: dyadic ⇒ ¬ OrderNormal, no Borwein needed)

/-! ## Part D — sharpness (finite certificates, optional) -/
-- For 2 ≤ L ≤ 8: an explicit cycle `cycL : List (Fin (2^L) × Fin 2 × Fin 2)` checked by `decide`
-- (balanced, every digit once, closed at carry 0, total cost = L·2^L·m1 L), plus a generic
-- `closedWalk_concat_admissible` lemma. Irrationality is not needed for "attained by a simply
-- normal number"; simple normality already excludes dyadics.
```

**Application layer (separate, lower priority).** "*E*<sub>+</sub>(8) is simply nonnormal in base 256" needs:
- (i) the transfer lemma *w̄*<sub>±</sub>(*E*<sub>+</sub>(2<sup>*k*</sup>)) ≤ *W*<sub>+</sub>/*k* (§4.6). This is feasible with the existing `NafGeometricTransfer` subadditivity lemmas;
- (ii) the bound *W*<sub>+</sub> ≤ 0.9082147, an Euler product with explicit tails. This is substantial and is best left as a Python-certified external numerical input under the `Lean-supported paper proof` label.

Suggested evidence labels:
- Parts A–C: `Kernel-verified` once built.
- Part D for *L* ≤ 8: `Kernel-verified` (finite).
- Base-256 for *E*<sub>+</sub>(8): `Lean-supported paper proof` until (ii) is formalized.

**C4.1 companion (optional, easy).** Both parts are pure Finset algebra over `ℤ` sequences:
- `signed_carry_conservation`: Σ<sub>*n*<*N*</sub>\|*q*<sub>*n*</sub>\| ≤ Σ\|*C*\| + *A*<sub>*N*</sub> + \|*q*<sub>*N*</sub>\| − \|*q*<sub>0</sub>\| from 2*q*<sub>*n*−1</sub> = *C*(*n*) + *q*<sub>*n*</sub> − *a*′<sub>*n*</sub>;
- `exp_carry_growth`: the per-window odd-doubling lemma plus a disjoint-window sum.

Neither needs real analysis once *q*, *a*′ are taken as integer sequences satisfying the recurrence. C4.2 itself, with its sieve and tilted local limit, is **not** a realistic Lean target in this phase.

---

## 6. Registry fidelity (`GF-51`)

- The statement's item (3) matches the note and the certified values: *k*<sub>req</sub> ≤ 24.75247, ≥ 4.36 × 10<sup>−5</sup>, *k*<sub>0</sub> = 25, slashing 3.05 × 10<sup>10</sup> by more than 1.2 × 10<sup>9</sup> (3.05 × 10<sup>10</sup>/25 = 1.22 × 10<sup>9</sup>), base 256 sharp at *L* = 8, bases 4 and 8 for *k* ≥ 4. ✓
- `inputs` correctly lists the 2-D Selberg upper-bound sieve as C4.2's only external input and marks C4.1 and C4.3 as zero-external. See m3 for the citation precision and m12 for Borwein, which is not needed.
- `scope` correctly keeps simple normality and *D*<sup>+</sup> < 1 for *E*<sub>+</sub>(8) open, and correctly states that the review is "not human peer review". ✓
- `related` should add `GF-40` (m14).
- No benchmark status change is implied or warranted. C4.2 and C4.3 concern *E*<sub>+</sub>(2<sup>*k*</sup>) for *k* ≥ 25 and *E*<sub>+</sub>(8) in base 256, neither of which is a `BC-*` roster constant at the relevant status level. This audit is cross-model review only.

---

## 7. Reproduction log

| Check | Result |
|---|---|
| `python -B scripts/phase26_mesoscopic_carries.py` (Windows, CPython 3.13.13) | Exit 0, about 7 s. `ALL CHECKS PASSED: 24497 [exact] + 2828 [encl] = 27325 zero-float theorem checks (plus 3 [finite] prefix measurements).` §5 prints *k*<sub>req</sub> ≤ 24.75247, *k*<sub>0</sub> = 25, *W*<sub>+</sub> ∈ [0.908065, 0.908215], *m*<sub>1</sub><sup>(128)</sup> = 0.301339, *m*<sub>1</sub><sup>(256)</sup> = 0.305664. |
| In-memory instrumentation of `run_section_5` | Exact certified eff = 1.0562264, *p*<sub>sm</sub> = 0.00065826, *p*<sub>*W*</sub> = 0.04708208, *k*<sub>req</sub> = 24.7524662, gap = 4.366998 × 10<sup>−5</sup>. |
| Independent σ<sub>2</sub> / eff / *R*<sub>*i*</sub> / *p*<sub>sm</sub> (float) | eff = 1.0533915, all *f*<sub>*i*</sub> and *R*<sub>*i*</sub> monotone, *p*<sub>sm</sub> = 0.00065826. |
| *p*<sub>*W*</sub> bracket (120,000-bin lower and upper Riemann) | [0.0442755, 0.0442847]. |
| *C*<sub>*U*,+</sub> (Euler product to 2 × 10<sup>6</sup>) | 1.2203097. |
| C4.1 falsification sweep (600 exact cases) | 0 violations. |
| C4.3 brute force (*L* ≤ 10 per word; *L* ≤ 18 averages; absorbing lemma *L* ≤ 7 exhaustive) | All agree with the closed form. |
| C4.3 Eulerian witnesses, opposite tie rule, *L* = 2…12 | All balanced and connected. Exact representation identity holds; cycle weight = *L*·2<sup>*L*</sup>·*m*<sub>1</sub>. |
| *W*<sub>+</sub> independent (float pmf) | 0.908182, inside the certified enclosure. |

> **Reminder.** This is a cross-model audit by a language model. It is not independent human peer review, and it must not be cited as such. Benchmark statuses may change only through registered results or named published theorems, never through this review.
