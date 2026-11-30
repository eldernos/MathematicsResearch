# Paper XIV v2.0 verification

The revision is a source-complete candidate for review. Independent human peer review and owner release authorization are pending. Cross-model review is not independent human peer review. The PDF was built in scratch space and the source directory contains no generated TeX outputs.

## Reproducible TeX build

On Hail over SSH, each of two initially empty workspaces received the same sources and the shared files in `papers/common/`. With TinyTeX's binaries on `PATH`, the following was run in each workspace's `papers/14-dense-digit-mass-lambert-v2/` directory.

```sh
TZ=UTC SOURCE_DATE_EPOCH=1795996800 FORCE_SOURCE_DATE=1 \
  latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error paper.tex
```

- TeX Live 2026, pdfTeX 1.40.29, latexmk 4.90.
- Both clean builds succeeded. `cmp` found byte-identical 33-page letter PDFs, each 660,595 bytes. SHA-256 `f1a5e4ad28e974da17cd4d2004a9065f5aeb5e8c2dd4a44276da5667dd33fa1d`.
- `pdfinfo` confirmed the manuscript title and author Christopher Anderson. Final TeX logs had no overfull boxes or unresolved citations or references. Twelve underfull box diagnostics remain in the inherited typesetting.
- All pages were rendered with Poppler at 120 dpi and visually inspected, including the revised equations, tables, proofs and bibliography. The rendered margins and page numbers are intact. PDF link annotations were checked for the new proof notes and Lean locations, the pinned Mira Cult claim and the Perelli–Pintz–Salerno citation.

## Evidence checks

- Verified 183 Lean citation instances against the declaration lines in their four inherited commits and the Phase 33 commit, 12 pinned proof-note links, 66 distinct cross-reference targets and all 17 metadata claim IDs. The historical kernel checks are recorded in the [v1.1 verification map](../14-dense-digit-mass-lambert/VERIFICATION.md) and [Phase 33 verification](../../notes/phase33/verification.md).
- Checked the displayed maximal progression estimate on pp. 529–530 in Perelli–Pintz–Salerno, including the Huxley–Iwaniec range above exponent $7/12$. The signed window quantifier and endpoint audit is in the [claim ledger](LEDGER.md#signed-window-quantifier-audit). [Published article](https://www.numdam.org/item/ASNSP_1984_4_11_4_529_0/)
- The Hail portal check passed for 310 registered results and 272 Markdown files, including the candidate's ledger and verification record. The candidate uses existing registered results.
