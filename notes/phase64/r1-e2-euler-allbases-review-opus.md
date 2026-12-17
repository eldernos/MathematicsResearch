# Referee report R1-E2: Euler at radix powers across bases (Appendix A5)

Referee: R1-E2 (Claude Opus 5.5), a cross-provider model referee. Cross-model review is not independent human peer review.

Under review (Team E2, Astra 6.3), in worktree `research/phase-64-classical-digit-laws` on base `eb07a77d`:

- `notes/phase64/w1-e2-euler-allbases-astra.md`
- `scripts/phase64_w1_e2_euler_allbases_astra.py`

**Verdict: Accept with minor fixes.** There is one Major finding, M1. It is an overclaimed secondary bound, and the fix is to downgrade one sentence of the headline and one sentence of §4. It needs no new mathematics. The primary result (1), including its uniformity in *U*, survived every refutation attempt below.

## 0. Reproduction

On Windows, with CPython 3.13.13, I ran `python -I -B scripts/phase64_w1_e2_euler_allbases_astra.py` and the same command with `-O` from the worktree root.

- Both runs exited 0 (about 5 s), and both stderr streams were empty (0 bytes).
- Stdout was byte-identical between the two runs.
- Source SHA-256 is `fc4c52f02a9dba0a0124a9a9363a7d9a318c8820378931c14665c1c9ca0e6204`, matching the note.
- After normalizing CRLF to LF, the output SHA-256 is `a509bc61cccae554654f179c0c614eea0aa5b3366583c9db0236b3a5e5cc2579`. This matches the note's Hail value. The output therefore agrees across Python 3.13 and 3.14 and across both hosts.
- The script contains no `float`, no `assert`, and no `/` outside `Fraction` construction. All checks use exact `int` or `Fraction` arithmetic through `check(...)`, which raises `ArithmeticError`, so `-O` cannot strip any of them.
- Every printed row matches both tables in §7: determinant valuations 6, 2, 2, 2, 2; degree histograms; and the starts, signs, rejected and matching counts for all 7 chain rows.

## 1. Attempted refutations

### 1.1 Arithmetic reduction (§1)

- **D, E data.** With *D* = 1, 1, 7, 71, 1001, 18089, 398959, … and *E* = 1, 3, 19, 193, …, the determinant is ±2 (Lean `padeNumerator` recurrence). *D* is odd, so gcd(*D*<sub>*i*</sub>, *E*<sub>*i*</sub>) = 1.
- **Mod 3.** The coefficients 4*i* + 2 have period 3. *D*<sub>3</sub> = 71 ≡ −1 and *D*<sub>4</sub> = 1001 ≡ −1, so *D*<sub>*i*+3</sub> ≡ −*D*<sub>*i*</sub>.
- **Mod 5.** The period is 5, the initial block is 1, 1, 2, 1, 1, and *D*<sub>5</sub> = 18089 ≡ −1, *D*<sub>6</sub> = 398959 ≡ −1. Hence *D*<sub>*i*+5</sub> ≡ −*D*<sub>*i*</sub>, and (*D*<sub>*i*</sub>, 30) = 1. **Confirmed.**
- **Ratios.** *D*<sub>*i*</sub>/*D*<sub>*i*−1</sub> = 4*i* − 2 + *D*<sub>*i*−2</sub>/*D*<sub>*i*−1</sub> lies in (4*i* − 2, 4*i* − 1]. **Confirmed.**
- **Estimate (2).** At least one *j* ∈ {*i*, *i*+1} has *QE*<sub>*j*</sub> − *PD*<sub>*j*</sub> ≠ 0, by linear independence (determinant ±2). That gives 1 ≤ 1/2 + *D*<sub>*j*</sub>|*Qe* − *P*|, with *D*<sub>*j*</sub> ≤ (4*i* + 3)·4*Q* and *i* = *O*(log 2*Q*). Then *g*² ≤ *U*·log(2*q*<sub>*n*</sub>)/*c*, using *C*<sub>*n*</sub> = *g*²·*Q*|*Qe* − *P*′|. **Confirmed**, with an absolute constant.
- **Estimate (3).** *q*<sub>*n*</sub> = *g*·*D*<sub>*i*</sub>, so *v*<sub>ℓ</sub>(*D*<sub>*i*</sub>) ≥ *n*·*v*<sub>ℓ</sub>(*b*) − log<sub>ℓ</sub> *g*. For ℓ ∈ {2, 3, 5} the left side is 0, which forces *n* = *O*(1 + log *U*). That is far below the stated *C*·*U* log 2*U*, so the claim holds with room to spare. **Confirmed.**
- **Index shift in (4).** I checked (4) against the Lean statement `pade_general_half_integer` ([ComplementaryRadixBounds.lean:1592](../../NormalityChecker/ComplementaryRadixBounds.lean#L1592)). The Lean coordinate is 2*q* = *aD*<sub>*k*+1</sub> + *bD*<sub>*k*</sub>, with error 64*U*²/(*k*+1), sign (−1)<sup>*k*</sup>, and hypotheses *q* ≥ 7, *D*<sub>2</sub> = 7 ≤ *q*, and *J* = 1. The shift *k* ↦ *k* + 1 gives exactly (4).
  - The noncoincidence hypothesis covers *i* ≥ 1. The case *i* = 0 (fraction 1/1) is impossible for *q* ≥ 7.
  - `D` in that file is local notation for `padeDenominator`, at line 531.
- **Bounds |*ah*| ≤ 4*U* and *k* ≥ 64*U*.** For *k* ≥ 64*U*, |*ah*|/2 < *U* + 64*U*²/*k* ≤ 2*U*. If *k* < 64*U*, then log *q*<sub>*n*</sub> ≤ log 4*U* + *O*(*U* log 2*U*). **Confirmed.**
- **Floor 1/2 when gcd(*b*, 30) > 1.** Coincidences vanish beyond *O*(1 + log *U*). On a subsequence with *C*<sub>*n*</sub> ≤ 1, *k* → ∞ and *ah* is a nonzero integer. **Confirmed.**

### 1.2 ℓ-adic valuation bound (§2), checked for every prime ℓ

The factors (*r* + *d* + ℓ²*t*) for *d* = 1 − *j*, …, *j* have constant terms forming 2*j* consecutive integers, and the variable coefficient ℓ² is divisible by ℓ and by ℓ². Each factor therefore contributes at least min(*v*(*r* + *d*), 2). Summed over the factors, this equals the number of multiples of ℓ plus the number of multiples of ℓ² in the block, which is at least ⌊2*j*/ℓ⌋ + ⌊2*j*/ℓ²⌋. The same argument applies to *S*(*k* − 1).

| ℓ | σ<sub>ℓ</sub> = 2/ℓ + 2/ℓ² − 1/(ℓ − 1) | (ℓ² − 2)/(ℓ²(ℓ − 1)) |
|---|---|---|
| 2 | 1 + 1/2 − 1 = 1/2 | 2/4 = 1/2 |
| 3 | 2/3 + 2/9 − 1/2 = 7/18 | 7/18 |
| 5 | 2/5 + 2/25 − 1/4 = 23/100 | 23/100 |
| 7 | 2/7 + 2/49 − 1/6 = 47/294 | 47/294 |
| 11 | 119/1210 | 119/1210 |

- *B*<sub>*j*</sub> > σ<sub>ℓ</sub>·*j* − 2, using ⌊*x*⌋ > *x* − 1 twice and *v*(*j*!) < *j*/(ℓ − 1).
- *B*<sub>*j*</sub> ≥ 0 because *v*(*j*!) is an integer at most *j*/(ℓ − 1) ≤ 2*j*/ℓ. This holds for all ℓ ≥ 2, ℓ = 2 included.
- The script checks the divisibility and lower-bound inequalities coefficientwise for every *j* below the truncation point, for ℓ = 2, 3, 5, 7, 11 and all ℓ² classes.
- The truncation index `stop = ceil((prec+2)/slope)` is correct.
- Evaluation at *t* = 0, 1, 2 matches (−1)<sup>*k*</sup>(*aD*<sub>*k*</sub> + *hD*<sub>*k*−1</sub>) modulo ℓ<sup>prec</sup>.
- The vanishing-at-origin form (*D*<sub>*r*−1</sub>, −*D*<sub>*r*</sub>) correctly finds residue 0.
- Nonvanishing of the series follows from the 2×2 determinant at the classes *r* and *r* + ℓ², whose ratios are strictly increasing.

**Confirmed.**

### 1.3 Uniform growing-threshold bound (1), the prime target

I tried to make a constant depend on (*a*, *h*), which can range up to about 4*U*. Every candidate dependence is removed by the note's construction:

1. **Minimum valuation *m*.** After dividing (*a*, *h*) by ℓ<sup>*w*</sup>, one coordinate is a unit. Multiplying (*f*(0), *f*(1)) by the integer adjugate gives ±det·(*a*, *h*). Since every evaluation has valuation at least *m*, we get *m* ≤ *v*(det) ≤ *M*<sub>ℓ</sub>. There are ℓ² classes, so *M*<sub>ℓ</sub> is finite, with recorded values 6, 2, 2, 2, 2. **Independent of (*a*, *h*).**
2. **Weierstrass degree *d*.** The degree-*i* coefficient receives only terms with 2*j* ≥ *i*, each of valuation at least *B*<sub>*j*</sub> > σ<sub>ℓ</sub>·*j* − 2. So *d* ≤ 2(*M*<sub>ℓ</sub> + 2)/σ<sub>ℓ</sub> =: *d*<sub>ℓ</sub>. **Independent of (*a*, *h*).**
3. **No root balls are needed.** I re-derived the divided-difference argument as follows.
   - On *t*<sup>*N*</sup>, the divided difference over *d* + 1 nodes equals the complete homogeneous polynomial *h*<sub>*N*−*d*</sub>(*t*<sub>0</sub>, …, *t*<sub>*d*</sub>). That is 0 for *N* < *d*, 1 for *N* = *d*, and ℓ-integral for *N* > *d*.
   - The coefficients beyond *d* have valuation greater than *m*, and the series converges.
   - Hence Δ*f* has valuation exactly *m*.
   - Expanding Δ*f* then forces some pair with *v*(*t*<sub>*i*</sub> − *t*<sub>*j*</sub>) ≥ (*A* − *m*)/*d*. When *d* = 0, *v*(*f*) ≡ *m*, so no hit exists.

   This is a uniform Strassmann-type substitute. Neither the local valuation constant nor the separation threshold depends on the coefficients beyond *M*<sub>ℓ</sub> and *d*<sub>ℓ</sub>. The fixed-form root-ball argument earlier in §3 is correct but not needed for (1).
4. **Normalization cost.** *w* ≤ log<sub>ℓ</sub>(4*U*) because |*a*|, |*h*| ≤ 4*U*. Valuation at least *n*/2 then needs only *n* ≳ log *U*, which the global cutoff absorbs.
5. **Distinct hits give distinct parameters.** Within one group (*a*, *h*, *r*), *F*(*k*) = 2*sb*<sup>*n*</sup> determines *n* from *k*, so distinct *n* give distinct *t*. The index bound *k* ≪ 1 + *n*′ and |*k* − *k*′| = ℓ²|*t* − *t*′| give *n*<sub>*i*+*d*</sub> ≥ 2<sup>*c*ℓ·*n*<sub>*i*</sub></sup>.
6. **Iteration threshold.** The threshold for *y*′ ≥ 2<sup>*y*</sup> is *n* ≥ log<sub>2</sub>(1/*c*′)/(*c*<sub>ℓ</sub> − *c*′), which does not depend on *U*.
7. **Source of *U* log 2*U*.** It arises twice. One source is the number of signed pairs, 4·Σ<sub>*a*≤4*U*</sub>⌊4*U*/*a*⌋ = *O*(*U* log 2*U*). The other is the single initial discard *n* < *C*·*U* log 2*U* that forces *k* ≥ 64*U*. Each group contributes at most ℓ² × *d*<sub>ℓ</sub> × (*L*(*X*) + *O*(1)) entries.
8. **Coincidences.** The restriction *b* ∤ *P*<sub>*n*</sub> leaves one hit per *i* (see 1.4). The group (1, 0) needs no normalization.

**Verdict on (1): correct and uniform in *U***, at the stated scope as a Paper proof.

### 1.4 Repeats and full-base nondivisibility (§4)

- If *n* < *n*′ give the same fraction, then *P*<sub>*n*′</sub> = *b*<sup>*n*′−*n*</sup>·*P*<sub>*n*</sub> and *C* scales by *b*<sup>2(*n*′−*n*)</sup>.
- Conversely, if *b* | *P*<sub>*n*</sub>, then *P*<sub>*n*</sub>/*b* is within 1/(2*b*) of *q*<sub>*n*−1</sub>·*e*, so it is nearest there.
- The test "first occurrence if and only if *n* = 0 or *b* ∤ *P*<sub>*n*</sub>" is therefore exact. **Confirmed.**
- I checked by hand that 38/14 = 19/7 = 133/49 = *E*<sub>2</sub>/*D*<sub>2</sub>. The values are 7*e* = 19.028, 14*e* = 38.056 and 49*e* = 133.196, with *C* ≈ 0.198, 0.78 and 9.6 respectively, all at most 10.
- When gcd(*b*, 30) > 1, coincidences are eliminated past *O*(1 + log *U*). Repeats of noncoincident fractions are counted directly by the (4)-groups, so dropping the restriction is valid. **Confirmed.**

### 1.5 Fixed-center window (§5)

I re-derived the display from `closedArc_span` ([Phase63DoublingWindowDiscrepancy.lean:414](../../NormalityChecker/Phase63DoublingWindowDiscrepancy.lean#L414)).

- `scaledDist b x p` = *b*<sup>*p*</sup>·‖*b*<sup>*p*</sup>(*b* − 1)*x*‖ = *A*<sub>*p*</sub> (definition at line 26).
- *t* − *p* = *T* − 1 − *h* − *r*, and the right side equals *b*(*b* − 1)/(1 − *b*<sup>−(*t*−*p*)</sup>) · *b*<sup>2*h*+*r*</sup>·λ. **Confirmed.**
- The second inequality uses *M* − *h* − *r* ≥ 0 and 1/(1 − *b*<sup>−1</sup>) = *b*/(*b* − 1). **Confirmed.**
- The guards hold for large *T*: 2*M* < *T* − 1, and *b*<sup>*M*+2</sup>·λ = *O*(√*T*·log *T*/*T*). Zero arc length is impossible because the orbit points are distinct.
- When gcd(*b*, 30) > 1, *A*<sub>*p*</sub> ≥ 1/(4*s*) eventually. Then *u*·*b*<sup>−2*u*</sup> is bounded below, so *u* is bounded and bounded away from zero, and *M* − *h* = *O*(1). From *M* = *B*<sub>*T*</sub> − *u* + ½ log<sub>*b*</sub> *T*, it follows that |*p* − (*T* + ½ log<sub>*b*</sub> *T*)| = *O*(1).
- Each *p* has *O*(1) preimages because the map *T* ↦ *T* + ½ log<sub>*b*</sub> *T* increases by at least 1 per step. Ties between minimizing arcs do not matter.
- The general-base *O*(log 2*X*) bound is correct. Each repeat chain costs *O*(log(2 + *n*<sub>0</sub>)), and the sum over finitely many lists with tower spacing is dominated by its last term.

**Confirmed.**

### 1.6 Greedy edges (§6)

- *K* and the seed match the note's definitions exactly.
  - In the script, ln 2 is bounded by 24 atanh terms. The tail bound 9/(4·3<sup>49</sup>) exceeds the true tail of at most 9/(196·3<sup>49</sup>), so the enclosure is valid.
  - `seed` = ⌈*X*²⌉ because *X*² is irrational.
  - *K* is pinned on both sides by the `lo`/`hi` checks.
- *t* ≤ 2*u* + *O*<sub>*b*</sub>(1) follows from the floor 1/2, and *J* ≫ *X* follows by doubling.
- *V* = *X*/(log *X*)² gives *O*(*X*·*L*(*N*)/log *X*) = *o*(*J*). This step needs uniformity in *U*, which §1.3 verified.
- The reduction to *n*<sub>*i*</sub>:
  - For *j* < *u*<sub>*i*</sub>, *f*<sub>*j*</sub> ≤ 1/(2*b*) < 1/(*b* + 1) = η, so *t*(*n*<sub>*i*</sub>) = *t*<sub>*i*</sub>.
  - The *t*<sub>*i*</sub> are strictly increasing because *u*<sub>*i*+1</sub> = *t*<sub>*i*</sub> + *K*.
- The note keeps the binary chain (OB-15) and the ternary chain (OB-16) separate. The matching statement is correctly labelled **Conditional**, the obstacle is **Open**, and no benchmark is changed.
- In the replay, the check `b**(7*seed) > B**8` gives γ<sub>*j*</sub> < 1/*B*. Together with `left >= b**(i-old)`, this means the departure clip already rejects every edge.

**Confirmed.**

## 2. Findings

### Critical

None.

### Major

**M1. The unrestricted log log bound for arbitrary bases is unsupported.** It appears in the headline sentence "For arbitrary bases and fixed *U*, the unrestricted count is *O*<sub>*b*,*s*,*U*</sub>(1 + log log(3 + *X*))" and at the end of §4.

The repeat cost after a primitive coincidence at *n*<sub>0</sub> is Δ ≤ ½ log<sub>*b*</sub>(*U*/*C*<sub>*n*<sub>0</sub></sub>). The sharpest available lower bound is *C*<sub>*n*<sub>0</sub></sub> ≫ 1/log(2*q*<sub>*n*<sub>0</sub></sub>), and log log *q*<sub>*n*<sub>0</sub></sub> ≍ log *n*<sub>0</sub>, not log log *n*<sub>0</sub>.

This order is genuine, not an artifact of the bound. Exact enclosures of *e* give 2*i*·*D*<sub>*i*</sub>|*D*<sub>*i*</sub>*e* − *E*<sub>*i*</sub>| = 0.905, 0.951, 0.975 and 0.988 at *i* = 5, 10, 20 and 40, so *D*<sub>*i*</sub>|*D*<sub>*i*</sub>*e* − *E*<sub>*i*</sub>| ≍ 1/(2*i*). A coincidence with bounded *g* at large *n*<sub>0</sub> would therefore produce about ½ log<sub>*b*</sub> *n*<sub>0</sub> repeats. For bases prime to 30 nothing rules such a coincidence out.

The note's own argument proves *O*<sub>*b*,*s*,*U*</sub>(log(2 + *X*)), which is the order §5 correctly uses for general bases. The sentence "the same argument for log log(3 + *n*<sub>0</sub>)" substitutes log log *n*<sub>0</sub> for log log *q*<sub>*n*<sub>0</sub></sub>.

**Fix:** state *O*<sub>*b*,*s*,*U*</sub>(log(2 + *X*)) in both places, and record the log log version as **Open**.

### Minor

- **m1.** In §4, "The looser *O*<sub>*b*,*s*,*U*</sub>(log(2 + *n*<sub>0</sub>)) also suffices" is not looser. It has the same order as *O*<sub>*U*</sub>(1 + log log(2*q*<sub>*n*<sub>0</sub></sub>)). This mislabel is the source of M1. Rephrase it.
- **m2.** `repeats()` does not certify that *h* is the *nearest* integer for *q* = 7 or 14. It checks only |*qe* − *h*|·*q* < 10, which allows |*qe* − *h*| up to 10/7 or 10/14. The facts are true (7*e* ≈ 19.03, 14*e* ≈ 38.06). Add the exact check `2*abs(q*x-h*f) < f` for *x* ∈ {*a*, *a* + 1}, since §7 says the coincidences are tested.
- **m3.** The "Matching" column is computed as `matching += edges % 2`, which is just ⌈edges/2⌉. It is a counter, not a matching of double-exception rejections. Given the §6 **Conditional** about matchings, the table should say so to avoid being read as evidence.

### Notes

- **n1.** The residue-root test `len(roots) <= d` holds automatically once the degree-*d* coefficient is a unit mod ℓ. It is a consistency check only. The note correctly disclaims lifting, but the check adds no evidence beyond the degree histogram.
- **n2.** All four Lean links resolve to the cited declarations at the stated lines: `padeDenominator_eq_signed_sum` at line 1133, `pade_general_half_integer` at 1592, `exists_minimizingClosedArc` at 131 and `closedArc_span` at 414. The general half-integer lemma is `private`. The Lean handoff's request for a public wrapper is the right next step before anyone cites it outside its module.
- **n3.** The evidence labels are correctly separated. The note adds no Lean declarations, and (1) and its consequences remain **Paper proof**, while §5 is **Lean-supported paper proof** through `closedArc_span`. The finite tables are labelled **Finite certificate**.
- **n4.** §3, "including boundary units": the phrase is unclear. Saying "including roots that are ℓ-adic units" would be clearer.
- **n5.** The fixed-form root-ball localization in §3 is correct but redundant for (1). Consider marking it as an alternative route, as the Lean handoff already does.

## 3. Summary

| Item | Status |
|---|---|
| (2), (3), (4) and the 30-coprimality of *D* | Confirmed |
| ℓ-adic bound *B*<sub>*j*</sub> and slopes σ<sub>ℓ</sub> for all ℓ (including 2, 3, 5, 7, 11) | Confirmed |
| Uniform (1), *O*(*U* log 2*U*·*L*(*X*)) | Confirmed. *M*<sub>ℓ</sub> and *d*<sub>ℓ</sub> are independent of (*a*, *h*), and the divided differences need no root balls |
| Repeats test, 19/7 = 133/49 example, gcd(*b*, 30) > 1 elimination | Confirmed |
| Unrestricted *O*(1 + log log *X*) for arbitrary bases | **Not proven (M1)**. The proof gives *O*(log *X*) |
| §5 center and fiber bounds | Confirmed |
| §6 near-doubling exclusion, OB-15 and OB-16 kept separate, no benchmark change | Confirmed |
| Checker: `-I -B` and `-O`, exit 0, empty stderr, identical stdout, SHA-256 match, no floats | Confirmed |

**Verdict: Accept with minor fixes.** Apply M1 by downgrading the bound, which needs no new argument, and apply m1–m3.

Cross-model review is not independent human peer review.
