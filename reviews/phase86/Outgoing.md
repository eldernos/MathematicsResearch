# Phase 86 J2 · Outgoing-range disclosure audit

## Coordinator disposition after the sample

The review below describes its sampled commit. The execution brief expressly requires the unchanged dispatch as an ancestor and directs a push of that one research branch after verification. F1 concerns the brief itself. Its working title is a research target, the cited digest identifies an already public paper, and the delivery folder is a generic name. No new manuscript text, proposed release forms, private branch contents or account data accompany it. F2 remains a consideration before moving any earlier material onto main. Neither a PR nor a merge is implied by the research push.

The first Phase 86 PDF contained the same eleven local destinations as the already posted Phase 85 review. F3 is resolved in the revised print generator. Its temporary print copy directs relative links to the pinned repository files and refuses a PDF containing a local file URI. The ordinary HTML keeps relative links for offline reading. F4 refers to an earlier build checkout with an already public account handle. No author delivery location or credential occurs there. The receipt gives coverage at the later verification pin.

## Original review

Range: `7823139193cb44a1836ba78dd343b43c3e3334b5..043f1d06d681a393a67b6020563a7d1e86d9e00e`. AI review by Claude Sonnet 5.6 (Anthropic). This is not independent human review.

## Verdict

I found no credential, private-branch object, manuscript source file, tag or release change in the range. **One new disclosure needs an owner decision before the push (F1).** The other findings are low or already published. This verdict covers the pinned head only. Later commits need the replay below.

## Findings

| ID | Level | Already on a remote ref | Finding | Action |
| --- | --- | --- | --- | --- |
| F1 | Owner decision | No | [The dispatch](../../docs/phase86-dispatch.md), section I, added in `17e08383`, states the private publication plan. It has an unreleased paper's working title, the approved version number and PDF digest of a sequel, its unresolved-attempt hold and the private delivery folder name. It has no manuscript text or credential. | Accept it explicitly, or hold the push. Earlier release plans with comparable data are already on the research branches. Removing it needs a history rewrite that breaks the dispatch ancestry. |
| F2 | Owner decision before a PR or merge | Yes | Phase 82–85 publication documents under `docs/` and `reviews/` carry draft openings, unsent outreach notes, delivery folder names, private branch names and PDF digests. None of this is on `main`. | A merge would put it on `main`. Decide this as part of the PR decision. |
| F3 | Low | Yes, and on `main` | [The running review PDF](../../review/Review.pdf) has `file:` link targets that include the Windows user profile path. `main` has 7 such links and the pinned head has 11. | Before the final rebuild, make `review/build.py` write repository URLs or drop these links. Then run the audit on the new PDF. |
| F4 | Low | No | [D-selector.md](D-selector.md) names a scratch path under the Linux account on the build server. The account name is the public repository handle, and `main` already has such paths. | None required. |
| F5 | Information | Yes | One Phase 81 note quotes a third-party author's academic address from a public preprint source. | None required. |
| F6 | Information | No | The scanner's credential-like matches in `scripts/test_alphaxiv_publish.py` are synthetic values. They are allowlisted by digest, so a new value is reported again. | None. |

## CI, releases and tags

- No file under `.github/` or `papers/` changes. Release manifests, archives and the candidate list are untouched. None of the 21 local tags points into the range, and each is reachable from a remote-tracking ref.
- A push of a non-`main` branch starts the quick `units` job in `lean.yml`. It also starts `manuscripts.yml`, because `assets/figures/data/proof-dependency-map.json` is in the range. That job has read-only repository permission and publishes nothing.
- `pages.yml` runs on `main` or manual dispatch. `alphaxiv.yml` runs on manual dispatch only.
- The range does change code that CI runs. [The verification runner](../../scripts/verification/runner.py) now requires module audits through Phase 86. The publisher used by the manual workflow is largely rewritten; [the H reviews](H-recheck-1.md) cover it, not this audit.
- Every `.gitattributes` entry in the range sets line endings only.

**Push one named branch only.** Do not use `--all`, `--mirror` or `--tags`. This clone has private local branches and tool checkpoint refs.

## Coverage

| Item | Result |
| --- | --- |
| Commits | 442, linear, noreply author and committer. 360 are on the pushed Phase 85 research branch and 82 are in no remote-tracking ref used here. |
| Paths | 769, with 643 added and 126 modified. No deletion, and no path added and later removed. All are regular non-executable files. |
| Contents | 1605 blob versions, including superseded ones, plus commit messages and identities. |
| PDFs | 14 versions under `review/`, all in already published commits. I scanned their extracted text, metadata and link targets once with `pypdf`. Besides F3, the only hit was a private branch name. |
| Areas | The paths are Lean sources and build files, the root README, `docs/`, Phase 78–86 `notes/` and `reviews/`, `review/`, `scripts/`, two Phase 38 generated files and one figure data file. I saw no unrelated work at this level. |
| Private branches | 52 local refs with 80 private-only commits. No outgoing blob equals a private-only blob. |

I read the Phase 82 manuscript brief, the Phase 83–85 release documents, the dispatch and the release engineering note. I did **not** read all 769 files. The rest was checked by pattern scans. I queried no remote, so "already on a remote ref" relies on this clone's tracking refs.

I also ran a one-off content comparison with the private-only objects, in memory and without printing private text. This goes beyond comparing object IDs.

- Nine SHA-256 digests of private PDFs and text files appear in outgoing documents. Eight are in published commits. The new one is in F1.
- Some runs of 12 words occur both in private drafts and in outgoing files but in no earlier public tree. Most are Lean `#print` output in `notes/phase86/Deterministic/Audit.md`. The samples I read elsewhere were proof sentences and review boilerplate. I did not establish which text was written first.
- One private draft heading equals the title of a registered result. The unreleased working title of F1 occurs only in the dispatch.

## Replay

[outgoing.py](../../notes/phase86/Integration/outgoing.py) is offline and read-only, with the standard library only. Run it on the final head, in this clone so that it can compare private refs.

```sh
python3 -I -B notes/phase86/Integration/outgoing.py \
  --base 7823139193cb44a1836ba78dd343b43c3e3334b5 --head <final-sha> \
  --published 5dc8861ffd65d96256ae3cc0ebbdc63cdee04a5f \
  --private-refs refs/heads/local
```

Require exit 0, then read each new `REVIEW` line. `--all` also lists those from published commits. A final `review/Review.pdf` will be flagged because the script cannot read page text. It detects `file:` links only where the PDF bytes or deflated streams expose them. It compares no private text.

On Hail, I replayed it at `52970b89b26b831f52532a8df661d7a663923fe9` in a full-history clone inside a mode-700 `mktemp` directory, with Python 3.14.4 and Git 2.53.0. The directory was then removed.

| Check | Normal and `-O` |
| --- | --- |
| Pinned range | Exit 0, 0 BLOCK, 78 REVIEW, identical output, SHA-256 `68e70bf7dfd504286f3431f89b7a662c89917dd09cc7a5e5bc596534af83580a` |
| Planted token, personal address and `papers/` file, added then removed | Exit 1, all three reported, identical output, token value not printed |

In one mode only, the script's own commit passed with 0 findings, a planted shared private object was reported and a shallow clone was refused with exit 2. The Hail clone had no private refs, so the pinned-range replay there did not compare them. The Windows run did, and both of its modes matched.
