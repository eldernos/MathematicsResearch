# Verification and reproduction — Candidate L

**Status on 3 December 2026.** Unreleased candidate for independent mathematical review. The underlying notes and the Lean module are pinned to `9a22456fdad3d39dd9ec19500dc11494a24fa9d7`. Written by the Phase 44 agent `W1-P-Publication-Glossary-Sonnet` (Claude Sonnet 5.5). [Metadata](metadata.toml) · [Setup sheet](submission/ALPHAXIV_SETUP.md).

**Cross-provider AI review is not independent human peer review.** Everything in this package was produced and checked by language models. No human specialist has reviewed the manuscript.

## 1. The PDF

`paper.pdf` was compiled **on Hail** (no WSL) from `paper.tex`, `byline.tex` and `references.bib` in a clean temporary directory under `/tmp`, which was deleted afterwards. Tools: TinyTeX in `~/.TinyTeX/bin/x86_64-linux` (pdfTeX and BibTeX). The PDF was transferred to the Windows host as gzip and base64 and decoded in Python, not by `scp`.

```sh
set -eu
export PATH="$HOME/.TinyTeX/bin/x86_64-linux:$PATH"
export SOURCE_DATE_EPOCH=1796169600 TZ=UTC
d=$(mktemp -d)
cp paper.tex byline.tex references.bib "$d/"
cd "$d"
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
bibtex paper
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdfinfo paper.pdf
grep -n "undefined\|Overfull\|Missing character" paper.log
```

| Check | Result |
|---|---|
| Pages | **10**, US Letter (re-read with `pdfinfo` on Hail from the committed bytes) |
| Size | 467,056 bytes |
| Undefined references / citations (`paper.log`) | **0 / 0** |
| BibTeX warnings | none; all seven entries cited |
| Overfull boxes | **0** |
| SHA-256 of the committed `paper.pdf` | `f7c7d65e84dd604b7d972274895e08a319c7524291510bf10458836c22cc2336` |

If `paper.tex` or `references.bib` change, the PDF must be rebuilt and this hash replaced. No page image was inspected for lost braces or clipping beyond the log checks above; a reader should look at the rendered displays before relying on the layout.

## 2. What is kernel-verified, and what is not

The manuscript's theorems are written proofs. Some integer ingredients (numerator identity, counter congruence, last digit, floor-of-tail step, carry-free tail inequalities, carry-balance lemma, prefix recursion, the finite Fermat identity and its binary complement form) are declarations in `NormalityChecker/IntrinsicDiscovery.lean` at the pinned research commit, registered as `GF-297` and `GF-298`. **This package ran no `lake build`, added no Lean declaration and did not re-audit the Lean module**; it relies on the registry record. The asymptotic and measure-theoretic statements, the discrepancy formulas and the coprime-quotient law are **not** formalized. Finite-state dimension zero is an external input and was not rechecked. Disjunctivity of the same constant was announced by Sude in a repository that no model of this project has opened.

## 3. Reproducing the finite certificates

Run from the repository root; the script needs only the Python standard library.

```sh
python3 -I -B papers/candidate-l-reciprocal-fermat-v1/independent_check.py
```

It was run **on Hail** (Python 3.14.4, from a temporary copy that was deleted afterwards; about 0.5 s) and **on the Windows host** (about 2 s). Both runs exit with status 0 and end with:

```
independent exact checks: 11334 assertions
all independent checks passed
```

The script uses only integers and `Fraction`, contains no floating-point operation (it parses its own source to confirm this), and **does not import any project verifier or the pinned Phase 43 scripts**: it recomputes everything from the definitions. It checks:

1. **Prefix law.** `floor(B_k R) = w_k` and the repeat-then-increment prefix recursion for 15 pairs `(b, c)`; the four binary prefixes `01`, `0110`, `01100111`, `0110011101101000`.
2. **Counter law, run bound and frequency enclosures.** The congruence `w_k ≡ w_{k0} + k − k0`, the bound `t_k ≤ k`, `t_k = ν₂(k+101)` for `3 ≤ k ≤ 154` in base two, the digit-count recursion, and rational enclosures of `p_1 = 0.5370107464345662747…` of width below `2^-230` (the ruler series was recomputed from the digits, not from the pinned numbers).
3. **Nonnormality bounds.** `p_0 ≥ 3/7`, `p_1 ≤ 3/8` and `p_1 ∈ (0.5367, 0.5371)` in the stated cases. The paper also contains a short hand proof of `p_1 ≠ 1/2` from `t_1, …, t_15` and the counter law modulo `2^16`; the script checks the numbers that proof uses.
4. **Fermat identity and complement.** The telescoping identity for `Σ_{n<J} 1/(b^{2^n}+1)` and, for `b = 2`, that the binary digits of `F = 1 − R_{2,2}` are the complements of those of `R_{2,2}`; the two constants `0.53701074643456627…` (for `R_{2,2}`) and `0.46298925356543372…` (for `F`) are checked to be complementary, never interchanged.
5. **Disjunctive schedule and persistence.** The scheduled endings `k = s + ((a − w_s) mod b^L) + j b^L`, checked exhaustively for small `L`.
6. **Mismatch bound and `D_∞` enclosure.** The periodic-approximant mismatch bound and the exact rational enclosure `3725803421895/17592186044416 ≤ D_∞ ≤ 3726468153145/17592186044416` at level 21, which agrees with the pinned note's rational enclosure.
7. **Quotient identities.** `D_∞(R/d) = D_∞(R)/d` at finite level, and lifted carry graphs for seven triples `(b, c, d)`.

The numbers in the manuscript were reproduced by this script, which is the writer's own code; they were not copied from the pinned scripts. A fault shared by the writer's reading of the definitions and the script would not be caught.

## 4. Review status and open gates

* Source notes: reviewed only by other language models (reviews R1, R7, R8 of Phase 43).
* This manuscript: no external referee report has been written for it.
* Priority: provisional. Sude's repository was not opened. No human priority search has been made.
* The coprime-quotient law is only outlined in the paper and fully argued in the pinned note.
