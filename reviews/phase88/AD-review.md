# Phase 88 · A+D review of discrepancy, radices and angles

**Verdict.** The combinatorial extraction from an all-prefix excess budget, both discrepancy signs, the growing-base length comparison, and the digit interpretation reconstruct. For each fixed affine rational logarithm the paper argument gives the stated hit and discrepancy orders in every fixed radix, and the hit count is uniform in every integer radix. The discrepancy bound itself stops at a growing-base cutoff. The π rows that use Darling’s Theorem C remain **Conditional**. The ordinary-measure transfer for arctan(1/2) is a paper proof of order (log *N*)². The new common-fibre note does not yet establish its *G*(*N*) claims. Cross-model review is not independent human peer review. Finite checks establish only the stated finite facts. No benchmark status changes.

Review base `206b254f3b04e390c7831626175117aae6ab5738`, tree `dabb08d4f9bf0f4fd58f790b19d2937f13cc7808`. Instructions were read from that pin. The audited blobs are Discrepancy `9da9be4f6dbc7d51e48d57abe532b382333913f6`, Radices `6228189ad028b231c713e9005ad57bc1047b6c70`, Angles `f142fedb28f3fa89edc667937cc556d65756d78e`, SharedFibre `a7d51cbb6324a4ed6b428ce52b16c22cb7f587dd` and A-blind `72fd8dd33c29fafc649883dad4b9b86296912755`. This review is independent of the builders. A-blind was used only after the combinatorial reconstruction below.

## 0. Claim table

| # | Claim | Label | Verdict | First failed or incomplete step |
| --- | --- | --- | --- | --- |
| 1 | Excess budget implies ≫ *F*(*N*) spaced binary hits and *N*(1−*D_N*) ≫ *L F*(*N*) | Paper proof, using CC-79 | ACCEPT | none in the transfer |
| 2 | Same order for log *s* in base 2, and for *u* log *s* + *v* in every fixed radix | Paper proof, using CC-79 and RationalLogs | ACCEPT WITH REVISIONS | identifier CC-86 is the Kempner control; the cited note is CC-80 |
| 3 | Growing range 2 ≤ *b* ≤ *N*/*F*(*N*) with factor 1/log *b* | Paper proof | ACCEPT | none; the length term is essential |
| 4 | Alternate partition extraction and relative-gap order statistics | Paper proof | ACCEPT | none; charging every long gap by a uniform maximum loses a logarithm |
| 5 | All-base hit count ≫_x *F*(*N*) for affine logarithms | Paper proof | ACCEPT | none; starts are not simultaneous across radices |
| 6 | Discrepancy for 2 ≤ *b* ≤ *N*^ρ, both signs | Paper proof | ACCEPT | none; unrestricted *b* is correctly refused |
| 7 | Digit change from a hit; no individual nonbinary digit | Paper proof and finite controls | ACCEPT | none |
| 8 | π discrepancy of order *L F*(*N*) | Conditional on Darling, Theorem C | ACCEPT as conditional | Theorem C is an unrefereed preprint |
| 9 | arctan(1/2) hit count ≫ log *N* and discrepancy ≫_b (log *N*)² | Paper proof, using Rosser–Schoenfeld | ACCEPT | none; the measure is deliberately coarse |
| 10 | Superlogarithmic angle conclusions from Darling’s fixed-base angle bound | Conditional | ACCEPT as conditional | the cutoff depends on *b* and on the fixed slack |
| 11 | SharedFibre *G*(*N*) digit and discrepancy bounds for π and arctan(1/2) | Paper proof for review | NOT ACCEPTED | common-fibre interpolation is sketched; Spread is still unreviewed |
| 12 | Finite certificates | Finite certificate | ACCEPT | Windows CRLF copies are not the hashed replay bytes |

## 1. Combinatorial extraction

Write ℓ_j = log(*n*_{j+1}/*n*_j) and assume

```math
\sum_{j\le J}(\ell_j-C/d)_+\le E(d)
```

for every prefix and every sufficiently large *d*. Take *P* = ⌈√*N*⌉, 1 ≤ *K* ≤ *P*, and the greedy hits in [*P*, *N*) separated by at least *K*. Delete the half-open windows [*n*, min(*n*+*K*, *N*)). Those windows are disjoint. Each remaining wait lies in one original gap, including a gap that begins before *P* or ends after *N*. Distinct waits charge distinct gaps. The empty selection is one wait. A hit at *P* starts a window there. A hit at *N* is not selected.

Each deleted window has logarithmic length at most log(1+*K*/*P*) ≤ *K*/*P*. Each of at most *M*+1 waits costs at most *C*/*d* plus its charged excess. Therefore

```math
\log(N/P)\le M K/P+(M+1)C/d+E(d).
```

The local form needs no hit before *P* or after *N*. Choosing *d* = ⌊λ *L*^{1/4} / *l*^{3/4}⌋ with λ small makes *E*(*d*) ≤ *T*/2 and *C*/*d* ≤ *T*/4. The spacing *dK*/*P* = *O*(*C*) then gives *M* ≫ *d L* ≫ *F*(*N*). The same clock works for every fixed multiple of *L* as spacing, and for *P* = ⌈*N*^α⌉ with 0 < α < 1.

A raw hit count cannot replace this budget. On the clustered clock with hits throughout [*B*_j, *B*_j+4^j) and *B*_j = 2^{2^j}, a prefix can contain ≫ *L*² hits while the *K*-spaced count is only *K* ≍ *L*. Independent enumeration for 3 ≤ *j* ≤ 7 recovered that loss.

CC-79 supplies the binary budget at threshold 106/257 with *C* = 17 and *E*(*d*) ≪ *d*⁴ (log *d*)³, including the cutoff-crossing gap. RationalLogs supplies the same form for each log *s*, *s* ≠ 1, after the rational-centre change. The registry identifier of that note is CC-80. CC-86 is the Kempner limitation. The Discrepancy note links the correct file and the wrong identifier, repeating the dispatch’s mislabel already recorded in PriorArt.

A-blind reconstructs the same binary implication from the excess budget, with a slightly different short-arc constant and with the extra fallback (*N*−1)/2 when a short arc contains no consecutive pair. Both presentations give order *L F*(*N*). A-blind’s matching upper bound belongs to a constructed sparse orbit. It does not prove sharpness for log *s* or for π. The Discrepancy control with ones at ⌊exp(*j*^{4/5})⌋ likewise shows that the budget can coexist with *D_N* → 1.

## 2. Circular arcs, both signs, and the alternate proofs

A half-open circular arc of length *w* and its complement partition the circle, including empty and full arcs and arcs that wrap. Signed excess reverses under complementation, so

```math
N(1-D_N)=\inf_I\bigl(O(I)+N|I|\bigr).
```

If two consecutive orbit points lie in an arc of length *w*, their circular difference is strictly less than *w*, hence ||(*b*−1)*b*^i *x*|| < *w*. Propagation by at most *K* shifts then gives a bound strictly below the hit threshold when *w* ≤ *c_b*/(2 *b^K*). In each predecessor window of length *K* ≥ 2, pairing adjacent positions therefore leaves at least ⌊*K*/2⌋ indices outside. One outside point per window would lose a factor *K*. Long arcs pay their length. This is a finite inequality.

The same geometry applies to the complementary arc, so both signs are covered before the supremum. Independent checks on rational orbits in bases 2, 3, 5 and 10 confirmed the predecessor exclusion, the complementary partition, and the finite lower bound. The wrong-arc controls survive: the binary orbit of 1/3 occupies a short arc about 1/3, and the ternary orbit of 1/2 is fixed at 1/2.

The fixed partition with cell length *k* = ⌊(*K*+1)/2⌋ is a second extraction. An occupied cell forces a preceding block of *k* indices. More than ⌈*k*/2⌉ visits to a short arc produce a consecutive pair, and propagation to the latest hit of the current cell costs at most 2*k*−1 ≤ *K* shifts. The occupied-cell count is again ≫ *d L*. This route does not assume that the occupied cell sits in a quiet interval.

The relative-gap tail bound is a third extraction. If ℓ_j > *t*, then *g*_j/*n*_j > *e^t*−1 ≥ *t*, so the CC-79 tail estimate applies with *t* in place of *e*. A uniform bound on individual logarithmic gaps is still required: a tail count only for *e* ≤ 1 permits one arbitrarily long gap. The *r*-th largest length is *O*(*r*^{−1/5} log^{3/5}(2*r*)), and the sum of the largest *R* lengths is *O*(*R*^{4/5} log^{3/5}(2*R*)). Substituting *R* ≤ ε *F*(*N*) contradicts log(*N*/*P*) ∼ *L*/2. Charging every long gap by the uniform maximum gives only *L*^{6/5}/*l*^{3/5}. Neither conversion locates the last exceptional gap.

When *K* is too small for predecessors, spacing two and the forward pairs [*n*, *n*+2) give min{*M*, *N c_b*/2}. That fallback is the growing-base argument below.

## 3. Quiet runs, digits, fixed and growing radices

On a strictly quiet run the signed errors of (*b*−1)*b^n x* satisfy *e*_{n+1} = *b e_n*, because the consecutive nearest-integer defect has absolute value strictly less than 1. Equality at 1/(*b*+1) is a hit and breaks the signed recurrence. Independent evaluation at *b* = 2, 3, 10 recovered that failure. The resulting approximation holds at every shift of the run, including clipped endpoints.

For *x* = *u* log *s* + *v*, clear denominators and take *D* = |*Q u*|(*b*−1). Then ||*D b^z* log *s*|| = ||*Q*(*b*−1)*b^z x*||. A long quiet run produces a block of exceptions for this single multiplier. Dilating the arithmetic cover by four absorbs the unit segments and the final overhang. Distinct runs may reuse the same exceptional intervals, so the total large-run cost remains *m* log(4 *R_d*). For each fixed radix this yields the excess budget. The local cutoff is independent of a growing radix up to *b* ≤ *N*, because log *D* = *O_x*(1+*L*) and log *U_d* = *O*(√(*L l*)).

The all-radix exception cover in Discrepancy §4 and Radices §1 is a paper specialization of Frequency §§3–4. The observation weights *w_i* = ⌈*v_i* log *b*⌉ still meet the ratio hypothesis after the factor 10, including composite *b*. Common powers of *b* divide every surviving determinant term without a coprimality hypothesis. The centre index remains the interpolation row index, distinct from the observation radix. Affine clearing preserves the original accuracy *d*, including a negative scale. The Phase 87 interpolation core is used as a paper input; this review checked the written radix changes, not a fresh reconstruction of the whole minor.

If two consecutive digits equal *a*, the phase lies in [*a*(*b*+1)/*b*², (*a*(*b*+1)+1)/*b*²), and ||(*b*−1)*z_n*|| ≤ (*b*−1)/*b*² < 1/(*b*+1). A hit therefore forces a change, including at equality. The converse fails: in base 3 the point 7/16 has digits 10 and distance 1/8. Each change meets a disagreement with any prescribed digit, and each disagreement meets at most two changes. For *b* ≥ 3 either of two other symbols can carry every disagreement. The ternary orbits of 1/4, 1/8 and 5/8 hit at every start and omit one trit. At the binary threshold 106/257 a hit is a change, and the two directions alternate.

Radices correctly claims one constant and one onset for the hit count in every integer *b* ≥ 2. The starts of distinct radices remain separate. The discrepancy argument does not inherit that unrestricted range. For *b* ≤ *N*^{1/4} the predecessor length *N c_b*/(2 *b^K*) dominates a polylogarithmic target. For larger *b* the forward-pair length is *N*/(2(*b*+1)). At the sample *N* = 10^6 and *b* = ⌊*N*/*F*(*N*)⌋ that length was about 6.46, while *F*(*N*)/4 was about 3.23. Beyond *N*/*F*(*N*) the length term can fall below the hit-count target. Uniform hit budgets alone do not give an unrestricted discrepancy gap. Radices states the weaker simultaneous range *b* ≤ *N*^ρ with the same factor max(1, log_b *N*). Both ranges are compatible. The stronger cutoff is the one in Discrepancy §5.

The displayed identity (5) in Radices opens with a broken delimiter `|\|`. The surrounding argument uses the intended nearest-integer distance.

## 4. π, arctan(1/2), and source clauses

Darling, Theorem C, Hexagon 2612.03143v1, p. 2, excludes *m* written pairs *q* = *c b^v* with 1 ≤ *c* ≤ *q*^δ and error at most *q*^{−(1+δ+1/*h*)}, under strict rounded-weight growth. Cofactors may vary and need not be prime to *b*. The parameters in (3) depend only on the dyadic *h*. Discrepancy §6 takes the least dyadic *h* ≥ 8*d* and δ = 1/*h*. Angles §2 takes the least dyadic *h* ≥ 4*d*. Both comparisons *c* ≤ *q*^δ and *q*^{2/*h*} ≤ *b*^{v/*d*} hold for *v* ≥ *h*, including *b* = 2. Index ratios of order *T* produce the strict weight ratios. The resulting cover has logarithmic cost *O*(*d*⁴ log³ *d*), uniform in *b*. The quiet-run packing then gives the conditional hit and discrepancy orders. Darling’s Theorem D already gives the digit-change rate; the discrepancy deduction is a different observable. Yu’s fixed-slack theorems do not permit the slack to vary with *N*. GF-524 gives the older (log *N*)² gap after division, with unspecified cutoffs.

The Hexagon record listed v1 as current on 23 December 2026, manuscript date 16 December and posting date 17 December. This review compared the public statement of Theorem C, Lemma 2 and Proposition 3. It did not replay Darling’s Lean development. Under project rules the π implication is **Conditional**. Discrepancy §6 says so. The opening paragraph calls the same premise an External input; the headline should keep the conditional label.

For *x* = arctan(1/2) one has *e*^{2*ix*} = (3+4*i*)/5. The contour integral in Angles §4 is independent of any tuple exclusion. On the arc *z* = √5 *e*^{iθ}, |θ| ≤ *x*, one has *Y*(*z*) = 2√5 cos θ − 4 ∈ [0, 2√5−4], *B*(*Y*) ≤ 1/8, and *B*(*Y*) ≥ 3/32 on a subsegment of length at least 1/40. The Laurent expansion is reciprocal, *J*_1 = 26−56*x*, and dropping the conjugate half changes the sign. Independent evaluation for 1 ≤ *n* ≤ 8 recovered the lower and upper bounds, the reciprocal coefficients, and *J*_1. Rosser–Schoenfeld, Theorem 12, (3.35), is ψ(*x*) < 1.03883 *x*, hence log lcm(1, …, 2*n*) < 2.07766 *n* and lcm < (799/100)^n. The resulting ordinary measure |*x*−*p*/*q*| ≥ *q*^{−κ}/(40·17920) with κ = log(17920)/log(800/799) ≈ 7830 is coarse and effective. Every start then waits at most a fixed multiple of itself, uniformly in *b*, and the packing of Angles §3 gives *N*(1−*D_N*) ≫_b (log *N*)² for each fixed *b*.

Darling’s pinned angle statement at revision `d87b787` is a fixed-base partly smooth bound with a cutoff depending on *b*, δ and ν. Letting the slack tend to zero gives the two superlogarithmic conclusions, still **Conditional**, and supplies no budget as the slack varies. The quantitative angle exclusion remains **Open** in Angles §5. Ordinary measures for π² or ζ(3), and the finite-measure control ∑ 2^{−2^j}, do not give the tuple estimate. Machin constituents are different numbers.

Krisman, Corollary 1.4, and Yu, Corollary 1.4, give superlogarithmic digit-change counts in each fixed base. Those qualitative statements are earlier than the present rates. They are not premises of the logarithm proofs audited here.

## 5. SharedFibre application

SharedFibre proposes a common interpolation for logarithms, π and arctan(1/2), with budget *O*(*d*² (log *d*)²) and rate *G*(*N*) = (log *N*)^{3/2}/log log *N*. The obstruction it names is real: Frequency §3 requires distinct nonzero multiplicative centres, while exp(2π *i*) = 1. On a common fibre the centres must be separated by the additive coordinates. The extra volume condition *K*(1+3σ)^m θ^m < 1 holds for large *d* under the Frequency parameters, because *m t*_0 → ∞.

The note does not yet prove the replacement interpolation. Frequency’s constant-fibre argument uses uniqueness of the centre. SharedFibre’s multi-centre fibre argument is a sketch: nested components of dimension between 1 and *m*−1, absence of coordinate coloops, and opposite greedy bases with Spread’s ratio *R*. A full-dimensional fibre component is not excluded in the text, and the passage from curves to jets is declared unchanged. Spread itself is labelled a paper argument for independent review, and its no-coloop proof uses the logarithm flow with varying *Y*. SharedFibre also quotes the packing of Discrepancy §5, whose written budget is the older *d*⁴ (log *d*)³ order.

Until that interpolation is written at the same level as Frequency §3 and Spread is checked, the *G*(*N*) rows for π and arctan(1/2) are not established. The accepted π discrepancy statement at this pin remains the conditional *F*(*N*) transfer. The accepted angle discrepancy statement remains the ordinary-measure (log *N*)² bound. SharedFibre’s warning that ordinary measures do not extend the argument to π² or ζ(3) is correct.

## 6. Finite replay on Hail

The working tree on this Windows host stores the six certificate files with CRLF. The Git index stores LF. After restoring LF, isolated Hail directories were replayed with Python 3.14.4:

```sh
python3 -I -B checker.py
python3 -I -B -O checker.py
```

and the corresponding `angles.py` commands. Ordinary and optimized outputs agreed with each other and with the LF fixtures. SHA-256 values:

| File | SHA-256 |
| --- | --- |
| Discrepancy `checker.py` | `ab4d2c2238d4f4df4ebea649612e05ad644518a02584cfd9ac01affefd920d3d` |
| Discrepancy transcript | `f8e1fc11d83d4932f3a2a05adcdf42812279ba75d9e6054bdb11857fbb442d2a` |
| Radices `checker.py` | `a2e8d5c65d51bf0cd70105a5c3824136eb9f8c8d90a9189d068c766de7b69c54` |
| Radices transcript | `e70af18292b798aa09941bce01f6f0cd1f9c2c7274636060f8234732f5d2a6b6` |
| `angles.py` | `7b8d3ef0317cd9bfec0620431908df39e317f62ee94ac7a3b1272476d35feb94` |
| Angles transcript | `95e7f6d927d4a521df63465641c0b279d493bd36582bc21842c6bdbe69d88f60` |

The discrepancy checker reported 32256 clock partitions and 2380 radix-window configurations. The angles checker reported 22479 quiet-run cases and 8642 circular predecessor controls. These scripts test finite identities, endpoint conventions and the listed controls. They do not evaluate CC-79, Darling’s Theorem C, or any asymptotic digit law.

An independent Hail script, using only integers and rationals, rechecked the digit implication, the ternary omissions, the clustered spacing loss, both discrepancy signs on rational orbits, the equality failure of the quiet recurrence, the Gaussian forms for *n* ≤ 8, and the growing-base length comparison at *N* = 10^6.

Lean modules named in Discrepancy/Lean.md were not rebuilt in this review. The paper notes remain paper proofs, with the π application conditional.

## 7. Corrections and remaining scope

1. Replace every CC-86 citation in Discrepancy/README.md that means RationalLogs by CC-80. Keep CC-86 for the Kempner control only.
2. Label the π discrepancy headline as **Conditional** on Darling’s Theorem C.
3. Repair the broken display (5) in Radices/README.md.
4. Do not promote SharedFibre’s *G*(*N*) statements until the common-fibre interpolation and Spread are independently checked.
5. Keep unrestricted all-base discrepancy, sharpness for the named constants, positive density, and normality out of the accepted claims.

The first remaining mathematical tests are a complete common-fibre interpolation with an explicit exclusion of full-dimensional fibre components, and a cheaper simultaneous bound for the Frequency margin, dimension and spacing. Either improvement can be fed back through the same finite discrepancy inequalities.
