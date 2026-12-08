# Phase 56 Wave I · Hail run ledger

The pinned checkout is `~/NormalityRuns/phase56/src-12f22054`, detached at `12f22054afed354b832fb07b5944111a8ea523c9` with parent `6feb54b15bc84bd15a0b4faca36d0ae255abe6eb`. It was fetched directly from `origin` and verified clean before and after sealed replays. The private runs used `~/NormalityRuns/phase56/{manifests,jobs,receipts,snapshots}`. The only production catalogue action was `python3 -B scripts/arithmetic_research_engine.py catalog --local` from the pinned checkout. It reported five available databases with 14,931, 43,264, 800, 24 and 2,046 candidates, all with zero incomplete and unreadable rows. The catalogue stdout SHA-256 is `fe0b9dea0c8521d072fef449365b55ce06ebc6f5f8c947a50b2fb68959146287`. [Catalogue output](manifests/w1-hail-catalog.json)

At `2026-12-08T02:15:28Z`, Hail ran Linux `7.0.0-43-generic` on an AMD Ryzen 7 7730U with 8 cores and 16 logical CPUs, affinity 0–15, 57 GiB RAM, 28 GiB available RAM, and 1.2 TiB available on the 1.8 TiB workspace volume. Python was 3.14.4 and SQLite was 3.46.1. No Phase 55 Python search jobs were present. All nine Phase 55 SQLite snapshots matched their inventory hashes and passed `PRAGMA integrity_check` through immutable read-only connections. The inventory receipt records every snapshot's hash, size and cursor. [Hail inventory](manifests/w1-hail-inventory.json)

## Commands and budgets

Upload the three worker files from `scripts/` and the two plan files from `notes/phase56/manifests/` into Hail's `phase56/manifests/`. Run the following on Hail. The Phase 54 SQLite checkpoint is the single writer, with synchronous transactions, a JSON heartbeat, and a 32 MiB SQLite budget per job. Each worker or replay is limited to 1 GiB virtual address space at niceness 10 and one logical CPU. Euler uses the signed magnitude cap 351, starts with primes under 1200, adds explicit primes below 8000 and reuses an inherited anchor with largest prime 59,308,553. Log uses 511 Lambert starts with 48 tail terms on the 17 carry samples, 256 Taylor starts with 32 tail terms, and five Legendre orders.

```bash
cd ~/NormalityRuns/phase56
src="$PWD/src-12f22054"
w=manifests/phase56_hail_worker.py

# Euler restart. The recorded run paused at cursor 4, then resumed for batch 5.
nice -n 10 taskset -c 6 prlimit --as=1073741824 -- \
  python3 -I -B "$w" --checkout "$src" euler run \
  jobs/w1-euler-v2 manifests/w1-hail-euler-plan.json --batches 1

# Log restart. The recorded run paused at cursor 1, then resumed for 3 batches.
nice -n 10 taskset -c 7 prlimit --as=1073741824 -- \
  python3 -I -B "$w" --checkout "$src" log run \
  jobs/w1-log manifests/w1-hail-log-plan.json --batches 3
```

Use the same profile and worker inputs after a stop. `status JOB` reads the committed cursor. To make a new immutable backup, use `snapshot JOB SNAPSHOT` with a fresh target and `export SNAPSHOT > PACKET`. Each sealed snapshot below passed SQLite integrity and was made read-only before export. For the replay commands below set `profile=euler` and `cpu=6`, or `profile=log` and `cpu=7`.

```bash
p="manifests/w1-hail-$profile-plan.json"
packet="manifests/w1-hail-$profile-results.json"
nice -n 10 taskset -c "$cpu" prlimit --as=1073741824 -- \
  python3 -I -B "$w" --checkout "$src" "$profile" replay "$p" "$packet"
nice -n 10 taskset -c "$((cpu + 2))" prlimit --as=1073741824 -- \
  python3 -I -B -O "$w" --checkout "$src" "$profile" replay "$p" "$packet"
```

The lock test held the exact `JOB/writer.lock` with Linux `flock` while invoking the same worker's `run` command. Both rejected the second writer with exit 1 and the expected lock exception. No SQLite file was created by either competing process. The held-lock diagnostic stderr is recorded separately from the clean worker and replay stderr. Replay checked the input source hashes, checkpoint cursor and each regenerated stage and summary. The wrapper and both profiles reject float or complex syntax and replay JSON rejects noninteger numeric tokens. Each pair of isolated replay processes exited 0 with empty stderr and byte-identical stdout.

## Log and known-answer control

The lock supervisor was PID `1600326`. PID `1600331` ran from 02:24:45 to 02:24:48 UTC and paused at 1/4. PID `1600339` resumed at 1/4 and completed 4/4 at 02:25:00 UTC. The paired-log control first reproduced all six decisions and stdout SHA-256 `9caa676b8d72eef7dbcae3a2ff6a4e8edaa7873216cfa03d51d30b2fbb42de01`. The Lambert control passed all 511 cases. The Taylor carry resolved 256 of 256 starts after restoring the tail, with seven corrections to the head digit. [Worker plan](manifests/w1-hail-log-plan.json) · [Exact log packet](manifests/w1-hail-log-results.json)

- Snapshot `snapshots/w1-hail-log.sqlite` is 724,992 bytes with SHA-256 `0e6b5b7e62e128c96bb9390ed5e1478abd47710b7da5431bfe50c1d960343f16`.
- Export SHA-256 is `d3c69d7840996ef4ba10dd1482fdca602a8de2848617a5d7b9bcc7cf7fc07bf4`.
- Replays PID `1600918` on CPU 7 and PID `1600919` on CPU 9 each produced 470 bytes. Both stdout SHA-256s are `40ea755ad95ab5fdc26704eaa436e43c6487fe006ceee4f362a0c805d0662ca0`. [Replay](manifests/w1-hail-log.replay.jsonl) · [Seal and process receipt](manifests/w1-hail-log-audit.json) · [Computation audit](manifests/w1-hail-log-computation.json)

## Euler signed roster

The first arithmetic decision preserved the seed at (*k*, *N*, *n*) = (2, 7, 6). The anchor-3 join then excluded every late −321 exponent lift, and the inverse-column check reproduced emptiness. The signed extension exhausted all 352 signed odd products through magnitude 351, including all parity rows allowed by the lattice. The initial engineering run used PIDs `1599609` and `1599654`, reached 5/5 and was superseded so the final worker also recomputes the inherited +287 exponent bridge in the same replay. [Worker plan](manifests/w1-hail-euler-plan.json) · [Euler proof and controls](w1-hail-engine-sol.md#eulers-late-321-row)

The first lock supervisor was PID `1599604`. For the final run, supervisor PID `1600900` launched the successful lock test under PID `1600905`. Worker PID `1600914` ran from 02:26:22 to 02:26:24 UTC and paused at 4/5. PID `1600922` resumed at 4/5 and committed the inherited-cover replay at 02:29:05 UTC. [Exact Euler packet](manifests/w1-hail-euler-results.json)

- Snapshot `snapshots/w1-hail-euler.sqlite` is 36,864 bytes with SHA-256 `6c1172b4be15eba4ef4938011f024bae010c7625bdde3b5b7db06c2ec3c68430`.
- Export SHA-256 is `10f8b7297da0a078134c929d0d736966dc60cb7526c7ccea1fbbb6d7c97fefd1`.
- Replays PID `1601956` on CPU 6 and PID `1601957` on CPU 8 each produced 1,160 bytes. Both stdout SHA-256s are `49b47a98c1f55825eddfba282b2f4e0e77f946383e435d3088efc7244362eece`. [Replay](manifests/w1-hail-euler.replay.jsonl) · [Seal and process receipt](manifests/w1-hail-euler-audit.json) · [Computation audit](manifests/w1-hail-euler-computation.json)

Both v2 computation manifests validated against an artifact tree built from the pinned Hail inputs and sealed outputs. The log seal supervisor was PID `1600901`. The final check found zero active Phase 56 Wave I Hail Python jobs. Both checkpoints are complete.
