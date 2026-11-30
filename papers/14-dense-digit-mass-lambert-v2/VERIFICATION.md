# Paper XIV v2.0 verification

The revision is a source-complete candidate for review. Independent human peer review and owner release authorization are pending. Cross-model review is not independent human peer review. The PDF was built in scratch space and the source directory contains no generated TeX outputs.

## Reproducible TeX build

On Hail over SSH, each of two initially empty workspaces received the same sources and the shared files in `papers/common/`. With TinyTeX's binaries on `PATH`, the following was run in each workspace's `papers/14-dense-digit-mass-lambert-v2/` directory.

```sh
TZ=UTC SOURCE_DATE_EPOCH=1795996800 FORCE_SOURCE_DATE=1 \
  latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error paper.tex
```

- TeX Live 2026, pdfTeX 1.40.29, latexmk 4.90.
- Both clean post-review builds succeeded. `cmp` found byte-identical 33-page letter PDFs, each 660,629 bytes. SHA-256 `ebb7e2ba15ca2158ada6416a9d83b095cf8dbb34acd3b5a25991e1040ceebecc`.
- `pdfinfo` confirmed the manuscript title and author Christopher Anderson. Final TeX logs had no overfull boxes or unresolved citations or references. Twelve underfull box diagnostics remain in the inherited typesetting.
- All pages of the author build were rendered with Poppler at 120 dpi and inspected, including the revised equations, tables, proofs and bibliography. After the link repairs, the renders of pages 1, 16 and 33 matched the corresponding integration-checkout renders byte for byte. The PDF annotations carry the corrected Mira Cult directory and the signed proof pin `009e72099bf784857a92b5818b791b89df4c6102`. The earlier Lean source pins and Perelli–Pintz–Salerno citation still apply.

## Evidence checks

- Verified 183 Lean citation instances against the declaration lines in their four inherited commits and the Phase 33 commit, 12 pinned proof-note links, 66 distinct cross-reference targets and all 17 metadata claim IDs. The historical kernel checks are recorded in the [v1.1 verification map](../14-dense-digit-mass-lambert/VERIFICATION.md) and [Phase 33 verification](../../notes/phase33/verification.md).
- Checked the displayed maximal progression estimate on pp. 529–530 in Perelli–Pintz–Salerno, including the Huxley–Iwaniec range above exponent $7/12$. The signed window quantifier and endpoint audit is in the [claim ledger](LEDGER.md#signed-window-quantifier-audit). [Published article](https://www.numdam.org/item/ASNSP_1984_4_11_4_529_0/)
- The Hail portal check of the author build covered 310 registered results and 272 Markdown files. The integration receipt records the scope of the later combined check. [Independent review and repairs](../../notes/consolidation-phase33/reviews.md#independent-public-claims-and-paper-xiv-review)
