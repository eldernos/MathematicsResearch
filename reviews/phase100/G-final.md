# Phase 100 · Track G final recheck

**REVISE · 0 Blocker · 1 Major · 1 Minor.** Exact integrated commit `16615647da2bd57c6af1ef859b2e013126ba0459`, checked 30 December 2026 against dispatch § G, the challenge brief and the [original review](G-review.md), [recheck](G-recheck.md) and [repair record](G-repair.md). All three Major and five Minor findings from the recheck are closed. The remaining Major arose where the retrospective meets the integrated evidence audit. This is automated cross-model review, not independent human peer review.

## Findings

### F1 · Major · Evidence labels contradict the integrated registry and roster

The Track E decisions are applied at this commit, and already at the linked archive `cce0a6d6`. The retrospective still gives the earlier labels.

| [Retrospective](../../docs/retrospective/retrospective-100.md) line | Printed | Integrated status |
| --- | --- | --- |
| 162 | `GF-536` is a "mixed record" | `paper` |
| 224, BC-16 | `GF-559` is `lean+paper` / `Lean-supported paper proof` (twice) | `paper` |
| 231, BC-33 | `Lean-supported paper proof` | roster `evidence = "paper"` |
| 233, BC-41 | `Lean-supported paper proof` | roster `evidence = "paper"` |
| 250 | `GF-39` is `Lean-supported paper proof` | `paper` |

Line 215 dates benchmark *statuses* to the opening baseline `e974bf7a`, which could cover rows 224–233 historically. It does not tell a reader that the evidence labels have since been lowered, and lines 162 and 250 carry no baseline date. Line 204 also says the audit ledger records decisions "ahead of registry application", which is no longer true of the integrated tree.

- **Disposition:** print the integrated labels (keeping the statements about which clauses Lean checks), update line 204, then rebuild and re-archive the three editions and relink.
- **Acceptance:** every label attached to a registry or benchmark ID in the Markdown, HTML and PDF equals the status in `docs/registry/*.toml` or the roster at the linked revision, or is explicitly marked as a historical label.

### F2 · Minor · Integrated state is described as pending

Line 200 calls Phase 100 result registration a separate closeout step, and the chronology's Phase 100 row leaves the result count unset. The integrated registry has 1,029 results, including `GF-723`–`GF-725`, which the retrospective does not cite. The text is dated to snapshot `0bcb5595`, so it is not false for that snapshot.

- **Disposition:** add one dated sentence giving the integrated registration and the three IDs. The integrated verification lock can remain described as pending.

## Closure of the recheck findings

| Finding | Result |
| --- | --- |
| Major · multi-base quantifier | Closed. Both sides are quantified over every irrational, with collective gcd 1 for liminf and a multiplicatively independent pair for limsup. This matches the two linked Lean iff statements. |
| Major · Figure H | Closed. SVG text and description, HTML and PDF page 28 give the reverse existential implication as open. No `⇏` or "NO reverse" remains in the HTML. |
| Major · edition routes | Closed locally. All 389 pinned GitHub links in HTML use `cce0a6d6`, and the PDF has 361 distinct pinned file targets, all present in Git. The archived editions link to `a1b40c4f`, an ancestor of this commit. The archived Markdown is byte-identical; HTML differs from the archive only in pins. |
| Minor · B1 | Closed. The bound is ⌊*N*/2⌋/*N* − 1/(8*N*), the *N* = 3 limit 1/3 checks by hand, and the mixed polynomial is defined. |
| Minor · B2 | Closed in the worked example and Era V. |
| Minor · M1 | Closed. Both BC-27 declarations are linked at the correct lines. |
| Minor · M6 | Closed. The nine extreme rows use `grid0`, `grid1`, √2 and ln 2. |
| Minor · M7 | Closed. The checker matches each scorecard count and breakdown in its named row. |

**Section-nine anchor:** closed. The heading's GitHub slug, the HTML heading ID and both kinds of internal link are `9-complete-phase-to-topic-navigation-index-phases-1-100`. The HTML has no duplicate IDs or missing fragment targets. Live GitHub rendering remains a post-push check.

**Dates and figures:** the repository's first commit is dated 23 November 2026, matching the text. The chronology table has 101 rows. Apart from F1, no new error was found in figure interpretation.

## Verification

- On Hail, from a bundle of the exact commit (Python 3.14.4): the retrospective checker passed with `-I -B` and `-I -B -O` (baseline `e974bf7a`, links `cce0a6d6`, HTML 426,990 bytes, 37 PDF pages). `scripts/figures/build.py --check` passed 34 variants. `scripts/portal.py check` passed with 1,029 results. The temporary checkout was removed.
- SHA-256 prefixes of Markdown, HTML and PDF are `441f6b7089da`, `f6e3132a8a43` and `fa2063e7165d`, matching the repair record.
- Chrome on Windows, at 320, 640 and 1,280 px with page scripts enabled and disabled: no page overflow or missing anchors, and every SVG is titled or hidden. The five table regions are named and focusable.
- Poppler on Hail: 37 Letter pages, tagged, no replacement characters in extracted text. Pages 1 and 28 were inspected visually.
- Not repeated: contrast measurement, the PDF bookmark tree, figure placement on pages other than 28, and Lean build or owner replay. Official site acceptance, the double build and post-push links remain coordinator checks. `pypdf` was unavailable on Hail.
