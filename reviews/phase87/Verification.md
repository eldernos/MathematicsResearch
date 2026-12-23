# Phase 87 · Verification on Hail

**Full verification passed.** At C the uncached suite passed 483 checks, including 429 Lean replays, with no failures. The report groups 501 skips under the optional `python:verifier:*` selector. The prescribed full command does not include `--include-verifiers`. The new finite checks and the inventory were replayed separately in both modes. Standalone discovery passed all 1,184 tests with zero skips. This receipt follows the lock and is the only new path after C. Its chronology link belongs in the next source refresh.

| Pin | Commit | Tree |
| --- | --- | --- |
| Dispatch | `fb8d7fbefbe091c517bdfbc01f02783171a3085d` | `3aa2a08fc1ebbdc80e0b34c1a493110d9ae51f19` |
| S · current running review | `99d1b5e9a8622b2a170c8408bcc9598d609e4157` | `75047fb027fde8d8480522f47b21fe54cf12e5d5` |
| C · verified source lock | `664479299fc43f077e145ee4cc07ef28ac8132a0` | `6f4463e41db1bb8834179dc63e4cc4903f036912` |

The Linux checkouts were clean, detached and full-history, with 21 original tags. Independent site and standalone jobs used separate checkouts at C. Lean 4.36.0, the pinned Lake dependencies, Python 3.14.4, Node 24.22.1, Git 2.53.0 and pdfTeX 1.40.29 were available. No timeout or check was relaxed.

## Reproduction

| Command | Observed result |
| --- | --- |
| `python3 scripts/lean_units.py sync` and `check`, `lake build`, `lake env lean Audit.lean`, `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` | Integrated from `cdc786be`. 9,520 jobs, 428 modules in seven units, 5,991 indexed theorems and lemmas. 596 audited declarations including generated names in the 15 new modules. All 15 passed a separate fatal-warning compile and kernel replay. No subsequent Lean source edits. |
| `python3 scripts/check_external_inputs.py --online` | Exit 0. 41 sources, 24 not published after refereeing. No promotion. [Publication alerts and access limitations](ExternalInputs.md) and [transfer clauses](../../notes/phase87/Transfer/Sources.md). |
| `python3 scripts/figures/build.py`, `python3 scripts/portal.py build` and `python3 scripts/portal.py check --strict --require-blurbs` | Clean regeneration. 903 results, 669 Markdown files. Eight inherited warnings. Seven concern missing inputs at GF-483, 529, 543, 549 and 557–559. GF-526 has an audit locator warning. |
| `python3 scripts/reader_digest.py check --strict --on-disk` and `python3 scripts/reader_schema.py fingerprint --check notes/phase87/Integration/baseline-blurbs.tsv` | All 903 summaries present in 69 pages, maximum 195,182 bytes and maximum 280 characters per blurb. No change to the 876 earlier record fingerprints. [Reader review](Reader-check.md). |
| `python3 scripts/site.py build --strict --out site` and `python3 scripts/site_acceptance.py site` | 2,559 files. All eight checks passed. The integration browser replay also passed at 320 pixels with and without JavaScript. |
| `python3 scripts/phase29_constraint_synthesis.py` and `python3 scripts/phase38_validate_inventory.py` | 20,593 exact assertions, zero floats or failures. Coverage 903/903, 768 nodes, 634 edges. No roster changes. OB-10 records the stronger paper count separately from the formal baseline. |
| `python3 review/build.py --pdf` and `python3 review/build.py --check` | Fresh at S. All 903 search entries contained the exact escaped summary and short proof route. The 78-page PDF contains no local file URI. |
| `python3 scripts/refresh_proof_sources.py apply . "$S" --write` then `python3 scripts/refresh_proof_sources.py check . --snapshot "$S" --only-lock-diff` | 17 sources, 1,474 notes. Only the proof README, rules, sources and engine pin changed between the final S and C. |
| `VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache` | Exit 0, 2425 seconds, 483 passes. |
| `python3 -B -m unittest discover -s scripts -p "test_*.py"` | Exit 0. 1,184 tests in 1253.252 seconds, no skips. Negative tests print expected rejection messages. |

Full log SHA-256 `b79d0538236c5a9f2b48b3eee80d3598233b50215d94a564e79200361584d9d1`. Standalone log `1aeaddca02d3a34264270aaa7f8ff202a820c4b9cff821fec4bb196009b775ff`. Site and replay log `89d641f308af0795f430aaad4262944d93e0d9f6b1d69348b4ea701627089362`.

## Exact checks

From a clean temporary directory use `python3 -I -B` with the absolute script path and repeat with `-O`. The directory names below are relative to `notes/phase87`. Each command exited 0 with empty stderr. Each stdout matched the LF fixture in Git, or was empty as specified. The [inventory and reviewer map](../../notes/phase87/Integration/README.md) also agreed across modes.

| Script | Fixture | SHA-256 in each mode |
| --- | --- | --- |
| `Visits/checker.py` | `expected.txt` | `eb51a59bbe8c22247da8469faab6df9027318828e0ed5d970d43508b7e374547` |
| `Visits/frequency.py` | `frequency_expected.txt` | `46a5d396675331af59bfc134ab61621c3a2f7c17d1b0e52aa2cd135214b4df92` |
| `Natural/checker.py` | `expected.txt` | `b62d17ef230d72c815ada5215038f20df7bd21411d295913aab483ad09b759f3` |
| `Natural/reverse.py` | Silent | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `Natural/arcs.py` | `arcs_expected.txt` | `b5b452ed18c3ed9c0c14a48aca12f8776bb02dace8f0c1ce0fa8bb021c361d69` |
| `Reciprocal/construct.py` | `expected.txt` | `dcb965f7cbe0131ebc693d4bae1a1c86848566b90c768c01f80e9617384085a4` |
| `Reconstruction/checker.py` | `expected.txt` | `e41ece5818648f18d5909830b27228c8fe380d24406ba18a7eca194e31b7b061` |
| `Separation/checker.py` | `expected.txt` | `803276c42d912c39751ebf9160c6f8898737c4a6e963fe55c512bfe2b408ceb3` |

These certificates establish only the stated finite facts. In particular the preperiod cutoff 4,566,660 − h for decimal periods h through 4,096 is finite. The natural-order sum remains unclassified. Cross-model review is not independent human peer review.

## Failures and repairs

The short-denominator proof needed the two-sided terminal comparison, and the reciprocal arc required a genuine omitted-tail guard. The quotient guard needs a nonnegative gap exponent. See the [substantive recheck](Repair-check.md) and [final arc statement](../../notes/phase87/Natural/Arcs.md). The transfer note now explicitly derives the cube-root endpoint using exponent slack.

An initial setup wrapper named an obsolete build-directory path in a manifest comparison. The corrected wrapper checked the intended manifest before verification. The first lock `c5f89d0d` at snapshot `a0356136` failed three occurrence-benchmark tests. Commit `16c4e22d` restores the elementary irrationality explanation and the earlier geometric waiting bound and checks both the newer paper count and prior kernel baseline. It also corrects the license description of the hosted reciprocal paper and relocates a roadmap row. The 34 occurrence tests passed before the full rerun. The final checks use the new snapshot and source lock.

## Range and publication boundaries

The live main at verification was `3e93272f23a0cbbb05ea41b0cbbae4b2e45eadba`. The common ancestor `3224ea6d25436cbdf68397de40024426ac1456fa` has the same tree as main. The two outgoing commit lists coincide. Main is ahead by the merge commit for Phase 86. The independently probed merge tree at C is byte-identical to C, and was checked again on Hail before site generation. This tests the integration content without changing main. The range at C has 62 commits, 167 paths, 20,692 insertions and 258 deletions. The receipt adds one commit and one path. The diff passes the whitespace check.

The [source audit](Outgoing.md) predates the final generated files. At C the two isolated scans agreed across all 62 commits and 223 file versions with zero blocking findings. The eleven review matches are one vendor credit, seven historical test fixtures, one PDF requiring separate inspection, an inherited name in the review and the proof-map data path that also triggers the read-only manuscript build. Both scan modes gave SHA-256 `9ffe467cb704295bc9c3a1ef2f02e8f8a1aea6d340e1af2aab204f966af49b0e` without private refs. The local check also compares private-only objects. The two shared finite-check files were committed first as research and subsequently reused in a private packet. No private manuscript, proposed submission field, release archive, workflow or tag change is included. See the [public record checks](Publication.md) and [merge assessment](MergeReadiness.md).
