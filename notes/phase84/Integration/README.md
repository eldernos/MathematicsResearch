# Phase 84 Package H — integration baseline

This package is limited to `notes/phase84/Integration/`. It does not modify the coordinator-owned `notes/phase84/Results.md` or `reviews/phase84/MergeReadiness.md`.

## Deliverables

- `baseline_audit.py` — standard-library-only, deterministic comparison of dispatch commit `0038506b2c787044850f7ccb90923564ae89d94f` with `origin/main` at `7823139193cb44a1836ba78dd343b43c3e3334b5`.
- `expected_output.txt` — complete successful audit output, LF terminated.
- `proposed_results_baseline.md` — dated starting draft for the coordinator's Results ledger.
- `proposed_merge_readiness_skeleton.md` — merge-readiness checklist with baseline evidence and explicit pending gates.
- `.gitattributes` — enforces LF for committed package files.

The audit reads Git objects rather than working-tree copies, so its output remains identical after this package is committed. It checks registry and phase-membership identity, exact per-phase and per-family additions, generated result-index coverage, barriers, Lean modules, declarations, benchmark rosters and metadata dates, evidence labels separately from `registry_ids`, chronology receipts, the Phase 46 snapshot, review-ledger omissions, the Phase 83 lock pin, and read-only mergeability. It uses no `assert`, network access, floating point or third-party package.

## Replay

From the repository root:

```sh
python -I -B notes/phase84/Integration/baseline_audit.py > actual.txt
python -I -B -O notes/phase84/Integration/baseline_audit.py > actual-optimized.txt
cmp actual.txt notes/phase84/Integration/expected_output.txt
cmp actual-optimized.txt notes/phase84/Integration/expected_output.txt
```

For a private Hail replay, transfer a Git bundle containing `HEAD` and `origin/main`, clone it into a new `mktemp -d /tmp/p84_H.XXXXXX` directory, check out the dispatch commit, and run the script with `--repo <clone>` in both modes. Compare both outputs byte-for-byte with the transferred `expected_output.txt`; remove the temporary directory with `trap`. Do not use WSL, `~/wave3b-timing`, or `~/phase83-hail`.

## Verification receipt

Verified on 21 December 2026 against dispatch commit `0038506b2c787044850f7ccb90923564ae89d94f` and tree `f7b291441b341fbaf90616f9e069ced1497ca727`.

| Replay | Toolchain | Normal mode | Optimized mode | Byte comparison |
| --- | --- | --- | --- | --- |
| Windows local | Python 3.13.13 | exit 0; 6,434 bytes; stderr 0 | exit 0; 6,434 bytes; stderr 0 | both equal `expected_output.txt` |
| Hail private Git-bundle clone | Linux 7.0.0-43-generic x86_64; Python 3.14.4; Git 2.53.0 | exit 0; 6,434 bytes; stderr 0 | exit 0; 6,434 bytes; stderr 0 | both equal `expected_output.txt`; clone clean |

The expected/plain/optimized SHA-256 is `de1ef69c49f99047862a6b78f0f1b6bd61be7456f52cc9d2dda9fa61fe6a0dc2` (117 LF-terminated lines, zero CR bytes). The private bundle had SHA-256 `380eafaf32172d3242579a68b7d5c1fc1cf2c14c3edfd6e2f8e7ad9a1c25cbbe`. The final LF-only script (SHA-256 `48358889afb1d1935e97d63fab2befcb48627c57a48e3b98d1807d89678c9028`, zero CR bytes) was replayed in `/tmp/p84_H.ko4YuB`, created by `mktemp -d /tmp/p84_H.XXXXXX` and removed by an `EXIT` trap; neither `~/wave3b-timing` nor `~/phase83-hail` was touched. WSL was not used.

The read-only merge check exited 0 and produced the dispatch tree itself. The merge base is `7823139193cb44a1836ba78dd343b43c3e3334b5`; the exact range contains 245 commits, the reverse range is empty, and neither `HEAD` nor `origin/main` changed during the check.
