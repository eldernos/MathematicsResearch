# Phase 100 Track G · Centennial Retrospective Build and Verification Guide

This directory owns the deterministic generator and verification suite for the standalone centennial retrospective **One Hundred Phases in the Arithmetic of Normality**.

- **Curated public source:** [`docs/retrospective/retrospective-100.md`](../../../docs/retrospective/retrospective-100.md)
- **Self-contained accessible HTML5:** [`docs/retrospective/index.html`](../../../docs/retrospective/index.html)
- **Print-quality PDF (with bookmark outline and source-hash stamp):** [`docs/retrospective/retrospective-100.pdf`](../../../docs/retrospective/retrospective-100.pdf)
- **Deterministic builder and checker:** [`build_retrospective.py`](build_retrospective.py) (Python 3 stdlib only, zero floating-point arithmetic, zero external CDN dependencies)
- **Opening inventory baseline pin:** `e974bf7a27416ba63e4e3ad98462f9352af0c045` (dated `30 December 2026`, Phase 99 closing / Phase 100 opening inventories prior to final integrated Phase 100 registration)
- **Phase 100 coverage snapshot (30 December 2026):** `0bcb55957aae69603ea3903680ade8a6c4da7f21` records the wired Lean library, declaration manifest, replay selection, and historical evidence audit decisions.
- **Pre-lock edition and evidence snapshot:** `e7ff26094a0d985cca8b7eb708ee7b22467f6269` contains the repaired Markdown, HTML, PDF, and Figure H. This commit must remain reachable when integrating the edition.

## Exact Build and Verification Commands

Run from the repository root with Python 3.11 or newer:

```sh
python3 -I -B notes/phase100/Retrospective/build_retrospective.py --sync-index --pdf
python3 -I -B notes/phase100/Retrospective/build_retrospective.py --check
python3 -I -B -O notes/phase100/Retrospective/build_retrospective.py --check
```

On Windows hosts where the interpreter is named `python`, substitute `python` for `python3`. The `--pdf` flag locates headless Chrome, Chromium, or Microsoft Edge automatically, renders `docs/retrospective/retrospective-100.pdf` with `--headless --disable-gpu --no-pdf-header-footer --print-to-pdf-no-header`, and appends a pure-stdlib PDF-1.4 incremental update adding a two-level `/Outlines` bookmark tree (Sections 1–10 and Figures A–H), `/PageMode /UseOutlines`, and a cryptographic `/Info` `/Keywords` freshness stamp binding the PDF to the exact SHA-256 digests of both `retrospective-100.md` and `index.html`.

## What Stdlib `--check` Verifies

`build_retrospective.py --check` runs purely with the Python 3 standard library plus `git` object lookups and verifies:

1. **Zero floating-point or complex arithmetic:** Parses `build_retrospective.py` via `ast` and rejects any `float`/`complex` literal, `float()`/`complex()` call, or integer true-division `/`.
2. **Line endings, encoding, and privacy hygiene across all owned text files (including `build_retrospective.py`):** Verifies UTF-8 decoding, zero CR (`\r`) bytes, zero denylisted private/host patterns (stored as assembled tuples so the script contains no raw private path literals), and zero links from public deliverables (`retrospective-100.md`, `index.html`, `retrospective-100.pdf`) to operational Phase 100 files that discuss held private work.
3. **Dated inventories:** Reads the Phase 99 registry, barrier atlas, declaration manifest, build units, replay manifest, and four rosters from their opening-baseline Git objects. The checker verifies each named scorecard row's count cell and looks for the expected details in that row's breakdown cell. The Phase 100 declaration and module totals, replay sizes, and audit dispositions are checked separately against the Phase 100 coverage snapshot.
4. **Complete Phase 1–100 navigation index:** Regenerates the `<!-- BEGIN PHASE INDEX -->` table from the opening revision's `docs/data/phases.toml` plus the dated Phase 100 row and requires exact agreement across all numbered slots, including the separate post-77 interval.
5. **Markdown links, figure catalogue provenance, and immutable edition targets:** Verifies internal `#anchor` links, relative file targets, embedded SVG slugs, and generated GitHub blob paths against the Git trees at their pinned revisions. The archived Markdown must match the current source. The archived PDF must carry the SHA-256 stamps of the Markdown and HTML at the same pin.
6. **Byte-exact HTML determinism and structural accessibility:** Rebuilds `docs/retrospective/index.html` in memory and requires exact **raw byte** equality (`read_bytes()`, no line-ending normalization), `< 512 KiB` total weight, `<html lang="en">`, viewport meta tag, `#main-content` skip link, `<header>`, `<nav>`, `<main>`, `<footer>`, print table of contents (`class="print-toc"`), zero `<script>` tags, zero external stylesheet/CDN links, unique `id` attributes across all headings and inlined SVGs, unique subject-specific `aria-label` names on all scrollable `.table-wrap` regions (rejecting generic `"Data table"`), and zero leaked raw TeX tokens.
7. **PDF structure, decompressed stream/URI hygiene, outline, and freshness binding:** Verifies `%PDF-` header, `%%EOF` trailer, positive page count, `/Type /Outlines` and `/PageMode /UseOutlines`, exact `/Keywords` SHA-256 freshness match against the current `retrospective-100.md` and `index.html`, and scans both raw PDF bytes and every `zlib`-decompressed `/FlateDecode` stream plus every `/URI (...)` annotation for zero `file:` links, zero denylisted patterns, and zero dead GitHub blob URIs (`git cat-file -e`).

## Separate Browser and Independent PDF Checks (Outside Stdlib `--check`)

Stdlib `--check` does not execute a browser layout engine or a third-party PDF text/glyph parser. Verify the following separately and record them in the verification receipt:

- **Narrow-viewport layout check:** Open the standalone or site-served edition in Chromium at `320px`, `640px`, and `1,280px`. Exercise the page with scripting enabled and disabled. Check formula rendering and contrast, verify that the page fits the viewport, and check that wide tables scroll within their named regions.
- **Independent PDF parser & visual page check:** Parse `docs/retrospective/retrospective-100.pdf` with an independent PDF reader (`pypdf` or equivalent) to confirm page count, populated two-level outline (`reader.outline`), non-empty extracted text on every page, zero replacement glyphs (`\ufffd`), and that every figure (A–H) keeps its explanatory ordinary-language caption on the same page as its graphic.

## Local, Pinned, and Site Navigation Routes

- **Local offline viewing:** Open the standalone HTML directly from the checkout. Its Markdown and PDF links open the sibling files. The HTML embeds its styles and figures.
- **Pinned GitHub copies:** The repaired editions are available as [Markdown](https://github.com/eldernos/MathematicsResearch/blob/e7ff26094a0d985cca8b7eb708ee7b22467f6269/docs/retrospective/retrospective-100.md), [standalone HTML source](https://github.com/eldernos/MathematicsResearch/blob/e7ff26094a0d985cca8b7eb708ee7b22467f6269/docs/retrospective/index.html), and [print PDF](https://github.com/eldernos/MathematicsResearch/blob/e7ff26094a0d985cca8b7eb708ee7b22467f6269/docs/retrospective/retrospective-100.pdf) once that commit is published. For later revisions, build the repaired editions and commit them first. Then bind `LINK_PIN_SHA` to that commit and rerun the build and checks.
- **Static site:** History and the site navigation link to the standalone retrospective. The site build copies the Markdown, HTML, and PDF into `retrospective/`. In print, GitHub evidence links remain active and the screen-only sibling links are hidden.

## Standing Disclaimers

Finite digit, frequency, and discrepancy computations verify only their tested finite inputs. Lean 4 kernel checking, automated verification scripts, and cross-model reviews are not independent human peer review. AI Track screening is not peer review.
