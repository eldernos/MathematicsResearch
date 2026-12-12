# Claim-to-source ledger for Paper I, version 3.0

| Evidence label | Assertion in this revision |
|---|---|
| Kernel-verified | The qualitative coprime c>2 scalar and joint theorems, inherited special cases, and the generic normality implication under retention. |
| Lean-supported paper proof | Normality for every rational polynomial of the three new individual degrees and nine new degree families. The explicit scalar exponent in the ordinary case also uses written analysis. |
| Paper proof | Digit recurrence, stronger variation bound, cubic reduction, cyclic descent, compactness of cuts and the uniform witness for each fixed degree. |
| Finite certificate | Complete interval partitions, six closed row sets, primality checks and three exhaustive modular subgroup tests. |
| Conditional | The generic implication requires retention. Whole-degree normality outside the established degrees follows if its full-shell nonvanishing test is supplied; the open-plateau criterion in §5 is also sufficient. |
| External input | Prior S08 and Manai statements for historical comparison. The quantitative section uses the cited exponential-sum literature and Erdős–Turán. The nine new families use no external analytic theorem beyond the verified transfer. |
| Open | The all-degree classification and normality of α(b,2)² − 2α(b,2) at each fixed odd radix. |

## Changes to Proposition 4.2 and Theorem 4.3

| Registry | Primary repository note |
|---|---|
| GF-241 | [Phase 40, K3](../../notes/phase40/w1-cyclotomic-classical-sol.md) |
| GF-260 | [Phase 41, M1](../../notes/phase41/w1-stoneham-classical-sol.md) |
| GF-276 | [Phase 42, Stoneham certificates](../../notes/phase42/w1-joint-crossapp-sol.md) |
| GF-338 | [Phase 44, §5.1](../../notes/phase44/w1-general-discovery-sol.md) |
| GF-388 | [Phase 45, Theorem 5.3](../../notes/phase45/w1-hj-phases-chains-sol.md) |

| d | Precision | Source cells | Minimum loss | Maximum loss | First maximum |
|---:|---:|---:|---:|---:|---|
| 129 | 917 | 414 | 783 | 916 | 524289/524288 |
| 130 | 921 | 331 | 791 | 920 | 259/256 |
| 256 | 2050 | 582 | 1801 | 2049 | 2129/2048 |

| Source | Multiplier | Prime | Finite arithmetic |
|---|---:|---:|---|
| GF-260 | 3 | 2731 | 1270 reachable rows |
| GF-260 | 4 | 43691 | 67643 reachable rows |
| GF-260 | 4 | 262657 | 42454 reachable rows |
| GF-276 | 4 | 178481 | 27100 reachable rows |
| GF-338 | 4 | 616318177 | 109562 reachable rows |
| GF-338 | 4 | 164511353 | 147977 reachable rows |
| GF-388 | 3 | 1103 | subgroup order 29, 900 tests |
| GF-388 | 3 | 2089 | subgroup order 29, 900 tests |
| GF-388 | 3 | 178481 | subgroup order 23, 576 tests |

The comparison with the sixteen posted descent pairs and all odd prime powers is in the [version changes](CHANGES.md). The proof instantiates the retention criterion once for each fixed degree. All real cuts, strict left limits and the shift from α to 2α enter the argument in §4. The computation tests membership in finite arithmetical sets and bounds 2-adic valuations. It uses no observed digit frequencies. [Manuscript](paper.pdf)

## Other claims

Theorem A and Theorem B formalize the q=c case of Mira Cult’s S08. Theorem 6.1 gives a scalar exponent for the prior effective saving. The quantitative proof includes a written short-orbit estimate. The established quadratic profile and criterion, all odd prime powers, the quartic theorem, least orbit order, plateau criterion, and conditional multi-polynomial pivot argument retain the hypotheses and evidence of the posted edition. ST-21, ST-22 and ST-34 give cycle bounds or radix classes for quadratics. These statements give no fixed-radix decision for the resonant example. [Posted statement-by-statement ledger](../01-stoneham-polynomials-v2/LEDGER.md) · [Historical comparison](PRIORITY_AND_READINESS.md)

GF-260 also contains a cancellation result using Tao–Teräväinen. Its M1 Stoneham certificate and the proof of Theorem 4.3 use the row recurrence, cyclic action and denominator retention. The analytic external input belongs to the separate cancellation assertion. [Phase 41 proof](../../notes/phase41/w1-stoneham-classical-sol.md)
