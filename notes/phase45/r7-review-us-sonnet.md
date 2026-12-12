# Phase 45 Review R7: Wave II Track U (Explorer UI) and Track S (search adapters S1–S6, suite S7)

Reviewer: `claude-sonnet-5-5`, high effort, read-only audit of commit `ee94229` (Explorer) and `4a2a24d` (Track S). **This is cross-provider AI review. It is not independent human peer review.** It changes no benchmark status, theorem status or registry entry.

## Verdicts

| Track | Verdict | Reason |
|---|---|---|
| **U** Explorer UI | **Accept with follow-ups** | No Critical finding. No unsafe DOM sink, no external request path, loopback and read-only defaults hold, and passports stay separate. Browser-level XSS and network evidence is manual only (U-M1). The note reports its partial demonstrations honestly. |
| **S** adapters S1–S6, suite S7 | **Revise S1 and S2; accept S3–S7** | S1 returns false exact frequencies when the degree-*d* coefficient has a rational part (S-C1). S2 states a limit conclusion its own enclosure does not support (S-M1). S3–S6 and the scratch suite passed every check I ran. |

## Checks run

- `python -m unittest discover -s scripts -p "test_explorer_ui.py"`: 14 tests, OK (6.5 s). The Node-only module test ran (not skipped).
- `python -m unittest discover -s scripts -p "test_arithmetic_phase45_adapters.py"`: 9 tests, OK (36 s).
- `node --check` passed on `dashboard.js` and all eight `explorer/*.js` modules.
- Static sweep of every JS and HTML file for `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write`, `eval`, `new Function`, inline handlers, `srcdoc`, `javascript:`, `http(s)://`, `WebSocket` and `sendBeacon`. Only `svg.js` contains the SVG namespace URI. The only network call is same-origin `fetch` in `api.js`.
- Independent numerical simulations for S1 and S2, and worst-case timing runs for all six adapters. I ran these from scratch-directory scripts; the repository was not modified.
- Not run: Hail (not required by this task), a live browser session (no `preview_*`), and any production database.

## Track S findings

### Critical

**S-C1. S1 ignores the rational part of the degree-*d* coefficient and returns wrong exact frequencies.**
`polynomial_order` (`phase45_adapters.py:69`) builds the phase as the root of `h²x² − r` and `tail` as `[0]*(d+1) + coeffs[d+1:]`. `coeffs[d]` is never used. The note says the triple "adds `√r/h` to the coefficient of degree `d`", so the effective leading coefficient is `coeffs[d] + √r/h`. The Newton difference is `Δᵈp = d!·(coeffs[d] + √r/h) + (rational terms)`, so the exact word volumes depend on `d!·coeffs[d] mod 1`.

Reproduction (base 2, `irrational=[2,2,4]`, `max_order=4`; `PYTHONPATH=scripts`, adapter `phase45-polynomial-order`):

| `coefficients` | Engine word-0 frequency at width 4 | Simulation, N = 200 000 |
|---|---|---|
| `[0,0,0]` | `13/6 − 6·(√2/4) ≈ 0.04535` | 0.0450 |
| `[0,0,"1/3"]` | identical certificate output, `≈ 0.04535` | **0.0671** |
| `[0,0,"1/2"]` | identical (`2!·½ ∈ ℤ`, no shift) | 0.0457 |

Degree 1 gives a sharper failure. With `coefficients=[0,"1/3"]` and `irrational=[1,2,4]`, the engine reports the width-2 frequency of word `00` as `1/2 − √2/4 ≈ 0.146`. The simulation gives 0.187, and the exact value is `1/3 + √2/4 − 1/2`. A case with a nonzero higher-degree rational term, `[0,0,"1/4"]` with `irrational=[1,2,4]`, agreed with the simulation (0.10355 against 0.10357), so the defect is confined to `coeffs[d]`.

Consequences:

- The certificate carries `mathematical_evidence="Paper proof"`, `status="asymptotic_result_certified"` and `theorem_ids=["GF-341"]`, but the recorded contrast word, frequency, `exact_normality_order` and `uniform_widths` can all be false.
- `verifier.replay` re-executes the same function, so replay cannot detect the defect (see S-m1).
- The shipped seeds and tests only use `coeffs[d] = 0`, so no test exercises it.
- A nonzero `coeffs[d]` with `d!·coeffs[d] ∉ ℤ` can also move the true order, not just the frequency.

Fix: either fold the rational part into the phase (minimal polynomial `h²(x−c)² − r` with the isolating interval translated by `c`, followed by the existing reduction), or reject `coeffs[degree] != 0` when `irrational` is given. Add a regression test against a Fraction or integer-arithmetic simulation. The fix changes the checker fingerprint, which is expected.

### Moderate

**S-M1. S2 states "equal extreme discrepancy limits strictly between zero and one" without checking it, and calls a declared continuation verified.**
`lambert_chain` always emits that conclusion, `common_limit=True` and `status="asymptotic_result_certified"`. The clamped enclosure can be vacuous:

| Input | `liminf = limsup` enclosure |
|---|---|
| `base=2, chain=[8], width=2` | `[0, 1]` |
| `base=2, chain=[2,4,8], width=2` | `[0, 1]` |
| `base=10, chain=[3,6,12], width=1, tail_multiplier=2` | `[13/60, 1]` |

The upper endpoint is not below 1 in any of these, and in the first two the lower endpoint is 0. The conclusion may follow from GF-343, but the certificate does not verify it for these inputs. The hypothesis that the chain continues by the declared multiplier is listed under `verified_hypotheses` although it is a declaration about an infinite object the finite checker cannot see. The same function bounds the error terms correctly. A test over four chains, extending each chain by up to five further levels, kept every word-frequency drift inside `word_frequency_error`.
Fix: emit the strict-bounds conclusion only when `lower > 0` and `upper < 1`. Move the declared continuation to a conditional or assumed list. The evidence label is "Paper proof instance, conditional on the declared continuation".

### Minor

**S-m1. Replay is re-execution of the same checker, not independent replay.** `replay` calls `certify_recorded` and compares encodings. A mathematically wrong adapter (S-C1) replays as `verified`. The docs and the Explorer help text say "check it independently"; they should say "reproduces the recorded computation with the recorded checker source". This is a pre-existing engine property, but Phase 45 relies on it for new Paper-proof labels.

**S-m2. Suite resource limits are CLI-only and Linux-only.** The RLIMIT, `alarm` and `flock` guards sit in `main()`, which imports `fcntl`. `run_suite` as an API has no budget enforcement, and there is no per-evaluation timeout. A candidate that always exceeds the wall alarm would kill the process on every resume with no progress marker. The seeded grid is modest (worst S1 case measured 11.6 s before hitting `SearchLimit`), so this is a design note, not an observed failure.

**S-m3. Doc wording.** `phase45-suites.md` says S1 "stops at … a strip-vertex budget". The code raises `SearchLimit`, which the suite records as an unevaluated receipt rather than a stop.

### Checked and sound

- **Zero runtime floats.** The AST test rejects float constants, `float`/`round`/`eval`, and `/` in `phase45_adapters.py`. A line-level trace asserts no float or complex local in the Phase 45 modules and their imports for one input per adapter. A grep of `phase45_ab_wrap_recurrence_sol.py`, `phase44_wildcard_sol.py` and `log_nullspace.py` found no float literal or `float(`; the one `/` is on Fractions in `phase44_wildcard_sol.rows`. The trace covers only the executed paths of those test inputs. Float inputs are rejected at validation.
- **Boundedness.** Worst-case inputs terminate: S1 raises `SearchLimit` at the 80 000-slot vertex budget in 11.6 s; S2 caps radix bits and cells; S3 caps length 256, lookahead 64, width 8; S4 caps lookahead bits and window size; S5 caps cutoff 256; S6 visits at most 16 384 assignments.
- **S3, S4, S5, S6.** The exact-identity assertions, finite-prime-supply and rationality-corridor checks, tail-enclosure bounds (S4, S5) and nullspace-annihilation and constraint rechecks (S6) read correctly. S4's `law` and S5's sparse Liouville criterion are paper results and are labelled `Paper proof`. The unconditional ternary and dense cases stay `Finite certificate` and `Open`, with EOP-01 to EOP-04 linked to the correct statements in `open-problems.toml`. S6's `visits < total` correctly adds the unvisited-suffix missing hypothesis.
- **S7 resume and isolation.** `scratch_database` requires a user-owned directory directly under the temp root and rejects foreign or linked files. `check_checkpoint` opens an existing database read-only and compares the recorded source and execution hash before `Store` opens it for writing. Neither `Domain` nor `Store` reads `Config` or any production path. Tests use temporary directories only. Split invocation, a second source revision rejected before the writer opens, and a foreign database left byte-identical all pass.

## Track U findings

### Critical

None.

### Moderate

**U-M1. Browser-level XSS and zero-network claims have no automated or archived evidence.** Spec A-7 asks for a browser test with a canary global, and A-8 asks for a network log. `test_explorer_ui.py` carries a `CANARY` hostile payload through the API (fixture labels, failure reasons, missing hypotheses, theta receipts), and a static regex scan covers every asset. No test renders the hostile rows in a DOM, and no test records network requests. The note reports a manual preview check (hostile markup rendered as text at 320 px, no off-origin requests) and cites three `browser-screenshot-localhost-*.png` captures that are not in the repository. My static review agrees with the claim: all text uses `createTextNode`, `node()` allow-lists attribute names (no `href`, no `on*`), `link()` accepts only `#/` routes and hash-pattern API paths, `external()` accepts only credential-free `https:`, and `svg()` allow-lists tags, attributes and values and the SVG export copies only regex-validated computed styles. The claim is credible. It is not reproducible from the repository.

### Minor

- **U-m1. Truncated chart labels.** `stacked` draws `values.join(" / ").slice(0, 13)` with no ellipsis, and `discrepancy`, `bars` and `stacked` slice row labels (10 to 21 characters). The exact data table beside each chart is intact, but a clipped exact value in the SVG reads as a different value.
- **U-m2. Unparseable values plot at zero.** `plotNumber(value) ?? 0` in `bars`, `discrepancy` and `stacked` draws a zero-length mark for a value the parser rejects (scientific notation, non-rational text). The label and table show the real string.
- **U-m3. Retry-After parsing.** `Number(error.retryAfter)` is `NaN` for an HTTP-date value, which would make `Math.max(1, NaN)` zero and retry immediately. The server only emits integers.
- **U-m4. Dashboard handler hardening.** The dashboard `Handler` sets no socket `timeout` (the API server sets 10 s). `/api/databases` returns absolute database paths and raw exception strings. Both are loopback-only with Host and Origin checks in place.
- **U-m5. Retry command quoting.** The unresolved-evaluations tab builds a POSIX single-quoted `retry-incomplete` command. It is displayed for copying only and runs nothing, but a Windows operator needs a different quoting.
- **U-m6. Metric collisions.** `frontier_axes` keys metrics by name within a definition group, so two metrics with one name and definition overwrite each other silently.
- **U-m7. A-10 is untested.** No test scans visible strings for *score*, *percent proved*, *almost* or *close to proof*. My search of the JS and HTML found none.
- **U-m8. Backoff and countdown.** The stale banner shows a fixed "Retrying in N s." with the 1.5/3/6/12/30 s schedule, not a live countdown. The note's demonstration 9 does not record the back-off series or the cold-load-during-lock behaviour that spec 13.2 lists. It reports only detection and recovery, which is what it verified.

### Checked and sound

- **Loopback and read-only.** The server binds `127.0.0.1` with no host option. `check_host` rejects foreign `Host` headers on every route, including assets. `POST /api/v1/requests` returns 403 unless `allow_requests` is set, and a request carrying an `Origin` header is rejected even then. The mode chip defaults to "Read-only" and stays so if the health call fails.
- **CSP and headers.** `default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'`, plus `nosniff`, `no-referrer`, `same-origin` and `no-store`. The asset list is an explicit tuple. `/explorer/projection.py` and path traversal return 404.
- **Passports.** The passport digest covers target, radix, adapter, model, both metric names with unit and direction, scope, definition and evidence. A mismatch between the x and y scope or evidence drops the row. Records with unknown target or radix get a per-record passport. The chart refuses a panel whose points carry another passport and the view shows an error banner (it does not draw an empty plot silently). Reference bands attach only to the matching radix-2 passport. `project()` uses exact interval dominance, and the panel reports dominated, hidden and omitted counts.
- **Exactness.** Tables, tooltips and cards use `exact()` with `data-exact`; enclosures show `[lo, hi]` first and a decimal with outward rounding only as "display only". The `exact.js` rounding is correct for negative lower and upper endpoints (tested: `-1/3` gives `-0.333334` and `-0.333333`). `parseExactJSON` stringifies integers outside the safe range. The server converts exact values to strings before sending. Float arithmetic is confined to axis placement in `plotNumber`, and the chart note says so.
- **Themes and accessibility.** Light and dark token sets are identical in the `prefers-color-scheme` block and the `data-theme` block. A script test checks 4.5:1 for text and badge pairs and 3:1 for rules, accent, reference and series colors in both themes. The page has a skip link, labelled `nav`, `main`, `aside` and `dialog` landmarks, `aria-live` status, captioned tables in focusable labelled regions, keyboard-operable chart marks (arrows, Home, End, Enter, Escape) with a text tooltip, `:focus-visible` outlines and a `forced-colors` block. The CSS has no animation, so there is no reduced-motion gap. A full screen-reader pass was not done and the note says so.
- **Demonstration reporting (U5).** The note reports eight passes and two partial passes. Demonstration 6 is partial because the per-hypothesis obligation matrix has no structured source. Demonstration 8 is partial because the Track T API rejects browser submissions and has no dry-run or cancel endpoint, so browser submission, execution and cancellation are stated as unverified. Test names `test_01` to `test_10` map to the ten demonstrations, and the partial items match what the tests assert (for example `test_08` checks 403, Origin rejection, deduplication and the limit, not a browser form). Deferred items (digit-state ring, A-9 main-thread timing, per-database activity buckets) are declared as such. I found no overstated demonstration. The note says no cross-provider implementation review had been done before this one, as spec A-12 requires.

## Summary of required and recommended action

1. **Required:** fix or reject `coeffs[degree] != 0` in S1 and add a simulation-backed regression test (S-C1). Re-fingerprint and regenerate any stored S1 certificate that used such an input.
2. **Required:** gate the S2 "strictly between zero and one" conclusion on the enclosure and relabel the declared continuation as a hypothesis (S-M1).
3. **Recommended:** add an automated DOM or canary test and a request-log assertion, and commit the cited screenshots or drop the file names from the note (U-M1).
4. **Recommended:** say "reproduces the recorded computation" rather than "independent" in replay text (S-m1), and move the resource limits into `run_suite` or document that they are CLI-only (S-m2).
5. The remaining Minor items are cosmetic or hardening.

Cross-provider AI review is not independent human peer review.
