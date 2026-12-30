# Phase 100 Track G · Centennial Retrospective Build and Verification Guide

This directory owns the deterministic generator and verification suite for the standalone centennial retrospective **One Hundred Phases in the Arithmetic of Normality**.

- **Curated public source:** [`docs/retrospective/retrospective-100.md`](../../../docs/retrospective/retrospective-100.md)
- **Self-contained accessible HTML5:** [`docs/retrospective/index.html`](../../../docs/retrospective/index.html)
- **Print-quality PDF:** [`docs/retrospective/retrospective-100.pdf`](../../../docs/retrospective/retrospective-100.pdf)
- **Deterministic builder and checker:** [`build_retrospective.py`](build_retrospective.py) (Python 3 stdlib only, zero floating-point arithmetic, zero external CDN dependencies)
- **Pinned baseline commit:** `e974bf7a27416ba63e4e3ad98462f9352af0c045` (dated `30 December 2026`, through Phase 99; Phase 100 final freeze counts live in [`notes/phase100/Results.md`](../Results.md))

## Exact Build and Verification Commands

Run from the repository root with Python 3.11 or newer:

```sh
python3 -I -B notes/phase100/Retrospective/build_retrospective.py --sync-index --pdf
python3 -I -B notes/phase100/Retrospective/build_retrospective.py --check
python3 -I -B -O notes/phase100/Retrospective/build_retrospective.py --check
```

On Windows hosts where the interpreter is named `python`, substitute `python` for `python3`. The `--pdf` flag locates headless Chrome, Chromium, or Microsoft Edge automatically and renders `docs/retrospective/retrospective-100.pdf` with `--headless --disable-gpu --no-pdf-header-footer`.

## What `--check` Verifies

1. **Zero floating-point arithmetic:** Parses `build_retrospective.py` with Python's `ast` module and rejects any float literal, `float(...)` call, or integer true-division `/`.
2. **Exact repository count verification:** Recomputes live counts from `docs/registry/*.toml`, `docs/atlas/barriers.toml`, `docs/benchmarks/*.toml`, `docs/data/lean-units.toml`, and `docs/data/declarations.json` (`1,026` registered statements: `183` `lean`, `121` `lean+paper`, `699` `paper`, `23` `computation`; `384` barriers; `7,586` indexed public declarations across `486` modules in `7` acyclic units; `50` BC / `27` BF / `15` EOP / `28` OB) and confirms the scorecard in `retrospective-100.md` matches verbatim.
3. **Complete Phase 1–100 navigation index:** Regenerates the `<!-- BEGIN PHASE INDEX -->` table from `docs/data/phases.toml` plus Phase 100, verifying exact agreement and presence of all 100 numbered slots (`1` through `100`), honestly recording Checkpoints `1`–`11`, the unnumbered publication interval at slot `12`, Phases `66`–`68` review-only entries, and the post-77 consolidation interval.
4. **Link and figure provenance integrity:** Verifies every `#anchor` link targets a real heading ID, every relative repository link resolves to an existing file, and every embedded SVG figure matches `assets/figures/figures.json`.
5. **Byte-exact HTML determinism and accessibility:** Rebuilds `docs/retrospective/index.html` in memory and requires exact byte equality, `< 512 KiB` total weight, `<html lang="en">`, viewport meta tag, `#main-content` skip link, semantic landmarks (`<header>`, `<nav>`, `<main>`, `<footer>`), zero `<script>` tags (100% identical with JavaScript off), zero external CDN links, zero duplicate `id` attributes across all inlined SVGs and headings, and zero raw TeX markers outside `<code>`/`<pre>`.
6. **PDF and privacy/line-ending hygiene:** Verifies `%PDF-` header, `%%EOF` trailer, positive page count, zero `file:` annotations, zero CR (`\r`) bytes across all owned text files, and zero private filenames or local host paths across all owned text and PDF files.

## Narrow-Viewport (`320px`) and Print Inspection

`docs/retrospective/index.html` uses responsive CSS (`@media (max-width: 640px)`) with horizontally scrollable table regions (`<div class="table-wrap" role="region" tabindex="0">`), responsive `viewBox` SVGs (`max-width: 100%; height: auto`), `overflow-wrap: anywhere`, and high-contrast ink (`#14232e` on `#fffefa`, accent `#00574f` / `#0f4c48`). Verify at `320px` viewport width with JavaScript disabled in headless Chromium/Edge that `document.documentElement.scrollWidth <= 320` (zero page-level horizontal overflow), and inspect the rendered PDF pages for clean page breaks and zero missing glyphs.

## Standing Disclaimers

Finite digit, frequency, and discrepancy computations verify only their tested finite inputs. Lean 4 kernel checking, automated verification scripts, and cross-model reviews are not independent human peer review. AI Track screening is not peer review.
