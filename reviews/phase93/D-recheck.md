# Phase 93 Package D adversarial recheck

**REVISE · 0 Blocker · 1 Major · 1 Minor**

Theorem 3.3 now controls every binary cutoff. Eleven findings close. D04 still claims two unproved comparisons between onset conditions. D05 fixes the budget calculation but overstates what any proof of nonemptiness must do.

| Revision | SHA |
| --- | --- |
| Recheck base | `13b2fcbb73ccc4c618afdaffeb6c7a75d99aad1b` |
| Audited HEAD and repaired Package D head | `13b2fcbb73ccc4c618afdaffeb6c7a75d99aad1b` |
| Original [D-review](D-review.md) audit base | `9e72ecc375742bcaf356d61d3f7eb03db28b5d94` |

Independent agent recheck on a clean checkout, limited to D01–D13. The review-only commit follows the audited HEAD. I used the local proofs, declarations, source records and Hail receipt. External inputs retain their recorded status. **Finite checks certify only their stated finite inputs. Cross-model review is not independent human peer review.**

## Disposition

Locations refer to the repaired [Geometry note](../../notes/phase93/Geometry/README.md) unless specified. Each ID counts once at its remaining severity.

| ID | Original | Disposition | Location and decisive check |
| --- | --- | --- | --- |
| D01 | Major | Closed | 20, 60, 83, 94, 363. [B2](../../notes/phase93/Effective/Slow.md#L44) records a common onset at stage j for bases through j+1 at tolerance 1/(j+1). Search for j covering the input base and tolerance. Star failure at the increasing powers of two bounds all four ranges below bⱼ with log(bⱼ)/Nⱼ < 1/j. This refutes even AN_mod ⇒ G_pos. |
| D02 | Major | Closed | 84–85. [Proposition 5.4(2)](../../notes/phase93/Resonance/README.md#L635) mixes absolutely continuous laws, hence μ_γ ≪ Leb. A1 transfers almost surely. The slow tail rules out the proposed single-base exponential estimate at exponents above γ log 2. It gives neither a singular example nor a G_pos versus G_I separation. |
| D03 | Major | Closed | 251–281. The prefix, clipped transition, complete cycles and final partial cycle account for all N starts. The last cycle costs at most 2^(−s−3). See the endpoint check below. |
| D04 | Major | **Major remains** | 287–290, 364. The open questions and the sufficient prime route are identified correctly. “Not equivalent”, “strictly stronger” and “strictly weaker than both” go beyond the implications proved. |
| D05 | Major | **Minor remains** | 285. Only the budget lower bound becomes negative. The two-sided asymptotic and Schmidt requirement are gone. The last sentence still makes another unsupported necessity claim. |
| D06 | Major | Closed | 21–25, 116–134, 152–160, 222–243, 336–341. The tuple hypothesis, conditional bridge, singleton converse, larger fields, Package C realizations and positive-input algorithms now have distinct scopes. See the declaration checks below. |
| D07 | Minor | Closed | 50, 53, 59, 85, 297–302. G_I explicitly includes all four ranges. Persistent extreme is the smallest and instantaneous star the largest at the same tolerance, so their common rate squeezes the others. Tuples require independence over ℚ modulo ℚ. Measure one is on [0,1), with co-nullity on ℝ. |
| D08 | Minor | Closed | 73–75, 88–98. The class of 4 includes 2. The selected union is dependence-closed. The simple spectra have the primitive-base and finite-or-full divisor-closed restrictions in [Sources](../../notes/phase93/Sources/README.md#L87). The attribute claims are examples and implications. |
| D09 | Minor | Closed | 94, 291. [B1](../../notes/phase93/Effective/Selection.md#L21) gives effective lower and upper tails at arbitrary budgets. Its [pullback](../../notes/phase93/Effective/Selection.md#L76) budgets defects, inverse slopes, translates and open enlargements. Taking summable budgets for each rational tolerance and slack gives the randomness deduction. |
| D10 | Minor | Closed | 243, 286, 365. Decreasing caps give upper semicomputability and finite strict failures, leaving lower semicomputability undecided. Both n ≥ 2 and modulus-free approximation are conditional readings of [Remark 2.4(1)](../../notes/phase93/Sources/README.md#L91). Exact oracle access alone gives no computability guarantee. |
| D11 | Minor | Closed | 80, 158, 297–306, 319, 323. The reciprocal is Theorem 2.3(3). Part (5) imports A1+A2. For the [character estimate](../../notes/phase93/Images/Selection.md#L131) Cᵢ/j, j₀ > Cᵢ/η gives error below η at every N ≥ j₀⁴. |
| D12 | Minor | Closed | [LeanReplay](../../notes/phase93/Geometry/LeanReplay.md#L48), lines 48–51 and 219 onward. The raw digest agrees with the prior Hail receipt. Both normalized streams reproduce locally. |
| D13 | Minor | Closed | 157, 270, 345–352 and [verify.py](../../notes/phase93/Geometry/verify.py#L508). The tuple check certifies symbolic rank, the burst is a toy block, and the arc and cell bounds match the code. The sole verifier diff is the corrected one-line comment at 509. |

## Remaining changes

**D04 · Major.** For a computable absolutely normal x satisfying (ii), a joint program would bound the prime onsets by the computable function k ↦ N_mod(pₖ, 1/4). Thus the prime growth in (b) suffices for (a). Absence of a reverse proof does not establish inequivalence. Also, (b) implies superlogarithmic growth in (c) since even an integer multiple of the bit length of pₖ is computable. B2 realizes (c) with (i), so (c) alone implies neither (a) nor (b). The missing direction in “strictly weaker than both” is **(a) ⇒ (c)**. Proposition 3.1 allows the logarithmic bound to depend ineffectively on the tolerance.

A quantifier check illustrates the gap. Let h(b) be the halting time of machine b on empty input, zero if it never halts. Consider an abstract onset table equal to the bit length of b plus h(b) when q ≤ 1/b, and just the bit length otherwise. Each fixed row is computable by hard-coding one integer. Each fixed q has only finitely many exceptional bases. A joint computable upper bound evaluated at q = 1/b would decide halting. This table tests the logic only. No realization by a radix orbit is claimed. State (b) as sufficient with the reverse open, retain strict weakness of (c) relative to (b), and say only that (c) does not imply (a).

**D05 · Minor.** [A1 §3, (1)](../../notes/phase93/Frontier/README.md#L121) gives the one-sided exponential upper bound at fixed base. Once that bound is below δ, subtracting δ fails to certify positivity. This calculation imposes no requirement on other proofs. With an empty old list and Iₛ = [0,1), a sufficiently long all-zero prefix already certifies a surviving cylinder. In a general interval, first choose a cylinder inside it and append a long zero run so all but a fixed initial segment of starts fall in [0,1/2). Present conditional control as one sufficient strategy and drop “therefore requires”.

## Theorem 3.3 endpoint check

At idle stages Kₛ = 0 and Pₛ − Lₛ = rₛ. A firing adds Kₛ + rₛ zeros and the final separator, giving Pₛ − Lₛ = Kₛ + 2rₛ + 1. At N = Lₛ the first block is everything. For N < Pₛ the transition ends at N. At N = Pₛ the next stage still contributes zero. Divide max(0, N − Pₛ) by 2^r with r = r_(s+1). For every completed cycle the next copy or the explicit wrap supplies the last r − 1 bits required by [Lemma 3](../../notes/phase46/w1-wildcard-sonnet.md#L91). At N = L_(s+1) the remainder is zero and the explicit wrap is essential.

For every interval, add the signed count errors and divide by N. The prefix costs at most 2^(−s−1), the transition at most (Kₛ + 2rₛ + 1)/Lₛ, complete cycles at most 2^(1−r), and the unfinished cycle at most 2^r/Lₛ ≤ 2^(s+4)/2^(2s+7) = 2^(−s−3). Empty pieces contribute zero. Each index fires at most once, so Kₛ/Lₛ tends to zero even with the ceiling error 1/Lₛ. This proves uniform convergence across cutoffs and hence binary normality. At a firing, writing a = 2^(−e), the excess numerator is at least (1/2 − 1/8 − 1/32)aLₛ = 11aLₛ/32, and N ≤ 25Lₛ/16. This clears the required a/8. The diagonal conclusion concerns base 2.

## Lean evidence and transcript

I ran `git rev-parse HEAD:NormalityChecker/Phase93RangeCore.lean HEAD:NormalityChecker/Phase93RangeTransfer.lean` and compared both paths with the original audit base. The diff is empty. These are the blobs from the [Hail receipt](D-review.md#d5-hail-receipt-and-semantic-checks). No new Lean build or Hail access was used.

| Module | Git blob |
| --- | --- |
| [Core](../../NormalityChecker/Phase93RangeCore.lean#L1327) | `791a162fb1068c5915638d443d72e062d5388e2d` |
| [Transfer](../../NormalityChecker/Phase93RangeTransfer.lean#L823) | `3a7fc76b0b5e1dda20c93fea9688cca074ce244e` |

Transfer 823–909 gives the integer character criterion on real tuples, rational obstruction and tuple equivalence under `hrat`. The polynomial equivalence at 979 is unconditional for b ≥ 2. The bridge at 1140 assumes polynomial success off the span and ternary failure of the difference. The singleton converse, enlarged-field examples and actual witnesses use paper arguments. Core 1327–1381 proves the bounded schedule and inverse specification. The noncomputable `Nat.find` searches ℕ including zero. Extending L(0,q) = 1 excludes zero for b ≥ 2. The running positive-input search and its Turing computability are paper deductions.

I hashed the LF Lean fence and normalized the displayed text fence by UTF-8 encoding `" ".join(s.split()) + "\n"`, once intact and once dropping the two leading checker lines. The raw Hail log is identified by the earlier replay receipt, not reconstructed from rewrapped text.

| Artifact | SHA-256 |
| --- | --- |
| Embedded script, 85 checks and 42 axiom prints | `c7f72e68004bf9e578d56967a439279ae5b959e28c98512f44e3778d405f94c0` |
| Raw log per D-review | `69cc0e0ca74587afd3dc0e4aec0f49ee47aab93847ef32d6c4cde6fde6f50473` |
| Normalized audit, 3,653 tokens | `a840eb9cbd08a324ca32937dd83a18fed5a0a282bb2ca6f0fbbb60703fbabc57` |
| Normalized combined transcript, 3,657 tokens | `36d65c93b9504f8058b6be96627b92ebe9d02d86659f03642c02c1411466e9ce` |

## Isolated finite replay

Windows AMD64, CPython 3.13.13. I compared both files byte-for-byte with HEAD, then copied only those files into each of two empty temporary directories, one per mode. Both inputs remained unchanged.

| Input | Bytes | SHA-256 |
| --- | ---: | --- |
| [verify.py](../../notes/phase93/Geometry/verify.py) | 27,156 | `f7e2c41004cf9c0857f566b2163224a8c3f496e5460173f06f7774a1c320cd9a` |
| [expected.txt](../../notes/phase93/Geometry/expected.txt) | 630 | `90c13e1f7641b10b5b339ea106e11af2062412ca1a5270809b5ce51278ff2981` |

```sh
python -I -B verify.py --check expected.txt
python -I -B -O verify.py --check expected.txt
```

Both passed in 3.052 s and 3.110 s respectively, exit 0, empty stderr and exactly 630 stdout bytes matching the expected digest, 12 LF and zero CR. Repeating each with a separate `mutated.txt` changing PASS to FAIL gave exit 1, empty stdout and a transcript mismatch on stderr.

An independent AST walk counted 6,092 nodes, 14 rejection calls, zero asserts and zero float or complex literals or constructor calls. The only true division at line 396 has Fraction operands throughout the tested rank calculations. The 209 multisets include repetitions. The right-limit count probes 1/12 beyond the endpoint while subtracting the original arc length. Grid enclosure pays 2/g + 2/b^k. The toy block has four order-four cycles, 38 zeros and a final one. The rank checks cover both signs through exponent 50 and reciprocal power tuples through dimension 10.

The base iterator uses 3, 4, 5, 6, 7, 11, 13 and 17 at H = min(b,c), giving 64 × 125² = 1,000,000 ordered row pairs. Independently grouping nonzero rows by frequency b(x + b(y + bz)) and matching opposite frequencies with multiplicity gave 16 nonresonant base pairs and 1,820 resonant solutions. These computations establish no infinite frequency law or computability separation.
