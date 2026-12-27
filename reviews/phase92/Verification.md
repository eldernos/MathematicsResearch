# Phase 92 · Hail Verification Receipt

Verified cleanly on the remote Linux build and test server **Hail** (`leanprover/lean4:v4.36.0`, full-history detached checkout cloned from `~/p90-verify-C2` with all 21 release tags) on **27 December 2026**.

## 1. Exact Revision Pins

| Pin | Commit SHA | Tree SHA |
| --- | --- | --- |
| Phase 92 dispatch | `e2dc66fd92649cf05a25dd6d4fc6e9c7674de93c` | `ce544ca641e21b9aefa1ebebe57bffc7cc251352` |
| Phase 91 receipt (comparison base) | `9277b2668e0ea0101f9d2a98731a38f44b11def0` | `586e15f932ad47e16ac5e14cfe51d636563df8c1` |
| Remote `origin/main` (untouched) | `c4cac31130434e490ffc1970884824e136cd8652` | `bd37fb7d28c51ec5245b4f74fad2ec22cd55d83b` |
| Phase 92 reviewed snapshot `S` | `8ec130fa9fca206136ed82ae8a56cbc2d3566427` | `a692d11267dd1421aa75fb64a5046b8a8a41fd5e` |
| Phase 92 proof-source lock `C` (verified) | `55ecf91599a75f3a80d8eeb0c378df538180e2ac` | `1f442e0a71ee8f08530dfdc880607cc438838a1c` |

- **Detached working tree status:** `git status --short` was empty both **before** (`STATUS_BEFORE=[]`) and **after** (`STATUS_AFTER=[]`) the entire Hail verification suite.
- **Release tags in clean detached checkout:** `21` original release tags intact.

## 2. Primary Verification Commands & Results (at Lock `C`)

| Command | Result | Timing | Log / Output SHA-256 |
| --- | --- | ---: | --- |
| `python3 -B scripts/refresh_proof_sources.py check . --snapshot 8ec130fa9fca206136ed82ae8a56cbc2d3566427 --only-lock-diff` | **VERIFIED** (exact 5 permitted lock files; `notes=1566`, `sources=17`, `public_manifest=e1e6590142355c7226c1f792c7bce9a9bd6f41b517233238b02630d1e8433a15`) | < 1s | — |
| `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` | **521 / 521 PASS** (**467** Lean kernel replays, **0 FAIL**, **501** optional historical exclusions) | 1,868.195s (`1869s` wall) | `448c8f767b672b9c0086e0348178321db67905982dacf66331ff05682b8d991b` |
| `python3 -B -m unittest discover -s scripts -p "test_*.py"` | **Ran 1,184 tests — OK (0 failures, 0 errors, 0 skips)** | 864.667s (`866s` wall) | `663ce92c9015ff8afe98a762f43aa1413a612faf8b7bdcd353d0f40b855ed86f` |
| `lake build` + `lake env lean Audit.lean` + `readme_theorems.lean` (Hail `~/p92-coord-build`, integrated tree) | **9,596** build jobs, 0 new warnings; **7,631** Phase 73–92 decls (incl. generated names), **8,496** audited public decls; **6,698** manifest theorems & lemmas | 45s | — |

## 3. Isolated Phase 92 Python Verifiers (Hail, `-I -B` and `-I -B -O`)

All seven scripts ran in clean temporary directories with zero stderr and byte-identical output between `python3 -I -B`, `python3 -I -B -O`, and their committed LF fixtures:

| Script | Bytes | Stdout SHA-256 | Fixture |
| --- | ---: | --- | --- |
| `notes/phase92/Converse/verify.py` | 538 | `1691509d0508c158202dbcc8cfe0046b5042af66432131f52996cacb86f48616` | `expected.txt` (exact) |
| `notes/phase92/Rates/verify.py` | 896 | `503ffa93d9cf5d9fd64ba0a8b703f8b60b83cf7cb63ddfe9e6a054561ab0ce13` | `expected.txt` (exact) |
| `notes/phase92/Partners/verify.py` | 1,379 | `8104e3c765554e6be7849b066f740f3d059525f070d7c4dbb0273d7489d360d3` | `expected.txt` (exact) |
| `notes/phase92/Radices/verify.py` | 1,394 | `e711bdd264130479b2acd2359c30f8c960f9e781fd668a147dd0df65ebd8083d` | `expected.txt` (exact) |
| `notes/phase92/Radices/independent.py` | 499 | `303919ae7e06f93f66a0e10871392a8e907b086a5639f1ef0169707bb0656af3` | `independent_expected.txt` (exact) |
| `notes/phase92/Binary/verify.py` | 771 | `79ef60df3d8e63e0fcc6e87db0e996ff27932b5b51e48c6d513c5aec432ed551` | `expected.txt` (exact) |
| `notes/phase92/Continuing/verify.py` | 5,628 | `bada8c1c1ad5ccf8779d0a2be22ae9be353c3bdbc03f11d910fe09d918984b79` | `expected.txt` (exact) |

## 4. Portal, Site, Figures, Reader Harness, Atlas & Inventory Gates

- **`scripts/lean_units.py check`:** `466` modules in `7` acyclic units; `lakefile.toml`, entry modules, and unit audits current and divide `Audit.lean` exactly.
- **`scripts/figures/build.py --check`:** `24` figure variants and their data are current (including Figure 12 `champernowne-radix-phase-diagram`, PDF exported via Hail headless Chrome and visually inspected).
- **`scripts/portal.py check --strict --require-blurbs`:** `966` registered results (`+7`: `GF-657`–`GF-662`, `LS-85`), `677` Markdown files, links, anchors, identifiers, topics and figures verified; **exact 8 inherited registry warnings** (`GF-483`, `GF-529`, `GF-543`, `GF-549`, `GF-557`, `GF-558`, `GF-559` `lean+paper without inputs`; `GF-526` `companion_floor_carry`), **0 new warnings**.
- **`scripts/reader_digest.py check --strict --on-disk`:** `966` results, `966` with a blurb, `0` pending; `72` pages, largest `docs/digest/phases-2.md` (`195,182` bytes <= `204,800` budget).
- **`scripts/reader_schema.py fingerprint --check notes/phase92/Integration/baseline-blurbs.tsv`:** `0` problems (all `959` pre-Phase-92 blurbs unchanged).
- **`scripts/phase29_constraint_synthesis.py`:** `21,216` `[exact]` assertions, `359` barriers across 5 categories (`+3`: `BA-357`–`BA-359`), `0` floats, `0` failures (`707 ms`).
- **`scripts/phase38_validate_inventory.py`:** `OK: coverage 966/966`, graph schema (`784` nodes, `634` edges, `359/359` barriers, `45/45` expansions).
- **`review/build.py --check`:** Passed `review is current` at reviewed snapshot `S = 8ec130fa9fca206136ed82ae8a56cbc2d3566427` (1,672 commits in `review/commits.tsv`, `Review.html` + `Review.pdf` built cleanly); at lock `C`, reports the single expected lock commit `55ecf91599a75f3a80d8eeb0c378df538180e2ac`.
- **`scripts/site.py build --strict` + `scripts/site_acceptance.py`:** `Wrote 2,770 files`; **8/8 OK** (`reader`, `coverage`, `reach`, `constants`, `tex`, `weight`, `sources`, `counts`).
- **Double-clean `scripts/reader_bundle.py` & 320px Chromium harness:** `diff -rq` identical across two clean builds on Hail; `open.html` SHA-256 `32bbd9c6c952e80724ef5a366011a99d94a343c2d8536f00dd321d34aba00686` (byte-identical to Windows build); `scripts/site_reader_browser.cjs` passed offline at 320px for both `JavaScript enabled = true` and `JavaScript enabled = false`.
- **`notes/phase92/Integration/inventory.py --candidate HEAD`:** `-I -B` and `-I -B -O` byte-identical (`SHA-256 5ccddd4c7d34c367637e47409f6ab93f0b98d10663156d1d5252326222df40a8`); confirmed **zero** benchmark status changes (`changed_benchmark_fields = {}`, `changed_result_statuses = []`, `roster_sha256 = cd0fe7655fbcfaa0f597b9bb98343300e81884a9c78223ac289ef369166b45f2`, `benchmark_records_sha256 = 07ff0f1171a3874e0225337a386cc25bc6847309318e5b9559b0f71700ff0aa7`).
- **`notes/phase92/Integration/reviewer_map.py`:** Exported `32` reviewer pages vs `origin/main` (`c4cac311`) and `7` reviewer pages since Phase 91 receipt (`9277b266`).
- **External-input check (`scripts/check_external_inputs.py --online`):** Executed live on 27 December 2026 (exit 0; 42 sources, 25 unpublished preprints; zero new Phase 92 `input_sources`; recorded in `reviews/phase92/ExternalInputs.md`).

## 5. Failed Attempts, Repairs, Exclusions & Disclaimers

- **Review repairs applied before snapshot `S`:**
  - `Phase92Converse.lean` initially omitted the Lean 4.36 `module` / `public import` / `public section` header (`b2ef09bf` fixed; built cleanly in 918ms with 0 warnings); `Converse/README.md` minor m1 (`2^(2^s) < j`) and m4 (open comeager `lim` note) polished (`10fd197e`).
  - Package B (`Partners`): `B-review.md` caught Blocker B1 (invalid multi-block multiplication of one-block conditional character bounds via Gibbs tilt $Q \propto (2+G)P$) + 3 Majors; repaired in `5c7534cf` (isolating `Open` $\mathrm{Hyp}_{\mathrm{ent}}$ and proving unconditional Theorem 2.8); `B-recheck.md` confirmed B1 resolved and Theorem 2.8 passed (`0/2/3`), and the 2 remaining prose qualifiers (admissible cut limits in Prop 2.4(3); past-only probability tail in Thm 3.2(1a, 2a)) plus 3 minors were polished in `10fd197e`.
  - Package D (`Binary`): `D-review.md` caught 3 Majors (`r = 641`, $C(1/3, 2/5) = 176/225 > 16/21$, residual partition) + 3 Minors; repaired in `a6be7e63` and accepted in `D-recheck.md` (`0/0/1`).
  - Hail script retry: initial Step 4 omitted sibling module `notes/phase92/Rates/codecs.py` and Step 7/8 passed incorrect CLI flags (`reader_bundle.py build`, `reviewer_map.py --head`); re-run cleanly with exact flags on the same untouched lock `C` checkout (`task-1337`, `task-1341`).
- **Optional historical exclusions:** `501` optional historical check exclusions inside `verify.sh --tier full` (identical to Phases 90–91); `0` skipped tests in `unittest` (`1,184/1,184 OK`).
- **Standing disclaimers:** Finite computational checks certify only their stated finite facts. Cross-model automated review and kernel checking are not independent human peer review.
