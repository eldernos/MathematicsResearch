# Phase 100 · Track E independent adversarial review

**REVISE — 1 Blocker, 8 Major, 6 Minor.** Reviewed commit `1d1f0b1f28dde6a85295bf0f219b2ab8ce4be89e` against opening revision `8ccef6cb`, the [dispatch](../../docs/phase100-dispatch.md), [registry rules](../../docs/registry/SCHEMA.md) and [change ledger](../../notes/phase100/Coverage/ChangeLedger.md). Counts below group related observations by required correction.

The 97 IDs and both votes per ID reconcile. All nine disputed downgrades are justified. The nine proposed mixed retentions are defensible **after repairing GF-199** and correcting their published explanations. The verifier cannot yet certify the integrated result. These are findings about the proposed registry text and its audit trail. The reviewed commit changes only the five Coverage files.

| Component | Verdict | Evidence |
| --- | --- | --- |
| Historical population and votes | Accept | 225 distinct IDs, 128 previously reviewed, 97 remaining, 63 agreements and 34 differences |
| Nine contested labels | Accept | Each whole statement requires substantial written work |
| Nine mixed retentions | Revise | Wrong proof attributions and missing hypotheses in GF-199 |
| Wording, metadata and atlas | Revise | Several new or surviving scope errors despite valid field replacements |
| Benchmark propagation | Accept | Nine evidence changes, two BC-50 prose edits, zero mathematical status changes |
| Phase 99 retained drift | Accept | 22 identical records, two input-only updates |
| Verification and receipt | Revise | Opening-only checks, undetected mutations and one changed source fingerprint |
| Encoding and privacy | Accept | All five files match their Git blobs, with zero CR bytes and no private references found |

## Blocker

**B1 · The verifier rejects the intended result.** Dispatch E.3 requires comparison of the plan with the committed result. [The checker](../../notes/phase100/Coverage/check_audit_97.py) at lines 254 and 665 onward requires the opening 1,026 records and 121 mixed rows. Feeding its own proposed registry back through the normal entry point failed at 33 mixed and 787 paper, even before any new registrations. It also expects the nine *old* benchmark labels, and looks for the old wording. A fresh output file alone cannot fix this. Preserve a reproducible opening replay and add an integrated comparison against the pinned opening records plus the approved edits. Compare the historical IDs separately from new registrations. Check actual fields, ordered Lean and proof lists, benchmark statuses and evidence, and the atlas companion. Exercise both modes on their intended inputs before closing E.

## Major findings

1. **M1 · The retention rationales in §6 misidentify the evidence.** Lines 653, 662, 680, 682, 699, 701 and 735 cite unrelated theorems, incorrect counts or the wrong phase. CC-24 cites LogComb, DS-07 cites discrepancy lemmas, GF-112 cites carry windows, GF-140 credits the wrong module with attainment, GF-442 describes 18 unrelated results despite 14 links, GF-449 cites Euler coverage, and GF-581 cites Phase 76 and omits the certificate. CC-35's “entire repository theorem” also overstates the scope of its radial comparison. Replace these explanations with the actual dependencies below. Several other §6 bases stop mid-word, for example CC-44 and GF-18. Finish those sentences.
2. **M2 · GF-199 cannot be retained verbatim.** [The packing lemma](../../NormalityChecker/RepresentationSynthesis.lean#L194) assumes sign symmetry and subadditivity of Δ. Take Δ(t) = t², x = 0, heads 1 and −1, opposite tails and γ = 4. Separation is 4 but the two costs sum to 2. State both premises. For a general block define j as the maximal 2-adic valuation of its indices. For powers of two this is the upper cutoff exponent. State the two at-most-one conclusions separately, since each uses its own cost. The dimension sum bound does not assert that each tail has dimension one. Add a wording repair and update the disposition totals.
3. **M3 · GF-589 needs a statement repair alongside the downgrade.** The opening text counts multipliers m “whose base-b expansion” avoids the words. The [proof](../../notes/phase78/Multipliers/README.md) and `interval_avoid_card_log` test **mx**. Literally every positive integer has a terminating binary expansion and eventually avoids 1, contradicting E = 0. Specify the fractional digits of mx. Keep E = 0 confined to avoidance of a single binary digit. The empty list gives E = M.
4. **M4 · GF-39, §3.4 line 291.** “Every real number” with partial quotients in {1, 2} admits finite continued fractions as written. For the finite continued fraction with integer part 1 and next quotient 2, x = 3/2 and q = 2 give zero. Require an infinite simple continued fraction with all positive-index quotients in {1, 2}. The deterministic lower bound then follows from the convergent estimate. The polynomial conclusion is almost sure under the stated fair product measure.
5. **M5 · CC-44, §3.4 line 258.** The affine **denominator** has slope −σᵢ. The integrand has derivative σᵢ/(aᵢ − σᵢx)². For a = 2 and σ = 1 the derivative at zero is 1/4, and the integral is ln 2. Keep the integer, positivity and pole conditions and correct the noun.
6. **M6 · GF-559, §3.2 line 167.** The signed-unit bound and eventual length-j exclusion now match Lean. The phrase “general bounded odd linear combinations” still omits the distinction between the two cutoffs. [`coordinates_linear`](../../NormalityChecker/Phase65EulerVariableLags.lean#L311) assumes k ≥ 5, q > 0, nonzero integer a,h, aDₖ + hDₖ₋₁ = 2q and 2ᵛ ∣ q. For B = 9 or 17, if 2ᵛ exceeds 16(k+1) or 32(k+1) respectively, then |ah| ≥ B, **with 3 ∣ q required for B = 17**. At k = 6, 3·398959 − 5·18089 = 2·553216. Here 256 ∣ q, 256 > 224 and |ah| = 15, but 3 ∤ q. State the guarded implication and drop “sharp” unless optimality is supplied.
7. **M7 · Contradictory evidence labels survive the projection.** The following 21 downgraded scopes still open with “Lean-supported paper proof” or “Lean-supported paper deduction” after §3. GF-451, GF-452, GF-457, GF-458, GF-461, GF-462, GF-466, GF-469, GF-470, GF-474, GF-476, GF-477, GF-478, GF-483, GF-488, GF-489, GF-494, GF-502, GF-507, GF-511 and GF-518. Align the overall labels and keep the specific formal subclaims. I also reproduced the 29 mixed-labelled atlas entries in §3.5 with only paper rows left. Review each barrier's own evidence under E.4, since a link alone cannot settle its classification.
8. **M8 · The opening checker accepts corrupted evidence.** In separate in-memory trials the ordinary entry point returned `STATUS=OK` after deleting GF-558's repair body but keeping the heading, removing §3.5, making GF-50's proposed blurb overlong, changing CC-16's two downgrade votes to two retains, emptying GF-112's proof list, duplicating its first Lean link over the second, changing GF-23's statement to “false”, or replacing BC-33's change instruction with “leave unchanged”. Lines 460–482 iterate only existing fenced Before snippets. Inline blurbs, After text and the companion are unchecked. The vote gate checks only 63/34, and the benchmark gate checks ID presence. Require exact edits and vote cells, authenticate the opening records, validate projected fields and test these mutations. A printed hash alone enforces no comparison.

## Minor findings

1. **m1 · Two self-tests bypass the production checks.** Controls 04 and 12 (lines 578 and 655) compare local values chosen to differ. Feed mutated records through the same validators as normal runs. Require the intended rejection reason and distinguish mutation setup failures from validator failures. The other ten controls reached their respective validator branches on this revision.
2. **m2 · The fingerprint instructions in §1 line 29 fail against the opening registry.** `reader_schema.py` excludes blurbs from its digest and rejects status changes even for allowed IDs. Applying the suggested three-ID allowance produced 89 errors, comprising 88 status changes plus CC-35. Compare against an approved projection, then verify the three blurbs directly.
3. **m3 · GF-73 line 369.** Say “GF-68's equivalence with positive lower density”. Whether the Pell density is positive remains open. At denominator 21, the 42-step orbits give 13 hits for numerators 1, 2, 4 and 15 for 5 and 10. Thus 5 is the smallest coprime witness and the denominator carries the uniqueness claim.
4. **m4 · GF-604 line 540.** The [source](../../notes/phase81/Analytic/README.md#L124) gives exactly v₂(n!) factors of two in the reduced denominator of Sₙ once v₂(n!) > v₂(d). Remove the unnecessary bounded loss from the “exact” exponent. Keep the odd root class for the coefficients and the four partial-sum classes modulo 9 separate.
5. **m5 · Coverage summary line 53.** The list of “22” further tightenings contains 21, consistent with §3.4.
6. **m6 · GF-18.** The source starts at t ≥ 2. At t = 1 the odd class already includes divisor 1 at every n, so the extension works. For s pieces write “for every N, some piece has at least N/s hits” or state an upper-density bound for a fixed piece. A general cover need not have natural densities.

## Statement-level checks

I compared the registry statements with the cited Lean source signatures and linked deductions. I used the existing declaration manifest and did not rerun the Lean kernel or independently recertify the external literature. External theorems below are named inputs. The review concerns the length and scope of the deduction from them.

### All nine disagreements resolve to paper

| ID | Formal boundary and remaining argument |
| --- | --- |
| AC-10 | `few_symbol_words` counts finite strings. The orbit model, rational union bound and summability over the prescribed schedule require the measure argument. |
| CC-14 | `eventually_below` gives the upper rate. The matching lower rate and truncation error require the written prime and tail estimates. |
| GF-82 | `sqrtTwo_discrepancy_iff_ground_density` stops at ground density. Excursion lengths and the clipped and mean-height criteria remain written. |
| GF-93 | `liminf_wordFreq_1111_ge_of_nafDensityLE` needs numerical hypotheses. The squarefree saving, popcount estimate and reflection supply them. |
| GF-103 | The two guarded counts and `word_translate` are finite. Entropy passage and Lambert density estimates support the stated numerical conclusions. |
| GF-132 | `grouped_arrivals_add_digits_le_raw_add_carry` needs actual arrivals and carries. Group density, the tail estimate and power-radix transfer remain written. |
| GF-160 | The prefix bounds and resonance cells count indices. Positive tails, partial-cell equidistribution and the dimension law require further arguments. |
| GF-451 | `blockTail_denominator_descent` gives divisibility. The exact gcd recurrence, cycles, stems and periodicity test extend beyond the fixed-point and family theorems. |
| GF-589 | The finite cut and injection bound leaves the factorial-gap witnesses and automaton growth proof. See M3. |

### Actual cores of the nine proposed retentions

| ID | Source and short remaining deduction |
| --- | --- |
| CC-24 | `LogarithmPrimaryCharacters` identifies the component, joint remainder, numerator and coprimality. Drop zero frequencies. With Q ≤ Xʳ take ε = min(δ, 1/3)/(2r). The interval length and local orders exceed Qᵋ, allowing the named Bourgain–Chang input. |
| DS-07 | `irrational_iff_frequently_nonzero` gives irrationality. Truncations have denominators dividing pʲ b^(pʲ). The geometric tail allows any exponent between 1 and p for Ridout, or above 2 for Roth when p ≥ 3. |
| GF-112 | `InnovationInformation` proves two quadratic bounds and off-diagonal symmetrization. Set the 11 mass to max(0,p−1/4) and realize the stationary table by a Markov chain, using the zero law at p = 0. One unmatched endpoint costs at most 1/(2N) after pooling. |
| GF-140 | `MarkedListCapacity.selectedRowMass_le_exception_add_min` bounds selected rows. Sort capacities, fill successive batches from the largest columns, split the last good atom and put the exceptional mass first. Apply finite majorization for the two envelopes. |
| GF-199 | `RepresentationSynthesis` proves packing, unique maximal valuation, normal power-cut differences and discrepancy separation. With M2, use CR-07 and apply sign invariance and strong-dimension subadditivity to the normal difference. |
| GF-442 | `EulerCubeCoverage` and `JacobiTripleProduct` give the exact thresholds and product bridge. Evaluate at successive thresholds and just before the next for the ±1/2 limits. Counting odd indices in the first quarter of each dyadic range gives the 1/8 and 1/5 endpoints. |
| GF-449 | `LambertDivisibilitySpectrum` gives the finite ruler law, causality, irrational coverage, rational family and exclusions. Invoke the earlier GF-432 frequency identity, stabilize the congruences and use decidable comparisons of a computable irrational with rationals. The complement in the interval is countable. |
| GF-581 | `Phase73Finite.rational_graph_bound` needs `FiniteChecks h`. The [certificate checker](../../notes/phase73/graph_check.py) reproduced the expected JSON with 729 edges, 1,458 halves and 27,702 identity checks. Sharpness follows from `sharp`. The concrete table remains a finite certificate outside Lean. |
| CC-35 | `fredholm_radial_deficit` has error at most 2 at each endpoint. Each 01 contributes at least one unit of escape. Subtraction gives cH − 4 on [N,N+H). The proposed `input_sources = ["cult-claim-0002"]` is correct. Keep the result provisional and conditional for fixed 7/12 < a ≤ 1 and Nᵃ ≤ H ≤ N. |

### Other repair checks

- **GF-490 and BA-249.** [Equation (5)](../../notes/phase54/w1-pi-linked-bbp-astra.md#sharp-width-for-three-square-survivors-before-reading-any-digits) is positive for prime q. For distinct prime factors use coprime complementary factors, and for q = pᵉ use a = p^⌈e/2⌉ and b = 2a. Both composite constructions give zero. The corrected direction is right for the common restricted square test, counting label zero and varying anchor and placement for sharpness. The separate 11 and 23 digit tests and the definition of the third-largest count agree. The BA-249 Before sentence matches once.
- **GF-519, GF-536, GF-549, GF-558.** The return with trit a = 1 or 2 gives Pₙ = 3ʲPₘ + a, hence v₃(Dₙ+a²) = j at the stated nonzero cuts for d ∈ {2,5}. The normalized gap is N(1−D_N)/(log N)² with the universal quantifier inside each equivalence. The binary case has P = 0 and contraction factor one. [PhiTilde](../../NormalityChecker/Phase65SharpParity.lean#L35) is b(m−1)t + (b+m−1)S(bmt/(b+m−1)). The construction allows 0 ≤ t ≤ b⁻², strict improvement requires t > 0, and inversion uses 0 < δ ≤ Ψ(b⁻²).
- **GF-48, GF-50, GF-82, GF-103.** The audited comparison and independently derived entropy bound justify empty source lists where proposed. Broadhurst's preprint is registered and the new GF-50 cue is present. The rational shift statement agrees with `bbpHankel_det_padicValRat_of_pIntegral`. GF-50, GF-82 and GF-103 have 255, 251 and 252 code points respectively.
- **CC-72, GF-49, GF-56, GF-59, GF-62.** The TV and transport targets are distinct. The Gram determinant needs nonzero h, since h = 0 collapses rank. The almost-all quantifier ranges over starts. The gauge telescopes with zero initial value and vanishing terminal term, with p ∤ b needed for the unscaled invariant. The radius claim excludes rational series.
- **GF-176, GF-181, GF-190, GF-193, GF-198.** Keep the late-window limit before stretch tends to infinity, zero measure entropy on every relevant remainder limit and nonzero rational slopes. In I4.3 the slope is divisible by p, giving period dividing p^(a−1) for k ≥ a. The top-shell height charges the nonzero last numerator and all denominators.
- **GF-205, GF-214, GF-220, GF-476, GF-482, GF-529, LS-35.** The 8 + 8 subset split, active-node maximum, nonvanishing release and active-ray hypotheses agree. The absolute Padé estimate follows by reverse triangle inequality. The two-hit restrictions match the common odd coordinates and index classes. The fixed-point floor and multiplier quantifiers agree. Countably many closure stages do not imply a countable extension of a continuum-sized field.

## Verification receipts

- The Phase 99 table has 100 outright downgrades, four bundled fallbacks and 24 retentions. Subtracting those 24 from the live 121 mixed rows exactly recovers §6's prior 97-ID remainder. Both sets of 97 votes, the public summary, ledger and expected output agree on IDs and dispositions. The eight nonzero vote cells in published row order are 8, 4, 5, 52, 23, 3, 1, 1. No hold remains in the submitted table.
- I applied the proposed 46 text replacements across 33 registry rows and five source-list edits in memory. All Before strings matched uniquely. The proposed split is 8 unchanged mixed, 1 repaired mixed, 56 plain downgrades and 32 repaired downgrades. This projects 183 lean, 33 mixed, 787 paper and 23 computation before new results. All 660 Lean links and 324 proof references on the 97 rows survive in order. Independently checked 2,407 declaration occurrences at the indicated source lines and 1,093 proof-file references across 408 records. These counts include repeated references.
- `portal.check_registry` returned zero errors and one remaining GF-526 audit warning. All 1,026 blurbs passed `reader_schema.blurb_problems` with projected status and provisional flags. No duplicate was found. This was an in-memory validation of the proposal, without rebuilding generated pages.
- `portal.check_benchmarks` reported precisely nine errors before alignment. BC-33 retains one lean and nine paper records. BC-41 and BF-08, BF-09, BF-10, BF-15, BF-17, BF-20, BF-27 have respectively 6, 26, 11, 12, 9, 10, 23, 2 paper records. After setting those nine evidence fields to paper and updating BC-50's two ST-29 phrases, all three portal benchmark validators returned zero errors. BC-50 retains its lean radix entry. BF-18 and BF-26 retain GF-131. EOP-08 retains GF-216, GF-351 and GF-353. No mathematical status was changed.
- Compared all 24 retained record bodies with `a10bd09c0374`. Only GF-674 and GF-684 changed, solely in inputs naming GF-712 and GF-722. There are 187 Lean and 93 proof references. Spot checks included CC-02, GF-23, GF-131, GF-351, both closure rows, OP-08 and ST-21. GF-23 independently proves strict inclusion. Its improvement of GF-18 is the sole typed link to a downgrade.

### Binary replay

Python 3.13.13, clean checkout, raw subprocess pipes. Each invocation exited 0 with empty stderr. Both ordinary outputs had 22,459 bytes and zero CR bytes. Both self-tests had 572 bytes and printed 12 passes.

```sh
python -I -B notes/phase100/Coverage/check_audit_97.py
python -I -B -O notes/phase100/Coverage/check_audit_97.py
python -I -B notes/phase100/Coverage/check_audit_97.py --self-test
python -I -B -O notes/phase100/Coverage/check_audit_97.py --self-test
```

The only difference from [expected output](../../notes/phase100/Coverage/expected.txt#L12) was line 12.

```diff
-  docs/data/declarations.json=309b85ca97f7635a
+  docs/data/declarations.json=89e89eea5fffeb8a
```

Substituting only the opening 7,586-declaration manifest in memory reproduced the saved bytes exactly. The current manifest contains 7,607 declarations. The module count changed from 486 to 488, but the checker does not read the unit list. Preserve the opening receipt, clearly identify its revision, and generate a separate live receipt after wiring and the B1 fix.

| Output | SHA-256 |
| --- | --- |
| Saved | `1a18aefcb98d1cd0f60b209b032790c2f31434a4b46df1488e2e6766b6ee76d5` |
| Live, both modes | `e50b75bb804bd1e141447ff468aa3d4436b3451109abbd6d8c87b88ddc5804f1` |
| Self-test, both modes | `49a55cdb409fa3050e5b1900c5da43b086c215b1a5761556683f8f26b2054338` |

The independent AST scan found zero float or complex literals or constructors, divisions, powers or assertions. I traced the twelve rejection reasons. Independent changes to the live opening count and a count-preserving CC-27 promotion both failed closed. All five Coverage files decoded as UTF-8 without BOM and matched their Git blobs byte for byte. Privacy scans found no local paths, host identifiers or private references.

Finite checks certify tested inputs only. Lean 4 kernel checking and cross-model automated review are not independent human peer review.
