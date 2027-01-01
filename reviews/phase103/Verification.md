# Phase 103 verification · 1 January 2027 (Chicago)

## Replay the selected statements

Use Linux, Bash, Git, Python 3.11 or newer, Elan and the pinned Lean toolchain. A first run may require the network. Choose a fresh directory.

~~~bash
export PATH="$HOME/.elan/bin:$PATH"
C=7b2f078d3e5331209c5a41e62f909a1ef9128666
git clone --no-checkout https://github.com/eldernos/MathematicsResearch.git owner-replay-103
cd owner-replay-103
git checkout --detach "$C"
bash scripts/owner_replay.sh --expected-rev "$C" --run-negative-fixtures
~~~

The ordinary command omits the final switch. The [owner guide](../../notes/phase103/OwnerReplay/README.md), [translated specifications](../../notes/phase103/OwnerReplay/Supplement.md) and [manifest](../../notes/phase103/OwnerReplay/manifest.json) give the formulas and dependencies. H-64 and H-65 bound integrated flagged leaves with their true weights under product length. H-80 uses a common sample, decay at 13 with prefactor and onset, separation, row norms and prefix budgets. H-81 needs single-event and good-pair hypotheses. H-54 through H-56 still take summability inputs. Neither input is proved from decay in Lean. The [full law at 13](../../notes/phase103/Flags/README.md), [sharper coefficients](../../notes/phase103/Thresholds/Half.md), [fixed small tolerances](../../notes/phase103/Thresholds/README.md) and [width-four obstruction](../../notes/phase103/Lifts/README.md) use paper arguments. See the [challenge record](Challenge.md).

## Identity

| Role | Commit | Tree |
| --- | --- | --- |
| Phase 102 receipt | 7092aa64d80455f2d21942386bca24053ff9cf22 | 49783584d0ed4e77a340949a43d3a182b3673c66 |
| Dispatch | ce98590f6bc2592bb9299c85cb13f3f3cff0b495 | 6d09c992cdfb14371a58fccf8ef7d0906d41ca1d |
| Integrated | 25cbd399878844fc5def51de1215c16ae31d8728 | 81d5eb48f5b434eb8668bf6f9332d1969fd4ac5a |
| Reviewed S | b1ab26c8c57d681bb6cdc27b4dc6ab7640d3819b | 86b28bcbed9990c8199bcac28ce5d4e4248f8f92 |
| Verified C | 7b2f078d3e5331209c5a41e62f909a1ef9128666 | 6b7d5de79dc110751f69cdfb94a1708aea49f767 |

The running review covers the integrated commit. On Hail `python3 review/build.py --pdf` produced 101 pages. The freshness check `python3 review/build.py --check` passed at S. Applying `python3 scripts/refresh_proof_sources.py apply . "$S" --write` changed only README.md, rules.json and sources.json under docs/engine/proof, scripts/arithmetic_engine/proof_index.py and scripts/test_proof_index.py. The lock check confirmed all 17 sources.

## Hail gate

Use full-history detached checkouts at C, Elan and Node on PATH and the normal Linux temporary directory. Set S and C to the complete identifiers above. Use an unused output path outside Git. The full run kept its timing report outside Git via VERIFY_TIMING_OUT.

~~~bash
set -euo pipefail
test "$(git rev-parse HEAD)" = "$C"
test -z "$(git status --porcelain)"
python3 scripts/refresh_proof_sources.py check . --snapshot "$S" --only-lock-diff
VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache
python3 -B -m unittest discover -s scripts -p "test_*.py"
OUT="$(mktemp -d)/replay"
bash scripts/owner_replay.sh --expected-rev "$C" --run-negative-fixtures --out-dir "$OUT"
test -z "$(git status --porcelain)"
bash scripts/owner_replay.sh --expected-rev "$C"
test -z "$(git status --porcelain)"
~~~

Python 3.14.4, Git 2.53.0, Node 24.22.1, Chrome 159.0.8154.112, Lean 4.36.0 (611c117), Lake 5.0.0-src and Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842 were used. The full library build reused Lake artifacts. Owner runs copied cached dependency sources and binaries and rebuilt the project closure. The host, tools and dependency binaries are trusted.

| Check | Observed outcome |
| --- | --- |
| Full tier | 569 passed in 1973.516 seconds, including 515 replay checks. No fallback. The standard tier excluded 501 optional phase verifiers. |
| Standalone discovery | 1187 passed in 993.307 seconds, no skips. Expected negative diagnostics include a deliberately rejected glossary path. |
| Owner with mutations | 2172.674 seconds. 81 headlines, four controls, 84 distinct propositions, 85 definition checks and 150 module replays passed. All 67 mutations were rejected in 63 groups. |
| Ordinary owner | 1276.049 seconds. Identical theorem records, controls, definition checks, axiom audit and module set. Mutation tests omitted by design. |
| Units and index | 514 modules in seven acyclic units, 7702 named public theorems and lemmas. All 15 new modules passed individual strict builds, strict source checks and kernel replay. |
| Portal and reader | 1045 results with blurbs, 388 barriers, 692 Markdown files, 75 digest pages, 34 figure variants, 3094 site files. Eight site checks passed. Offline 320 px checks passed with JavaScript enabled and disabled. Two clean exports were byte-identical. |

H-36 and H-37 have the same conclusion. H-24, H-25 and H-29 retain steering premises. X-01 assumes Schanuel. All inspected axiom sets lie inside propext, Classical.choice and Quot.sound. A failed type comparison alone does not refute a mathematical statement. Cross-model reviews are not independent human peer review.

## Additional exact-C checks

~~~bash
python3 scripts/lean_units.py sync
python3 scripts/lean_units.py check
lake build
lake env lean Audit.lean
NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean
for f in NormalityChecker/Phase103*.lean; do
  m=NormalityChecker.$(basename "$f" .lean)
  lake build --wfail "$m"
  lake env lean -DwarningAsError=true "$f"
  lake env leanchecker -v "$m"
done
python3 scripts/phase29_constraint_synthesis.py
python3 scripts/phase38_validate_inventory.py
python3 scripts/check_external_inputs.py --online
python3 scripts/figures/build.py
python3 scripts/figures/build.py --check
python3 scripts/portal.py build
python3 scripts/portal.py check --strict --require-blurbs
python3 scripts/reader_digest.py check --strict --on-disk
python3 scripts/site.py build --strict --out site
python3 scripts/site_acceptance.py site
node scripts/site_reader_browser.cjs site
python3 -B scripts/reader_bundle.py --out ../current-reader-a
python3 -B scripts/reader_bundle.py --out ../current-reader-b
diff -qr ../current-reader-a ../current-reader-b
~~~

The browser check used playwright-core and Chrome. Within notes, run verify.py in phase96/Saturation, phase97/Fluctuations, phase97/Structural and phase101/TraceSeven and check.py in phase102/Lower, phase102/TraceSeven, phase103/Lifts and phase103/Thresholds. Each passed with `python3 -I -B` and `python3 -I -B -O`, identical stdout matching expected.txt and empty stderr. The earlier trace self-test also passed. The new checks found four surviving vectors among 2401, computed a fourth moment of 474/125 and rejected six corrupted controls.

The 1039 prior result records, 387 barriers, 7637 declaration records and all four benchmark rosters are unchanged. The external check lists 26 of 43 inputs without confirmed refereed status. The Kalisch and Borwein–Bradley comparisons remain limited as described in the challenge record. No external status was promoted.

**Repairs.** The inherited unused hv warning at Phase70Cosine line 234 remains outside the new modules. Pilot testing exposed a timeout in an attempted negative control. Testing the missing shift in the separation premise directly now produces a type mismatch. The first full run timed out in embedded discovery after 1800 seconds. A fresh detached full run at the same C passed embedded discovery in 872.559 seconds with the same timeout and assertions.

## SHA-256

| Artifact | Digest |
| --- | --- |
| Consumer | cb7eb7fc9674af6e13dd44915802c58ae559d3c54454c7d6515bd7bb24947852 |
| Manifest | 871c148b18d59a7fec6ec85c2d953e2deee3e0a54dc70f02be6c5e42ab9b057a |
| Full timing report | 1b2e90f4119f92e27518d5afcf532b6cb5105550bcb115e878a9e7069df2f8af |
| Owner with mutations | 0eb3dea1edbe512b27700f204b79e4646670cca170ac37395a4c75ea79a0ed81 |
| Ordinary owner | 2d7e6a8e501c0762cdbb3e99c5a57227552ffafb689eb0786dd45493457b4a01 |
| Reader manifest | 63f9436aa6cefeae9cddff023ea3ceee698c82ead64740a91c641540cf7f9ed2 |

Reports contain timings. Compare the semantic fields on replay. This receipt covers pre-push checks only.
