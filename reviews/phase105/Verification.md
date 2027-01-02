# Phase 105 verification · 2 January 2027 (Chicago)

## Reproduce the checked statements

Use an unused directory on Linux with Git, Bash, Python 3.11 or newer and the pinned toolchain via Elan. Allow network access and storage for dependencies if uncached.

~~~bash
export PATH="$HOME/.elan/bin:$PATH"
C=fc8b6f66691ea121e1eca8b5e8b4ded166fe6601
git clone --no-checkout https://github.com/eldernos/MathematicsResearch.git owner-replay-105
cd owner-replay-105
git checkout --detach "$C"
bash scripts/owner_replay.sh --expected-rev "$C" --run-negative-fixtures
~~~

The [guide](../../notes/phase105/OwnerReplay/README.md), [expected types](../../notes/phase105/OwnerReplay/Expected.md), [consumer](../../notes/phase105/OwnerReplay/OwnerReplay.lean) and [manifest](../../notes/phase105/OwnerReplay/manifest.json) describe coverage. The ordinary invocation omits the last switch.

**Scope.** H-118–125 cover the internal run charge, the buffered upper count, broader simultaneous five-bit observations of ln 2, common-horizon Gram bound and diagonal. H-126–128 concern nonnegative upper products, marks and an integral comparison with explicit hypotheses. H-129 verifies the first distinct edge in characteristic seven. The full [component comparison](../../notes/phase105/Comparison.md), [moving law](../../notes/phase105/Threshold/Sufficiency.md), [opposition](../../notes/phase105/Threshold/Opposition.md) and [characteristic-zero argument](../../notes/phase105/Slopes/README.md) are paper proofs. The finite examples do not prove digit frequencies. Neither a fixed-base benchmark status nor a publication status changed. Cross-model review is not independent human peer review.

## Pins

| Object | Commit | Tree |
| --- | --- | --- |
| Previous receipt | a05d6ebd748c4933f18c857b7dce71a245a624a8 | f52fbdf1e93f3dbcc511fa93c09b60e00eda817a |
| Dispatch | cd2ff16f0a5f2858501ef171dcec40262772b858 | d4116ab7ab7f73506889d6d59c6bf4a389100a59 |
| Mathematical integration | 2c7be3759fb1f23fa3982e5f3fa8d425cbb80e99 | 7538edceff9dfa047a190d1b7c20b0d837d965af |
| Review ledger endpoint | 7055d34a5cf716bb9d13ad3bb390af91c6d8c5f1 | cb9e8d2b47f1426beca798bcb0b0db2a51376663 |
| Reviewed S | e94c4d1dcff9e2d09c12f35315877de04516e812 | 644f59fd13437ab09bd0d4950e45316efc071a1d |
| Verified C | fc8b6f66691ea121e1eca8b5e8b4ded166fe6601 | 65a86b0c3de682133ac614cd81c5403e71bd2dc5 |

The two instruction commits remain between the previous receipt and dispatch. The 2088-row review ledger ends at integration. On Hail, `python3 review/build.py --pdf` produced 103 pages and `python3 review/build.py --check` passed at S. Applying `python3 scripts/refresh_proof_sources.py apply . "$S" --write` changed only docs/engine/proof/{README.md,rules.json,sources.json}, scripts/arithmetic_engine/proof_index.py and scripts/test_proof_index.py. The lock check verified all 17 sources. The ledger deliberately predates the lock. An additional review check at C reported the subsequent lock commit outside the ledger, as expected. No edit was made to the lock.

## Exact gate on Hail

Set S and C to the full hashes above, with Elan and Node on PATH. Use a detached full-history checkout with existing historical tags. Set VERIFY_TIMING_OUT to a fresh file outside the tree if recording times. The run used the default Linux temporary filesystem for the suite.

~~~bash
set -euo pipefail
test "$(git rev-parse HEAD)" = "$C"
test "$(git rev-parse --is-shallow-repository)" = false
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

Hail used Python 3.14.4, Git 2.53.0, Node 24.22.1, Chrome 159.0.8154.112, Lean 4.36.0 (611c117), Lake 5.0.0-src and Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. The full tier reused Lake build products with verification caching disabled. Both owner commands copied cached dependency sources and products, verified dependency pins, rebuilt the project closure afresh and ran one kernel replay per module. Host, tools and dependency binaries are trusted.

| Check | Result |
| --- | --- |
| Full tier | 606 passed in 1990.345 seconds, 552 replay checks, no fallback. Embedded discovery took 914.393 seconds. The standard full tier excluded 501 optional phase verifiers. |
| Separate discovery | 1187 tests passed in 878.854 seconds with no skips. Printed path and glossary rejections belong to deliberate negative tests. |
| Owner with negative fixtures | 1806.272 seconds, 129 headlines and four controls, 132 distinct propositions, 139 definition or equation checks, 193 module replays. All 118 mutations rejected in 114 groups. |
| Ordinary owner | 1402.905 seconds, identical statements, definitions, hypotheses, axioms and module set. Adverse tests omitted by design. |
| Library | 551 modules in seven acyclic units, 7807 indexed declarations. The Phase 73–105 audit covers 12237 declarations including generated names in 202 modules. |
| Portal | 1064 results, 393 barriers, 696 Markdown files, 77 digest pages, 34 figure variants, 3166 site files. All eight acceptance checks and 320 px offline navigation in both JavaScript modes passed. Two independent reader exports agreed byte for byte. |

The earlier 182 modules and all earlier selected statements and definitions remain. H-36 and H-37 have the same proposition. H-24, H-25 and H-29 retain steering premises. X-01 retains Schanuel. H-54–56, H-104, H-108, H-112 and H-113 retain their transfer assumptions. All audited axiom sets lie within propext, Classical.choice and Quot.sound. The earlier 1052 result records, 390 barriers and 7789 declaration records matched their initial fingerprints. Only the evidence links on BC-08 and BC-09 changed across the four benchmark rosters.

## Additional detached checks at C

~~~bash
python3 scripts/lean_units.py sync
python3 scripts/lean_units.py check
lake build
lake env lean Audit.lean
NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean
for f in NormalityChecker/Phase105*.lean; do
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
python3 -B scripts/reader_bundle.py --out ../reader-a
python3 -B scripts/reader_bundle.py --out ../reader-b
diff -qr ../reader-a ../reader-b
~~~

All five new modules passed strict compilation and explicit kernel replay by name. The inherited unused hv warning is in Phase70Cosine line 234. Chrome and playwright-core were supplied for the reader check. The graph has 818 nodes and 634 edges. Of 43 external records, 26 remain without confirmed refereed status in the register. See the [source qualifications](Challenge.md) and [comparison](../../notes/phase105/Sources/README.md).

Run verify.py in notes/phase96/Saturation, phase97/Fluctuations, phase97/Structural and phase101/TraceSeven. Run check.py in phase102/Lower, phase102/TraceSeven, phase103/Lifts, phase103/Thresholds, phase104/BranchValues, phase104/Checks, phase105/Slopes and phase105/Checks, plus initialized.py in phase105/Arithmetic. All 13 passed with `python3 -I -B` and `python3 -I -B -O`, empty stderr and byte equality with expected.txt or initialized.txt. The Phase 101 self-test rejected 12 changes and the [new slope checks](../../notes/phase105/Slopes/README.md#replay-and-limits) rejected eight variations in both modes.

**Pilot repairs.** The first isolated Lean setup lacked a toolchain selection and project import path. Explicit toolchain and complete dependency paths fixed it. The consumer needed explicit universes. Three early mutations timed out and were replaced with direct mismatches without counting the timeouts. A reversed-digit control was restricted to the nine coefficients it tests. The portal caught long summaries and a number missing from the corresponding scope. A transferred fixture used CRLF. Using LF and verifying the exact Git tree resolved this. Initial site checks lacked earlier manuscript tags. Reading the existing tags into the isolated clone restored the links.

## SHA-256

| Artifact | Digest |
| --- | --- |
| Consumer | cb2717f45bcfbba9d47d447a04946d915ba80bd99bf1e3ac65255102ba0f8d2b |
| Manifest | d1e844e33aa388984618223208648372189ddaa6862d26c44705666e2101e6bd |
| Timing | f85b3e117ca2c9d4b2b794f6c01f3cdaa11d6fcd6572f3d9a87ee205fc541c1b |
| Full log | 1707cfd4bbeface40c429253eeea93b126aeda0feb56abeeaed27491b569aea2 |
| Separate discovery | dfb5e6b319c01c3c422bc6b61221454e7ebad2e53c874d9238fcc6b3be73d01c |
| Owner with mutations | 80e6cb29bd05878787dde0b5912310f4352f72838bbbf97ae066ae7df5f56016 |
| Ordinary owner | 967d73ada33bff1f1ba4b098832a345f315ac438ee68a250e5437a9d7439cf75 |
| Offline reader manifest | f5caef5045abab1ec095c2ec959ef617e27ed8c7dd4abc7a38bab7257490c13c |

Reports include timings. Compare semantic fields on reproduction. This receipt records pre-push evidence only.
