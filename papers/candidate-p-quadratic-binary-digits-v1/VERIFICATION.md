# Verification record — Candidate P (unreleased candidate)

Drafted 5 December 2026 by the Phase 51 Track P agent (`W3-Paper-Sonnet`, Claude Sonnet 5.5), compiled on Hail by the coordinator, cross-provider reviewed by `R3-Paper-Astra` (`notes/phase51/r3-paper-review-astra.md`, Verdict: `Revise`; all 10 findings repaired), and recompiled on Hail. **Cross-provider AI review is not independent human peer review.** No human specialist has read this manuscript.

The drafting agent ran **no** `lake build`, used **no** Hail connection and made **no** git write (executing only `independent_check.py` on Windows). The coordinator compiled `paper.pdf` on Hail and replayed the end-of-phase release gate on Hail.

## 1. PDF build

Compiled **on Hail** by the coordinator (TinyTeX TeX Live 2026, throwaway `/tmp/cand_p_build`, `SOURCE_DATE_EPOCH=1796342400 TZ=UTC`, `pdflatex` + `bibtex` + `pdflatex` ×2):

| Check | Result |
|---|---|
| Pages | **21**, US Letter (`612 x 792 pts`) |
| Size | 622,562 bytes |
| Undefined references / citations | **0 / 0** |
| BibTeX warnings | **0** |
| Overfull `\hbox` / `\vbox` warnings | **0 / 0** (standard `T1/lmr/bx/sc` font-shape substitution and math-in-PDF-bookmark `hyperref` warnings only) |
| SHA-256 of `paper.pdf` (Hail = local) | `58e04efc690fc192e9d65e0c77cdac1c113b1880bd7441b814c2e0d6b2ef8f1c` |

## 2. Exact check script

`independent_check.py` uses only the Python standard library, exact integers and `fractions.Fraction`, no floating point, no `assert`, no project import. It audits its own source for those properties at start-up.

Platform: Windows 11, CPython 3.13.13. Each run took about 7 s.

| Invocation | Exit | stderr | stdout |
|---|---|---|---|
| `python -I -B independent_check.py` | 0 | empty | 18 lines, 1778 bytes with CRLF, SHA-256 `42086f664b32aefb99671d922c4f067a72632da4689aa49f182c0859f1fe6fb5` |
| `python -I -B -O independent_check.py` | 0 | empty | byte-identical to the row above |

The CRLF is the Windows console translation. With line endings normalized to LF the stdout is 1760 bytes with SHA-256 `a89956e901eef8e95a45ed4b9d894bd741c726c5a635a46538acd73107ea01dc`; **a Linux run (Hail) should reproduce the LF value**. The script file has no CR. Last stdout lines: `independent checks run: 21510` and `all independent checks passed`.

### What each section replays

| § | Check | Checks the paper statement |
|---|---|---|
| 1 | π enclosure | constants below |
| 2 | Degree-11 Bernstein certificate: 8 cosine and 14 sine dyadic cells, exact bound 5633642896/5168950875 | β₂ ≥ 5633642896/5168950875 > 10899/10000 |
| 3 | Mixed-frequency certificate, 1025 and 2049 nodes, Taylor and secant margins, quadratic projection (*E* = 2260) | β₂ > 110369/100000 |
| 4 | Cubic vector (2, 4, 5, 6, 5, 4, 2) with *d* = 107/1000, scaled bound −222029; *D* ≥ 4 vector (2, 4, 5, 5, 4, 2) with *d* = 23/200 over 110 exponent cells, scaled bound −1035080 | β₃ > 1107/1000, β<sub>*D*</sub> > 223/200 |
| 5 | Abel enclosures: 4/π ∈ [1.27323, 1.27324), *D* = 3 ∈ [1.40435, 1.40436), *D* = 4 ∈ [1.48154, 1.48155) | β<sub>*D*</sub> ≤ Γ(1+1/*D*)<sup>−*D*</sup> |
| 6 | κ(*q*) for the 151 odd *q* ≤ 301 (cycle and totient-walk forms agree); κ₂, κ₃, κ₄ = 2, 3, 12; ternary κ = 1, quaternary 7/18, 1/√5 value 3/5; ternary multiplication-by-5 triples | cycle constants, base-*b* departures, 1/√5 bounds |
| 7 | 9216 instances of the complement carry identity *T*′<sub>*k*</sub> − *T<sub>k</sub>* = *A*(*k* − 1 − 2*S*(*k*)) − *B* | Proposition on complements |
| 8 | 1100 binary digits of six numbers from exact integer-polynomial bisection; carries (truncated tails compared to exact integer recurrences with tolerance 2<sup>−100</sup>); exact integer ordinary zero carries at cut 17 (√2) and at cuts 4 and 5 (φ) | digit sanity checks only |
| 9 | decimal constants 1.476414…, 1.485725, 1.48526, 1.49195, 1.91255, 1.05056, 0.81376, 1.4277 | numerical values quoted in the text |

These are finite measurements and finite exact certificates. They do not establish any asymptotic statement about an actual algebraic number; the asymptotic content rests on the paper proofs and on Ridout (1957), an **External input**.

## 3. Lean evidence (carried over, not produced here)

Module `NormalityChecker/GlobalArithmeticBounds.lean`: 75 public declarations, 137 exported names. The hypothesis `RidoutDyadic y` (for every *q* > 0 there is *M* such that for all *n* ≥ *M* and all odd *p*, 1 ≤ 2^{(*q*+1)*n*}·|*y* − *p*/2^*n*|^*q*) is carried as a hypothesis and is **not** proved in Lean.

Receipt recorded by the Phase 51 Wave II track in `notes/phase51/w2-lean-global-bounds-sol.md`: Hail checkout `5cb51ebd`, Lean 4.36.0, source SHA-256 `4b158cb81a5e5220c193341c32b054a288b36c7d99fbc748d9e9a63ade3ab70b`, `lake build` exit 0 with no warnings, `leanchecker` exit 0, import-based `print axioms` over all 137 names showing only `propext`, `Classical.choice`, `Quot.sound`. The file was untracked in the working tree when this package was drafted, so **no commit pin exists yet**; the pin is finalized at release. This package did not re-run any of that.

Declarations cited in the manuscript (names checked by text search in the module on the drafting host, not by compilation): `quadratic_binary_digits_strict_of_dyadic`, `sqrt_two_binary_digits_strict_of_dyadic`, `golden_ratio_binary_digits_strict_of_dyadic`, `quadratic_threshold_comparison`, `doublingKappa_one`, `doublingKappa_nine`, `signedQuadraticCarry_complement`, `RidoutDyadic`.

## 4. Source hashes (post-review Hail build)

| File | Bytes | SHA-256 |
|---|---|---|
| `paper.tex` | 72935 | `a1435e8b6eaa6c64af6222bd372b09911fe81db8ba8bf19cbdeba57f93d2a125` |
| `paper.pdf` | 622562 | `58e04efc690fc192e9d65e0c77cdac1c113b1880bd7441b814c2e0d6b2ef8f1c` |
| `references.bib` | 8896 | `64fcf8005a67c2234c0253659bb5f57d2c7e0f8a4c61fad7420c452f2420d41b` |
| `byline.tex` (identical to Candidate O) | 1102 | `a9544d1aaa6f5f5a8cc11656f882b2988004f2071b3147bd2344149721f2fb15` |
| `independent_check.py` | 33563 | `fabf0cc5d8f5a76fca6a8894ee2b80cc68e7b7dc805b98fc174fc7536fb10931` |

If any file changes after review, these hashes must be refreshed.

## 5. What is not verified

- Human specialist peer review (no human mathematician has read this manuscript; cross-provider AI review is not independent human peer review).
- Any hand proof beyond what the script and the Lean module cover. The universal interval theorem for *D*-tuples (Theorem D) and the signed extension (Proposition 8.1) are outlined in the paper; their full arguments are in `notes/phase51/w1-a2-quadratics-words-deg-astra.md`, cross-provider reviewed but not human reviewed.
- The passage from the finite certificates to the continuous constants (weak-limit transfer, Fourier difference test) is a paper proof; only the finite atomic form of the degree-11 case is kernel-verified.
- Full systematic literature search (MathSciNet / zbMATH) and human verification of every primary bibliographic source (see `PRIORITY_AND_READINESS.md`).
- Positive lower digit frequencies, normality, exact β<sub>*D*</sub>, and breaking the exponent *N*<sup>1/*D*</sup> for actual numbers are **Open**.
- No benchmark status changes; `BC-01`–`BC-07` stay Open.
