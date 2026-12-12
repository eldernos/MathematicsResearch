# Phase 51 Verification Receipt

- **Branch:** `research/phase-51-global-arithmetic-constraints` (pushed to `origin`; `main` untouched at `9a22456fdad3d39dd9ec19500dc11494a24fa9d7`)
- **Base commit:** `e1c35de9375dceb15171bb92bacfbbf40539c2d4` (Phase 50 head)
- **Verified research commit:** `f58de53443d0ef125399d02144fa8a2083f5c776`
- **Verified tree SHA:** `1af363bd437ed12ee2da7d6efa14036fbc4d70f3`
- **Hail checkout:** `~/phase38-full-gate` (Lean `4.36.0`, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, Release; Python `3.14.4`; TinyTeX TeX Live 2026; clean working tree after gate: `GIT_STATUS_LINES=0`)
- **New Lean 4 module:** `NormalityChecker/GlobalArithmeticBounds.lean` (`SHA-256: 4b158cb81a5e5220c193341c32b054a288b36c7d99fbc748d9e9a63ade3ab70b`, `module` header, 75 named public declarations / 54 named public theorems & lemmas / 137 exported names, 0 warnings, standard axioms `[propext, Classical.choice, Quot.sound]` only)

> **Evidence boundary.** Cross-provider AI review (Anthropic/Claude reviewing OpenAI/Codex and vice versa, plus OpenAI reviewing Google/Neon) is **not** independent human peer review. Finite Python replays establish **Finite certificates** only; finite digit statistics are finite measurements only. Lean 4 kernel checks verify the exact statements in `NormalityChecker/GlobalArithmeticBounds.lean` (including the conditional eventual digit-count bounds under `RidoutDyadic`, exact Euler 2-adic valuations & `{1, 4, 32}` classification, and the universal F2.1 digit-partition identity). Named external theorems (Ridout 1957, Euler's regular CF for *e*, Legendre's convergent criterion, Bugeaud 2012, Bugeaud–Evertse 2008, Hermite–Lindemann, Newhouse/Astels gap lemma, Landau 1908, Hooley 1971, Matomäki–Radziwiłł 2020, Barnoff–Bright–Shallit 2024/2026, Euler beta–gamma integral) remain **External inputs**.

## Hail Release Gate Summary (`f58de53443d0ef125399d02144fa8a2083f5c776`)

| Check | Command on Hail | Result |
| --- | --- | --- |
| Full verification suite | `VERIFY_JOBS=6 bash scripts/verify.sh` | **PASS** — `356` executed, `0` failed, `304` optional phase verifiers skipped (`527s` total) |
| Lean build | `lean:build` inside `verify.sh` | **PASS** (`2.843s`, `8934` jobs, 0 warnings) |
| Axiom audit | `lean:audit` (`Audit.lean`, +27 headline Phase 51 declarations) | **PASS** (`6.628s`, standard axioms only) |
| Theorem index & manifest | `lean:theorem-index` | **PASS** (`6.354s`, **3,405** named public theorems & lemmas = `3,351 + 54`) |
| `GlobalArithmeticBounds` kernel replay | `lean:replay:NormalityChecker.GlobalArithmeticBounds` + standalone `lake env leanchecker NormalityChecker.GlobalArithmeticBounds` | **PASS** (`17.178s`; standalone exit `0`) |
| Candidate P independent checker | `papers:python:papers/candidate-p-quadratic-binary-digits-v1/independent_check.py` | **PASS** (`6.594s`, `21,510` exact zero-float checks) |
| Barrier atlas & synthesis | `docs:barriers` + `python3 -B scripts/phase29_constraint_synthesis.py` | **PASS** (`0.798s` / `533ms`, **236** barriers `BA-01`–`BA-236`, `15,811` exact assertions, 0 floats) |
| Phase 38 inventory & graph | `docs:inventory` + `python3 -B scripts/phase38_validate_inventory.py` | **PASS** (`0.311s`, `653/653` registered results, `659` nodes, `632` edges) |
| Portal strict check | `docs:portal` + `python3 -B scripts/portal.py check --strict` | **PASS** (`12.602s`, `653` registered results, `416` Markdown files, links, anchors, identifiers, topics, figures) |
| Occurrence benchmarks | `python3 -B scripts/occurrence_benchmarks.py check` | **PASS** (`28` rows verified; `BC-01..50` and `BF-01..27` 100% untouched) |
| Manuscript release check | `papers:release` + `python3 -B papers/check_release.py` | **PASS** (`1.436s`, `15` manuscripts verified; `papers/manifest.toml` and `papers/SHA256SUMS` untouched) |
| Python unit test suite | `python:unittest` inside `verify.sh` | **PASS** (`196.823s`) |

## Dual-Mode Exact-Arithmetic Python Replays on Hail

Every Phase 51 script exited `0` with empty `stderr` and byte-identical `stdout` between unoptimized and `-O` runs on Hail (x86-64 Linux, Python `3.14.4`, LF line endings):

| Script | Mode | Script SHA-256 | Stdout bytes | Stdout SHA-256 (Hail LF) |
| --- | --- | --- | ---: | --- |
| `scripts/phase51_a1_quadratics_extremal_sol.py` | `-I -B` vs `-I -B -O` | `68416d175bde9d1e7d8625cdfbc1e4a191ed68ee5f05d75ae49035089edfe5ff` | 323 | `30675514ac5ec0855906898c295eea9d31bfd35b52520d56eb4f0967498b74c2` |
| `scripts/phase51_a2_quadratics_words_deg_astra.py` | `-I -B` vs `-I -B -O` | `add7a2bdc5496c6ab67491379a4646727de9f94cf9ca92c6ed3fc7684ca0f267` | 374 | `7391c2253e49a809a6dab05a6baba1bc63e8e628bd69015f60a37af453946ae7` |
| `scripts/phase51_b_ostrowski_automata_sonnet.py` | `-I -B` vs `-I -B -O` | `6b44aa5ec504167a74e41af2b7895ff49c98498f3b492b0b9fe3fa1f4cf2d474` | 22,007 | `9fd16ae7a00da0ebbdba5ff614ee66745cbfb7f9a2f766be60c63213dc5c3bc9` |
| `scripts/phase51_c1_log2_numerator_fourier_sol.py` | `-I -B` vs `-I -B -O` | `f904d44aad7a4d4d8245d4216e4c83a1d9c8c87bca36ece010e1fdbdefc7b9bd` | 534 | `29faf6674570a8bc6691805f286d1f18caa546d3986b980c1caaee48de6081c4` |
| `scripts/phase51_c2_log2_remainder_heads_opus.py` | `-I -B` vs `-I -B -O` | `286dfeea36743568d99a41002cda4fd0ae929c3e20ed63f3b602303191a1fb05` | 4,401 | `0953748aaaecbd235c0379c5a10207d9fb6116274fa2de164c31e00cb3fa6dd0` |
| `scripts/phase51_de_classical_labs_astra.py` | `-I -B` vs `-I -B -O` | `39c7a577a4d1c03c862911ad4d4de90a9ae229dee3204d422875467acd205502` | 523 | `ed6aa596797356ee77cbf8f2c9b32467f564af8df75bb32b1d907a2019f342be` |
| `scripts/phase51_f_synthesis_obligations_neon.py` | `-I -B` vs `-I -B -O` | `0836bab5da93ef8e8d7e1a4a41d0519b9c5c6b2c88c81fa8547612f013f2c041` | 2,951 | `69c1433ddb747754634c0d4cc85951629acda3376fe6060a99f139faeb054190` |
| `scripts/phase51_w1_wildcard_opus.py` | `-I -B` vs `-I -B -O` | `04eaa0f2c527ff8124c125603be519d9d1c0e8191630639fd976fa6b132eec2a` | 9,567 | `3f030903b8439f050da28a75a3a416d0be38b7714d82073378c5dfbd6e23405a` |
| `scripts/phase51_w2_exchange_astra.py` | `-B` vs `-B -O` (imports sibling `phase51_a1`) | `8b610d0081af0a3e7ea35c7387315b0a15a85ecf4e8e64dea362f88ab597209d` | 589 | `b59765e99e95b5e4a6493e35fb48e5ffc0aed423b032df3e04d73ae53eb9a1e8` |
| `scripts/phase51_w2_wildcard_sonnet.py` | `-I -B` vs `-I -B -O` | `94e8e52f3c5bb4324c2647a82cc420e9013afa72dde2cf3493f67f5417159ccd` | 929 | `a576c0f6ebb2b04351c443546f2ebcf676b6d5e79763e413f3727cdfb12c6b94` |
| `papers/candidate-p-quadratic-binary-digits-v1/independent_check.py` | `-I -B` vs `-I -B -O` | `fabf0cc5d8f5a76fca6a8894ee2b80cc68e7b7dc805b98fc174fc7536fb10931` | 1,760 | `a89956e901eef8e95a45ed4b9d894bd741c726c5a635a46538acd73107ea01dc` |

## Candidate P Manuscript Build Receipt (`papers/candidate-p-quadratic-binary-digits-v1/`)

Compiled on Hail (TinyTeX TeX Live 2026, `SOURCE_DATE_EPOCH=1796342400 TZ=UTC`, `pdflatex` + `bibtex` + `pdflatex` ×2) after repairing all 10 findings from `notes/phase51/r3-paper-review-astra.md`:

- **Pages:** 21, US Letter (`612 x 792 pts`), `622,562` bytes
- **Warnings / errors:** `0` LaTeX errors, `0` undefined references/citations, `0` BibTeX warnings, `0` Overfull `\hbox` / `\vbox` warnings
- **SHA-256 (Hail = local):**
  - `paper.tex`: `a1435e8b6eaa6c64af6222bd372b09911fe81db8ba8bf19cbdeba57f93d2a125`
  - `references.bib`: `64fcf8005a67c2234c0253659bb5f57d2c7e0f8a4c61fad7420c452f2420d41b`
  - `byline.tex`: `a9544d1aaa6f5f5a8cc11656f882b2988004f2071b3147bd2344149721f2fb15`
  - `paper.pdf`: `58e04efc690fc192e9d65e0c77cdac1c113b1880bd7441b814c2e0d6b2ef8f1c`
  - `independent_check.py`: `fabf0cc5d8f5a76fca6a8894ee2b80cc68e7b7dc805b98fc174fc7536fb10931`

## Cross-Provider Reviews Audited & Repaired (7 Reviews)

| Review file | Scope & Providers | Verdict | Repair Status |
| --- | --- | --- | --- |
| `notes/phase51/r1-a12-quadratics-review-opus.md` | `W1-A1` & `W1-A2` (Anthropic Opus reviewing OpenAI Sol/Astra) | Accept with minor fixes (0 Crit, 0 Maj) | All 17 Minor/Nit items repaired (+ Barnard–Steinerberger DOI fixed) |
| `notes/phase51/r1-bc2w-anthropic-review-astra.md` | `W1-B`, `W1-C2`, `W1-W1`, `W1-W2` (OpenAI Astra reviewing Anthropic Sonnet/Opus) | Revise (`B`, `C2`); Accept with minor fixes (`W1`, `W2`) | All findings repaired across all 4 notes/scripts |
| `notes/phase51/r1-dec1-labs-log2-review-sonnet.md` | `W1-DE` & `W1-C1` (Anthropic Sonnet reviewing OpenAI Astra/Sol) | Accept with minor fixes (`W1-DE`: 0 Crit/Maj; `W1-C1`: 1 Maj label fix) | All findings repaired in notes & `phase51_c1` script |
| `notes/phase51/r1-f-synthesis-review-sol.md` | `W1-F` (OpenAI Sol reviewing Google/Neon) | Revise (base-4 inequality & F2.2 log coeff) | All 13 findings repaired in note & `phase51_f` script |
| `notes/phase51/r2-exchange-review-opus.md` | `W2-Exchange` (Anthropic Opus reviewing OpenAI Astra) | Accept with minor fixes (0 math errors; `BC-07` label fix) | All findings repaired in note |
| `notes/phase51/r2-lean-review-opus.md` | `W2-Lean` (`GlobalArithmeticBounds.lean`, Anthropic Opus read-only Hail audit of OpenAI Sol) | Accept with minor fixes (0 Crit, 0 Maj; 0 Lean changes) | All 4 prose notes repaired in `w2-lean-global-bounds-sol.md` |
| `notes/phase51/r3-paper-review-astra.md` | `Candidate P` (OpenAI Astra reviewing Anthropic Sonnet) | Revise (0 Crit, 4 Maj, 5 Min, 1 Nit) | All 10 findings repaired, PDF recompiled on Hail (0 overfulls) |
