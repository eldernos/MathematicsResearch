# Phase 85 G2 · Offline publisher repair

**Builder evidence only. Live release remains closed pending independent review and the other release gates.** Cross-model review is not independent human peer review.

The [publisher](../../../scripts/alphaxiv_publish.py) and [regressions](../../../scripts/test_alphaxiv_publish.py) start from dispatch `dcde1c9b03b48c7392775475128fd01a527c7ad1` (tree `81dae210ece594f944c87769b5c52e0122e94411`). The [first review](../../../reviews/phase84/G4-eng-review.md) identified five issues. The [recheck](../../../reviews/phase84/G4-eng-recheck-1.md) left four open or partial and accepted the ledger and lock for local use. This note covers [G2](../../../docs/phase85-release.md#g2--repair-and-challenge-the-publisher) only.

## Checks and scope

1. **File identity.** For each Linux input, the reader opens every directory from the preceding descriptor with `O_DIRECTORY | O_NOFOLLOW`. The leaf stat and nonblocking no-follow open use the same parent handle. Regular type and device/inode must agree before reading. The swap test renames the parent and inserts an outside symlink immediately before opening the leaf. The read still returns the original bytes and a fresh traversal refuses the link. A corresponding receipt rename test leaves the outside directory untouched. Live operations require Linux. Other platforms retain only the dry-run path under a stable, trusted namespace. The simulated reparse test supplies no native Windows evidence.
2. **Pinned release.** For the unique selected directory the approved manifest must match the canonical ID and version. Only absent or Boolean false `archived` is active. Tests include quoted false, zero, one, containers, true and false in real tagged commits. Regular and linked Git worktrees exercise the default root and control ref. Moving the tag after resolution leaves the receipt bound to the original commit. Earlier moving-control and changed-disk tests still check that disclosure and records come from one commit and that the upload uses verified PDF bytes.
3. **Credential handling.** The supported input is 8–512 visible ASCII characters without spaces. Short or malformed keys fail before transport. The check covers whole-key substrings, hex, standard and URL-safe Base64 with or without padding, mixed percent escapes and ASCII hex/Unicode escapes, both before and after shell tokenization. Excess encoding depth fails closed. This is a finite reflection policy. It assumes a trusted service and cannot detect arbitrary transformations or deliberate splitting across independent fields. Transport and instruction errors use fixed diagnostics. HTTP errors are closed explicitly to keep their reason phrases out of cleanup warnings. Live stdout omits the request preview. Receipts retain local identity, allowlisted classifications, a digest and constrained URL and identifier fields. A matching URL shape proves no public availability.
4. **Outcome and storage.** A private pending record is synced before the first external request, including upload instructions. The common Git directory holds a nonblocking lock. Each new receipt uses an exclusive temporary file, mode 0600, file sync and directory sync. First installation uses a no-clobber hard link and updates use atomic replacement. Supply a fresh `--result` outside Git state with no symlink ancestors. A destination created after preflight remains untouched. The reply bound is 4 MiB and JSON depth is at most 64. The parser rejects duplicate keys, nonfinite values, invalid Unicode scalars, competing replies and ambiguous tool content. Interrupts and failures through decoding, hashing, classification and writing trigger separate best-effort unknown receipts. If storage fails, the previously installed marker still blocks retries. Even a classified response leaves the marker in place.
5. **Reconciliation.** The interlock covers a canonical ID and version across linked worktrees sharing one Git directory. It cannot coordinate separate clones or account activity elsewhere. Use a trusted checkout, Git configuration, repository metadata and private output location on a filesystem supporting these operations. Other writers must not replace the repository or state directories, alter mounts or remove the marker. After any attempted transmission, reconcile the account, pending receipt and ledger before a further attempt. No automatic retry is provided.

## Replay on Hail

Use an isolated checkout of the reviewed commit with dispatch history. The [replay driver](replay.py) makes ten synthetic paper fixtures in a temporary directory using only the workflow names and regression expectations. It copies the scripts there, runs the suite and compares stdout and stderr byte-for-byte against the dispatch publisher for each dry run. All transport is mocked. No private files, real credentials, live API or GitHub Actions are involved.

```sh
set -eu
work=$(mktemp -d)
mkdir "$work/home" "$work/tmp"
git show dcde1c9b03b48c7392775475128fd01a527c7ad1:scripts/alphaxiv_publish.py > "$work/base.py"
env -i PATH=/usr/bin:/bin HOME="$work/home" TMPDIR="$work/tmp" LC_ALL=C.UTF-8 \
  python3 -I -B notes/phase85/ReleaseEng/replay.py "$work/base.py"
```

Hail Linux, Python 3.14.4 and Git 2.53.0, dedicated temporary directory with isolated home and temporary paths. The dispatch blob was `47e9e03854fb8502e939f7c3eb25c0d977480dbd`. The staged script blob IDs matched Hail. Ordinary and optimized runs each passed 77 tests (64 retained and 13 new) and both streams matched for all ten synthetic workflow choices. The final run emitted no warnings. These are finite tests. They establish neither compatibility with a live response nor approval of an artifact.

| File | SHA-256 on Hail |
| --- | --- |
| Publisher | `410bc98653a902fb938afb05565bfefb28539f7a98812c12a08f5cce61a701e4` |
| Tests | `1f738080eed724b09c17b364fddcb27abe974ee8ac417236ae47f3bdd4c6a4d3` |

During development the reparse mock needed the new descriptor keyword, an unquoted escape reached the mocked transport after tokenization, and an unclosed synthetic HTTP error produced a cleanup warning. The final tests cover each correction.

**Next check.** A fresh reviewer from a different provider should replay the exact committed revision and challenge all five previous findings, including swapped ancestors, alternate encodings, competing responses, interrupted storage and retry blocking. Recheck any material change. The coordinator owns review assignment, author decisions and the separate release gates.
