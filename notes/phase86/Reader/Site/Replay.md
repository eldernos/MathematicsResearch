# Reading and checking the result catalogue

The [reader generator](../../../../scripts/site_reader.py) uses the registry blurb verbatim. A summary is a reading aid. Follow the title to the full statement, scope, evidence label, proof notes and Lean declarations where available. An implication retains its hypotheses. A finite computation alone gives no limiting law. Cross-model review is not independent human peer review.

The reader searches words across the title, summary, statement, scope, identifiers and associated metadata. An exact result ID selects that record. Try `reader/index.html#q=LS-45` or `reader/index.html#group=logarithm-selections&phase=phase-85`. The address changes with the filters. Without scripting, choose **subject** and use Find on the resulting page. Catalogue and detail links retain their original paths. The Markdown digest and review have separate generators and coverage checks.

## Replay after integration

Complete the registry backfill and phase assignments first. From the integrated checkout with the usual release tags, run the following on the build host.

```sh
python3 scripts/portal.py check
python3 scripts/site.py build --strict --out site
python3 scripts/site_acceptance.py site
python3 -B -m unittest discover -s scripts -p 'test_site*.py'
python3 -B -m unittest discover -s scripts -p 'test_catalogue*.py'
```

With Node, Playwright Core and a Chromium executable, run the optional offline browser test. Set `CHROMIUM` to the executable path if using a system browser.

```sh
node scripts/site_reader_browser.cjs site
```

Commit the integrated sources and data before export. The [exporter](../../../../scripts/reader_bundle.py) reads HEAD in a fresh checkout, builds in strict mode, pins branch-based repository links, preserves historical revisions and runs acceptance. Use two fresh directories outside the checkout to compare outputs.

```sh
out=$(mktemp -d)
python3 scripts/reader_bundle.py --out "$out/first"
python3 scripts/reader_bundle.py --out "$out/second"
diff -qr "$out/first" "$out/second"
```

Open `reader-<commit>/open.html`. Keep the directory together. The manifest gives the revision, entry path and SHA-256 of every other file. The edition map uses committed candidate metadata, including barrier references. It does not import private delivery files. Result search uses local scripts because browsers can block fetch requests from local files. Use a served copy for the general site search. GitHub sources and external publications require a connection. Local Git checks establish object presence only. Confirm remote availability separately after publication.

## Scope of the builder checks

Two fixture exports matched byte for byte. Each manifest covered 2,453 files, including the offline entry page with links for 24 candidate editions. The largest HTML page was the catalogue at 461,430 bytes against a 524,288-byte limit. The reader data script was 1,687,167 bytes. Its size includes searchable statements and scope for offline use.

At the dispatch base, all 860 results had a subject and phase. A temporary in-memory overlay supplied test summaries while the editorial backfill was pending. The LS-45 test string included π², angle brackets, quotes, a closing script tag and a 240-digit quantity. Browser checks covered keyboard focus, combined filters, reload, no matches, reset, 320-pixel width and navigation with scripting disabled. Three candidate references (BA-108, BA-117 and BA-118) required the barrier atlas. Treat these checks as software tests only. Repeat them against the integrated data and record the final counts and page sizes there.
