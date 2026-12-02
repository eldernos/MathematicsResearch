# Phase 39 · Wave I · Track B (independent): stationary arc optimisation, carry bounds and local entropy for *E*(4) and *E*(2<sup>*k*</sup>)

Agent `W1-B-Sonnet` (Claude Sonnet 5.5), base commit `62524d8`. Repaired against the cross-provider referee report [r1-sonnet-tracks-sol.md](reviews/r1-sonnet-tracks-sol.md) (findings `B-C1`–`B-m2`).
Verifier: [`scripts/phase39_ordinary_stationary_sonnet.py`](../../scripts/phase39_ordinary_stationary_sonnet.py), pure standard library, exact `Fraction` and integer arithmetic in every certificate calculation (the only clock reading is an integer nanosecond counter for the timing line), AST zero-float audit, `python -B` exit 0 in about 10 s.

**Disclaimer.** This note is a cross-model research product. **Cross-model review is not independent human peer review.** No benchmark, registry entry, atlas row or README claim is changed by it. Every number below is either an exact rational computation from the embedded External input (the Phase 38 certificate, replayed from its rounded-down table `CERT`) or an elementary paper argument; nothing here is a Lean theorem.

## 0. Summary of findings

Notation. *E*(2<sup>*k*</sup>) = Σ<sub>*n*≥1</sub> (2<sup>*kn*</sup> − 1)<sup>−1</sup>, *k* = 2, 3, 4. The binary digit sequence has density *f*<sub>1</sub> of ones. *ρ* = *C*/*k* where *C* = lim (1/*N*) Σ s<sub>2</sub>(τ(*n*)) ∈ [1.339103, 1.339116] (Phase 24). *O<sub>G</sub>* are the Phase 38 certified raw-occupancy floors (width *G*), embedded as `CERT`, rounded down to 10<sup>−12</sup>.

| # | Finding | Label |
|---|---------|-------|
| F1 | Phase 38's radial floors (*r*+1)*s*\* are the exact optimum of the multi-width run-mass LP: simultaneous capped zero-run floors at several widths give **nothing beyond the best single width** *G*\*. | Paper proof + Finite certificate |
| F2 | The arc test applied to floors (*r*+1)/*n* returns the periodic discrepancy *D<sub>n</sub>* of the single-one orbit of period *n* to within 3·10<sup>−5</sup> for **20 ≤ *n* ≤ 60 (the tested range; no larger range is claimed)**, and below 10<sup>−10</sup> at 44 ≤ *n* ≤ 60. | Finite certificate |
| F3 | Digit-level witnesses: explicit measures (verified primal feasibility) with *D*(μ) = 0.8789963298, 0.8219643353, 0.8056531597 sit below Phase 38's *D*⁺ bounds by 2.9·10<sup>−11</sup>, 1.9·10<sup>−6</sup>, 7.6·10<sup>−6</sup> (E(4), E(8), E(16)). This is a **bracket** [*D*(μ), Phase 38 bound], not a certified optimum. | Finite certificate |
| F4 | Raw-level barriers: genuine periodic **superperiod** witnesses (each ergodic component has raw mean exactly *ρ*, certified *O<sub>G</sub>* holds on the mixture) with *D* ≥ **0.870921**, **0.810297**, **0.790303** (ε = 10<sup>−5</sup>; the LP limits as ε→0 are 0.870930, 0.810306, 0.790312). Hence from 𝓘 alone **E(4) < 0.85 and E(8) < 0.80 are impossible**; E(16) < 0.80 is not excluded (window [0.7903, 0.8057]). | Finite certificate |
| F5 | No floor on *f*<sub>11</sub>, *f*<sub>101</sub>, *f*<sub>000</sub> follows from 𝓘: the periodic 001 carry model is a **full-𝓘 witness** with *f*<sub>11</sub> = *f*<sub>101</sub> = *f*<sub>000</sub> = 0 for all three *k*. Word floors that would be **necessary** to reach 0.85 / 0.80 are tabulated in §5 (explicit witnesses; no maximality claim). | Finite certificate |
| F6 | B3: *f*<sub>1</sub> = *ρ* − *c̄* exactly; certified floors give *c̄* ≤ *C*<sub>up</sub>/*k* − *s*\* ≤ **0.647120, 0.407861, 0.290831** (rounded up). For *k* ≥ 3 the upper prefix frequency of ones is at most *C*/*k* < 1/2; this re-derives [GF-36](../../docs/results.md#gf-36). For *k* = 2 simple normality is *c̄* = *κ*<sub>\*</sub> = (*C* − 1)/2, and full-𝓘 zero-entropy witnesses exist at *f*<sub>1</sub> = 2/3, 1/2, 1/3. | Paper proof + Finite certificate |
| F7 | B4: no condition of the form "finitely many bounded-window expectations on a finite alphabet lie in prescribed intervals" yields *h* > 0: a finite mixture of periodic orbit measures (cycle decomposition of the rational circulation) satisfies it exactly. The de Bruijn orbits *B*(2,*m*) are the single-orbit instance. | Paper proof + Finite certificate |

Not established. No unconditional improvement of Phase 38's *D*⁺ upper bounds, no *dim*<sub>FS</sub> > 0 for *E*(4), and no floor on *f*<sub>11</sub>, *f*<sub>101</sub>, *f*<sub>000</sub> from existing certificates. These are **Open**.

## 1. Setting and information set

For a stationary joint process (*R<sub>j</sub>*, *c<sub>j</sub>*, *d<sub>j</sub>*) over binary positions: *d<sub>j</sub>* ∈ {0,1} digits, *c<sub>j</sub>* ∈ ℤ<sub>≥0</sub> carries, *R<sub>j</sub>* ∈ ℤ<sub>≥0</sub> raw column sums, with

```math
R_j + c_j = d_j + 2 c_{j-1}.
```

Taking expectations (for integrable *R*; if only bounded-mean raw tails are assumed, tightness and the truncated recurrence force *c<sub>j</sub>* ≤ Σ<sub>*i*≥1</sub> 2<sup>−*i*</sup>*R*<sub>*j*+*i*</sub> and hence integrability of *c*), **E***R* = *f*<sub>1</sub> + *c̄* where *c̄* = **E***c*. Per ergodic component **E***R* = *ρ* = *C*/*k*.

*Information set* 𝓘 (what Phase 38 and this note allow a proof to use): (i) the identity above, with the stated ranges; (ii) **E***R* = *ρ* **on each ergodic component**, *C* ∈ [*C*<sub>lo</sub>, *C*<sub>up</sub>] = [1.339103, 1.339116]; (iii) at mixture level, the unoccupied density unocc<sub>*G*</sub> (density of cuts *j* with *R*<sub>*j*+1</sub> = … = *R*<sub>*j*+*G*</sub> = 0) is at most 1 − *O<sub>G</sub>* for every certified width *G*.

*Barrier principle.* If an explicit invariant measure satisfies 𝓘 for some admissible *C* ∈ [*C*<sub>lo</sub>, *C*<sub>up</sub>] and has circular-arc excess ≥ *t*, then no proof that uses only 𝓘 can show *D*⁺ < *t*. The raw-level witnesses below use *C* = *C*<sub>lo</sub> as one admissible value of *C*; no monotonicity in *ρ* is needed (the two-variant lift family is *not* monotone in *ρ* when its upper variant jumps). The digit-level witnesses use *C*<sub>up</sub> in *σ<sub>G</sub>*, the weakest digit constraint.

Digit-level reduction (from Phase 36–38, reused): with *N<sub>g</sub>* = μ[0<sup>*g*</sup>1] (nonincreasing in *g*), the run-mass *S<sub>G</sub>* = Σ<sub>1≤*g*<*G*</sub> *N<sub>g</sub>* satisfies

```math
S_G \ge \sigma_G = O_G - C/k .
```

## 2. B2: the multi-width LP and its exact dual

**Theorem 1 (hull theorem; Paper proof, verified for the three profiles).** Let *s*<sub>\*</sub> = max<sub>*G*</sub> *σ<sub>G</sub>*/(*G*−1), attained at *G*\*. For every nonincreasing (*N<sub>g</sub>*) with *S<sub>G</sub>* ≥ *σ<sub>G</sub>* for all *G* and every 1 ≤ *r* ≤ *G*\*−2,

```math
N_1 + \sum_{g\le r} N_g \;\ge\; (r+1)\, s_* .
```

*Dual certificate.* Write *N* = Σ<sub>*m*</sub> λ<sub>*m*</sub> 1[*g* ≤ *m*], λ<sub>*m*</sub> ≥ 0. Both sides are linear in λ, so it suffices to test the rays *m* = 1, …, *G*\*−1: there *N*<sub>1</sub> + Σ<sub>*g*≤*r*</sub> *N<sub>g</sub>* = 1 + min(*r*,*m*) and *S*<sub>*G*\*</sub> = *m*, and 1 + min(*r*,*m*) ≥ (*r*+1)*m*/(*G*\*−1). The script checks this for all (*r*,*m*). Other widths enter only through *s*<sub>\*</sub>.

*Primal attainment.* Mix single-one orbits of periods *n*<sub>1</sub> = ⌈1/*s*<sub>\*</sub>⌉ − 1 and *n*<sub>1</sub> + 1 so that the run-mass density is *s*<sub>\*</sub>. The script verifies *S<sub>G</sub>* ≥ *σ<sub>G</sub>* at **every** certified width and equality *b<sub>r</sub>* = (*r*+1)*s*<sub>\*</sub> for *r* = 1..8.

| *E*(2<sup>*k*</sup>) | *G*\* | *s*<sub>\*</sub> | 1/*s*<sub>\*</sub> | attaining periods |
|---|---|---|---|---|
| *E*(4) | 13 | 0.022438417 | 44.566 | 44, 45 |
| *E*(8) | 11 | 0.038511887 | 25.966 | 25, 26 |
| *E*(16) | 10 | 0.043948941 | 22.754 | 22, 23 |

Consequence: simultaneous multi-width capped zero-run floors are redundant. Double counting cannot arise because only one width is active. To beat Phase 38 one must add a constraint of a different kind (§5) or use the carry structure (§3). The table is replayed from the embedded rounded-down Phase 38 certificate `CERT`; it does not independently re-establish the arithmetic floors *O<sub>G</sub>*.

**Theorem 2 (sharpness of the arc test; Finite certificate, tested range 20 ≤ *n* ≤ 60).** Re-deriving the Phase 37 §3 short-arc test (chain lengths (2<sup>*H*−1</sup>−1)/2<sup>*H*+*r*</sup>, exclusions *e*(*H*,*r*), *D*⁺ ≤ 1 − gap), floors (*r*+1)/*n* give a bound that exceeds the exact extreme-arc discrepancy *D<sub>n</sub>* of the period-*n* single-one orbit by less than 2<sup>−*n*/2</sup> **for every tested 20 ≤ *n* ≤ 60** (maximum observed excess 3.0·10<sup>−5</sup> at *n* = 20; 5.8·10<sup>−11</sup> at *n* = 44). No statement is made for *n* > 60. Examples: *D*<sub>34</sub> = 0.851103, *D*<sub>44</sub> = 0.877841, *D*<sub>45</sub> = 0.879861.

**Theorem 3 (digit-level witnesses and the bracket; Finite certificate).** Exact two-phase rational simplex over mixtures of single-one orbits (periods in the ranges stored in `DIGIT_DATA`), constraints *S<sub>G</sub>* ≥ *σ<sub>G</sub>* at all certified widths, objective the anchored excess at the single phase *y* = 2<sup>*j*</sup>/(2<sup>*n*<sub>0</sub></sup>−1). The script **asserts primal feasibility** of each reported measure (weights nonnegative with sum 1, *S<sub>G</sub>* ≥ *σ<sub>G</sub>* at every certified width) and evaluates its exact arc discrepancy *D*(μ):

| | witness *D*(μ) (equal to its anchored excess here) | Phase 38 bound | Phase 38 − witness |
|---|---|---|---|
| *E*(4) | 0.8789963297783 | 0.8789963298075 | 2.9·10<sup>−11</sup> |
| *E*(8) | 0.8219643352764 | 0.8219662444878 | 1.9·10<sup>−6</sup> |
| *E*(16) | 0.8056531597121 | 0.8056608040079 | 7.6·10<sup>−6</sup> |

The anchored LP maximises the excess at **one selected endpoint within a restricted period range** (the period ranges are active: the supports touch the range ends 70, 60, 50), and the supremum over all arcs is evaluated afterwards. So these are verified **witnesses**: the **sharpest *D*⁺ obtainable from the digit-level floors *σ<sub>G</sub>* alone lies in [*D*(μ), Phase 38 bound]**, a bracket of the stated widths. No certified optimum over all admissible measures is claimed, no dual is emitted (a dual would be needed only to report an exact optimum of the restricted anchored objective), and **no attribution of the residual gap to the arc test's chain depth is made**.

**Theorem 4 (thresholds; Finite certificate).** Let the proved run-mass slope be *s*. The arc-test bound is a continuous function of *s*, so the strict verdict "the arc test proves *D*⁺ < target" holds for *s* > *s*<sub>crit</sub> and fails for *s* < *s*<sub>crit</sub>; the script brackets *s*<sub>crit</sub> by exact bisection (width 2<sup>−60</sup>). The reported sufficiency numbers are **upper brackets** for *s*<sub>crit</sub>: *s*<sub>crit</sub> ∈ [1/34, 0.0296876] for target 0.85 and *s*<sub>crit</sub> ∈ [1/22, 0.0458385] for target 0.80. The lower ends come from necessity: *D*<sub>34</sub> ≥ 0.85 > *D<sub>n</sub>* for every period 6 ≤ *n* ≤ 33 (checked exactly; periods below 6 are not tested), and *D*<sub>22</sub> ≥ 0.80 > *D<sub>n</sub>* for 6 ≤ *n* ≤ 21. Compare the certified slopes:

| | certified *s*\* | needed for <0.85 | needed for <0.80 |
|---|---|---|---|
| *E*(4) | 0.022438 | ≈0.0297 (+32%) | ≈0.0458 (+104%) |
| *E*(8) | 0.038512 | already <0.85 (0.8220) | ≈0.0458 (+19%) |
| *E*(16) | 0.043949 | already <0.85 | ≈0.0458 (+4.3%) |

The "single-one periodic orbit bottleneck" is exactly 1/(2<sup>*n*</sup>−1) with *n* = 34 (target 0.85) and *n* = 22 (target 0.80).

## 3. What the occupancy data can and cannot give (B2, raw level)

Phase 38 discards the creation/waste terms in the occupancy identity (a carry cut that turns on at a one has *R* = 0 and *c* = 1; creation is avoided only by clustered ones such as 11 and 101). Keeping them, with per-component raw mean exactly *ρ*, strictly strengthens the information.

**Lemma 5 (monotonicity in the carry length; Finite certificate for the checked range, elementary in general).** For the word 0<sup>*n*−1</sup>1 with *a* active carry cuts starting at the one, the unoccupied *count* (cuts with ≥ *G* raw-zero columns after them) is max(0, *n*−*a*−*G*+1) for *a* ≥ 1 and max(0, *n*−*G*) for *a* = 0; the **density** is this count divided by *n*. It is nonincreasing in *a* (for *a* ≥ 1). The script verifies this exactly for *n* ∈ {12, 20, 31}, *G* ∈ {3, 6, 9} and all *a*. Monotonicity in *a* does not give monotonicity of a two-variant mixture in *ρ*, and none is used.

**Superperiod construction (B-C1; Paper proof + Finite certificate).** For each displayed period *n* the earlier "product of mixtures" put the two carry variants (*a* = 0 and *a*<sub>hi</sub> = max(⌈*ρn* − 1⌉, 1)) in two different ergodic components with means 1/*n* and (1 + *a*<sub>hi</sub>)/*n*; their mixture has mean *ρ* but 𝓘(ii) requires *ρ* on **each** ergodic component. The repair places the two variants in two consecutive stretches of **one** periodic superperiod, in exactly their rational proportions θ : 1 − θ (θ = *u*/*v* with *u* cycles of *a* = 0 followed by *v* − *u* cycles of *a*<sub>hi</sub>, repeated by a multiplier *r*), leaving the digit word 0<sup>*n*−1</sup>1 unchanged. With the one digit at offset 0 of each cycle, the carry cuts of a cycle with *a* cuts sit at offsets 0, …, *a* − 1 and the occupied offsets are {0} for *a* = 0 and {1, …, *a*} for *a* ≥ 1, so each variant completes its carry inside its own cycle and the superperiod is a single ergodic component with raw mean (*P*(1 + 0) + *Q*(1 + *a*<sub>hi</sub>))/(*n*(*P* + *Q*)) = *ρ* exactly. The zero gap between cycles gains or loses at most one cut at each of the two changes of variant (closed form checked against explicit cyclic raw sequences in 480 cases), so the unoccupied density at each *G* is at most its old two-variant average plus 2/*T*, *T* the superperiod length.

*Restoring slack.* Add a rational weight ε > 0 of a periodic model with mean *ρ* and **zero** unoccupied density at all certified widths: repeat the digits 001 and turn on one block of exactly (*ρ* − 1/3)*T* carry cuts starting at a one (the period *T* clears the rational denominator; *T* = 6·10<sup>6</sup>, 3·10<sup>6</sup>, 12·10<sup>6</sup> for *k* = 2, 3, 4). Raw values are *R* = *d* + 1 ≥ 1 inside the block except *R* = 0 at its first one, and *R* ≥ 2 at its end, so the longest raw void is 3 (the void straddling the start of the block; verified for every *T* = 3*M*, 3 ≤ *M* ≤ 8, and 1 ≤ *m* ≤ *T* − 6, with the structure independent of *T* and *m*). Every certified width is ≥ 5, so this model has unocc<sub>*G*</sub> = 0 for every certified *G*. Choose the multiplier *r* so that 2/*T* ≤ ε·min<sub>*G*</sub>(1 − *O<sub>G</sub>*) for every lift; then the mixture (1 − ε)·(lifts with the LP weights) + ε·(001 model) satisfies every certified occupancy bound exactly (verified for each *G*), every ergodic component has raw mean *ρ*, and the anchored excess drops by at most 2ε.

**Theorem 6 (raw-level barriers; Finite certificate).** Exact LP over mixtures of the single-one lifts with the certified *O<sub>G</sub>* imposed on the mixture gives the limit values below; the genuine superperiod witnesses with ε = 10<sup>−5</sup> are re-verified (weights sum to 1, every unocc constraint with the exact superperiod counts, per-component raw mean exactly *ρ*, anchored excess ≥ LP value − 2ε, exact arc discrepancy of the support at least the excess):

| | LP limit value (ε → 0) | exact *D*(μ<sub>LP</sub>) | witness *D*(μ<sub>ε</sub>), ε = 10<sup>−5</sup> | Phase 38 bound | LP support periods |
|---|---|---|---|---|---|
| *E*(4) | 0.870930510 | 0.870930510 | **0.870921488** | 0.878996330 | 34–61 (10 words) |
| *E*(8) | 0.810305741 | 0.810305749 | **0.810297021** | 0.821966245 | 18, 25, 27 |
| *E*(16) | 0.790312365 | 0.790312365 | **0.790303837** | 0.805660805 | 12–36 (7 words) |

The displayed barriers are limits of valid witnesses: ε = 10<sup>−5</sup> already preserves the strict exclusions at 0.85 and 0.80. Conclusions, each within the information set 𝓘:

* *E*(4) < 0.85 cannot be proved from 𝓘 (witness 0.87092 > 0.85). The sharpest *D*⁺ obtainable from 𝓘 lies in [0.870921, 0.878996]; the upper endpoint is not improved here.
* *E*(8) < 0.80 cannot be proved from 𝓘 (witness 0.81029 > 0.80). Range [0.810297, 0.821966].
* *E*(16) < 0.80 is **not** excluded: range [0.790303, 0.805661] straddles 0.80. Closing it needs either a sharper upper analysis or a new stationary constraint; I have not found either.

Caveat on scope: the witness family (single-one digit words, two carry variants, plus the ε-model) is restricted, so these are lower bounds on the sharpest provable *D*⁺, not the exact raw-level optimum. No claim of an exact attainable lifted optimum is made.

## 4. Why no f<sub>11</sub>, f<sub>101</sub> or f<sub>000</sub> floor follows from the occupancy data (F5)

The Theorem 6 witnesses consist, up to the ε-model, of words 0<sup>*n*−1</sup>1, with *f*<sub>11</sub> = *f*<sub>101</sub> = 0; a large *f*<sub>000</sub> ≈ 1 − 3/*n* in that model cannot by itself establish the absence of a positive floor on *f*<sub>000</sub>. The cleaner statement uses **full-𝓘 witnesses**: the periodic 001 carry model above (digits 001, one block of (*ρ* − 1/3)*T* carry cuts started at a one) has *R* ≥ 0, **E***R* = *ρ* exactly, unocc<sub>*G*</sub> = 0 at every certified width, and *f*<sub>000</sub> = *f*<sub>11</sub> = *f*<sub>101</sub> = 0, for all three *k*. Hence **no inequality *f*<sub>11</sub> ≥ ε, *f*<sub>101</sub> ≥ ε or *f*<sub>000</sub> ≥ ε with ε > 0 is derivable from 𝓘**; any such floor is new arithmetic input. An *upper* bound on *f*<sub>000</sub> or on long-run mass would be informative, but none is available here (Open).

## 5. Word floors that would suffice: necessity side (B2)

**Theorem 7 (necessity of word floors; Finite certificate, explicit witnesses only).** For each row there is an explicit mixture of a single-one orbit (period *n*<sub>A</sub>) and a word orbit (0<sup>*n*<sub>B</sub>−2</sup>11 or 0<sup>*n*<sub>B</sub>−3</sup>101, weight *w*) that satisfies *S<sub>G</sub>* ≥ *σ<sub>G</sub>* at every certified width, has μ[*word*] ≥ *v* **for that specific word** (a floor on the word 110 is not a general lower bound on the frequency of 11), and has an anchored arc excess ≥ the target. Hence a proof of *D*⁺ < target from the run-mass floors plus a floor μ[*word*] ≥ *v*′ needs *v*′ > *v*:

| | target | μ[110] must exceed | μ[101] must exceed | witness excess (110 / 101) |
|---|---|---|---|---|
| *E*(4) | 0.85 | 0.0125 | 0.0125 | 0.853977 / 0.850344 |
| *E*(4) | 0.80 | 0.0300 | 0.0250 | 0.802447 / 0.810937 |
| *E*(8) | 0.80 | 0.0100 | 0.0075 | 0.801944 / 0.801465 |
| *E*(16) | 0.80 | 0.0025 | 989533103/(13·88281250000) ≈ 0.000830 | 0.800568 / 0.803353 |

The floors *v* are those of the stored witnesses. **No search or infeasibility check shows that any *v* is maximal or that an unrestricted threshold lies within any distance of it**; the earlier "grid of step 1/400 / threshold within 1/400" claim is deleted. The *E*(16) 101 value is the exact weight-derived floor *w*/13 of its stored witness (not a zero floor). The conditions are **necessary** only. I did not prove a matching sufficiency lemma converting a word floor into improved phase-norm floors, so whether the arc test reaches the target at these thresholds is **Open**. In the pure single-one regime every one of these floors is at most a few percent; they quantify "the single-one orbit is the bottleneck": the first additional constraint that matters is a clustering floor of order 10<sup>−2</sup> on 110 or 101.

## 6. B3: carry bounds

**Theorem 8 (identity; Paper proof; re-derives GF-36).** *f*<sub>1</sub> = *ρ* − *c̄*. Hence:

* *c̄* ≤ *C*<sub>up</sub>/*k* − *s*<sub>\*</sub> (from *f*<sub>1</sub> ≥ *N*<sub>1</sub> ≥ *S*<sub>*G*\*</sub>/(*G*\*−1) ≥ *s*<sub>\*</sub>, where *s*<sub>\*</sub> is computed from *σ<sub>G</sub>* with *C*<sub>up</sub> and the true *C* ≤ *C*<sub>up</sub>): *E*(4): *c̄* ≤ 0.647120; *E*(8): ≤ 0.407861; *E*(16): ≤ 0.290831 (unrounded 0.6471195824…, 0.4078601123…, 0.2908300582…, rounded **upward**). The **upper** end of the mean enclosure is used for an upper bound on *c̄*; *C*<sub>lo</sub> is reserved for constructed models.
* Within the lift family (§3), the smallest reachable digit density is *f*<sub>1</sub> = 0.024455, 0.042398, 0.049057 (LP limit values; the superperiod witnesses reach them up to ε) versus *s*<sub>\*</sub> = 0.022438, 0.038512, 0.043949. Whether the raw-level identity forces a larger floor than *s*<sub>\*</sub> in general is Open; the lift family only shows the digit-level floor is not attained at raw level within that family.
* *k* ≥ 3: *c̄* ≥ 0 gives *f*<sub>1</sub> ≤ *ρ* = *C*/*k* < 0.4464 < 1/2 for the upper prefix frequency of ones (unless the existence of a digit density has been established, in the actual-orbit corollary refer to the upper prefix frequency), so simple normality in base 2 fails for *E*(8) and *E*(16). **This is a rederivation of [GF-36](../../docs/results.md#gf-36)**: Phase 24 ([dense-digit-mass-and-lambert.md](../phase24/dense-digit-mass-and-lambert.md)) already gives the sharper *C*<sub>true</sub>/*k* limsup bound by paper proof and finite certificate, and `DigitMassTransfer.erdosBorwein_two_pow_not_simplyNormal` kernel-verifies the base-2 conclusion for every *k* ≥ 3 with the weaker mean bound. Nothing here is a new priority claim, and the status of *E*(4) (*k* = 2) is unchanged and **Open**.
* *k* = 2: simple normality ⇔ *c̄* = *κ*<sub>\*</sub> = *ρ* − 1/2 = (*C* − 1)/2 ∈ [0.169551, 0.169558]. There is no stationary inequality in 𝓘 pushing *c̄* to *κ*<sub>\*</sub> from either side.

**Full-𝓘 witnesses (Finite certificate, exact).** Each is a periodic digit pattern with a single block of exactly (*ρ* − *f*<sub>1</sub>)*T* carry cuts activated at a one; the script clears the denominator in the superperiod, verifies *R* ≥ 0 and **E***R* = *ρ* = *C*<sub>lo</sub>/*k* exactly, and checks the longest raw void across the two ends of the block (at most 3, shorter than every certified width ≥ 5), so unocc<sub>*G*</sub> = 0 at every certified *G*: all three are full-𝓘 witnesses of entropy 0.

| *k* | digits | *f*<sub>1</sub> | block of *m* cuts in period *T* | role |
|---|---|---|---|---|
| 2 | 011 | 2/3 | 17309 in 6·10<sup>6</sup> | *c̄* < *κ*<sub>\*</sub> (*f*<sub>1</sub> > 1/2) |
| 2 | 01 | 1/2 | 339103 in 2·10<sup>6</sup> | **simply normal, *c̄* = *κ*<sub>\*</sub> exactly** |
| 2 | 001 | 1/3 | 2017309 in 6·10<sup>6</sup> | *c̄* > *κ*<sub>\*</sub> (*f*<sub>1</sub> < 1/2) |
| 3 | 001 | 1/3 | 339103 in 3·10<sup>6</sup> | *f*<sub>000</sub> = 0 |
| 4 | 001 | 1/3 | 17309 in 12·10<sup>6</sup> | *f*<sub>000</sub> = 0 |

So *c̄* = *κ*<sub>\*</sub> is compatible with zero entropy, and so are *c̄* < *κ*<sub>\*</sub> and *c̄* > *κ*<sub>\*</sub>, each within the full information set. (The previous identity-only checks on particular lifts verified a raw identity for particular *a* without verifying that each listed mean is *ρ* or that the occupancy floors hold; they are not witnesses and are no longer presented as such.)

Positive-density statements: positive lower frequency of every word does **not** imply positive entropy (§7).

## 7. B4: local completed-digit entropy and *dim*<sub>FS</sub>

Recall (Phase 32; External input: Case–Lutz and the BHV finite-state dimension results): *dim*<sub>FS</sub> of a sequence is the minimum over its cluster measures μ of *h*(μ)/log *b*, and entropy is affine on ergodic decompositions. Every cluster measure must therefore have positive entropy, uniformly.

**Theorem 9 (de Bruijn countermodel; Paper proof, Finite certificate for *m* ≤ 10).** For each *m*, the periodic orbit of the binary de Bruijn word *B*(2,*m*) (period 2<sup>*m*</sup>) has every word of length *w* ≤ *m* with frequency exactly 2<sup>−*w*</sup>, the Bernoulli(1/2) value, and exactly 2<sup>*m*</sup> distinct blocks of every length ≥ *m*. Therefore its entropy is ≤ *m* log 2/*j* for all *j* and equals 0.

Consequently, for criteria that take **Bernoulli values of finitely many completed-word statistics** at a fixed finite scale *m*:

| Criterion | Value on *B*(2,*m*) | Verdict |
|---|---|---|
| positive lower frequency of all words of length ≤ *m* | 2<sup>−*w*</sup> | satisfied, *h* = 0 |
| finite-window conditional entropy *H*(*X*<sub>0</sub> \| *w* previous digits), *w* < *m* | log 2 | satisfied, *h* = 0 |
| Rényi-2 collision sums Σ μ[*u*]<sup>2</sup> at length ≤ *m* | 2<sup>−*w*</sup> | satisfied, *h* = 0 |
| local transducer: *d* is a sliding-block image of (*R*, *c*-window) | zero-entropy sources map to zero entropy | gives upper bounds only |
| XOR bridge *h*(*d*) ≥ *h*(*R* mod 2) − *h*(*c* mod 2) | 0 ≥ 0 − 0 | vacuous on this periodic model; both parities have zero entropy rate, so it does **not** refute an application whose *input* is an actual positive entropy rate for raw parity |
| Lebesgue floor μ ≥ *c*λ (⇒ *h* ≥ *c* log 2) | fails for periodic measures | valid but needs full-scale input |

**Theorem 10 (barrier for finite-scale entropy conditions; Paper proof + Finite certificate).** Let 𝒜 be a **finite** alphabet (for the joint process, the finite set of attainable (*R*, *c*, *d*) values; all enforced local rules, such as the carry recurrence, are encoded in the allowed windows) and let 𝒞 be a condition on a shift-invariant measure of the form "finitely many expectations of bounded-window functions (windows of length ≤ *m*) lie in prescribed intervals". If some positive-entropy invariant measure ν satisfies 𝒞 with rational window law, then a **finite mixture of periodic orbit measures, hence of entropy zero,** satisfies 𝒞 too. *Proof.* The length-*m* window law of ν is a rational balanced flow on the order-(*m*−1) de Bruijn graph over 𝒜; clearing denominators gives an integer circulation. Its support can be **disconnected** (take a rational mixture of the point mass at 0<sup>∞</sup> and a Bernoulli stream on {1,2} and prescribe its length-two law on the ternary alphabet: no single periodic orbit has that law), so a single Eulerian circuit need not exist. But an integer circulation decomposes into cycles *C*<sub>*i*</sub> with multiplicities; the mixture of the cycle orbit measures with weights proportional to (length)·(multiplicity) reproduces the law exactly and has entropy 0 (entropy is affine on the decomposition, each periodic measure has entropy 0). Every cycle uses only edges of the support, so the encoded local rules are preserved. The script checks three disconnected rational window laws (including a Markov-chain mixture at window length 3) with 15 cycles in total. A **single** periodic witness needs connected positive-edge support, or slack permitting small bridges. □

*Scope.* The theorem concerns expectations of finitely many bounded-window functions on a finite alphabet at mixture level; it does **not** assert that "every proposed criterion" fails. For arbitrary countable alphabets (unbounded carries) or for constraints imposed separately on each ergodic component (as 𝓘(ii) is), the mixture may violate a per-component constraint, and one must prove a finite reduction or state a finite-support result; that is not done here.

What is true and what remains open:

* The entropy relations *h*(*R*) = *h*(*d*) + *h*(*c* | *d*) and *h*(*d*) ≥ *h*(*R* mod 2) − *h*(*c* mod 2) are quoted from Phase 36 B7 and were not re-derived here. They are relations among entropies and give *h*(*d*) > 0 only when an entropy lower bound for *R* mod 2 beyond *h*(*c*) is supplied. That lower bound is exactly what finite-scale statistics cannot give (Theorems 9, 10).
* A usable route must supply an *infinite-scale* statement. **Exponential growth of the number of possible observed words is still insufficient for measure entropy**, even if asserted at every cluster measure (a measure supported on exponentially many words can still have zero entropy). The proposed injectivity target should be replaced by a **lower bound for block Shannon entropies, or a collision-probability upper bound, under each such measure**; a Lebesgue-type density floor would also serve. None of these is available for *E*(4) from the present data; each is **Open**.
* Sigmund's specification theorem ([Sigmund, *On dynamical systems with the specification property*](https://www.ams.org/journals/tran/1974-190-00/S0002-9947-1974-0352411-X/); External) supports the full-shift example: ergodic full-support zero-entropy measures exist and are dense, so full support or irreducibility alone does not help.

## 8. Reproducibility and evidence labels

Run `python -B scripts/phase39_ordinary_stationary_sonnet.py` (exit 0, about 10 s). It audits its own AST for float literals and `float()`/`complex()` calls, replays the arc test from the embedded rounded `CERT` table (the Phase 38 certificate), checks Theorems 1–10 as described, and prints PASS only if every assertion holds. The exact-arithmetic claim is scoped to the certificate calculations; the timing line uses an integer nanosecond counter.

| Item | Evidence label |
|---|---|
| Certified *O<sub>G</sub>* (rounded down) and *C* interval | External input (Phase 24, 38), replayed from `CERT` |
| Theorem 1, 8, 10 proofs | Paper proof (finite checks as stated) |
| Theorems 2, 3, 4, 6, 7 (exact rational LP, arc tests, explicit measures) | Finite certificate (relative to the External input) |
| Lemma 5, Theorem 9, full-𝓘 witnesses | Paper proof; Finite certificate on the stated ranges |
| Unconditional improvement of Phase 38 bounds; word-floor sufficiency; *dim*<sub>FS</sub> > 0 | Open |

Finite digit statistics are not used anywhere: every computation is over exact periodic invariant measures. Cross-model review is not independent human peer review.
