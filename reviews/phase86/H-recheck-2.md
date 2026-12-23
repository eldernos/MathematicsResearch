# Phase 86 H · Focused second recheck

**PASS for the offline repair. B1 is closed.** No blocker found in the reviewed changes. Keep the live path closed. The earlier incident remains unresolved and only the owner can reconcile it. This is a fresh automated review by GPT-6.3 Astra. Cross-model review is not independent human peer review.

## Pins and findings

- Reviewed integration `8eaf21c96a04b6735198f910df176c3fbec32ec6`, tree `a72ca6d86ffd0ae294fbadfb0193ba02e6937e48`. Publisher repair `5105bab7b3d128ecdc5345282765d678259f8ae2` follows [recheck 1](H-recheck-1.md) at `868340db6eac35c2cecec39acbb636693fd1a19d`. The publisher, tests, replay drivers, workflow and replay instructions are unchanged from the repair to integration. The historical dry-run comparator is `dcde1c9b03b48c7392775475128fd01a527c7ad1`.
- **B1.** The new regression injects a disk-full write error at `reply_parse` and a JSON-RPC error containing the fixture key. Both the refusal and marker identify `invalid_response`, the marker retains `storage_failure=true`, and a second attempt stops before upload. The code converts only the pending outcome to unknown. Malformed envelopes, UTF-8 decoding failures and tool errors take the same ordinary refusal path by inspection. The combined test exercises the JSON-RPC case. A mandatory checkpoint failure now raises `_StorageRefusal` independently of the earlier storage flag.
- **[Prior findings](H-review.md).** The three advisory writes after reply arrival still permit classification, preserving the published URL in both receipts on a transient fault while returning failure. Broken display preserves both accepted states, including unpublished `in_review`. The 28 sync positions were each tested with a disk error and an interrupt. Failed request intents stop the next send. Exit during publication leaves a blocking intent. Exclusive creation, collision protection and the single copy attempt remain intact.
- **Injection and privacy.** Upload instructions are parsed as data, with allowed fields and destinations checked before transfer. The repair adds no server text to diagnostics. The replay checks reflected credentials, malformed inputs, fixed refusal messages and sentinel exclusion at transport boundaries.
- **Timeout, static review only.** The planner gives the exclusive `python:unittest` process 1,800 seconds for both full discovery and selected modules. This leaves 560 seconds above the supplied Hail observation of 1,240 seconds. Individual Python checks retain 900 seconds and Lean checks 3,600. Both runner paths consume `check.timeout`. Timeout still fails the check with partial output and Linux process-group termination remains in place. The updated test covers all three budgets. I did not rerun that test, the aggregate suite or any build.

## Hail evidence

I inspected `git show 5105bab7 -- scripts` and `git show 8eaf21c9 -- scripts/verification/planner.py scripts/test_verification_tiers.py docs/verification.md`. The following comparison exited 0.

```sh
git diff --exit-code 5105bab7 8eaf21c9 -- scripts/alphaxiv_publish.py scripts/test_alphaxiv_publish.py notes/phase86/ReleaseEngineering notes/phase85/ReleaseEng/replay.py .github/workflows/alphaxiv.yml
```

I streamed only the [documented inputs](../../notes/phase86/ReleaseEngineering/README.md) from pinned Git blobs in a tar archive over SSH to Hail. The workflow input contained only the ten choice lines. The private directory had mode 700 and was removed on exit. The single replay used Python 3.14.4 and Git 2.53.0 with inherited seccomp denial of socket creation, connect and io_uring setup. The wrapper verifies socket denial before starting the fixtures. All transports and state were synthetic. No real credentials, account, pending state or live publisher call were used.

```sh
set -eu
umask 077
work=$(mktemp -d)
trap 'cd / && rm -r -- "$work"' EXIT
mkdir -p "$work/home" "$work/tmp" "$work/.github/workflows"
tar -xf - -C "$work"
cd "$work"
stat -c %a .
python3 -V
git --version
sha256sum scripts/*.py notes/phase*/Release*/[or]*.py base.py
env -i PATH=/usr/bin:/bin HOME="$work/home" TMPDIR="$work/tmp" LC_ALL=C.UTF-8 python3 -I -B notes/phase86/ReleaseEngineering/offline.py "$work/base.py"
```

Exit 0. Normal mode passed 90 tests in 59.621 s and optimized mode passed 90 in 53.170 s. Both stdout and stderr matched the historical dry runs for all ten choices in each mode. The SHA-256 values matched the README.

| Input | SHA-256 |
| --- | --- |
| Publisher | `76462a7c9bdaaee5600b8d2ac22494fde83ac1fab3b5698d9affc47e24f03b83` |
| Tests | `15bb42af93046f81233d4d0f195d8879ab86f3bec7be705d4a3b3a9bfd6bf23b` |

The replay cannot establish live compatibility or crash durability under power loss. Persistent disk faults may leave only an earlier checkpoint. The interlock covers one Git common directory. The nonblocking observations N1–N3 from recheck 1 remain outside this repair.
