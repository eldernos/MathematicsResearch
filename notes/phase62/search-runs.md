# Phase 62 Wave I Hail search ledger

**Finite certificate.** Four bounded searches ran on Hail under `~/NormalityRuns/phase62/` from branch `research/phase-62-classical-digit-distribution` and base revision `6663f54f8de77da456fd3286c0196fef18a9fc7b`. The receipts identify the uncommitted worker and kernel sources by SHA-256. [Findings](w1-hail-engine-sol.md)

## Preflight and exit

Hail had zero live search workers at entry on 2026-12-12 at 07:03:24 UTC and at exit at 07:18:54 UTC. Both checks used immutable read-only SQLite connections to all four Phase 61 seals. Each preserved mode `0444`, the published byte count and SHA-256, and returned `ok` from `PRAGMA integrity_check`. The process census excluded the owner’s long-lived read-only catalogue dashboard. The receipt includes both timestamps, both inventories and the independent final comparison of the Phase 62 seals, packets, stages and replay streams. [Preflight and exit receipt](manifests/w1-hail-preflight.json) · [Phase 61 ledger](../phase61/search-runs.md)

| Phase 61 seal | SHA-256 at entry and exit |
|---|---|
| `p61-ln2-cells.sqlite` | `2ffc4d296314ae524885a370864e8593e5a6aa78c52f74396e3aedcc7fa7e89f` |
| `p61-phi-exits.sqlite` | `e61ed15976609667c6552dfb3f98a1bea9a0a4e3ebe5d0058f60326cf29240db` |
| `p61-pi-machin-bbp.sqlite` | `3bc0de1059f7f584f941ec5a6d2afa44c3d784b1297a1ab992155db909be4ec2` |
| `p61-quad-mod-charge.sqlite` | `c68cbdfdbcdd08acd59e34c8d5c79b0499e8c70df1f679e0585d1e4290dc98ae` |

The owner CLI at `ea21382f7f3ed61f2ece213874ba5a7ee8687b8d` read `$HOME/NormalitySearch` via `--local`. All five catalogued databases were available. Queries found no cards for √2, √5, φ or e, one for π, and 34,191 for ln 2. The inspected π and ln 2 cards exported and independently replayed as `exact_identity_verified` in checker compatibility mode. The π card certifies a Gaussian arctangent identity and lists denominator growth and digit laws as missing. The ln 2 card certifies its rational-log identity and finite radix arithmetic, with the complete logarithm’s distribution and off-radix local rates listed as missing. Original card, export and verification SHA-256 values are in the preflight receipt. [Catalogue](manifests/catalogue-catalog.json) · [π card](manifests/BC-08-catalogue-card.json) · [π replay](manifests/BC-08-catalogue-replay.json) · [ln 2 card](manifests/BC-09-catalogue-card.json) · [ln 2 replay](manifests/BC-09-catalogue-replay.json)

## Worker caps and replay

Python 3.14.4 and SQLite 3.46.1 ran on Hail. Each invocation used one logical CPU via `taskset`, niceness 10, a 145-second CPU limit, `timeout` at 150 seconds with five seconds of kill grace, 1 GiB address space and a 128 MiB file size limit. The SQLite cap was 16,384 pages of 4,096 bytes. The worker holds an exclusive file lock, commits each completed stage in one transaction with full synchronization, validates the input metadata and existing stage hashes on restart, and publishes the integrity-checked backup as a mode-`0444` file with exclusive destination creation.

Each search ran once to a one-stage checkpoint and again from that checkpoint to completion. Every final seal preserves the first stage’s hash and timing across that restart. Normal and optimized isolated replays recomputed stage summaries and detail hashes, returned byte-identical stdout and empty stderr, and agreed with the immutable SQLite exports. The AST audit rejected 21 negative fixtures per checked source, including inexact operations and direct use of `eval`, `exec`, `pickle`, `marshal` and `subprocess`. The SHA-256 of each empty stderr stream is `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The first worker draft’s AST check caught path construction written with an overloaded division operator. The worker now uses explicit path joins. An early BA-285 stage hit the memory cap when retaining an exponentially growing off-root carry. The final code proves a signed invariant once the carry crosses the coefficient bound and keeps exact carry values through that crossing. The final seals use fresh slots. Earlier Phase 62 draft checkpoints and seals live in the same phase directory.

## Final seals and digests

### `p62-ternary-shallow`

CPU 6. Checkpoint slot `p62-ternary-shallow-v2`. Stages `genuine`, `controls`, `norms`. The genuine scan ends at ternary cut 32,768 and retains lookahead and the near-doubling deficits through 12.

- SQLite seal `p62-ternary-shallow-v2.sqlite` · `2fa3a4d4d60854a876eaf0b779a7a98c1634c700b054e9f85a92de7553896654` (8,114,176 bytes).
- Result packet SHA-256 `ba06bfa05182eb3b9fea8aae37d516a36f901d19c49613df0a61294a2721b270`. [Packet](manifests/p62-ternary-shallow-results.json)
- Replay stdout SHA-256 `d36314b5c56e1ce682ec3d2415c6bbdc5555a889adddbc44fb7c6b11382a5d2c`.
- Receipt SHA-256 `421cf92c77e206efb8a3791d6b7f65dc3aedd913126875809a2429c4614ad7b3`. [Receipt](manifests/p62-ternary-shallow-receipt.json)

### `p62-ln2-pairs`

CPU 7. Checkpoint slot `p62-ln2-pairs-v2`. Stages `81`, `243`, `729`, `2187`, `6561`. The fresh packet starts at base-4 index 3,281 and ends at 9,841. The early window ends at 4,100.

- SQLite seal `p62-ln2-pairs-v2.sqlite` · `419b16fea513ceda7fb4bfab6e3aa058bfcecb659ff8e599fc2796c5185e6bc7` (8,896,512 bytes).
- Result packet SHA-256 `bcf49ab96ecfbb060f03fedc8cfa136a22fbaa79b77cfa192771b748081a0a77`. [Packet](manifests/p62-ln2-pairs-results.json)
- Replay stdout SHA-256 `9ead796f28ae30def08a9f3e9689f5dcbee0e9a2cf77bd98ff53e3b1f94e64b3`.
- Receipt SHA-256 `f0503df9847094e98df97405f0f55db25db7de4c79c4a998f8cb586e57d8ff6d`. [Receipt](manifests/p62-ln2-pairs-receipt.json)

### `p62-quad-gate`

CPU 8. Checkpoint slot `p62-quad-gate-v3`. Stages `sqrt2`, `phi`, `ba285`. The genuine scan includes every even cut from 16,384 through 131,072. The largest control cut is 1,048,576.

- SQLite seal `p62-quad-gate-v3.sqlite` · `8d3c0880c025acbec745345b023d9c5b70212119d19c8a17123585708d9b5341` (12,308,480 bytes).
- Result packet SHA-256 `ea55e64ce9a73ef1d81b9b3fe031ebe3bbaa0f36017209f76b7923248e726ec7`. [Packet](manifests/p62-quad-gate-results.json)
- Replay stdout SHA-256 `7a0dccc3ccc9a187e7103d5d27e14a90690d8ca665c8e0be6de38a70e6be12f2`.
- Receipt SHA-256 `fdbc97071129ad85931766960d5ad61b60afeeb5ed9317db9c94a747a2e12f05`. [Receipt](manifests/p62-quad-gate-receipt.json)

### `p62-multibase`

CPU 9. Checkpoint slot `p62-multibase-v3`. Stages `extremal`, `sparse`, `ostrowski`, `sturmian`. The shared cut cap is 8,192 with a 48-digit orbit-point guard.

- SQLite seal `p62-multibase-v3.sqlite` · `011f4c4d052dca8e050a2bf2ac5026bfe57ee80aa5684011a3c57b2eaf9e4593` (2,285,568 bytes).
- Result packet SHA-256 `5137a9eecbc01a55636bda5b78a6fe4a683afd93d1e2a1b77e1b548fb21fcd6f`. [Packet](manifests/p62-multibase-results.json)
- Replay stdout SHA-256 `8e8c96c14086d2c93c6a6eba5e2190f7b3d64d8ca4a94c760dfdc08ad2e16b3c`.
- Receipt SHA-256 `5af375871eb3508c35aec357dd07705c5c2a76d0e1d98a9e02580efbe359656d`. [Receipt](manifests/p62-multibase-receipt.json)

## Repeat on Hail

Use `ssh hail`. The Linux shell below uses fresh receipt directories in the Phase 62 tree and checks each exported packet against its immutable SQLite seal.

```bash
cd ~/NormalityRuns/phase62
set -euo pipefail
w=manifests/phase62_hail_worker.py
bounded() {
  taskset -c "$cpu" nice -n 10 timeout -k 5s 150s \
    prlimit --cpu=145:145 --as=1073741824:1073741824 --fsize=134217728:134217728 -- "$@"
}
for spec in p62-ternary-shallow:6:v2 p62-ln2-pairs:7:v2 p62-quad-gate:8:v3 p62-multibase:9:v3; do
  IFS=: read -r job cpu version <<< "$spec"
  packet="manifests/$job-results.json"
  snapshot="snapshots/$job-$version.sqlite"
  d=$(mktemp -d "$PWD/receipts/repeat.XXXXXXXX")
  for mode in plain opt; do
    flags=(-I -B)
    if [ "$mode" = opt ]; then flags+=(-O); fi
    bounded python3 "${flags[@]}" "$w" "$job" replay "$packet" > "$d/$mode.stdout" 2> "$d/$mode.stderr"
    test ! -s "$d/$mode.stderr"
  done
  cmp "$d/plain.stdout" "$d/opt.stdout"
  bounded python3 -I -B "$w" "$job" export "$snapshot" | cmp - "$packet"
  sha256sum "$snapshot" "$packet" "$d/plain.stdout" "$d/opt.stdout" "$d/plain.stderr" "$d/opt.stderr"
done
```

For a fresh split-and-resume check, use the same shell and choose one of the job and CPU pairs above. SQLite digests commit to the measured stage times. A fresh sealed search can produce a different SQLite digest with identical stage and packet digests. The last command emits one detailed stage.

```bash
job=p62-ln2-pairs
cpu=7
jobdir=$(mktemp -d "$PWD/jobs/$job-repeat.XXXXXXXX")
snapshot="snapshots/$(basename "$jobdir").sqlite"
bounded python3 -I -B "$w" "$job" run "$jobdir" --stages 1
bounded python3 -I -B "$w" "$job" run "$jobdir"
bounded python3 -I -B "$w" "$job" seal "$jobdir" --snapshot "$snapshot"
bounded python3 -I -B "$w" "$job" export "$snapshot" | cmp - "manifests/$job-results.json"
bounded python3 -I -B "$w" "$job" detail "$snapshot" --name 6561
```
