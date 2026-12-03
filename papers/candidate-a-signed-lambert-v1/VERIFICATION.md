# Verification receipt — Candidate A

Candidate: *Digit Asymmetry and Simple Nonnormality in Signed Lambert Series*, unreleased candidate v1.0, assembled 2 December 2026 (Phase 42, W1-P3). Research and Lean checkpoint `b4c8865f9730b58d84492848d8964e804d87f74b`; the project-wide eight-stage Hail verification for that checkpoint is recorded in [notes/phase41/verification.md](../../notes/phase41/verification.md) and in the Phase 41 W4 receipt commit `343979cae3cd25d5fc50e4895a34ef37505b59a2`. [Claim ledger](LEDGER.md) · [Readiness](PRIORITY_AND_READINESS.md) · [Metadata](metadata.toml)

Cross-model review is not independent human peer review. Nothing below is a referee report.

## Manuscript build (Hail)

| Item | Result |
|---|---|
| Host | `ssh hail` (Linux, TinyTeX); no WSL |
| Directory | clean `/tmp/phase42-canda-repair` (rebuilt after the Campaign VIII cross-provider repair pass), removed after copying the PDF |
| Sequence | `pdflatex`, `bibtex`, `pdflatex`, `pdflatex` (`SOURCE_DATE_EPOCH=1796169600`, `TZ=UTC`) |
| Pages | 14, US letter |
| Undefined references / citations | 0 / 0 |
| BibTeX | 11 entries, all cited, no warnings |
| Overfull boxes | 0 |
| Underfull boxes | 1 (badness 5345, front matter, cosmetic) |
| `paper.pdf` SHA-256 | `a996c8f613572b9c2026e8b8005f8a9743631003060d1799a8bf3c965a2a28e1` (rebuilt after the repair pass; the previous digest `4aa966ff…97f5` is superseded) |

The PDF was compiled on Hail from `paper.tex`, `byline.tex` and `references.bib` in this directory and copied back unchanged.

## Statement-to-declaration map (pinned at `b4c8865`)

Kernel-verified declarations that the manuscript quotes. Line numbers are those of the pinned checkpoint.

| Manuscript statement | Lean declaration | Line |
|---|---|---|
| Prop. 2.1 coefficient valuation and decomposition | `SignedLambertAsymmetry.coefficient_valuation`, `coefficient_decomposition` | 44, 52 |
| Cubic minorant and integral (`k ≥ 78`) | `SignedLambertAsymmetry.p3_minorant`, `Q3_integral` | 102, 117 |
| Prop. 3.1 signed-floor conservation | `SignedBorrowClosure.floor_sub_bounds`, `signed_digit_succ`, `signed_prefix_conservation` | 25, 91, 122 |
| NAF block floors `1/4, 1/4, 9/32` | `SignedBorrowClosure.naf_block_floors` | 343 |
| Asymmetric normalization (finite multisets) | `JointArithmeticFrontiers.asymmetric_signed_normalization` | 41 |
| Periodic asymmetric normalization | `JointArithmeticFrontiers.periodic_asymmetric_signed_normalization` | 87 |
| Signed suffix borrow | `JointArithmeticFrontiers.signed_suffix_borrow` | 102 |
| Base-16 block costs and uniform floor | `JointArithmeticFrontiers.hexadecimal_block_costs`, `hexadecimal_uniform_block_floor` | 214, 221 |
| Weighted block floors | `FrontierEscape.weighted_block_floors`, `weighted_block_floor_base32_opt` | 1410, 1422 |
| Theorem C(d) | `Base256Lambert.normalIn_of_normalIn_pow`, `erdosBorweinPlusPow_not_normalIn_two_pow`, `erdosBorweinPlusPow_disjunctive_nonnormal`, `erdosBorweinPlus_eight_not_simplyNormal_base256` | 17, 36, 41, 559 |
| Theorem D(d): source-displacement boundary flux (summation by parts for the endpoint-count bound) and matching credit | `ArithmeticSynthesis.discrete_boundary_flux`, `source_boundary_flux`, `source_disjoint_matching_bound` | 1196, 1214, 1249 |
| Companion `200/(411k)` inequality | `ArithmeticSynthesis.divisor_difference_binary_bound` | 1308 |

**Kernel-verified.** The Phase 41 receipt reports that `Audit.lean` found standard axioms only (`propext`, `Classical.choice`, `Quot.sound`), zero `sorry`/`admit`, and that `lake env leanchecker NormalityChecker.ArithmeticSynthesis` passed. The `Base256Lambert` file has no external input.

**What Lean does not check here.** The kernel does not verify the passage from finite carry identities to the infinite series: the arrival-set densities, the Bonferroni and local-Gaussian moment bounds, the Poisson–Dirichlet limit, the Halász-type phase equidistribution and the Euler-product transfer are written proofs. These are labelled *Lean-supported paper proof* or *Paper proof* in the manuscript.

## Exact certificates

`checks/replay_certificates.py` reproduces, in exact integer and `Fraction` arithmetic with no floating point, the finite identities quoted in the paper: the coefficient table, the cubic integral `3526006879/6936000000 > 1/2`, the two-state block-floor tables, the base-16 mean `33/16` (recomputed from scratch) and the total-variation inequality checked against the quoted `GF-231` certified arithmetic-cost bound `2.026393745` (a quoted input; its full prime-convolution certificate is in `scripts/phase40_signed_lambert_astra.py`), the total-variation constant `> 0.009026563`, and the companion inequality `200/(411k) < 1/2` for `k = 1, …, 399`.

```sh
python3 -B checks/replay_certificates.py
```

Result: `all replay assertions passed`, on the author's Windows host and on Hail (Python 3, no dependencies). **Finite certificate.** The script is a reproducibility aid; it is not a substitute for the kernel check and verifies no asymptotic claim.

The larger certificates (octal circulation with 38 states and 77 edges at 2,000,000 digits, period-3 margin `[−0.008442473, −0.008349579]`, enclosures at `k = 16` and `k = 15`) are produced by the project scripts named in the ledger, which were run in the Phase 41 Hail gate:

```sh
python3 -B scripts/phase40_signed_lambert_astra.py
python3 -B scripts/phase40_cross_track_exploitation_astra.py
python3 -B scripts/phase41_signed_octal_binary_astra.py
python3 -B scripts/phase41_cross_track_exploitation_astra.py
```

These scripts were not re-run in W1-P3; their recorded Hail exit status is in the Phase 41 receipt (Stages 3 and 5).

## External inputs

Mertens estimates; Halász 1968; Granville–Soundararajan 1999, Corollary 1 (arXiv HTML text read by the Phase 41 W2 audit, journal version not checked), used for the quantitative least-bit phase law in Theorem C and Theorem D(a)–(c) and not for the matching count or the `200/(411k)` companion bound; Billingsley's Poisson–Dirichlet limit; Reitwiesner 1960. **External input**, used as stated.

## Citations and links

All eleven bibliography entries are cited at least once (no undefined keys; one unused entry was removed before the final build). The `\leanref` anchors point at the pinned checkpoint `b4c8865`; the line numbers in the table above were checked against the pinned Lean files in this repository before the PDF was built.
