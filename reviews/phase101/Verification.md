# Phase 101 verification · 31 December 2026

## Reproduce the selected claims

Use a new directory on Linux with Bash, Git, Python 3.11 or later and the project's Lean toolchain available through Elan. A first run may fetch dependencies. The [replay guide](../../notes/phase101/OwnerReplay/README.md) gives the definitions, controls and trust boundary.

~~~bash
export PATH="$HOME/.elan/bin:$PATH"
C=e9d7052c8602c65eb7c6b25443ed9f14a89e77d2
git clone --no-checkout https://github.com/eldernos/MathematicsResearch.git owner-replay-101
cd owner-replay-101
git checkout --detach "$C"
bash scripts/owner_replay.sh --expected-rev "$C" --run-negative-fixtures
~~~

The named changing-base bounds are H-49 and H-50. Their one-sided quartic inputs are H-51 and H-52. H-53 requires irrationality and the specified norm minus one unit data. The bit bound and strict extreme discrepancy apply to the same base. [GF-726](../../notes/phase101/QuarticHeight/README.md) formalizes an existing height order. The smaller exponent 23 is a paper deduction. The [trace exclusion](../../notes/phase101/TraceSeven/README.md) combines a paper proof with a finite certificate. The [two reset tests](../../notes/phase101/LogGrid/README.md) give no improved bound for the actual digits of ln 2.

## Reviewed objects

| Object | Commit | Tree |
| --- | --- | --- |
| Dispatch | bb610e4ce24377d96517d2d844953d62bd649d2b | 7159d2c727b03a7b979e060c56f0cae6c91c6e33 |
| Integration | 1f7fcafdd69b4069098044a51d3c9880ad02c97e | f79285fce4b9c4e39b9c9dbb2bd6f94b22372ff9 |
| Reviewed S | 8925c521fbd52c0c376d20b281d765747f449ee0 | 001caf0c050a59d9de15901284750595bd74a238 |
| Verified C | e9d7052c8602c65eb7c6b25443ed9f14a89e77d2 | cf1846470db96340a6f928aec04e1b02f132decc |

The review was rebuilt on Hail with `python3 review/build.py --pdf` and checked with `python3 review/build.py --check`. The snapshot covers the integration commit. The lock refresh against S changed only the proof-index README, rules and sources under `docs/engine/proof` and `scripts/arithmetic_engine/proof_index.py`. This receipt is outside C.

## Hail checks at C

Clean detached full-history checkouts with 21 existing tag names used separate writable outputs. Python 3.14.4, Git 2.53.0, Node 24.22.1, Chrome 159.0.8154.112, playwright-core 1.66.1, Lean 4.36.0 (611c117), Lake 5.0.0-src and Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. The general build reused Lake artifacts. Each owner invocation copied pinned dependency sources and binaries into an empty project build and rebuilt the imported project closure. The operating system, tools and dependency binaries are trusted.

With S and C as above, OUT a new output directory outside the checkout and Elan and Node on PATH, the principal checks were

~~~bash
set -euo pipefail
test "$(git rev-parse HEAD)" = "$C"
test -z "$(git status --porcelain)"
python3 scripts/refresh_proof_sources.py check . --snapshot "$S" --only-lock-diff
VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache
python3 -B -m unittest discover -s scripts -p "test_*.py"
bash scripts/owner_replay.sh --expected-rev "$C" --run-negative-fixtures --out-dir "$OUT/replay"
bash scripts/owner_replay.sh --expected-rev "$C"
python3 scripts/lean_units.py sync
python3 scripts/lean_units.py check
lake build
lake env lean Audit.lean
NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean
for m in Linear Weyl Fejer Height Closure Data; do
  name=Phase101Quartic$m
  lake build --wfail NormalityChecker.$name
  lake env lean -DwarningAsError=true NormalityChecker/$name.lean
  lake env leanchecker -v NormalityChecker.$name
done
python3 scripts/check_external_inputs.py --online
python3 scripts/figures/build.py
python3 scripts/figures/build.py --check
python3 scripts/portal.py build
python3 scripts/portal.py check --strict --require-blurbs
python3 scripts/reader_digest.py check --strict --on-disk
python3 scripts/phase29_constraint_synthesis.py
python3 scripts/phase38_validate_inventory.py
python3 scripts/site.py build --strict --out site
python3 scripts/site_acceptance.py site
node scripts/site_reader_browser.cjs site
python3 -B scripts/reader_bundle.py --out "$OUT/reader-a"
python3 -B scripts/reader_bundle.py --out "$OUT/reader-b"
diff -qr "$OUT/reader-a" "$OUT/reader-b"
test -z "$(git status --porcelain)"
~~~

| Check | Outcome |
| --- | --- |
| Full verifier | 549 passed, zero failed in 2,785.864 seconds with six workers, including 495 replay checks. The standard full tier excludes 501 optional historical verifiers. No required check was skipped. |
| Standalone suite | 1,187 tests passed in 1,537.406 seconds, no skips. The glossary privacy diagnostic is from a deliberate invalid-input test. |
| Lean | 494 modules in seven units, 7,620 indexed theorems and lemmas. The Phase 73–101 audit counted 11,221 declarations including generated names in 145 modules. All six new modules passed strict checks and individual replay. An inherited unused variable warning remains at Phase70Cosine.lean line 234. |
| Fixture replay | 1,921.497 seconds. All 53 headlines and four controls passed, with 56 distinct propositions, 27 definition checks, 130 project modules and 29 rejected mutations in 25 groups. |
| Default replay | 1,734.526 seconds. Identical claims, controls, definition comparisons, axiom results and module set. Optional mutations omitted. |
| Portal and site | 1,032 records, 385 barriers, 690 Markdown files, 75 digest pages, 34 figure variants and 3,051 site files. All site sections passed. Offline 320px checks passed with and without JavaScript. Two reader exports agreed byte for byte. |
| Finite checks | The LogGrid, QuarticHeight and TraceSeven scripts passed under both `python3 -I -B` and `python3 -I -B -O`, with identical stdout and empty stderr. TraceSeven matched its recorded fixture and rejected twelve corruptions. |

The permitted axiom set was propext, Classical.choice and Quot.sound. H-36 and H-37 share a conclusion. H-24, H-25 and H-29 retain steering premises and X-01 assumes Schanuel's conjecture. Formula mismatch is distinct from a counterexample. Cross-model review is not independent human peer review.

The 1,029 original records and 384 earlier barriers are unchanged. No benchmark identity or status changed. Of 43 registered external sources, 26 still lack confirmed refereed status in the register. The Kalisch revision and the Borwein–Bradley journal comparison retain the [prior limitations](../phase100/Verification.md). No new source was promoted.

**Repairs.** An early audit caught missing top-level imports. The catalogue required regenerated declarations and topic assignments. The first proof lock failed a verifier that expected 139 integrated modules through Phase 100. The corrected verifier requires 145, including the six new modules, and tests omissions and duplicates. A new review and lock followed. A temporary filesystem quota caused file-write failures during overlapping builds and tests. The final runs used isolated scratch space and repeated the full gate without changing the new lock.

## SHA-256

| Artifact | Digest |
| --- | --- |
| Consumer | 0c3788b04c71890ca92e2f5d462dda094ef8aaf6c1ddd069da1f4336e009b70b |
| Manifest | f81d5ce39b42fed35b57f90d4ddd600e7c8c02be332c4227e386494db87d99b5 |
| Reader manifest | 1f81570bde641fa914f5e1f5ed0d94894ad27df64fc13b6f43216fc721ec855f |
| Full verifier log | 44d338edaa220756e7471eb6a6fa33fe4f9d4589d66752b7a15d3c4f8037c4f2 |
| Standalone suite log | bdb53f8c3d5fa0b67c329e457c48d7f7f7c28e97473ec1ebf87df62c035ca3b7 |
| Fixture report | 902c352b3918b46ad4dee034b60d5d39a5f77dd1f5d4ccc6d0c25b6880e4b438 |
| Default report | a119f7745cf6b19cd00034d41b7ed1e9822f46d7c75a31dc0747764b00431c36 |

The reports include timings. Compare the mathematical fields on a new run. This receipt describes pre-push verification only.
