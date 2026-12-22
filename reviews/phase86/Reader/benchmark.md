# Phase 86 G2 · Benchmark and provisional summary review

**Correct only after restriction.** At `043f1d06d681a393a67b6020563a7d1e86d9e00e`, several short descriptions allow stronger readings than the evidence supports. The proposed patch has 26 entries. The clearest errors are the nonexistent impossibility theorem in GF-65, the wrong reading base in GF-107 and the missing schedule index in OP-15. The table separates substantive objections from clarifications that prevent a plausible misreading. The registry and all benchmark labels remain untouched.

This is an additional independent AI pass on mathematical fidelity to the pinned records. Cross-model review is not independent human peer review. I compared the summaries in batches with the registered statements, scope, evidence and input metadata, using the cited notes or Lean types for disputed points. The review does not reprove the corpus, certify the outside sources or rerun the underlying calculations. Finite checks establish only finite facts.

## Coverage ledger

I took the union of every top-level `registry_ids` list in the four [suites](../../../docs/benchmarks), including finite records when linked. Every referenced result resolves.

| Suite | Rows | Links | Distinct results |
| --- | ---: | ---: | ---: |
| Classical constants | 50 | 753 | 351 |
| Arithmetic families | 27 | 634 | 428 |
| Occurrence targets | 28 | 239 | 125 |
| Open problems | 15 | 120 | 93 |
| Combined | 120 | 1,746 | 595 |

I joined every `result.input_sources` key to the [input register](../../../docs/data/external-inputs.toml) by `source.key`. All 103 references resolve. There are 71 preprint references and five unrefereed-claim references across 55 results, with no withdrawn source. The other 27 references are published. Of the 55, 45 are suite-linked. The ten additional results are CC-69, CC-73, GF-193, GF-197–198, GF-218, GF-225, GF-544, GF-553 and GF-596.

I also scanned statements for BC, BF, OB and EOP codes and the literal suite fields `name`, `constant` or `title` at word boundaries. I removed Markdown emphasis, braces, dollar signs, backslashes and sub/sup tags, normalized Unicode with NFKC, folded case and collapsed whitespace. The code scan found 109 IDs, including GF-208 and GF-299 outside the linked and provisional sets. The name scan found 421, with 425 in the combined text scan. This added 81 to the first 605, for **686 candidates**. Short names such as e can also denote variables. A second scan for variants such as log 2, Stoneham, Lambert, Euler products, BBP, Pell and radicals expanded the candidate list to 739. To avoid relying on alias matching I screened the remaining 136 summaries as well. A text hit alone does not warrant a new benchmark link.

| Registry | Screened | Linked | Provisional | Name or code | Replacements |
| --- | ---: | ---: | ---: | ---: | ---: |
| AC | 11 | 1 | 0 | 0 | 0 |
| CC | 77 | 46 | 22 | 34 | 3 |
| CR | 7 | 7 | 0 | 1 | 0 |
| DS | 11 | 8 | 0 | 0 | 0 |
| GF | 615 | 434 | 32 | 345 | 12 |
| LS | 63 | 50 | 1 | 28 | 8 |
| MW | 10 | 10 | 0 | 0 | 2 |
| OP | 22 | 7 | 0 | 3 | 1 |
| ST | 35 | 24 | 0 | 8 | 0 |
| SY | 24 | 8 | 0 | 6 | 0 |
| Total | 875 | 595 | 55 | 425 | 26 |

Each family was covered from 01 through its screened count without omissions. The columns overlap. I read the provisional entries together, then the other families and the remaining GF entries in batches ending at 106, 215, 320, 423, 520 and 615. I checked for changed objects, conditions, rates, numerical bounds, evidence claims and omissions of exceptional cases, returning to the full records where the comparison raised a question. The 849 IDs outside the table below have no proposed change in this pass. Of the replacements, 21 are linked, seven are provisional and five are both. CC-25, GF-291 and OP-15 came from the wider screen.

**Provisional IDs** (inclusive ranges within each family)

- CC 51–62, 64–66, 68–70, 73–75, 77
- GF 43, 53, 56, 69, 127, 193, 197–198, 218, 225, 236–237, 239, 243, 261, 272, 284, 402, 441, 524–525, 528, 530–531, 533, 538, 544, 552–553, 555, 560, 596
- LS 59

I checked which part of each multi-claim record actually uses the input. For example, GF-560 selects the kernel-verified independence implication and sharpness example in Part A. The unrefereed application belongs to Part D. GF-544 and GF-553 withhold priority in light of the preprints. GF-127 distinguishes the external claim from its written reconstruction. CC-66 uses the large-stretch window of [Words](../../../notes/phase71/Words.md), while the additional logarithmic forms estimate there concerns fixed stretch. The explicit provisional wording in CC-21, CC-35 and the related Lambert reconstructions was also checked even where no provisional key was attached.

## By-ID objections and proposed disposition

Each row maps to one replacement in `fixes/benchmark.json`. The primary source for each is the same ID in the [registry](../../../docs/registry), including its scope and proof list.

| ID | Finding | Why the replacement is narrower or more precise |
| --- | --- | --- |
| CC-25 | Scope | “Most prime choices” and “short windows” lose the band and minimum power length inherited from CC-24. A one-point window cannot give cancellation. |
| CC-64 | Input | The pointwise rate uses both Ringer and the pinned Bugeaud preprint, Theorem 1.1 (1.2), in [Rates](../../../notes/phase71/Rates.md). The register still awaits comparison with the published version. |
| CC-73 | Condition | The high-probability onset belongs to independent draws. Ringer alone supplies no effective orbit estimate for the actual sum. [G1a–c](../../../notes/phase81/Rates/README.md) require a separate quantitative premise for that transfer. |
| GF-56 | Quantifier | Fix the word before the window onset. A finite window cannot contain every word at once. Keep the shorter all-window extension conditional on the unrefereed GRH input. |
| GF-65 | Overclaim | [E2.2](../../../notes/phase27/lambert-frontier-continuation.md) supplies a threshold for each word. Dependence in this proof does not exclude one common threshold. |
| GF-69 | Limit | The written sieve result bounds liminf and limsup away from the endpoints. “In the limit” suggests convergence. Keep the preprint-dependent squarefree claim separate. |
| GF-107 | Wrong base | The [0.260666 bound](../../../notes/phase31/lambert-reciprocal.md) counts overlapping binary 0000 at stretch six. The 64 is the series parameter. Four base-64 zeros would require 24 bits. |
| GF-197 | Domain | An empirical law on starts requires a nonempty finite sample. The preprint attribution concerns the dimension inequalities. |
| GF-236 | Scope | The unique valuation maximum is for finite intervals of seeds. Allowing the entire infinite run of rays would include ln 2. |
| GF-291 | Object | The formula is for the Baum–Sweet real formed in base b and measured in b. “The constant … in every base” suggests changing the reading base of one fixed real. |
| GF-327 | Object | Group the logarithm argument before dividing by the root. The obstruction concerns only the ratio 3/4 representation of BC-26. See [Exclusion 2](../../../notes/phase44/w1-finite-family-sol.md). |
| GF-334 | Scope | Restore the nonzero integer polynomial and division by the prime power in the [Euler operator proof](../../../notes/phase44/w1-general-discovery-sol.md). The zero operator would yield just the zero stream. The positive extra mass is a combined mass. |
| GF-401 | Hypothesis | A constant stream vacuously satisfies a condition on successive changes. [Theorem 6.3](../../../notes/phase45/w1-abc-alternative-sonnet.md) starts with an infinite sequence of changes. |
| GF-477 | Alignment | Both summands are read at the same shift, allowing every shift. “Aligned” can suggest only disjoint pairs. The converse uses irrationality of the sum, satisfied by ln 2. |
| GF-574 | Exception | The [Pell estimate](../../../notes/phase71/Pell/Separation.md) exempts exact integers. Even the zero coefficient pair violates an unrestricted positive lower bound. The repetition result has an offset cutoff. |
| LS-30 | Hypothesis | Small widths alone allow bounded widths. The permutation law requires nondecreasing widths tending to infinity with square negligible relative to the shell scale. |
| LS-33 | Object | Identify the [prefix-path family](../../../notes/phase83/Fields/README.md). Taking all subsums would put ln 2 in the field and make the irrational-element assertion apply to the unchanged total. |
| LS-53 | Cost and scope | The polynomial cost is in the numerical index. [WideFast](../../../notes/phase86/Selection/Wide/README.md) covers independently chosen nonempty proper unions. Its count does not carry the full weighting theorem. |
| LS-58 | Threshold | “Shorter than about” risks including arbitrarily small relative slack. The proof fixes positive slack before taking the cutoff large and changes initialization. |
| LS-59 | Condition | The inherited denominator and protected-digit conditions, sufficiently late scales and fixed multiplier matter. See [Resets and errors](../../../notes/phase86/Logarithm/README.md). The conclusion gives no density for genuine hits. |
| LS-61 | Clarification | Identify the fifth value and allow separate nonempty proper label sets. Exclude any transfer to the original totals. |
| LS-62 | Clarification | Exposure means a nonzero formal coefficient. Counting by numerical equality of real constants would require another argument. |
| LS-63 | Clarification | Name the exponential averages and the two inputs to the common bound. The obstruction applies to the direct comparison at a fixed nonzero frequency. |
| MW-04 | Domain | [dense_polynomial_normal](../../../NormalityChecker/DensePolynomial.lean#L118) takes a natural order. The degree inequality alone in prose can suggest arbitrary real exponents. |
| MW-08 | Domain | Restore the rational polynomial coefficients and integer orders inherited from LS-09. Arbitrary real coefficient scaling could turn an individual nonzero sum into a rational. |
| OP-15 | Wrong hypothesis | [Section 2](../../../notes/phase19/nonlinear.md) requires the position at index ⌊ck⌋ divided by the position at k to tend to zero. Dividing the index itself by the position would allow quadratic schedules, whose position ratio tends to c². |

## Endpoint checks

All three [endpoint results](../../../notes/phase86/Endpoints/README.md) are Paper proof and linked to BC-09, BC-12 and BC-22. Their mathematical conclusions pass with the scope above.

- **LS-61, §4.** On the attainable space the cubic and quadratic coefficients eliminate the two polynomial entries in a constant character. The remaining linear rows have determinant 96/7. Separate proper sets still allow the needed variations. The almost-sure law and deterministic construction are separate assertions. Taking every class removes the variation. Neither harmonic coordinate is among the five.
- **LS-62, §5.** Balancing the formal character at the zero and all-ones vertices adds at most two support points. Slicing on a distinguishing bit lowers the degree of the vanishing moments by one in each slice, giving at least 2 raised to d+1 points before subtracting two. For degrees one through three this gives 2, 6 and 14. Inclusion and exclusion attain them. An additive complementary pair can recover all totals.
- **LS-63, §6.** For shared length J′ the difference average forces nB ≥ min(n,J′)(1−ε) − max(n−J′,0). For n below J′ this gives B+ε ≥ 1. Otherwise adding the discarded n−J′ terms and εJ′ and dividing by J′ gives at least 1 again. The proof leaves estimates that use different bounds for the two averages untouched.

## Verification

The dispatch baseline is `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41`. All 860 baseline records retain their non-blurb fingerprints and labels. The 15 additions are CC-76–77 and LS-51–63. Comparing parsed suite records against that commit found only added registry links at BC-08, BC-09, BC-10, BC-12 and BC-22. No roster, evidence or status changed. The input register is unchanged.

```sh
python -B scripts/reader_schema.py fingerprint --check notes/phase86/Reader/Schema/baseline-17e08383.tsv
python -B scripts/reader_schema.py check
python -B scripts/reader_schema.py import fixes/benchmark.json --replace
```

The fingerprint check found zero problems. The schema check found 875 of 875 blurbs and zero errors. Dry-run import accepted 26 replacements across five files. The longest proposal has 277 Unicode characters. No registry edits were applied.
