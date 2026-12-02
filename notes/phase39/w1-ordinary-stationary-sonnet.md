# Phase 39 · Wave I · Track B (independent): stationary arc optimisation, carry bounds and local entropy for *E*(4) and *E*(2<sup>*k*</sup>)

Agent `W1-B-Sonnet` (Claude Sonnet 5.5), base commit `62524d8`.
Verifier: [`scripts/phase39_ordinary_stationary_sonnet.py`](../../scripts/phase39_ordinary_stationary_sonnet.py), pure standard library, exact `Fraction` and integer arithmetic only, AST zero-float audit, `python -B` exit 0 in about 10 s.

**Disclaimer.** This note is a cross-model research product. Cross-model review is not independent human peer review. No benchmark, registry entry, atlas row or README claim is changed by it. Every number below is either a kernel-free exact rational computation from the embedded External input or an elementary paper argument; nothing here is a Lean theorem.

## 0. Summary of findings

Notation. *E*(2<sup>*k*</sup>) = Σ<sub>*n*≥1</sub> (2<sup>*kn*</sup> − 1)<sup>−1</sup>, *k* = 2, 3, 4. The binary digit sequence has density *f*<sub>1</sub> of ones. *ρ* = *C*/*k* where *C* = lim (1/*N*) Σ s<sub>2</sub>(τ(*n*)) ∈ [1.339103, 1.339116] (Phase 24). *O<sub>G</sub>* are the Phase 38 certified raw-occupancy floors (width *G*), embedded as `CERT`, rounded down to 10<sup>−12</sup>.

| # | Finding | Label |
|---|---------|-------|
| F1 | Phase 38's radial floors (*r*+1)*s*\* are the exact optimum of the multi-width run-mass LP: simultaneous capped zero-run floors at several widths give **nothing beyond the best single width** *G*\*. | Paper proof + Finite certificate |
| F2 | The arc test applied to floors (*r*+1)/*n* returns the periodic discrepancy *D<sub>n</sub>* of the single-one orbit of period *n* to within 3·10<sup>−5</sup> (*n* ≥ 20), and below 10<sup>−10</sup> at *n* ≥ 44. | Finite certificate |
| F3 | Digit-level optimum: Phase 38's *D*⁺ bounds are within 2.9·10<sup>−11</sup>, 1.9·10<sup>−6</sup>, 7.6·10<sup>−6</sup> of the exact optimum 0.8789963298, 0.8219643353, 0.8056531597 (E(4), E(8), E(16)). | Finite certificate |
| F4 | Raw-level barriers (stationary carry identity, raw mean *C*/*k* per component, certified *O<sub>G</sub>*): explicit measures with *D* ≥ **0.870930**, **0.810305**, **0.790312**. Hence from *O<sub>G</sub>* alone **E(4) < 0.85 and E(8) < 0.80 are impossible**; E(16) < 0.80 is not excluded (window [0.7903, 0.8057]). | Finite certificate |
| F5 | The barrier measures are mixtures of single-one words: *f*<sub>11</sub> = *f*<sub>101</sub> = 0. So no floor on *f*<sub>11</sub>, *f*<sub>101</sub> follows from the occupancy data. Floors on these words that would be **necessary** to reach 0.85 / 0.80 are tabulated in §6. | Finite certificate |
| F6 | B3: *f*<sub>1</sub> = *ρ* − *c̄* exactly; certified floors give *c̄* ≤ *ρ* − *s*\*. For *k* ≥ 3, *f*<sub>1</sub> ≤ *ρ* < 1/2 (simple nonnormality in base 2 follows from *c̄* ≥ 0). For *k* = 2 simple normality is *c̄* = *κ*<sub>\*</sub> = (*C* − 1)/2 ≈ 0.16955, and zero-entropy models exist on both sides. | Paper proof + Finite certificate |
| F7 | B4: no criterion built from finitely many word frequencies, finite-window conditional entropies, collision sums at fixed scale, or the XOR bridge yields *h* > 0. The de Bruijn orbits *B*(2,*m*) (checked exactly for *m* ≤ 10) satisfy every such criterion with the Bernoulli(1/2) values at scale ≤ *m* and have entropy 0. | Paper proof + Finite certificate |

Not established. No unconditional improvement of Phase 38's *D*⁺ upper bounds, no *dim*<sub>FS</sub> > 0 for *E*(4), and no floor on *f*<sub>11</sub>, *f*<sub>101</sub>, *f*<sub>000</sub> from existing certificates. These are **Open**.

## 1. Setting and information set

For a stationary joint process (*R<sub>j</sub>*, *c<sub>j</sub>*, *d<sub>j</sub>*) over binary positions: *d<sub>j</sub>* ∈ {0,1} digits, *c<sub>j</sub>* ∈ ℤ<sub>≥0</sub> carries, *R<sub>j</sub>* ∈ ℤ<sub>≥0</sub> raw column sums, with

```math
R_j + c_j = d_j + 2 c_{j-1}.
```

Taking expectations, **E***R* = *f*<sub>1</sub> + *c̄* where *c̄* = **E***c*. Per ergodic component **E***R* = *ρ* = *C*/*k*.

*Information set* 𝓘 (what Phase 38 and this note allow a proof to use): (i) the identity above, with the stated ranges; (ii) **E***R* = *ρ* on each ergodic component, *C* ∈ [*C*<sub>lo</sub>, *C*<sub>up</sub>] = [1.339103, 1.339116]; (iii) at mixture level, the unoccupied density unocc<sub>*G*</sub> (density of cuts *j* with *R*<sub>*j*+1</sub> = … = *R*<sub>*j*+*G*</sub> = 0) is at most 1 − *O<sub>G</sub>* for every certified width *G*.

*Barrier principle.* If an explicit invariant measure satisfies 𝓘 and has circular-arc excess ≥ *t*, then no proof that uses only 𝓘 can show *D*⁺ < *t*. Barriers use *C*<sub>lo</sub> for the raw mean (the larger-barrier end; occupancy is monotone in *ρ*, §5) and the weakest digit constraint, *C*<sub>up</sub> in *σ<sub>G</sub>*.

Digit-level reduction (from Phase 36–38, reused): with *N<sub>g</sub>* = μ[0<sup>*g*</sup>1] (nonincreasing in *g*), the run-mass *S<sub>G</sub>* = Σ<sub>*g*<*G*</sub> *N<sub>g</sub>* satisfies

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

Consequence: simultaneous multi-width capped zero-run floors are redundant. Double counting cannot arise because only one width is active. To beat Phase 38 one must add a constraint of a different kind (§6) or use the carry structure (§5).

**Theorem 2 (sharpness of the arc test; Finite certificate).** Re-deriving the Phase 37 §3 short-arc test (chain lengths (2<sup>*H*−1</sup>−1)/2<sup>*H*+*r*</sup>, exclusions *e*(*H*,*r*), *D*⁺ ≤ 1 − gap), floors (*r*+1)/*n* give a bound that exceeds the exact extreme-arc discrepancy *D<sub>n</sub>* of the period-*n* single-one orbit by less than 2<sup>−*n*/2</sup> for 20 ≤ *n* ≤ 60 (maximum observed excess 3.0·10<sup>−5</sup> at *n* = 20; 5.8·10<sup>−11</sup> at *n* = 44). Examples: *D*<sub>34</sub> = 0.851103, *D*<sub>44</sub> = 0.877841, *D*<sub>45</sub> = 0.879861.

**Theorem 3 (digit-level exact optimum; Finite certificate).** Exact two-phase rational simplex over mixtures of single-one orbits (periods in the ranges stored in `DIGIT_DATA`), constraints *S<sub>G</sub>* ≥ *σ<sub>G</sub>* at all certified widths, objective the anchored excess at the phase *y* = 2<sup>*j*</sup>/(2<sup>*n*<sub>0</sub></sup>−1), is verified against the exact arc discrepancy of the optimal mixture:

| | exact digit-level barrier | Phase 38 bound | gap |
|---|---|---|---|
| *E*(4) | 0.8789963297783 | 0.8789963298075 | 2.9·10<sup>−11</sup> |
| *E*(8) | 0.8219643352764 | 0.8219662444878 | 1.9·10<sup>−6</sup> |
| *E*(16) | 0.8056531597121 | 0.8056608040079 | 7.6·10<sup>−6</sup> |

So **from the digit-level floors *σ<sub>G</sub>* alone, Phase 38's *D*⁺ values are optimal to within these gaps.** (The residual is the arc test's finite chain depth, not slack in the floors.)

**Theorem 4 (thresholds; Finite certificate).** Let the proved run-mass slope be *s*. The arc test proves *D*⁺ < 0.85 iff *s* is at least a critical value in (1/34, 0.0296876], and *D*⁺ < 0.80 iff in (1/22, 0.0458385] (necessity from *D*<sub>34</sub> ≥ 0.85 > *D*<sub>33</sub> and *D*<sub>22</sub> ≥ 0.80 > *D*<sub>21</sub>, checked exactly for all smaller periods). Compare the certified slopes:

| | certified *s*\* | needed for <0.85 | needed for <0.80 |
|---|---|---|---|
| *E*(4) | 0.022438 | ≈0.0297 (+32%) | ≈0.0458 (+104%) |
| *E*(8) | 0.038512 | already <0.85 (0.8220) | ≈0.0458 (+19%) |
| *E*(16) | 0.043949 | already <0.85 | ≈0.0458 (+4.3%) |

The "single-one periodic orbit bottleneck" is exactly 1/(2<sup>*n*</sup>−1) with *n* = 34 (target 0.85) and *n* = 22 (target 0.80).

## 3. What the occupancy data can and cannot give (B2, raw level)

Phase 38 discards the creation/waste terms in the occupancy identity (a carry cut that turns on at a one has *R* = 0 and *c* = 1; creation is avoided only by clustered ones such as 11 and 101). Keeping them, with per-component raw mean exactly *ρ*, strictly strengthens the information.

**Lemma 5 (monotonicity; Finite certificate for the checked range, elementary in general).** For the word 0<sup>*n*−1</sup>1 with *a* active carry cuts starting at the one, unocc<sub>*G*</sub>(*a*) = max(0, *n*−*a*−*G*+1) for *a* ≥ 1 and *n*−*G* for *a* = 0. It is nonincreasing in *a*, hence in *ρ*. The script verifies this exactly for *n* ∈ {12, 20, 31}, *G* ∈ {3, 6, 9} and all *a*.

**Theorem 6 (raw-level barriers; Finite certificate).** Mixtures of single-one words, each realised as a two-variant carry mixture (*a* = 0 and *a* = ⌈*ρn*−1⌉) with exact per-component raw mean *ρ* = *C*<sub>lo</sub>/*k*, the certified *O<sub>G</sub>* imposed on the mixture, solved by exact simplex and re-verified (weights sum to 1, every unocc constraint, anchored excess equals the LP value, and the exact arc discrepancy of the support is at least the excess):

| | raw-level barrier | exact *D* of that measure | Phase 38 bound | support periods |
|---|---|---|---|---|
| *E*(4) | 0.870930510 | 0.870930510 | 0.878996330 | 34–61 (10 words) |
| *E*(8) | 0.810305741 | 0.810305749 | 0.821966245 | 18, 25, 27 |
| *E*(16) | 0.790312365 | 0.790312365 | 0.805660805 | 12–36 (7 words) |

Conclusions, each within the information set 𝓘:

* *E*(4) < 0.85 cannot be proved from 𝓘 (0.8709 > 0.85). The sharpest *D*⁺ obtainable from 𝓘 lies in [0.870930, 0.878996]; the upper endpoint is not improved here.
* *E*(8) < 0.80 cannot be proved from 𝓘 (0.8103 > 0.80). Range [0.810305, 0.821966].
* *E*(16) < 0.80 is **not** excluded: range [0.790312, 0.805661] straddles 0.80. Closing it needs either a sharper upper analysis or a new stationary constraint; I have not found either.

Caveat on scope: the barrier family (single-one digit words, two carry variants) is restricted, so these are lower bounds on the sharpest provable *D*⁺, not the exact raw-level optimum. The restriction is why the raw-level number is a barrier and not an optimum.

## 4. Why no f<sub>11</sub>, f<sub>101</sub> or f<sub>000</sub> floor follows from the occupancy data (F5)

The Theorem 6 witnesses consist only of words 0<sup>*n*−1</sup>1, so *f*<sub>11</sub> = *f*<sub>101</sub> = 0 on a measure that satisfies all of 𝓘 and has *D* ≥ 0.8709 (E(4)). Hence **no inequality *f*<sub>11</sub> ≥ *ε* or *f*<sub>101</sub> ≥ *ε* with *ε* > 0 is derivable from 𝓘**; any such floor is new arithmetic input. The same measures have *f*<sub>000</sub> ≈ 1 − 3/*n* large, so lower floors on *f*<sub>000</sub> are not informative either; an *upper* bound on *f*<sub>000</sub> or on long-run mass would be, but none is available here (Open).

## 5. Word floors that would suffice: necessity side (B2)

**Theorem 7 (necessity of word floors; Finite certificate).** For each row there is an explicit mixture of a single-one orbit (period *n*<sub>A</sub>) and a word orbit (0<sup>*n*<sub>B</sub>−2</sup>11 or 0<sup>*n*<sub>B</sub>−3</sup>101, weight *w*) that satisfies *S<sub>G</sub>* ≥ *σ<sub>G</sub>* at every certified width, has μ[*word*] ≥ *v*, and has an anchored arc excess ≥ the target. Hence a proof of *D*⁺ < target from the run-mass floors plus a floor μ[*word*] ≥ *v*′ needs *v*′ > *v*:

| | target | μ[110] must exceed | μ[101] must exceed | witness excess (110 / 101) |
|---|---|---|---|---|
| *E*(4) | 0.85 | 0.0125 | 0.0125 | 0.853977 / 0.850344 |
| *E*(4) | 0.80 | 0.0300 | 0.0250 | 0.802447 / 0.810937 |
| *E*(8) | 0.80 | 0.0100 | 0.0075 | 0.801944 / 0.801465 |
| *E*(16) | 0.80 | 0.0025 | > 0 (trivial) | 0.800568 / 0.803353 |

The values are on a grid of step 1/400 (largest grid value for which a witness exists; the true thresholds lie in [*v*, *v* + 1/400)). They are **necessary** conditions only. I did not prove a matching sufficiency lemma converting a word floor into improved phase-norm floors, so whether the arc test reaches the target at these thresholds is **Open**. In the pure single-one regime every one of these floors is at most a few percent; they are the quantitative form of "the single-one orbit is the bottleneck": the first additional constraint that matters is a clustering floor of order 10<sup>−2</sup> on 11 or 101.

## 6. B3: carry bounds

**Theorem 8 (identity; Paper proof).** *f*<sub>1</sub> = *ρ* − *c̄*. Hence:

* *c̄* ≤ *ρ* − *s*<sub>\*</sub> (from *f*<sub>1</sub> ≥ *N*<sub>1</sub> ≥ *S*<sub>*G*\*</sub>/(*G*\*−1) ≥ *s*<sub>\*</sub>): *E*(4): *c̄* ≤ 0.647114; *E*(8): ≤ 0.407856; *E*(16): ≤ 0.290827.
* Within the lift family (§3), the smallest reachable digit density is *f*<sub>1</sub> = 0.024455, 0.042398, 0.049057 versus *s*<sub>\*</sub> = 0.022438, 0.038512, 0.043949. Whether the raw-level identity forces a larger floor than *s*<sub>\*</sub> in general is Open; the lift family only shows the digit-level floor is not attained at raw level within that family.
* *k* ≥ 3: *c̄* ≥ 0 gives *f*<sub>1</sub> ≤ *ρ* = *C*/*k* < 0.4464 < 1/2, so simple normality in base 2 fails for *E*(8) and *E*(16) (Paper proof, uses only the cited mean *C* and *c* ≥ 0; I did not check whether an earlier phase already records this).
* *k* = 2: simple normality ⇔ *c̄* = *κ*<sub>\*</sub> = *ρ* − 1/2 = (*C* − 1)/2 ∈ [0.169551, 0.169558]. There is no stationary inequality in 𝓘 pushing *c̄* to *κ*<sub>\*</sub> from either side.

**Exact sharpness countermodels (Finite certificate, exact).**

1. *f*<sub>1</sub> = 1/*n*: digits 0<sup>*n*−1</sup>1 with *a* carry cuts have **E***R* = 1/*n* + *a*/*n* (checked for *n* ∈ {44, 45, 25, 26, 22, 23} and *a* ∈ {0, 5, *n*−1}). Entropy 0.
2. *f*<sub>1</sub> = 1/2, *c̄* = *κ*<sub>\*</sub> exactly: digits (01)<sup>10<sup>6</sup></sup> (period 2·10<sup>6</sup>), a block of 339103 carry cuts turned on at a one; *R* ≥ 0, **E***R* = 1339103/2·10<sup>6</sup> = *C*<sub>lo</sub>/2 exactly, *f*<sub>1</sub> = 1/2. The model is simply normal, satisfies every constraint in the identity, and has entropy 0. So *c̄* = *κ*<sub>\*</sub> is compatible with zero entropy, and *c̄* < *κ*<sub>\*</sub> and *c̄* > *κ*<sub>\*</sub> (item 1) are compatible with zero entropy.

Positive-density statements: positive lower frequency of every word does **not** imply positive entropy (§7).

## 7. B4: local completed-digit entropy and *dim*<sub>FS</sub>

Recall (Phase 32; External input: Case–Lutz and the BHV finite-state dimension results): *dim*<sub>FS</sub> of a sequence is the minimum over its cluster measures μ of *h*(μ)/log *b*, and entropy is affine on ergodic decompositions. Every cluster measure must therefore have positive entropy, uniformly.

**Theorem 9 (de Bruijn countermodel; Paper proof, Finite certificate for *m* ≤ 10).** For each *m*, the periodic orbit of the binary de Bruijn word *B*(2,*m*) (period 2<sup>*m*</sup>) has every word of length *w* ≤ *m* with frequency exactly 2<sup>−*w*</sup>, the Bernoulli(1/2) value, and exactly 2<sup>*m*</sup> distinct blocks of every length ≥ *m*. Therefore its entropy is ≤ *m* log 2/*j* for all *j* and equals 0.

Consequently, for every proposed criterion at a **fixed finite scale** *m*:

| Criterion | Value on *B*(2,*m*) | Verdict |
|---|---|---|
| positive lower frequency of all words of length ≤ *m* | 2<sup>−*w*</sup> | satisfied, *h* = 0 |
| finite-window conditional entropy *H*(*X*<sub>0</sub> \| *w* previous digits), *w* < *m* | log 2 | satisfied, *h* = 0 |
| Rényi-2 collision sums Σ μ[*u*]<sup>2</sup> at length ≤ *m* | 2<sup>−*w*</sup> | satisfied, *h* = 0 |
| local transducer: *d* is a sliding-block image of (*R*, *c*-window) | zero-entropy sources map to zero entropy | gives upper bounds only |
| XOR bridge *h*(*d*) ≥ *h*(*R* mod 2) − *h*(*c* mod 2) | 0 ≥ 0 − 0 | vacuous on periodic models |
| Lebesgue floor μ ≥ *c*λ (⇒ *h* ≥ *c* log 2) | fails for periodic measures | valid but needs full-scale input |

**Theorem 10 (barrier for finite-scale entropy criteria; Paper proof).** Let 𝒞 be any condition on an invariant measure of the form "finitely many cylinder frequencies of length ≤ *m* lie in prescribed closed sets and finitely many bounded-window expectations are in prescribed intervals". If some positive-entropy measure ν satisfies 𝒞 with rational frequencies and slack, then a periodic (zero-entropy) measure satisfies 𝒞 too (Eulerian circuit in the order-*m* de Bruijn graph with the prescribed integer edge multiplicities). So no such condition implies *h* > 0. The carry histories enter 𝒞 only through finite windows, so adding (*R*, *c*) window statistics does not change this.

What is true and what remains open:

* The entropy relations *h*(*R*) = *h*(*d*) + *h*(*c* | *d*) and *h*(*d*) ≥ *h*(*R* mod 2) − *h*(*c* mod 2) are quoted from Phase 36 B7 and were not re-derived here. They are relations among entropies and give *h*(*d*) > 0 only when an entropy lower bound for *R* mod 2 beyond *h*(*c*) is supplied. That lower bound is exactly what finite-scale statistics cannot give (Theorem 9).
* A usable route must supply an *infinite-scale* statement: e.g. a growth rate of distinct raw words (a topological count, still insufficient for measure-theoretic *h* at every cluster measure), arithmetic injectivity of carry histories at all scales (an exponential lower bound on the number of distinct digit words *for every cluster measure*), or a Lebesgue-type density floor. None of these is available for *E*(4) from the present data; each is **Open**.
* Sigmund-type genericity (External): ergodic full-support zero-entropy measures exist and are dense, so full support or irreducibility alone also does not help.

## 8. Reproducibility and evidence labels

Run `python -B scripts/phase39_ordinary_stationary_sonnet.py` (exit 0, about 10 s). It audits its own AST for float literals and `float()`/`complex()` calls, replays the Phase 38 bound from `CERT`, checks Theorems 1–10 as described, and prints PASS only if every assertion holds.

| Item | Evidence label |
|---|---|
| Certified *O<sub>G</sub>* (rounded down) and *C* interval | External input (Phase 24, 38) |
| Theorem 1, 8, 10 proofs | Paper proof (finite checks as stated) |
| Theorems 2, 3, 4, 6, 7 (exact rational LP, arc tests, explicit measures) | Finite certificate (relative to the External input) |
| Lemma 5, Theorem 9 | Paper proof; Finite certificate on the stated ranges |
| Unconditional improvement of Phase 38 bounds; word-floor sufficiency; *dim*<sub>FS</sub> > 0 | Open |

Finite digit statistics are not used anywhere: every computation is over exact periodic invariant measures. Cross-model review is not independent human peer review.
