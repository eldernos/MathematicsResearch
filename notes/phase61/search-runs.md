# Phase 61 Wave I Hail search ledger

**Finite certificate.** The four runs used branch `research/phase-61-classical-digit-distribution` and base revision `ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43`. Source and packet hashes identify the uncommitted search code. Each final checkpoint and seal resides under `~/NormalityRuns/phase61` on Hail. [Findings](w1-hail-engine-sol.md)

## Preflight and verification

At entry at 00:03:51 UTC and exit at 00:16:25 UTC on 2026-12-12, Hail had zero matching search workers. All five Phase 60 SQLite snapshots kept their original SHA-256, size and mode `0444` and passed `integrity_check` via immutable read-only connections. The three published final Phase 60 digests matched at both checks. [Preflight and exit receipt](manifests/w1-hail-preflight.json)

The owner CLI at revision `ea21382f7f3ed61f2ece213874ba5a7ee8687b8d` read the production catalogue via `--local`. The cited BC-08 card (`084ec23db04329026199fae562ca08c6de83f4e70a88bac51aa0afeecc90f6a5`) and BC-09 card (`0006725d52cd363921ae9b1493bab0995ec11c1a07750cd7f20d356b64c41537`) both carry recorded `source_revision` `9a22456fdad3d39dd9ec19500dc11494a24fa9d7` and empty `incomplete_evaluation_reasons`, and both returned `verified` and `exact_identity_verified` on replay. BC-08 certifies a Gaussian arctangent identity (`missing_hypotheses`: `"denominator growth and digit-law theorems"`). BC-09 certifies the rational-log identity and specified finite radix-2 arithmetic at shift 16 (`missing_hypotheses`: `"a distributional theorem for the complete logarithm"` and `"local rates at off-radix node primes"`). The replays used compatibility mode with the recorded checker hash `a83fc68f288ec3c44918269649a9623f5503f95102d765c0973a44b14071ef2d` and live checker hash `a2d906edcd09bfd3dea56e305feb5490620bd5578410b34596bafe717e6f8b4d`. [BC-08 card](manifests/BC-08-catalogue-card.json) · [BC-08 replay](manifests/BC-08-catalogue-replay.json) · [BC-09 card](manifests/BC-09-catalogue-card.json) · [BC-09 replay](manifests/BC-09-catalogue-replay.json)

Hail used Python 3.14.4 and SQLite 3.46.1. Every bounded worker invocation used one logical CPU, niceness 10, a 145-second CPU cap, a 150-second wall timeout with five seconds of kill grace, 1 GiB address space, a 128 MiB file limit and a 16,384-page SQLite cap at 4,096 bytes per page. Each committed stage uses a single synchronized transaction under an exclusive writer lock. Restart verifies the input and source metadata and each committed stage hash. Sealing publishes an integrity-checked backup in mode `0444` and requires an unused destination.

The embedded AST audit checked every new search script and rejected all ten negative fixtures for each source. The four packet replays recomputed their stages and verified both the compact summaries and exact detail hashes. Normal and optimized replay stdout were byte-identical with empty stderr in all four runs and the cross-check. The SHA-256 of empty stderr is `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. The cross-check SHA-256 is `8d9a126d187777a9d4be00ff6a76939840efd4f02b3d5495fdd25c14ec53c385`. Cross-model review is not independent human peer review. [Cross-check](manifests/w1-hail-crosscheck.json)

## Runs and digests

### `p61-ln2-cells`

CPU 6. Slot `p61-ln2-cells-v2`. Split at 1/5 stages, then resumed through the last even shift in \(B_{2187}\). The five stages took 131,754,418,552 ns in total. The snapshot contains the exact numerators, per-origin rows and all carry and signed-increment corrections.

- SQLite SHA-256 `2ffc4d296314ae524885a370864e8593e5a6aa78c52f74396e3aedcc7fa7e89f` · 15,396,864 bytes
- Packet SHA-256 `7460fc00b88b9219a8780a93bdfb557455a330059dad3a6f145f216bba74f4d1` · [Result](manifests/p61-ln2-cells-results.json)
- Replay stdout SHA-256 `e77b34ec5c30119201b4be49f45bc598a0abf45e0adde976bc67adbd30961959` · [Receipt](manifests/p61-ln2-cells-receipt.json)

The first draft stopped before committing stage 27 when an inherited-control rounding check caught an incorrect scale factor. The final slot uses the corrected scale, with the literal and CRT heads also checked by exact rational arithmetic. The signed absolute displacement test uses the sealed Taylor anchors and independently certified control offsets.

### `p61-phi-exits`

CPU 7. Slot `p61-phi-exits-v2`. Split at 1/3 stages, then resumed through both convergent families at index 400. The exact orbit and the two seed scans took 29,371,590,455 ns.

- SQLite SHA-256 `e61ed15976609667c6552dfb3f98a1bea9a0a4e3ebe5d0058f60326cf29240db` · 13,684,736 bytes
- Packet SHA-256 `dfda45b8b118b338a8fe6fb047cfa92ad71472467556fd2d4648d3c12215e1d5` · [Result](manifests/p61-phi-exits-results.json)
- Replay stdout SHA-256 `fcb590ac601788d2c0b24ced597a097b0c260967e9599e677a74e9920bb9e040` · [Receipt](manifests/p61-phi-exits-receipt.json)

The final convergent stage explicitly handles a seed whose first disagreement occurs at cut zero. It has an empty pre-expiration margin list.

### `p61-pi-machin-bbp`

CPU 8. Single stage to row 255, with guard row 256 for successor checks. Compute time was 153,783,118 ns. The guard is excluded from the increment sums and veto counts.

- SQLite SHA-256 `3bc0de1059f7f584f941ec5a6d2afa44c3d784b1297a1ab992155db909be4ec2` · 888,832 bytes
- Packet SHA-256 `b6c9738b67a150dbb753f9f40b55a38c8c2c0e77f8ca626515a3e2535823016f` · [Result](manifests/p61-pi-machin-bbp-results.json)
- Replay stdout SHA-256 `eefc0334fde906739dabb17596357cf58e9e094b15c5c330b95137cdf01f6564` · [Receipt](manifests/p61-pi-machin-bbp-receipt.json)

### `p61-quad-mod-charge`

CPU 9. Split at 2/4 stages, then resumed through the two BA-279 control fixtures and the Euler scan. The four stages took 2,571,966,986 ns. The quadratic scan extends through cut 32,768 and guards the first support successor. The Euler digit cap is 131,072 ternary digits and bounds actual greedy-chain coverage to annuli 1–4. Integer label endpoints and sizes were computed for annuli 1–60.

- SQLite SHA-256 `c68cbdfdbcdd08acd59e34c8d5c79b0499e8c70df1f679e0585d1e4290dc98ae` · 3,977,216 bytes
- Packet SHA-256 `372f3d90f2e9efa278eead59eee5d7df20f99b06774c2520d7d042d90870afdf` · [Result](manifests/p61-quad-mod-charge-results.json)
- Replay stdout SHA-256 `3ba473ba7a6efcc3e40b636ae31b27a9708d7d5b563f3fa2e79b4f96c1d8adb2` · [Receipt](manifests/p61-quad-mod-charge-receipt.json)

## Replay commands

Run on Hail via `ssh hail`. The code is staged under `~/NormalityRuns/phase61/manifests`. The four existing snapshots are immutable. The commands below replay the compact packets and optionally stream individual snapshot detail stages.

```bash
cd ~/NormalityRuns/phase61
set -euo pipefail
w=manifests/phase61_hail_worker.py

for entry in p61-ln2-cells:6 p61-phi-exits:7 p61-pi-machin-bbp:8 p61-quad-mod-charge:9; do
  job=${entry%:*}
  cpu=${entry#*:}
  packet="manifests/$job-results.json"
  file="snapshots/$job.sqlite"
  bounded() { taskset -c "$cpu" nice -n 10 timeout --kill-after=5s 150s "$@"; }
  for mode in plain opt; do
    flags=(-I -B)
    if [ "$mode" = opt ]; then flags+=(-O); fi
    bounded python3 "${flags[@]}" "$w" "$job" replay "$packet" \
      > "receipts/$job.repeat.$mode.json" 2> "receipts/$job.repeat.$mode.stderr"
    test ! -s "receipts/$job.repeat.$mode.stderr"
  done
  cmp "receipts/$job.repeat.plain.json" "receipts/$job.repeat.opt.json"
  bounded python3 -I -B "$w" "$job" export "$file" | cmp - "$packet"
done

# Example exact row retrieval, including E_i and J_i in hexadecimal
python3 -I -B "$w" p61-ln2-cells detail snapshots/p61-ln2-cells.sqlite --name 729

# Cross-check the old binary arrays and the signed Taylor anchor
old="$HOME/NormalityRuns/phase60/manifests/p60-quad-opp-carry-results.json"
for mode in plain opt; do
  flags=(-I -B)
  if [ "$mode" = opt ]; then flags+=(-O); fi
  timeout --kill-after=5s 150s python3 "${flags[@]}" manifests/phase61_hail_checks.py "$PWD" "$old" \
    > "receipts/crosscheck.repeat.$mode.json" 2> "receipts/crosscheck.repeat.$mode.stderr"
  test ! -s "receipts/crosscheck.repeat.$mode.stderr"
  cmp "receipts/crosscheck.repeat.$mode.json" manifests/w1-hail-crosscheck.json
done
```

To rerun the search, choose a fresh slot. The job and CPU are as above. The optional first command simulates the split for the logarithm, ternary and quadratic jobs using `split=1,1,2`, respectively. The SQLite file hash also commits the measured stage times, so a fresh run can yield a different SQLite hash while reproducing the same stage and packet hashes.

```bash
job=p61-ln2-cells
cpu=6
split=1
slot="$job-repeat"
bounded() { taskset -c "$cpu" nice -n 10 timeout --kill-after=5s 150s "$@"; }

bounded python3 -I -B "$w" "$job" run "jobs/$slot" --stages "$split"
bounded python3 -I -B "$w" "$job" run "jobs/$slot"
bounded python3 -I -B "$w" "$job" seal "jobs/$slot" --snapshot "snapshots/$slot.sqlite"
bounded python3 -I -B "$w" "$job" export "snapshots/$slot.sqlite" | cmp - "manifests/$job-results.json"
```

From a Linux checkout the packet replay accepts the same flags and job names with worker path `scripts/phase61_hail_worker.py` and packet path `notes/phase61/manifests/$job-results.json`. It uses neither SQLite nor the production catalogue.
