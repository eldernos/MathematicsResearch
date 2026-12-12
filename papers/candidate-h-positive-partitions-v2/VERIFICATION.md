# Verification record: Candidate H, version 2.0

## Source revision

| Item | Value |
| --- | --- |
| Lean, scripts and notes pin | `20df915da5b16ba7548c9eaa8d7c7234adaefd30` (Phase 42 theorem-index refresh; 2907 public theorems) |
| Phase 42 baseline receipt (Hail 8-stage run and GitHub Actions) | `b25ee4f` |
| Branch and base of this package | `t3/phase43-w1-paper-ab-v2`, branched at `428e434` (Phase 43 Stage 0) |
| Manuscript date and version | 3 December 2026, version 2.0 |

All Lean links in the manuscript point at the pinned commit `20df915`. This package did not rebuild Lean; the Lean statements are cited as kernel-verified on the strength of the Phase 42 Hail receipt `b25ee4f`. Each Lean line anchor used in the manuscript was checked to open on the declaration named, at the pinned commit.

## PDF

| Item | Value |
| --- | --- |
| File | [paper.pdf](paper.pdf) |
| Pages | 17 (letter) |
| SHA-256 | `6045bf5f5569044e86f9ed9c1bbc520e56535d5271cd5a0d92b1f5e07bd22250` |
| Built on | remote Linux server `hail` (SSH alias, not WSL), TinyTeX / TeX Live 2026, `SOURCE_DATE_EPOCH=1796256000` |
| Hail working directory | `/tmp/phase44-p1-repair-b` (removed after the build; the Phase 43 build used `/tmp/phase43-p1-repair-h`) |
| Sequence | `pdflatex`, `bibtex`, `pdflatex`, `pdflatex` (all with `-interaction=nonstopmode -halt-on-error`) |
| Size | 513,108 bytes |
| Copy-back check | PDF transferred as `gzip -c | base64 -w0` and decoded in Python; `sha256sum` on Hail and on the local copy are identical |

Build log summary (final pass): 0 undefined references, 0 undefined citations, 0 BibTeX warnings, 0 overfull boxes, 0 occurrences of `??` in the extracted text; eight cosmetic underfull-box notices (table cells, Lean links and one bibliography line). The PDF was rebuilt in the Phase 43 repair pass `Repair-P1-PaperAB-Sonnet` (R5 review findings C3.1, C3.2, M3.1, m3.1 to m3.4) and the earlier hash `da31d264...` is superseded. It was rebuilt again in the Phase 44 repair pass `W2-P1-Repair-ABCD-Sonnet` (all findings of `notes/phase44/w1-p1-manuscript-rereview-sol.md` for this paper: the unfinished aggregate preserves the negative part of each odd valuation, `M_G`, `E_G`, `R_G` reconciled, and the minor items); the Phase 43 hash `a6c398a7...` (16 pages) is superseded. Same build counts as above (0 undefined, 0 BibTeX warnings, 0 overfull; eight underfull). `independent_check.py` was re-run unchanged: ALL CHECKS PASSED.

Rebuild:

```
cd papers/candidate-h-positive-partitions-v2
export SOURCE_DATE_EPOCH=1796256000
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
bibtex paper
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
sha256sum paper.pdf
```

The hash is reproducible on the same TeX Live release; a different distribution may produce a different byte stream with the same text.

## Computations

### Independent check (this package)

`python3 -I -B independent_check.py`, standard library only, no float or complex literals and no true division (an AST audit at start refuses any). It does not import any repository verifier. Results (about 3.4 s):

* Exact exhaustive scalar bank: for every prime 5 ≤ *p* ≤ 251 the least universal width *h*(*p*) such that, for every *B*, the subset sums of {*B*<sup>*m*</sup>/*m* : *h* ≤ *m* < 2*h*} fill 𝔽<sub>*p*</sub>. No universal width below *p*/2 exists for *p* = 5, 7, 11, 13; the maximum over the remaining primes is 13 (at *p* = 193, 239); *h*(101), *h*(151), *h*(199), *h*(251) = 12, 11, 12, 12; the counting bound 2<sup>*h*</sup> ≥ *p* holds throughout.
* Modulo *p*² finite measurements for *p* = 37, 43 (least covering width 13 or 14 for the bases 1, 2, 1+*p*).
* The descent lemma replayed at *X* = 4, 8, 16: groups of 5, 11, 23 indices closing at 48, 160, 576, with dyadic sum (reduced denominators 2⁵², 2¹⁶⁵, 2⁵⁸²) verified by exact arithmetic.
* Fermat self-similarity for *p* ≤ 13, *e* ≤ 2; conservation of the odd denominator at *N* = 160; every odd prime in (*N*/2, *N*] divides the denominator of the partial sum for *N* = 50, 100, 150, 200.
* Factorial rows: all 65,535 subsets of {1..16} for *b* = 2 (groups of size ≥ 2 with sum in ℤ[1/2] have top ≤ 4; admissible singletons {1}, {2}); the largest *t* ≤ 20,000 with *t*−1 and *t* both *b*(*b*+1)-smooth is 9, 9, 81, 64 for *b* = 2, 3, 5, 6.
* Selective localization: valuations of Li₃(2/3) and Li₄(3/4) for *n* ≤ 255; pole sum of Li₃(2/3) not 2-integral; the group {5, 10, 30, 90} of Li₃(2/3) has reduced denominator 3⁹⁶ in ℤ[1/6]; {1, 2, 3, 4} of Li₄(3/4) has denominator 2¹⁶·3; exponents 4*s*+3 = 15, 19 (the cited extension with the elementary bank of Theorem C).

Result: `ALL CHECKS PASSED`.

These are finite measurements. They certify the stated instances and do not establish any asymptotic theorem or the Breuillard–Varjú and Dobrowolski inputs. Section [6] also checks, exactly, that the product of all primes ≤ *x* is below 4^*x* for every *x* ≤ 3000 and records the least power of two *H* = 2^*k* satisfying the four sufficient inequalities of the elementary joint bank (Section 4 of the manuscript) for bit lengths 256, 512, 1024 and (*S*, *A*) ∈ {(1,1), (2,1), (1,2)}.

### Repository verifier

`python -I -B scripts/phase42_partitions_astra.py` (about 8 s) ends "All finite certificates passed": 21,908 successful base tests with last (*p*, *h*) = (503, 14); 15 inverse-square banks modulo *p*²; 4 full joint banks in ℤ/*p* × ℤ/*p*² for *p* = 43, 47; the shifted exceptional bank (all 64 even-coordinate targets modulo 16); 336 native paired BC-13/BC-24 pole projections; disjoint reserved windows with closing indices [1, 160, 3328]; log 2 prefixes through cutoff 128 with last denominator 1270; standalone octal and radix-thirty slot prefixes. These are Finite certificates.

## Repository gates run for this package

Run before commit (results in the commit report): `python -B scripts/portal.py check`, `python -B papers/check_release.py --require-all`, `git diff --check`, and both `independent_check.py` scripts.

## What this record does not establish

* Cross-provider AI review is not independent human peer review. Every proof has had AI review only.
* **Breuillard–Varjú Proposition 24 and Dobrowolski** were verified against the primary texts by the Phase 43 audit `S0-Audit-Banks-CM-Automata-Sol` (`c8d554b`, cross-checked by `R1-Gemini`, `d0cc84b`). That is an AI audit, not independent human verification.
* The fixed-stride (residue-class) scalar bank, the general (*S*, *A*) elementary bank and the elementary Chebyshev-type bounds are proved in full in the manuscript. The several-row, slot, localization and doubled-logarithm statements (Cited extension E and the doubled-log paragraph) are **not** proved there: they are cited from the Phase 42 note with outlines only.
* Readiness and gates: [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md).
