# Verification and reproduction — Candidate J

**Status on 3 December 2026.** Unreleased candidate for independent mathematical review. Source revision pinned to the verified Phase 42 baseline `20df915da5b16ba7548c9eaa8d7c7234adaefd30` (receipt `b25ee4f655c9362c70478028b3d3f03fd16108d6`). Written by the Phase 43 agent `W1-P2-PaperCD-Sonnet`. [Claim ledger](LEDGER.md) · [Priority and readiness](PRIORITY_AND_READINESS.md) · [Metadata](metadata.toml).

**Cross-provider AI review is not independent human peer review.** Everything in this file was produced and checked by language models. No human specialist has reviewed the manuscript.

## 1. The PDF

`paper.pdf` was compiled **on Hail** (no WSL) from `paper.tex`, `byline.tex` and `references.bib` in a clean temporary directory (`/tmp/phase43-p2-candj` for the original build; `/tmp/phase43-p2-repair-j` for the rebuild after the Phase 43 R6 repairs, `Repair-P2-PaperCD-Sonnet`; `/tmp/phase44-p1-repair-c` for the rebuild after the Phase 44 re-review repairs, `W2-P1-Repair-ABCD-Sonnet`), which was deleted afterwards. Tools: TinyTeX in `~/.TinyTeX/bin/x86_64-linux` (pdfTeX and BibTeX, TeX Live 2026), with `SOURCE_DATE_EPOCH=1796169600` and `TZ=UTC`.

```sh
set -eu
export PATH="$HOME/.TinyTeX/bin/x86_64-linux:$PATH"
export SOURCE_DATE_EPOCH=1796169600 TZ=UTC
d=$(mktemp -d)                       # the actual run used /tmp/phase43-p2-candj
cp paper.tex byline.tex references.bib "$d/"
cd "$d"
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
bibtex paper
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdfinfo paper.pdf
grep -n "undefined\|Overfull\|Underfull\|Missing character" paper.log
```

Result of the committed build:

| Check | Result |
|---|---|
| Pages | **19**, US Letter |
| Undefined references / citations (`paper.log`) | **0 / 0** |
| BibTeX warnings | none; all entries cited |
| Overfull boxes | **0** (four overfull displays found in the first build were rewritten with `align*`) |
| Underfull boxes | 5, cosmetic |
| SHA-256 of the committed `paper.pdf` | `1a59a0cf905885f7068c4f77d82876f25dd325a80a39f2c2d621f09bc5107a15` (591,397 bytes; PDF copied back as `gzip -c | base64 -w0` decoded in Python, SHA-256 identical on Hail and locally; the Phase 43 hash `27163644...` is superseded) |

Pages 1, 3, 9 and 16 were inspected as rendered images after the original build, before the R6 repairs. After the Phase 44 repair rebuild (greedy Rudin–Shapiro `[BAC]` desubstitution, the paperfolding initial 2-adic comparison, a direct block-bet proof of strong dimension 0 replacing the binary-only BHV citation) the log was rechecked (0 undefined references or citations, 0 BibTeX warnings, 0 overfull boxes, 5 underfull boxes, 19 pages; `SOURCE_DATE_EPOCH=1796169600`, scratch directory deleted) and `independent_check.py` was re-run (160360 assertions passed) but no page image was re-inspected. No lost braces, literal commands, missing symbols or clipping were seen in the inspected pages of the original build. If `paper.tex` or `references.bib` change, the PDF must be rebuilt and this hash replaced.

## 2. What is kernel-verified, and what is not

**Nothing in this paper is verified by the Lean kernel.** The manuscript's statements are Paper proofs, with Finite certificates for finite parts and External inputs for transcendence and finite-state dimension. No Lean declaration is cited, and this task did not run `lake build`. The repository's Lean theorem index (2,907 public theorems at the pinned commit) is not affected by this package, and no declaration was added.

## 3. Reproducing the finite certificates

Run from the repository root at the pinned revision; the script needs only the Python standard library.

```sh
python3 -I -B papers/candidate-j-automatic-discrepancies-v1/independent_check.py
```

It was run in this task **on Hail** (Python 3.14.4, from a temporary copy in `/tmp/phase43-p2-candj-chk`, deleted afterwards; about 14 s; re-run after the R6 repair from `/tmp/phase43-p2-repair-chk`, deleted afterwards, about 14 s) and **on the Windows host** (about 25 s). Both runs exit with status 0 and end with:

```
independent exact checks: 160360 assertions
all independent checks passed
```

The script uses only integers and `Fraction`, contains no floating-point numbers, and does **not import the project's verifier** (`scripts/phase42_wildcard_gemini.py`). It recomputes:

1. **Mahler and Thue–Morse constants.** The product and series forms of `Y_b`, the identity `Y_b = b/(b-1) - 2b·tau_b` at `b = 2..7`, and the exact enclosures of `Y_2`, `(2/3)Y_3`, `2Y_4 - 1` at twelve digits.
2. **Cylinder masses and the floors.** Exact desubstitution for the Thue–Morse (`m(L) = 1/(3·2^k)`), Rudin–Shapiro (`1/(8·2^k)`) and paperfolding systems; Fibonacci masses `phi^-4, phi^-3, phi^-2, phi^-3`.
3. **The endpoint optimisation.** For each system an audit builds the cylinder hulls of depth `D`, certifies the cylinders attaining `max g` and `min g`, and checks that the resulting width encloses the closed form. Reported enclosures: Thue–Morse `b = 2` width in [0.3501834, 0.3501853]; Rudin–Shapiro [0.0972976, 0.0972995]; paperfolding [0.1848344, 0.1848363]; for `b = 3..8` and all 27 digit gaps the extremizers are `b_11, a_00` (15 cases) or `b_01, a_10` (12 cases).
4. **Rudin–Shapiro and paperfolding.** Orders 3 and 2 and the frequency sets `{1/32, 3/32}` and `{1/16, 3/16}`; the extremal word `01001011100010·ā`; `F(b_010010) = 11/32`; the quartic Mahler equation and series to `2^-100`; `R_{2m} ≡ S_m + 2⌊m/2⌋` for `m ≤ 500`; the `6×6` matrix over `Z[ω]` annihilated by `(x-(1-ω))(x-(1+ω))(x^4-(3+ω)x^2+3(1+ω))`, and the integer inequalities `144·7 < 32²`, `11² > 37`.
5. **Sturmian words.** The Christoffel values `2/3, 4/7, 16/31`, the span `(2^(q-1)-1)/(2^q-1)` and `D ≥ 2^(q-1)/(2^q-1) > 1/2` for every reduced `p/q` with `2 ≤ q ≤ 14`.
6. **Rational scaling.** Complete reachable orbits and the commutator identity for `(b, d) = (2,7), (2,13), (3,7), (5,11)` (294, 1014, 294, 146,410 states); bijectivity and strong connectivity of `F_0, F_1`; tiling commutation on 10,710 exact instances; classification of dyadic-order primes for 269 `(b, p)` pairs; the exact cancellation identity for `b ≤ 6`, `k ≤ 3`; and **finite measurements** (a uniform joint law for six non-dyadic `d` with worst deviation below 0.0029 and a non-uniform one for four Fermat-order `d` with deviation at least 0.0526, over `2^17` steps; the eight `f_1` values of `tau_2/d` within `1/500` over `2^15` digits; subword complexity `≤ d·p_TM(L)` for `L ≤ 10`).

**Finite certificate caveat.** The enclosures certify the identity of the extremal cylinders and the numerical value to the printed accuracy, not the closed form as a real number. Every digit-prefix comparison is a finite measurement; none is evidence for a limit. The limits follow from the written proofs.

**Corrections made to the check script while writing it** (none changes a claimed result): the Mahler series tolerance was compared against a deeper enclosure; the digit-gap extremizer assertion was made branch-dependent to match the theorem's two branches; a quartic-equation check was moved to base 16 for `f(q^4)` at `q = 1/2`; the `(2,49)` commutator orbit (about 4.9 million states) was replaced by `(5,11)` (146,410 states); and an integer Horner evaluator replaced a quadratic `Fraction` evaluation.

## 4. Review summary

* **Method.** The manuscript was written from the Phase 42 research note ([`w1-wildcard-gemini.md`](../../notes/phase42/w1-wildcard-gemini.md), by Gemini 4 Neon) and the cross-provider audit [`r6-review-wildcard-gemini-sol.md`](../../notes/phase42/r6-review-wildcard-gemini-sol.md) (GPT-6.2 Sol; verdict *sound with repairs*), with registry entries `GF-279` and `GF-280`. The proofs were re-derived and written fresh by `claude-sonnet-5-5`, not copied.
* **R6 repairs incorporated.** (i) *continuous* excess function (not nowhere differentiable); (ii) the Mahler-reciprocal identity `Y_b ≡ b/(b-1) - b(2·tau_b) (mod 1)` with the corrected translation and digit index; (iii) the half-limit containment, which was false, replaced by the `D_k(2) = 2^(M-1) Y_2 / Y_{2^M}` argument; (iv) the lifting argument for non-dyadic-order primes replaced by the valuation lemma; (v) existence for `tau_b/d` via the identity with modulus `E = 2(b-1)d`; (vi) the Sturmian intercept coding made monotone and inequality 6 stated as a six-symbol bound; (vii) the plateau claim for four exploratory slopes dropped and the plateau shown to have empty relative interior.
* **Not done.** No line-by-line audit of the universal existence argument for `tau_b/d`, which is only a remark here; no independent AI reviewer of this specific manuscript text; no human reading. **Cross-provider AI review is not independent human peer review.** An independent human reading of Theorem A and of the non-dyadic-order theorem (§6) is the recommended next gate.

## 5. Repository gates run for this commit

Run on the Windows host in this worktree, at the final commit. Only the two directories `papers/candidate-j-automatic-discrepancies-v1/` and `papers/candidate-a-signed-lambert-v2/` are added.

```sh
python -B scripts/portal.py check               # Portal verified ... (exit 0)
python -B papers/check_release.py --require-all # Verified source companions and SHA-256 for 15 manuscripts (exit 0)
git diff --check                                # clean
```

The 15 released manuscripts in `papers/manifest.toml` are unaffected: no file in that manifest, no archived directory, no release tag, `papers/alphaxiv-records.toml`, `papers/RELEASES.md`, `papers/CANDIDATES.md` and no `main` ref was touched. Nothing was submitted, uploaded to alphaXiv, posted or emailed.
