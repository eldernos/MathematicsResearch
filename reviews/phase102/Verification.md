# Phase 102 verification · 31 December 2026 (Chicago)

## Reproduce the selected formal statements

On Linux with Bash, Git, Python 3.11 or later and the pinned Lean toolchain available through Elan, use a fresh directory. The first run may need network access for dependencies.

~~~bash
export PATH="$HOME/.elan/bin:$PATH"
C=0ece1e227de5822ee619d1220a7cc0321c441ed0
git clone --no-checkout https://github.com/eldernos/MathematicsResearch.git owner-replay-102
cd owner-replay-102
git checkout --detach "$C"
bash scripts/owner_replay.sh --expected-rev "$C" --run-negative-fixtures
~~~

The [owner guide](../../notes/phase102/OwnerReplay/README.md) and [manifest](../../notes/phase102/OwnerReplay/manifest.json) give the formulas and assumptions. H-54 through H-56 prove conditional transfers from summability. H-57 bounds exceptional ordered pairs. H-58 and H-59 work over the field of seven elements. H-60 through H-63 are finite resolution and Fourier-layer inequalities. In particular H-63 uses coefficient 13 with a prefactor, onset, frequency separation, support, norm and budget assumptions. The [lower](../../notes/phase102/Lower/README.md) and [upper](../../notes/phase102/Upper/README.md) laws at 13 remain paper proofs. See also the [negative-part obstruction](../../notes/phase102/Sharpness/README.md) and [trace and lift boundary](../../notes/phase102/TraceSeven/README.md).

## Source identity

| Role | Commit | Tree |
| --- | --- | --- |
| Prior receipt | 7b5e166a4a273f17762374eff225c7d25d6c33d5 | c8a3eff9a0ac1e1288ce090c43982069eeb27b59 |
| Cleanup policy | 067138efc2ac7dda29459d8b37c21e0e70d76984 | f472d2feee90b5c2c9cffdcfc654af8ac066bebf |
| Dispatch | d764914737c9706a45350bbdac6c75a1c65a2fca | 9c57e86529291c980f486a21c44eab643ce1255c |
| Integrated | 43214bb81891c9ff143247c8f42717f78576485d | 8f450aa79750b76453b3b51db21f7a1eaf7e087c |
| Reviewed S | 3b78ee7909fc67e48b60cd2a23fb1879cdb3a61a | d0ec8165160db350f685e09a9e1b23dec8712f02 |
| Verified C | 0ece1e227de5822ee619d1220a7cc0321c441ed0 | 6ddbd0f9333edb9e6f9d05228d8dcef6c54dc8db |

The review covers the integration commit. The PDF was generated on Hail with `python3 review/build.py --pdf`. The review passed `python3 review/build.py --check` at S. The proof-source refresh against S changed only README.md, rules.json and sources.json under docs/engine/proof and scripts/arithmetic_engine/proof_index.py. This receipt is added separately.

## Final gate

Detached full-history Hail checkouts at the same C, with 21 existing tag names and separate output locations, started and ended clean. The environment used Python 3.14.4, Git 2.53.0, Node 24.22.1, Chrome 159.0.8154.112, Lean 4.36.0 (611c117), Lake 5.0.0-src and Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. The integrated library build reused Lake artifacts. Both owner runs copied pinned dependency sources and binaries into fresh scratch, rebuilt the project closure and replayed each imported project module independently. The host, tools and dependency binaries are trusted.

Use the full S and C above, an unused output directory OUT outside the checkout, Elan and Node on PATH, and playwright-core and Chrome available for the browser check. Preserve the normal Linux temporary-directory default for the test suite. Run the heavy stages separately.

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
for m in Transfer Partners Trace Budget Sharp; do
  name=Phase102$m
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

| Gate | Observation |
| --- | --- |
| Full uncached verifier | 554 passed, no failures in 1,951.307 seconds with six workers. This includes 500 kernel replays. The default full tier excluded 501 optional historical verifiers. No required check was skipped. |
| Standalone tests | 1,187 passed in 1,991.932 seconds. No skips. The rejected glossary markers are intentional negative tests. |
| Formal library | 499 modules in seven units and 7,637 indexed declarations. The Phase 73–102 audit covered 11,340 declarations including generated names in 150 modules. All five additions passed strict compilation and individual kernel replay. The inherited unused variable warning in Phase70Cosine.lean line 234 remains. |
| Full owner command | 3,023.177 seconds. 63 headlines and four explicit controls, 66 distinct propositions, 46 definition comparisons, 135 individual module replays, 43 rejected mutations in 39 groups. |
| Ordinary owner command | 1,239.926 seconds. Identical theorem records, assumptions, definitions, axioms and module set. Negative controls omitted by design. |
| Portal and site | 1,039 records and 387 barriers, 691 Markdown files, 75 digest pages, 34 figure variants and 3,068 site files. All site checks passed. Two clean exports were byte-identical. Offline checks at 320 pixels passed with JavaScript enabled and disabled. |

H-36 and H-37 have the same conclusion. H-24, H-25 and H-29 retain steering premises. X-01 assumes Schanuel's conjecture. All axiom sets were subsets of propext, Classical.choice and Quot.sound. A rejected comparison need not be a counterexample. Neither cross-model review nor kernel checking is independent human peer review.

**Finite certificates.** Within notes, the scripts verify.py in phase96/Saturation, phase97/Fluctuations, phase97/Structural and phase101/TraceSeven, and check.py in phase102/Lower and phase102/TraceSeven, passed both `python3 -I -B` and `python3 -I -B -O`. Each pair produced identical stdout matching expected.txt, with empty stderr. The prior trace self-test rejected 12 corruptions. The new checks rejected six Fourier and four trace mutations.

**Reconciliation.** All 1,032 earlier result records, 385 earlier barriers, 7,620 earlier declarations and the four benchmark rosters were preserved. No benchmark status changed. The external check still identifies 26 of 43 registered inputs without confirmed refereed status. The [challenge record](Challenge.md) describes the Kalisch and Borwein–Bradley limitations. No review status was promoted.

**Repairs and exclusions.** Initial summaries failed formatting checks. The first lock exceeded the 64,000-byte README contract. A shorter survey preserved the proof links and passed at 63,258 bytes. The review and lock were refreshed. Two inherited scratch tests require directories directly under the system temporary root. Removing the custom setting restored both. At the new lock the embedded suite timed out during concurrent builds. With the same timeout and no competing project builds the suite passed in 867.746 seconds inside the fresh full run. No test assertion was relaxed.

## SHA-256 digests

| Artifact | Digest |
| --- | --- |
| Consumer | 1b046036e85bf40d4590228b93aa11836c896ca1c7c4fb6762d4e829efe377a0 |
| Manifest | 5fdad40210e8f746f6cb9b2902bb8093362cdacaa7f5898cf73274ab192ce81d |
| Full verifier log | 2c02663f3fddea5c6e1084931cfa38a0bb14ae0005d8106e3b76c88eb15c9ae4 |
| Standalone test log | 5883ae8c817da79a42241915c269b9f494fc9f7ef819312877a5dadc089e3d52 |
| Fixture report | 8f3cf12b8e12bd4c72581433287df5f4c104970cda00065ab865acaf7d6dbf8f |
| Default report | cf1a684806022b0d6687cdd72731e0643575036f5d236f432910b60a0fd5f4a2 |
| Offline manifest | ec1f1bc7281e58189a8408b93c1ab204a118c2fd217e98ea22e5fcd7ab2bbc14 |

The reports contain timings. Compare semantic fields on a new run. This receipt describes pre-push checks only.
