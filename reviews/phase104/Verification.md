# Phase 104 verification · 1 January 2027 (Chicago)

## Reproduce the coefficient-13 result

Use Linux, Bash, Git, Python 3.11 or newer and the pinned Lean toolchain through Elan. Start from an unused directory. The cold path needs network access for dependency sources and caches.

~~~bash
export PATH="$HOME/.elan/bin:$PATH"
C=b7c7b1ce399219d719e634f504678775657f953e
git clone --no-checkout https://github.com/eldernos/MathematicsResearch.git owner-replay-104
cd owner-replay-104
git checkout --detach "$C"
bash scripts/owner_replay.sh --expected-rev "$C" --run-negative-fixtures
~~~

The shorter invocation omits the final switch. See the [owner guide](../../notes/phase104/OwnerReplay/README.md), [statement map](../../notes/phase104/OwnerReplay/Expected.md), [manifest](../../notes/phase104/OwnerReplay/manifest.json) and [proof chain](../../notes/phase104/Brackets/README.md).

**Scope.** H-103 bounds actual single and separated pair counts at the original strict half-tolerance threshold. H-105 and H-114 discharge the ceiling and floor inputs respectively. H-115 to H-117 prove the four limits under the eventual coefficient-13 hypothesis for a real-line probability and the stated list conditions. H-116 uses a single exceptional null set for the prescribed countable family. The original conditional declarations retain their premises. Passing to a circle representation is a written identification. The [moving theorem](../../notes/phase104/Moving/README.md), [threshold order](../../notes/phase104/Cancellation/README.md) and [branch-value test](../../notes/phase104/BranchValues/README.md) are paper proofs. No external tensor theorem is used.

## Source identity

| Role | Commit | Tree |
| --- | --- | --- |
| Prior receipt | 57c1729f027ba480c211fdfee2679c20bb890e4c | 1cc891c28c6813b1dc1cb3c8d3a0ab819382f198 |
| Dispatch | 781601f5f93a647522d9068485058967250bae19 | e3d184d6527823719264329707a2cabf0403b2fc |
| Integrated | d3ec9473d93c1a4a69a3d93d25bdf59de9f25008 | ef8ed32600af376f3f2d71e11eb0cb65e8d95817 |
| Reviewed S | 3635329ef70db8033e6031307e8e43b200fc0c6c | a97e66ef46739d8bcd15f3c714116cad22dfdcf6 |
| Verified C | b7c7b1ce399219d719e634f504678775657f953e | 14bb4e316a9de9a87c7a85953578596bbf197e80 |

The review ledger ends at integration. On Hail `python3 review/build.py --pdf` produced 102 pages and `python3 review/build.py --check` passed at S. Applying `python3 scripts/refresh_proof_sources.py apply . "$S" --write` changed only docs/engine/proof/{README.md,rules.json,sources.json}, scripts/arithmetic_engine/proof_index.py and scripts/test_proof_index.py. The lock check verified all 17 sources.

## Exact gate

Use the full S and C above in a clean detached full-history checkout. Elan and Node must be on PATH. Use the default Linux temporary root for the test suite. Output locations are fresh and outside the checkout. The run used VERIFY_TIMING_OUT for the full timing report.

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

Hail used Python 3.14.4, Git 2.53.0, Node 24.22.1, Chrome 159.0.8154.112, Lean 4.36.0 (611c117), Lake 5.0.0-src and Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. The library build reused Lake artifacts. Each owner run copied cached dependencies into fresh scratch, rebuilt the project closure and replayed each imported project module individually. The host, tools and dependency binaries are trusted.

| Check | Result |
| --- | --- |
| Full tier | 601 passed in 1992.548 seconds, including 547 replay checks. Embedded discovery passed in 807.483 seconds. No fallback. The standard tier excluded 501 optional phase verifiers. |
| Standalone discovery | 1187 tests passed in 873.568 seconds. No skips. |
| Owner with negatives | 1704.890 seconds. 117 headlines and four controls, 120 distinct propositions, 130 definition or equation checks, 182 module replays. All 101 mutations rejected in 97 groups. |
| Ordinary owner | 1333.757 seconds. The same theorem records, definitions, assumptions, axioms and module set. Negative fixtures omitted by design. |
| Library | 546 modules in seven acyclic units. 7789 indexed theorems and lemmas. The Phase 73–104 audit includes 12189 declarations with generated names across 197 modules. |
| Documentation | 1052 results with blurbs, 390 barriers, 693 Markdown files, 75 digest pages, 34 figure variants and 3137 site files. All eight acceptance checks passed. Offline 320 px checks passed with and without JavaScript. Two fresh exports were byte-identical. |

H-36 and H-37 have the same conclusion. H-24, H-25 and H-29 retain steering premises and X-01 retains Schanuel. H-54 to H-56 retain their transfer premises. H-104, H-108, H-112 and H-113 are also conditional. All inspected axiom sets are subsets of propext, Classical.choice and Quot.sound. A changed type can be rejected even when the alternative statement is true. Automated checks and cross-model review are not human peer review.

## Additional exact-C checks

The second checkout was also detached at C. The browser test used playwright-core and Chrome.

~~~bash
python3 scripts/lean_units.py sync
python3 scripts/lean_units.py check
lake build
lake env lean Audit.lean
NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean
for f in NormalityChecker/Phase104*.lean; do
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

All 32 new modules passed strict compilation and explicit kernel replay. For each replay the log records the requested module name. The inherited unused hv warning in Phase70Cosine at line 234 is outside those modules.

Run verify.py in notes/phase96/Saturation, phase97/Fluctuations, phase97/Structural and phase101/TraceSeven, and check.py in phase102/Lower, phase102/TraceSeven, phase103/Lifts, phase103/Thresholds, phase104/BranchValues and phase104/Checks. Each passed both `python3 -I -B` and `python3 -I -B -O`, matching expected.txt byte for byte with empty stderr. The Phase 101 trace self-test passed. The [new controls](../../notes/phase104/Checks/README.md) include signed lower products, wrong horizons and offsets, the grid union, artificial independence and incompatible persistence denominators. The 16807-vector residue sieve uses two arithmetic methods and rejects an order-15 cutoff.

**Reconciliation.** All 1045 earlier result records, 388 barriers, 7702 prior declaration records and the four benchmark rosters are unchanged. The inventory covers 815 nodes and 634 edges. Of 43 external inputs, 26 remain without confirmed refereed status in the register. See [challenge outcomes](Challenge.md) and [source comparison](../../notes/phase104/Sources/README.md). No benchmark or external status was promoted.

**Repairs before the lock.** Initial component checks lacked root imports. The integrated audit caught the omission. Adding all 32 imports and rebuilding restored complete coverage. The earlier inventory omitted the new results and barriers. The strict portal checks exposed summary formatting, a duplicate typed relation, an unavailable future receipt link and a stale dependency figure. These were corrected and regenerated. The first site source check referred to a phase card before its commit. Rebuilding at the integration commit restored the link. One experimental mutation timed out and was replaced by a direct minimum-length mismatch before the gate. The final tests require the expected diagnostics.

## SHA-256

| Artifact | Digest |
| --- | --- |
| Consumer | 85815d0fd7ade339a16995922389d88d222604adeb88ec54a915e74c153fa6c7 |
| Manifest | f9a6cafab8c925dea3087c639f7e6d93fadc06a67df470a5a025218c652ae85e |
| Full timing report | a9c085e1b22fc47dc1a25f8a42bcd114cc3f97210a9f9bb59ac30c8ea87009c2 |
| Owner with mutations | 47ec89d2ab8b816870b5cb646d4f458a8464ae88c62c774c217c9cba690178e4 |
| Ordinary owner | e2051b36e7f0f9136ee7620300a5e9b39c2bca2a71f37f8a7cac51789d63d82c |
| Reader manifest | 61c131e26f54d39a98836fd99f5c1110a68ec8697b6e2bec956471e8a92cdbe9 |

Reports contain timings. Compare semantic fields across reruns. This receipt covers only pre-push evidence.
