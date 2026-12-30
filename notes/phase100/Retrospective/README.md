# Phase 100 Track G · Centennial Retrospective Build and Verification Guide

This directory owns the deterministic generator and verification suite for the standalone centennial retrospective **One Hundred Phases in the Arithmetic of Normality**.

- **Curated public source:** [`docs/retrospective/retrospective-100.md`](../../../docs/retrospective/retrospective-100.md)
- **Self-contained accessible HTML5:** [`docs/retrospective/index.html`](../../../docs/retrospective/index.html)
- **Print-quality PDF (with bookmark outline and source-hash stamp):** [`docs/retrospective/retrospective-100.pdf`](../../../docs/retrospective/retrospective-100.pdf)
- **Deterministic builder and checker:** [`build_retrospective.py`](build_retrospective.py) (Python 3 stdlib only, zero floating-point arithmetic, zero external CDN dependencies)
- **Opening inventory baseline pin:** `e974bf7a27416ba63e4e3ad98462f9352af0c045` (dated `30 December 2026`, Phase 99 closing / Phase 100 opening inventories prior to final integrated Phase 100 registration)
- **Linked public source snapshot pin:** `06831cd0cb24a5a8220df8d70c89cbbd59de1dbe` (audited Wave 2 public snapshot containing `docs/retrospective/*` and the unconditional Phase 100 Lean closures [`Phase100SteeringClosure.lean`](../../../NormalityChecker/Phase100SteeringClosure.lean) and [`Phase100QuadraticSize.lean`](../../../NormalityChecker/Phase100QuadraticSize.lean))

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
3. **Pinned inventory agreement and structured scorecard table verification:** Verifies via `git show e974bf7a:<path>` that every live inventory file (`docs/registry/*.toml`, `docs/atlas/barriers.toml`, `docs/benchmarks/*.toml`, `docs/data/phases.toml`, `docs/data/lean-units.toml`, `docs/data/declarations.json`) matches the claimed `BASELINE_PIN_SHA` byte-for-byte (normalized to LF), recomputes all counts (including the 5 barrier categories `152`/`139`/`46`/`38`/`9`, 6 `Kernel-verified` barrier evidence rows, and `7,230` `theorem` + `356` `lemma` = `7,586` declarations), and checks the parsed 7-row scorecard table directly.
4. **Complete Phase 1–100 navigation index:** Regenerates the `<!-- BEGIN PHASE INDEX -->` table from `docs/data/phases.toml` plus the public Phase 100 snapshot row and requires exact agreement across all 100 numbered slots (`1`–`100`).
5. **Markdown links, figure catalogue provenance, and generated GitHub blob targets:** Verifies every internal `#anchor`, every relative file target, every embedded SVG slug against `assets/figures/figures.json`, and every generated `https://github.com/eldernos/MathematicsResearch/blob/<sha>/<rel>` destination in HTML via `git cat-file -e <sha>:<rel>` (zero dead pinned URLs).
6. **Byte-exact HTML determinism and structural accessibility:** Rebuilds `docs/retrospective/index.html` in memory and requires exact **raw byte** equality (`read_bytes()`, no line-ending normalization), `< 512 KiB` total weight, `<html lang="en">`, viewport meta tag, `#main-content` skip link, `<header>`, `<nav>`, `<main>`, `<footer>`, print table of contents (`class="print-toc"`), zero `<script>` tags, zero external stylesheet/CDN links, unique `id` attributes across all headings and inlined SVGs, unique subject-specific `aria-label` names on all scrollable `.table-wrap` regions (rejecting generic `"Data table"`), and zero leaked raw TeX tokens.
7. **PDF structure, decompressed stream/URI hygiene, outline, and freshness binding:** Verifies `%PDF-` header, `%%EOF` trailer, positive page count, `/Type /Outlines` and `/PageMode /UseOutlines`, exact `/Keywords` SHA-256 freshness match against the current `retrospective-100.md` and `index.html`, and scans both raw PDF bytes and every `zlib`-decompressed `/FlateDecode` stream plus every `/URI (...)` annotation for zero `file:` links, zero denylisted patterns, and zero dead GitHub blob URIs (`git cat-file -e`).

## Separate Browser and Independent PDF Checks (Outside Stdlib `--check`)

Stdlib `--check` does not execute a browser layout engine or a third-party PDF text/glyph parser. Verify the following separately and record them in the verification receipt:

- **Narrow-viewport (`320px`) no-JS layout check:** Open `docs/retrospective/index.html` in headless Chrome/Edge at `320px`, `640px`, and `1,280px` widths with JavaScript disabled (HTML contains zero `<script>` tags) and verify `document.documentElement.scrollWidth <= window.innerWidth` (zero page-level horizontal overflow; tables scroll inside their named `.table-wrap` regions).
- **Independent PDF parser & visual page check:** Parse `docs/retrospective/retrospective-100.pdf` with an independent PDF reader (`pypdf` or equivalent) to confirm page count, populated two-level outline (`reader.outline`), non-empty extracted text on every page, zero replacement glyphs (`\ufffd`), and that every figure (A–H) keeps its explanatory ordinary-language caption on the same page as its graphic.

## Local, Pinned, and Wave 3 Site Navigation Routes

- **Local offline viewing:** Open `docs/retrospective/index.html` directly in any browser (self-contained, zero network requests, zero JS) and `docs/retrospective/retrospective-100.pdf` in any PDF viewer.
- **Pinned GitHub viewing:** Both the HTML source and PDF binary are directly reachable at the pinned commit (`docs/retrospective/retrospective-100.md`, `docs/retrospective/index.html`, `docs/retrospective/retrospective-100.pdf`), providing a tested fallback whenever a static documentation build does not serve raw PDF routes.
- **Wave 3 common-file integration hook (owned by coordinator `I`, not edited by Track G):** During Wave 3 integration, wire the retrospective into `scripts/site.py` (`copy("retrospective/index.html", ...)` and `copy("retrospective/retrospective-100.pdf", ...)`), top-level `README.md`, and `docs/README.md` / site navigation links, then advance `LINK_PIN_SHA` to the pre-lock commit before push and re-run `--pdf` and `--check`.

## Standing Disclaimers

Finite digit, frequency, and discrepancy computations verify only their tested finite inputs. Lean 4 kernel checking, automated verification scripts, and cross-model reviews are not independent human peer review. AI Track screening is not peer review.
