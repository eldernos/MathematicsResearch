# Phase 100 · Track G repair verification

The repaired centennial retrospective closes the three major and five minor findings in the [fresh recheck](G-recheck.md) of the [original Track G review](G-review.md). The verification below describes the worktree edition at `3cb47064d989a42f5f16b401294bc6d480754e8e`. Its local source archive was `2d7e59a0e204adae29581f26555748723ffd2329`. The integrated branch uses the identical archived edition files at `a1b40c4f3d9daa6019acaff8293712a232158dd2` and regenerates the outgoing links. The following hashes describe the earlier review input.

| Finding | Repair |
| --- | --- |
| M2 · Multi-base criteria | Era IV quantifies over every irrational on the left of both criteria. It states collective gcd 1 for the liminf and existence of a multiplicatively independent pair for the limsup. The two Lean iff declarations are linked. |
| M2/M6 · Figure H | The generator's subtitle, legend, box, caption and accessible description give the reverse existential implication as open. Both SVG themes and the two rendered editions carry the correction. |
| M5 · Edition routes | The site History page and footer navigation expose the retrospective. The site copies the three editions byte for byte. The standalone HTML uses sibling links for Markdown and PDF, and the HTML and print editions link the pre-lock archive. The checker compares the archived Markdown with the current source and checks the archived PDF stamps against both archived source files. |
| B1 · Worked trace | The fixed-horizon bound is at least ⌊*N*/2⌋/*N* − 1/(8*N*). The *N* = 3 example gives limiting star discrepancy 1/3. The mixed-trace paragraph defines its own Laurent polynomial. |
| B2 · Finite constraints | The worked example and Era V require a nonempty open subinterval in the intersection with the prescribed prefix cylinder. |
| M1 · BC-27 | The row links `eulerPentagonal_discrepancy_tendsto_one` and `eulerProduct_eq_eulerPentagonalSum` directly and gives the paper scope of the exact gap and word laws. |
| M6 · Figure F | The text alternative names the four plotted inputs, `grid0`, `grid1`, √2, and ln 2. |
| M7 · Scorecard | The checker reads original inventory objects at the Phase 99 closing pin. Each named row has its own exact count cell and expected breakdown entries. The chronology uses that same historical revision plus the dated Phase 100 entry. |

The 30 December 2026 Phase 100 snapshot at `0bcb5595` records 7,607 declarations across 488 modules and a replay selection of 48 headlines and four controls. Track E adjudicated 7 retains, 2 retains with wording repair, 55 paper downgrades, and 33 paper downgrades with wording repair. The 24 prior retains passed drift review and zero audit decisions are pending. The scorecard retains the Phase 99 closing totals. Final integrated registration and replay results remain outside these snapshot counts.

## Verification

- In an isolated full-history Hail checkout, Python 3.14.4 passed the retrospective checker with `python3 -I -B` and `python3 -I -B -O`. Both runs matched the regenerated HTML bytes, checked pinned targets and scanned PDF links and streams. Four deliberate corruptions failed in both interpreter modes: swapped scorecard counts, misplaced breakdown content, an altered audit count, and Markdown that differed from the pinned edition.
- `python3 scripts/figures/build.py --check` passed all 34 figure variants and their data. The generator refreshed Figure B's module-scan count from 486 to 488 when it rebuilt the figure catalogue.
- `python3 -B scripts/site.py build --strict --out <output>` wrote 3,033 files. All eight `site_acceptance.py` checks passed with the existing manuscript release tags available in the isolated clone.
- Four focused `test_site.DesignSystemTests` passed for edition routes, document structure, site links, and in-page anchors. The edition-route test also covers the bracketed trace prose and nested emphasis in the BC-16 label.
- Chromium 159 on loopback rendered the site edition at 320, 640, and 1,280 CSS pixels, each with script execution enabled and disabled. The page fit the viewport at all six settings. At 320px the five separately named table regions scrolled within the page. Section anchors resolved, the chronology contained 101 display rows, and all six math regions had accessible labels. The trace formula rendered at 320px, and the lowest sampled contrast for article and navigation text was 8.08:1. Requests for the Markdown, HTML, and PDF routes all returned HTTP 200.
- The 37-page tagged PDF has 10 section bookmarks and eight figure bookmarks. Independent pypdf 7.1.1 inspection checked both source hashes, nonempty extractable text on every page, figure artwork and captions together on pages 21–28, and all 401 HTTPS annotations, including 361 distinct immutable Git blob targets. Poppler renders were inspected for the title page, displayed formulas, figures, and closing page.

| Review input | SHA-256 |
| --- | --- |
| [Markdown](../../docs/retrospective/retrospective-100.md) | `ededf01616c733af50b2c1ae5f3e7aaf980b1b82610de56629a4b40ce5e60fed` |
| [HTML](../../docs/retrospective/index.html) | `59d1d62439561e63411d17f6a915fc8b343e6e661ae9d0e7a0d7f03be8fef5f6` |
| [PDF](../../docs/retrospective/retrospective-100.pdf) | `7a15a4411ef3f13b70d5534e40cf5de722543d248801f9f0ef4a0325e0bffcc5` |

GitHub archive availability remains a post-publication check. The integrated Lean and owner replay gates belong to the phase verification. Finite checks cover only their tested inputs. Cross-model review is not independent human peer review.

## First integrated routes

The original archived files match those at `a1b40c4f` byte for byte. The portal checker also detected a mismatch in section 9. GitHub drops an en dash from the heading slug where the standalone generator inserts a hyphen. Using an ASCII hyphen in the range in that heading lets both routes reach the same target. All three editions were rebuilt and archived at `cce0a6d6a00d392f29cc264eb0d5658a99b93be9`. The outgoing links now point to that revision. The integrated HTML and PDF were regenerated on Hail.

- [retrospective-100.md](../../docs/retrospective/retrospective-100.md) · `441f6b7089da4f6f28b933f0f73679d9794490babda80b0ce56876bc36f311f2`
- [index.html](../../docs/retrospective/index.html) · `f6e3132a8a43f402d9cc5ce0283580829bef382645a4e548358a5bbc49db8b24`
- [retrospective-100.pdf](../../docs/retrospective/retrospective-100.pdf) · `fa2063e7165d2e0b6662d74f3fa9d9dfc8de28ba83b72a3901e7ff3d8f3a3a7e`


## Final evidence alignment

The [final review](G-final.md) found that the integrated evidence decisions had overtaken the earlier scorecard. The revised text labels GF-39, GF-536, GF-559, BC-33 and BC-41 as paper proofs while preserving the formal subclaims. It identifies the three new results and dates the opening counts. The new archive is `e7ff26094a0d985cca8b7eb708ee7b22467f6269`. The Hail rebuild uses that archive for the following files.

- [retrospective-100.md](../../docs/retrospective/retrospective-100.md) · `db732daafc3fd0e03d88c6b75547025f46d3079c50abfeee77c4fdc3a6d435ea`
- [index.html](../../docs/retrospective/index.html) · `268f79147fd918734272cbbe308f77785fa919e24c4e5f62b8ac8f818cbf849f`
- [retrospective-100.pdf](../../docs/retrospective/retrospective-100.pdf) · `315893d335f227fd2b4b4a6d64be2bcb9d5c5b35be744de0a570a54d80040aa5`

### Site-wide review notice

The first lock run showed that the standalone HTML lacked the exact cross-model review notice required of every site index. The generator now states the role of Lean separately. The Markdown and the source archive remain unchanged. The current standalone files have SHA-256 digests as follows.

- index.html · `bfab0583e0fa69b00732b217482ece6d6aa19765cd22fb328776132fee78d967`
- retrospective-100.pdf · `460822518b0a357a2a7bb520596fa87332ad3cff96123dcac9f7c3195e006e22`
