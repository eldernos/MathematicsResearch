# Phase 65 · R1-W-Recheck-Astra

**Accept with minor fixes.** Remaining findings — **0 Critical / 0 Major / 1 Minor / 0 Nit**. Seven prior findings are closed. **m4** remains partially open on coverage wording. I found no regression in the mathematical conclusions or the computed comparisons.

For invariant probabilities on [0, 1) in even base *b* = 2*m* ≥ 4, let *p* be the even-minus-odd first-digit mass, *P* = (*m*−1)/(*b*−1), δ = *p*−*P*, and *D* the half-open interval discrepancy. The revised [note](w1-w-sharp-parity-opus.md) correctly distinguishes the nominal excess bound *t* = Ψ⁻¹(δ) from the actual excess of the constructed measure μₜ. At matched parity all three certificates beat the nominal bound. **A and C beat μₜ. B loses to μₜ.**

Cross-provider AI review is internal review and **not independent human peer review**. This targeted re-check uses the [prior review](r1-w-sharp-parity-review-astra.md) and the pinned [script](../../scripts/phase65_w1_w_sharp_parity_opus.py). No new kernel verification, benchmark change or claim of optimality follows.

## Remaining finding

**m4 · Minor · partially closed.** The detailed descriptions of E3, the shared S2 evaluator, S3 sampling and S4 strides now agree with the implementation. Three broader statements still overstate what ran.

- Script lines 18–23 say “just above b^-2” and group the endpoint with three methods. Lines 285–288 reject every *t* > *b*⁻². Lines 1165–1215 run three selectors strictly below *b*⁻², with two-sided probes around selected smaller powers, and only strips and arrangements at equality. Describe those two ranges separately.
- Note lines 75 and 163 should scope the full W1–W6 verification to the **S2 pairs**. The parameter sets in §2.5 also include E3-only inputs such as (*b*, *t*) = (40, 40⁻³). Script lines 222–226 check the weaker *u*−*bd* ≤ *A*, *O* ≤ *u* there. Neither S2 selector runs on that pair.
- Note line 411 should say that S7 checks **both comparisons and the bounds used to prove them**. The extra maximizing index 17425 and the two lists of edge continuations at line 403 are correct by my independent calculation. The script explicitly checks attainment at 50193 and sums the depth-eight mass directly. It has no separate assertions for the second index or the lists.

These are scope edits only. No extra computation is needed to support the stated conclusions.

## Disposition of the prior findings

| ID | Status | Evidence |
|---|---|---|
| M1 | Closed | Note 19, 375–411, 520 and script 1067–1145, 1335–1338. Both comparisons use the same exact parity in each row. The B computation is detailed below. |
| m1 | Closed | Note 212–219, 432–434. Strictness holds through the closed endpoint. The two asymptotic scales and compactness argument pass. |
| m2 | Closed | Note 294–349 and script 723–774, 1306–1331. Interior budget, plateau, smooth constant and all 48 optimizer checks pass. |
| m3 | Closed | Note 446–475. The supported preimage, real half-lines, Stieltjes left limits, L5, L6 and simultaneous chain are corrected at blueprint level. |
| m4 | Partially closed | Note 130–149, 159–163, 192–203, 500–502 and script 420–500, 584–589, 629–652. One residual coverage finding above. |
| n1 | Closed | Note 35–43, 52–67, 107, 149, 169, 250. Feasible δ ≤ 1−*P*, empty-set convention, nonnegative series arguments, restricted Ψ inverse, *r* ≤ 1−*p* at the cap and *cu* ≤ *u* at zero are explicit. |
| n2 | Closed | Note 300, 361–369, 419–421. Both *s*₁ > 0 and ρ > 0 are required. The atom at zero gives ρ = ε = 0. Actual odd slacks use *D*−*p*/*b* and nominal slacks use *t*. The exploratory LP column subtracts *p*/4. |
| n3 | Closed | Note 204–210, 383–389 and script 89–101, 1081–1083, 1233–1235, 1300–1302. Truncations carry ≈ or ASCII ~. The printed upper bounds use ceilings. |

## M1 · Finite certificate

I parsed only the three literal count blocks for a separate calculation, decoded base-four tuples with leading zeros, checked prefix/suffix balance and expanded positive transitions with exact fractions. The depth-nine supports had 766, 526 and 1100 words, each law of mass one. Forward prefix-error oscillation plus two meshes reproduced the three upward-rounded discrepancy caps. I solved Ψ(*t*) = δ piecewise and evaluated the construction by inverting the upper envelope of the partial sums of *f*, independently of the script's knot interpolation.

| Case | Exact *t* | Markov *D* upper | Independent comparison with μₜ |
|---|---|---|---|
| A | 2720145959/206158432032 | 0.144846768 | At 49/64 the deficit 238943348753/1649267456256 exceeds this cap. |
| B | 501079525/103079215968 | 0.112908630 | The Markov lower bound exceeds the μₜ upper bound below. |
| C | 5440291817/2748779113600 | 0.097649994 | At 193/256 the deficit 10749157947263/109951164544000 exceeds this cap. |

The three caps are below *p*/4 + *t*. For the independent low graph I used the minimum of (*z* + 2*k t*) / ((2/3)(1−4⁻ᵏ)) over positive *k* with 4⁻ᵏ > *t* as the rising inverse *U*, then *A*(*z*) = 4*z*−2(*U*−4*t*).

**B has no shortcut.** In lines 1022–1037, starting at depth 6, each transition multiplies by the next edge count divided by the outgoing count of the five-digit suffix. At the second extension the script saves the depth-eight dictionary. The third extension builds a fresh dictionary, preserving that snapshot. Lines 1084, 1117 and 1136–1142 use that exact distribution, independently of the rounded depth-nine upper bound. The hard-coded rationals are equality checks on calculated quantities.

With *N* = 65536 the half-open filter 41 ≤ *x* < 12705 gives mass 1314788485/4294967332. I also recovered it by summing six-digit words 2 through 794. Their boundary continuations are {9, 10, 14} and {0}. Subtracting 12664/*N* gives *D*<sub>B</sub> ≥ 992953495641/8796093095936.

Lines 602–619 and 1119–1135 generate the full grid recursively, check gluing and scan all *N*+1 deficits. My independent maximum was 23822537409739/211106234302464 at exactly 17425 and 50193. Since the paper cone gives sup(*M*−id) = 0 and *M* is nondecreasing, one mesh covers the off-grid deficit. Thus *D*(μₜ) ≤ 11912879317619/105553117151232 and

```math
D_B-D(\mu_t)\ge \frac{2562630073}{105553117151232}>0.
```

This verifies `A_beats_actual_mu_t`, `C_beats_actual_mu_t` and `B_loses_to_actual_mu_t` in their stated directions.

## Paper proof and blueprint checks

**m1.** Put *r* = 1/*b*, *c* = 1−*P* and *a* = (1−*r*)(1−*c*). On [*bt*, *r*] the successive slope bounds telescope to a factor at least 1−*r*, yielding *M*−*f* ≥ *axt* at *x*. The cap is outside the propagation intervals. On the even branches the slack is at least *t*. On the odd branches the three ranges below *bt*, through *r*, and above *r* give strict positivity, including *bt* = *r*. Compactness gives *D*(μₜ) < *d*. For *t* ≤ *r*³, the small-*u* estimate uses (1−*r*)*c* = 1/2. Together with the power in [*bt*, *b*²*t*) this gives

```math
(1-r)at^2/b \le d-D(\mu_t) \le 2b^2t^2.
```

Dividing by *t* gives relative saving Θ<sub>b</sub>(*t*). Replacing *t* by *t*−(*d*−*D*) in δ/(*bmt*) gives a shift Θ<sub>b</sub>(*t* log<sub>b</sub>(1/*t*)), with only an O<sub>b</sub>(*t*) change in the logarithm. For feasible positive parity 0 < *p* ≤ 1 the compactness argument accounts for the exceptional constant top sequence. Moving its mass *q* to zero shifts interior prefix errors by *q* and preserves the oscillation bound because −*q* was a limiting error. Dilution by *p*/(*p*+2*q*) contradicts minimality if *q* > 0. This proves attainment only.

**m2.** The sum over 1 ≤ *i* < *b* is *m*η−β. The reindexing identity *S*(*y*)−*y* = *S*(*by*)/*b*−(*y*−*b*⁻²)₊ gives the weighted Jensen bound. For *w* = *bm*η/(*b*+*m*−1), equality uses (*x*, *y*) = (*w*, *w*/*b*) through *w* = 1/*b*, then *y* = *b*⁻² with the remaining budget in *x*. Thus

```math
\widetilde\Phi(\eta)=b(m-1)\eta+(b+m-1)S\left(\frac{bm\eta}{b+m-1}\right).
```

The linear term ensures strict increase and the geometric tail ensures continuity. The smooth majorant keeps *m*ηω⁺. In all 3 × 4 × 4 S6 cases I independently evaluated *S* by splitting at the first capped power and summing the geometric remainder. The returned optimizer value, its objective at the returned split, the Jensen split and the closed form agreed **48/48**.

**m3.** I read the [Phase 64 source](../../NormalityChecker/Phase64ParityThreshold.lean) and pinned mathlib on Hail at `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. L5 restricts the inverse to [*bt*, *r*], adds the final knot *r* and isolates the singleton. L6 clips the last branch so *v* = 1 gives (*j*, *u*) = (*b*−1, 1) and supplies nonemptiness and completeness. L7 intersects the preimage with [0, 1), uses continuity for `StieltjesFunction.measure_Ico` and support of both measures for all half-lines in `MeasureTheory.Measure.ext_of_Ici`. These match `Stieltjes.lean` line 598 and `BorelSpace/Order.lean` line 622. The §5.2 plan sums the forcing terms before telescoping once. This is a blueprint assessment. I ran no Lean build.

**m4.** E3 reproduced 285 cases, 2660 knots and 16471 vertex visits. S2 used 29 + 9 + 25 open-range pairs, including 6⁻¹⁰. Strips, arrangements and probes share `Construction.windows` and gave 2391 visits, 1250 points and 5189 probes. The probes vary *u* and include admissible horizontal cuts. S3 samples the previous iterate's knots plus four probes. S4 scans the entire discrepancy grid and compares iterates at stride `max(1, N // 4096)`, equal to 4 on the depth-seven base-four grids and 1 elsewhere in S4.

## Windows replay receipt

Branch `research/phase-65-classical-repetitions`, HEAD `250deacac3e2a771e6ea40e00ef4a8fb92737f57`. Both targets were untracked. I verified the following raw fingerprints before and after both runs and compared the input bytes directly. They were unchanged.

| Input | Bytes | LF / CR | SHA-256 before and after |
|---|---:|---:|---|
| Note | 73,486 | 545 / 0 | `0e1d2839939239106b921db973dd9d44bb09f3e1cf30c691d1f29b21937c58b3` |
| Script | 66,511 | 1349 / 0 | `e8f63638c78994ce2c00ec0a457485626f1b14c3d3e92f6b75d2d6662a60738a` |

Windows 11 AMD64, 16 logical processors, CPython 3.13.13. Two concurrent subprocesses from the repository root, with separate binary pipes captured in memory.

```sh
python -I -B scripts/phase65_w1_w_sharp_parity_opus.py
python -I -B -O scripts/phase65_w1_w_sharp_parity_opus.py
```

| Mode | Seconds | Exit | stderr bytes | stdout bytes | LF / CR | Checks passed |
|---|---:|---:|---:|---:|---:|---:|
| Ordinary | 34.428 | 0 | 0 | 13,629 | 124 / 0 | 434,850 |
| Optimized | 34.428 | 0 | 0 | 13,629 | 124 / 0 | 434,850 |

Both ended with `ALL CHECKS PASSED` across 11 families. Direct binary equality passed without newline conversion. Both stdout SHA-256 values were `5eb570e275cf871605717aabaf28cc6b23e8767151ec3c049c8120271c0bd06b`.

An independent `ast.parse` and `ast.walk` over the pinned source found 13,406 nodes, zero float or complex literals, zero float or complex constructor calls, names or attributes, zero `ast.Div` and zero `ast.Assert`. The explicit failure path survives optimization. The replay verifies finite assertions within the ranges above. The universal claims depend on the paper arguments. This report is the sole review artifact.
