# Phase 87 · Outgoing-range disclosure audit

Head `11b972675c62df8627d24d22b28bee07d26ae250`. Range base `3224ea6d25436cbdf68397de40024426ac1456fa`. AI review by Claude Sonnet 5.6 (Anthropic), 22 December 2026. This is not independent human review.

The comparison target is `origin/main` at `3e93272f23a0cbbb05ea41b0cbbae4b2e45eadba`. It is the merge of the Phase 86 branch and is not an ancestor of the head. Its tree equals the tree of `3224ea6d` (`fc6d1eb75f5497293e4655fcbed126f41ecf7fcb`), which is the merge base. `origin/main..head` and `3224ea6d..head` both contain 49 commits.

## Coordinator disposition

The execution request specifies the original dispatch as the ancestor of the authorized research push. Its planning text and the requested mathematical verdict are part of that public history. They disclose no additional manuscript text, forms, private branch content or credentials. Temporary build locations in test records have no account identifiers. The original review below concerns an earlier pin. The final scan is recorded in the receipt.

## Verdict

I found no credential, private-branch object, manuscript source file, archive, PDF, workflow change, release file change or tag in the range. **One disclosure needs an owner decision before the push (F1).** The other items are low or informational. The verdict covers this head only.

## Findings

| ID | Level | Finding | Action |
| --- | --- | --- | --- |
| F1 | Owner decision | [The dispatch](../../docs/phase87-dispatch.md), added in `fb8d7fbe`, states private publication planning at line 28, lines 230–235 and lines 239–243. It gives private folder names, candidate paper folders and version labels, revision and hold plans, the planned delivery kit and the hash of an owner-supplied checker. It contains no manuscript source or credential. It is not on `main`. Publication planning of the same general kind from earlier phases is already on `main`. | Accept it explicitly, or hold the push. The dispatch requires itself as an ancestor, so removing the text needs a history rewrite. |
| F2 | Low | [Results.md](../../notes/phase87/Results.md) and the A reviews record that a sharper wait is ready for a revision of an existing paper. The dispatch asks for this verdict, and it also asks that private editorial material stay off the research branch. I saw verdicts and proofs, no draft paper, form text or announcement. | Confirm that revision verdicts are meant to be public. |
| F3 | Low | Four review notes (`B-check.md`, `C-lean.md`, `C-pair.md`, `G-square.md`) name temporary or home-relative directories on the build server. No account name appears. `Results.md` also records local environment counts. | None required. |
| F4 | Information | Nine commits carry a `Grok Build` co-author trailer with a vendor address. It is the single scanner `REVIEW` hit and is not a personal address. All author and committer addresses are GitHub noreply addresses. | None. |
| F5 | Information | One commit subject (`df63a726`) begins with a byte-order mark. | None. Changing it would rewrite history. |

## CI, runner rules, releases and tags

- No file under `.github/`, `papers/`, `review/` or `assets/` changes. No registry file, registry schema, publisher script or publication ledger changes. No toolchain or dependency pin changes.
- A push of a non-`main` branch starts the quick `units` check in `lean.yml`. No path in the range matches the `manuscripts.yml` filter. `pages.yml` runs on `main` or manual dispatch and `alphaxiv.yml` on manual dispatch only.
- [The verification runner](../../scripts/verification/runner.py) now requires module audits for Phases 73–87 and 79 modules instead of 64. The increase matches the 15 new Phase 87 Lean modules. [Its test](../../scripts/test_verification_tiers.py) changes to match. I saw no relaxed condition. I did not run the test.
- None of the 21 local tags points at a commit in the range.
- **Push one named branch only.** Do not use `--all`, `--mirror` or `--tags`. This clone has private local branches.

## Coverage

| Item | Result |
| --- | --- |
| Commits | 49, linear, no merges. |
| Paths | 100: 80 added and 20 modified. No deletion, and no path added and later removed. |
| Added | 15 Lean modules, 42 files under `notes/phase87/`, 22 under `reviews/phase87/` and the dispatch. |
| Modified | 8 root audit and entry modules, the README, `lakefile.toml`, 4 files under `docs/data/`, 4 other generated or hand-written documents and 2 verification scripts. |
| Contents | 120 blob versions, including 20 superseded ones, plus commit messages and identities. All text. The 64 final note and review files have mode `100644`, and the scanner reported no executable or non-regular mode. |
| Private branches | 52 refs under `refs/heads/local` with 80 private-only commits, compared by object ID only. No shared object. |
| Unrelated work | None seen at path and diff level. |

I ran the fixed-pattern scanner and a second search of all introduced lines for local paths, private folder and publication vocabulary, LaTeX source and secret words. I reviewed its path and publication hits with account names and long hashes masked, and did not check its hash hits one by one. The second search found no LaTeX document source, secret word or Windows user path. Its apparent drive-letter and IP hits were formulas, URLs and a section number.

I read the dispatch opening, section A and section H, `Results.md`, the runner, test and build diffs, and the workflow triggers. I did **not** read all 100 files and did not review the mathematics or Lean proofs. I did not open owner folders, private files or private blob contents, so no private text or private-file hash was compared. Pattern and object-ID checks cannot detect a private passage that was retyped or reworded.

I did not fetch or query the remote. `origin/main` is this clone's tracking ref, and the clone has no tracking ref for a Phase 87 branch.

## Not covered

At the time of this audit the local branch `research/phase-87-arithmetic-rigidity` was one commit past the head, at `06ed1395`, which adds one review file. That commit and all later ones need the replay below. The head has no Phase 87 registry entry, running-review update or verification receipt yet.

## Replay

[outgoing.py](../../notes/phase86/Integration/outgoing.py) is offline and read-only. Use `3224ea6d` as the base: the script requires an ancestor of the head, which `3e93272f` is not.

```sh
python3 -I -B notes/phase86/Integration/outgoing.py \
  --base 3224ea6d25436cbdf68397de40024426ac1456fa --head <final-sha> \
  --private-refs refs/heads/local
```

At this head it exits 0 with 0 `BLOCK` and 1 `REVIEW` finding. Normal and `-O` runs under Python 3.12.2 on Windows gave identical output, SHA-256 `570af17770de201f3cd9f7ad02514fba9f3ce36800e99689f0b79cf83ec343c0`. This was a local audit run, not the Hail verification.
