# Verification record: Candidate I, version 2.0

## Source revision

| Item | Value |
| --- | --- |
| Lean, scripts and notes pin | `20df915da5b16ba7548c9eaa8d7c7234adaefd30` (Phase 42 theorem-index refresh; 2907 public theorems) |
| Phase 42 baseline receipt (Hail 8-stage run and GitHub Actions) | `b25ee4f` |
| Branch and base of this package | `t3/phase43-w1-paper-ab-v2`, branched at `428e434` (Phase 43 Stage 0) |
| Manuscript date and version | 3 December 2026, version 2.0 |

All Lean links in the manuscript point at the pinned commit `20df915`. This package did not rebuild Lean; the Lean statements are cited as kernel-verified on the strength of the Phase 42 Hail receipt `b25ee4f`.

## PDF

| Item | Value |
| --- | --- |
| File | [paper.pdf](paper.pdf) |
| Pages | 16 (letter) |
| SHA-256 | `4913993ee3311e6bfcc054c180c7a50ac75040658eefbda6d8019ff3048108c6` |
| Built on | remote Linux server `hail` (SSH alias, not WSL), TinyTeX / TeX Live 2026, `SOURCE_DATE_EPOCH=1796256000` |
| Hail working directory | `/tmp/phase44-p1-repair-a` (removed after the build; the Phase 43 build used `/tmp/phase43-p1-repair-i`) |
| Sequence | `pdflatex`, `bibtex`, `pdflatex`, `pdflatex` (all with `-interaction=nonstopmode -halt-on-error`) |
| Size | 519,983 bytes |
| Copy-back check | PDF transferred as `gzip -c | base64 -w0` and decoded in Python; `sha256sum` on Hail and on the local copy are identical |

Build log summary (final pass): 0 undefined references, 0 undefined citations, 0 BibTeX warnings, 0 overfull boxes, 0 occurrences of `??` in the extracted text, 0 hyperref warnings; four cosmetic underfull-box notices (the Lean-link line of the evidence list and one bibliography line). The PDF was rebuilt in the Phase 43 repair pass `Repair-P1-PaperAB-Sonnet` (R5 review findings C2.1, M2.1 to M2.3, m2.1 to m2.5) and the earlier hash `1169269e...` is superseded. It was rebuilt again in the Phase 44 repair pass `W2-P1-Repair-ABCD-Sonnet` (all findings of `notes/phase44/w1-p1-manuscript-rereview-sol.md` for this paper: complete cancellation of streams, head initialization and `H_pre`, a single progression convention, and a direct finite-state gambling proof of dimension 0 in place of the binary-only BHV citation); the Phase 43 hash `9d84ee5d...` (16 pages) is superseded. Same build counts as above (0 undefined, 0 BibTeX warnings, 0 overfull; four underfull). `independent_check.py` was re-run unchanged: ALL CHECKS PASSED.

Rebuild:

```
cd papers/candidate-i-qseries-automata-v2
export SOURCE_DATE_EPOCH=1796256000
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
bibtex paper
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
sha256sum paper.pdf
```

The hash is reproducible on the same TeX Live release; a different TeX distribution may yield a different byte stream with the same text.

## Computations

### Independent check (this package)

`python3 -I -B independent_check.py`, standard library only, no float or complex literals and no true division (an AST audit at start refuses any). It does not import any repository verifier. It rebuilds the oriented residue automata from the definitions, a generic multi-series automaton with exact multiquadratic-field arithmetic and the Weyl phase boxes, and re-derives:

* sharp series at (*b*, *k*) = (2, 2), (2, 3), (3, 2) with uniform site measure;
* dilated Jacobi laws: φ(−2<sup>−4</sup>)/5 order 2 (discrepancy 2/5), /15 order 3 (7/30), 23φ(−2<sup>−8</sup>)/255 order 3 (46/255), 11φ(−2<sup>−8</sup>)/255 order 4 (61/510), φ(−2<sup>−8</sup>)/527 order 4 with mass of 00000 equal to 7/200;
* maximal order 1 at denominator 7 over all numerators and dilations (finite instance of the kernel-verified exclusion);
* ψ(1/2)/*d* one-frequency < 1/2 and φ(−1/2)/*d* exact order 1 for odd *d* ≤ 101;
* the algebraic spectrum: −*S*₁+*S*₂ → 1 − √2/4; −*S*₁+*S*₂+*S*₃ → *W* = 1 − √2/4 − √3/6 + √6/18 (exact win probability in the field, enclosed in [0.493854238299, 0.493854238299]); nonvanishing of all 2<sup>*r*</sup> radical coefficients for *r* ≤ 4 at the primes 2, 3, 5, 7; the density formula;
* the joint laws (Ψ/3, *U*/3): masses (2,3,1,2)/8, discrepancy 9/16, and (*DE*/3, *V*/3): digit masses (4,3,2,3)/12, discrepancy 5/9;
* 100,000-digit prefixes of two Jacobi expansions against their exact laws (finite measurements, within 1/100).

Result: `ALL CHECKS PASSED`, wall time about 75 s (84 s in the first run).

Not independently replayed by this script (certified only by the repository verifier below): minimality of the denominators 255 and 527, and exact order 1 of φ(−1/2)/*d* for every *d* ≤ 50,000.

### Repository verifier

`python -I -B scripts/phase42_automata_astra.py` (about 8 s). Output lines relevant here: "undilated signed theta through denominator 50000: exact order one"; minimum (order, denominator, numerator, dilation) = (1,1,1,1), (2,5,1,4), (3,15,1,4), (4,255,11,8); "minimum at order four with numerator one and variable dilation: 527"; the three-clock winning volume for (1, √2, √3, √6) with coefficients (1, −1/4, −1/6, 1/18); and the finite Euler-operator law tables. These are Finite certificates.

## Lean statements cited

See [LEDGER.md](LEDGER.md), section 3. The decisive kernel-checked statement for the headline exclusion is `NormalityChecker.ArithmeticOptimization.theta_seven_order_two_exclusion`.

## Repository gates run for this package

The following were run on the package before commit (results recorded in the commit report):

* `python -B scripts/portal.py check`
* `python -B papers/check_release.py --require-all`
* `git diff --check`
* both `independent_check.py` scripts of Candidates I and H (version 2)

## What this record does not establish

* Cross-provider AI review is not independent human peer review. The multi-clock theorem and the passage to infinite series have had AI review only.
* Finite computations certify only the instances checked.
* The publication readiness verdict and remaining gates are in [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md).
