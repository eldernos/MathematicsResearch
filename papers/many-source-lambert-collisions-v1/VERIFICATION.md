# Verification and reproduction

**Status on 30 November 2026.** Unreleased candidate for independent mathematical review. The source package includes all TeX inputs and a local copy of the project's approved byline. The PDF is a reproducible review artifact. The [claim ledger](LEDGER.md) identifies the sources of the proofs. The [metadata](metadata.toml) records authorship, AI contributions and checkpoint identifiers.

## Statement map

- **Theorem A, page 1, Lean-supported paper proof.** Equations (1)–(2) give the divisor expansions. Theorem B produces source-disjoint pairs and triples. Section 5 verifies the true infinite-series recurrence, the raw count and the terminal error and obtains the two all-prefix digit bounds.
- **Theorem B, page 2, Paper proof.** Sections 2–4 prove the ordinary-count theorem with both parameters fixed. The only prime-distribution estimates are the first and second Mertens estimates, derived in the paper. The arithmetic proof reaches every sufficiently large integer scale. [Prime-sum reference, Theorems 13 and 15](https://terrytao.wordpress.com/2014/11/23/254a-notes-1-elementary-multiplicative-number-theory/)
- **Lemma 2.1, page 3, Paper proof.** The uniform local law is for the independent-prime residue model and remains uniform upon fixing one prime. Its arithmetic use requires the sieve in Lemma 3.1.
- **Lemma 3.1, pages 4–5, Paper proof.** The complete-pattern CRT comparison is two-sided. Equation (8) sums the absolute supplementary-prime remainders, including those incurred by divisibility tests at every prime in the stated range.
- **Lemma 5.1, page 6, Paper proof.** The prefix identity includes the carry from all columns beyond the prefix and accounts for the integer part. This provides the infinite-to-finite transfer for each radix.
- **Finite carry inequality, page 7, Kernel-verified.** `NormalityChecker.LambertTransitionWindows.grouped_arrivals_add_digits_le_raw_add_carry` assumes a digit range and a column recurrence. In its zero-based indexing, `R(j)` is the paper's `A(j+1)`, and `d(j)` is digit `j+1`. At the research checkpoint Hail printed the statement and its axioms `propext`, `Classical.choice` and `Quot.sound`. A fresh `leanchecker` replay of the module exited successfully. [Declaration, line 656](https://github.com/eldernos/MathematicsResearch/blob/40fb4ef4b3e54a494bfcc5f9132d4896b45ee1c5/NormalityChecker/LambertTransitionWindows.lean?plain=1#L656) · [Phase 33 build and replay receipt](../../notes/phase33/verification.md)
- **Equation (13), page 7, External input.** The exact shift intensity on a density-one set of dyadic exponents is a historical comparison. Its proof uses the cited preprint, Theorem 3.1(ii). None of Theorem A, Theorem B or the three lemmas uses (13). [Historical proof](../../notes/phase30/arithmetic-applications.md#f1-where-the-fixed-deficit-for-e4-comes-from) · [Preprint v2](https://arxiv.org/abs/2512.01739v2)

## Reproduce the TeX builds

Run in this candidate directory on Hail. The epoch is the commit timestamp of research checkpoint `40fb4ef4b3e54a494bfcc5f9132d4896b45ee1c5`. The two builds use separate copies of the source and bibliography and generate their own auxiliary files.

```sh
set -eu
export PATH="$HOME/.TinyTeX/bin/x86_64-linux:$PATH"
export SOURCE_DATE_EPOCH=1796055927 FORCE_SOURCE_DATE=1 TZ=UTC LC_ALL=C
build_root=$(mktemp -d)
for name in first second
do
    dir="$build_root/$name"
    mkdir -p "$dir/png"
    cp paper.tex byline.tex references.bib "$dir/"
    (cd "$dir" && latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error paper.tex)
    pdftoppm -r 104 -png "$dir/paper.pdf" "$dir/png/p"
done
cmp "$build_root/first/paper.pdf" "$build_root/second/paper.pdf"
diff -qr "$build_root/first/png" "$build_root/second/png"
sha256sum "$build_root/first/paper.pdf"
pdfinfo -url "$build_root/first/paper.pdf"
```

Both clean builds used pdfTeX 1.40.29 and BibTeX 0.99e (TeX Live 2026). They produced byte-identical US Letter PDFs of 8 pages and 336,773 bytes, SHA-256 `881a48d290055a3db67e0e462d4e1a67aa2f2373310caecdbfead974e5ee964c`. The final logs contained no TeX or BibTeX warnings, undefined references, missing characters, or overfull/underfull boxes. All eight pairs of page renders were byte-identical. Visual inspection covered the displayed exponents and floors, the probability and fraction bars, the carry subscripts, page breaks and bibliography. The title, author and theorem numbering agree with the extracted PDF text and metadata.

All three bibliography entries are cited. All 37 internal PDF links resolve to named destinations. All ten external URL targets returned HTTP 200, including the source pin and line for the Lean inequality, the two primary literature sources, the project's research notes, license and public issue tracker. The arXiv record and the versioned theorem text identify the preprint used in (13). The candidate's Markdown paths and section anchors resolve in the assembled checkout. The Hail portal check passed with 310 registered results.

## Reproduce the arithmetic and formal checks

Run at the research checkpoint from a built project root on Hail.

```sh
python3 -B scripts/phase33_e_star.py
lake env leanchecker NormalityChecker.LambertTransitionWindows
```

**Finite certificate.** The exact arithmetic program passed its numerical sieve budgets and all 4,096 product-sieve configurations. With illustrative `z = 61`, width `8` and base target `1`, it returned 7,735 eligible sources and 559 selected binary pairs at `x = 32,768`, and 32,201 eligible sources and 3,073 pairs at `x = 131,072`. The source-disjointness assertions passed in both runs. These are finite checks with illustrative cutoffs. [Exact program](../../scripts/phase33_e_star.py)

**Review recommendation.** The source, claim map and reproducible typesetting are ready for an independent analytic-number-theory review of the conditional local law, the summed CRT error and the recovery of disjoint sources. A human literature and priority assessment remains outstanding. Cross-model review is not independent human peer review.
