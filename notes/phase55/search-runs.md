# Phase 55 Hail search ledger

All job times are UTC on 2026-12-07. Paths in the ledger are relative to
`/home/eldernos/NormalityRuns/phase55` on Hail. Both searches use the
Phase 54 single-writer lock, transactional stage commits, and SQLite backup API.
The committed cursor counts stages whose results are fully stored. A restart
with identical code and plan begins at the next uncommitted stage.

## Host and inputs

- At 18:51:42 Hail ran Linux 7.0.0-43-generic on x86-64, with 16 logical CPUs,
  load 5.45, 5.56, 5.45, 57 GiB RAM, 28 GiB available, and 1.2 TiB available under
  the home filesystem. `receipts/host-inventory.txt` records uptime, memory and
  swap, filesystem, active process inventory, dashboard PID 549693 and
  `Audit.lean` PID 3928787.
- `src-9407400e` is a detached `git clone --shared --no-checkout` from
  `~/phase38-full-gate`. The seed checkout was at
  `963f0f3592bd89d76ec3077549c71da071d96572` with tree
  `b88848bc56dd059f4a014a296d26f09ed021c05f`. The incremental
  `manifests/32ce9883-9407400e.bundle` verified against prerequisite
  `32ce9883496669e1594c01d1efb2aee69c071e50`. Its SHA-256 is
  `35fd7a5ebc737f245c0f9d02ddef148aabb3561596f482c3ff0e191dfc59471f`. After
  fetching the bundled ref and checking out `FETCH_HEAD`, Git reported the exact
  receipt commit `9407400e45ae9e3b33778b608d69cd4a0f5775ef` and a clean checkout.
  The search sources live in the phase-local `manifests/code*` directories.
- From that checkout, `python3 -B scripts/arithmetic_research_engine.py catalog --local`
  returned five available databases under the owner data root. The read-only
  output is `receipts/catalog-local.json` (SHA-256
  `fe0b9dea0c8521d072fef449365b55ce06ebc6f5f8c947a50b2fb68959146287`).
  The host inventory SHA-256 is
  `8538fe544b05fa8c752f5419cb4f001a10703e340e853256fc616bc15cd9da64`.
- Discovery used CPython 3.14.4 and the Phase 54 venv's SciPy 1.18.1 and
  NumPy 2.5.5. Replay used Hail's system CPython 3.14.4. The recorded
  Phase 54 checker and checkpoint hashes are in each packet's `run` field.

## Start and resume

Run from an SSH session on Hail. These are the initial launch commands,
including the pinned plan and source version. To resume, run the matching
command from a stopped job with the same job directory. Append to the logs
on a restart to preserve the earlier record.

```bash
r=$HOME/NormalityRuns/phase55
src=$r/src-9407400e
venv=$HOME/NormalityRuns/phase54/jobs/q-sector-opt-venv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1

j=$r/jobs/q-jensen-shell
mkdir -p "$j"
nohup nice -n 10 taskset -c 4 prlimit --as=2147483648 -- \
  "$venv/bin/python" -I -B "$r/manifests/code/phase55_hail_q_worker.py" --checkout "$src" \
  run "$j" "$r/manifests/q-jensen-shell-plan.json" \
  </dev/null >"$j/worker.log" 2>"$j/worker.stderr" &
echo "$!" >"$j/pid"

j=$r/jobs/q-jensen-shell-repair
mkdir -p "$j"
nohup nice -n 10 taskset -c 6 prlimit --as=2147483648 -- \
  "$venv/bin/python" -I -B "$r/manifests/code-v2/phase55_hail_q_worker.py" --checkout "$src" \
  run "$j" "$r/manifests/q-jensen-shell-repair-plan.json" \
  </dev/null >"$j/worker.log" 2>"$j/worker.stderr" &
echo "$!" >"$j/pid"

j=$r/jobs/euler-open-branches-v3
mkdir -p "$j"
nohup nice -n 10 taskset -c 5 prlimit --as=1073741824 -- \
  python3 -I -B "$r/manifests/code-v3/phase55_hail_e_worker.py" --checkout "$src" \
  run "$j" "$r/manifests/euler-open-branches-plan.json" \
  </dev/null >"$j/worker.log" 2>"$j/worker.stderr" &
echo "$!" >"$j/pid"
```

Each quadratic job has a 64 MiB SQLite page cap and one CPU, with at most
two active quadratic jobs. The Euler job has a 48 MiB SQLite page cap, one
CPU, and an explicit cap of 150,000 local exponent classes per lift stage.
Each LP call has a three-second HiGHS limit. Plan budgets count individual
HiGHS calls, including cutting-plane iterations.

Inspect a job from a second SSH session with its worker name, job directory,
and the three commands below. Use `snapshot` to make a consistent sealed
copy with an integrity check and its own SHA-256. `export` opens that copy
read-only. The worker log records the PID, run ID, cursor and stage summaries.

```bash
ps -p "$(cat "$j/pid")" -o pid,ppid,stat,ni,psr,rss,etime,comm
cat "$j/heartbeat.json"
python3 -I -B "$w" --checkout "$src" status "$j"
python3 -I -B "$w" --checkout "$src" snapshot "$j" "$r/snapshots/NEW.sqlite"
python3 -I -B "$w" --checkout "$src" export "$r/snapshots/NEW.sqlite"
```

## P55-Q-Jensen-Shell

- Main PID `1509295`, run `f22683baa1ea45dd99cb48bef74be2a0`, launched at
  18:54:40. At 18:57:15 a separate SSH session saw the same PID with PPID 1,
  nice 10, CPU 4, RSS 520,888 KiB and cursor 3. The backup
  `snapshots/q-jensen-shell-wave1.sqlite` sealed cursor 3, 454,656 bytes,
  integrity `ok`, SHA-256
  `8b547779b6cdbed37abb8a42e32df70a817eb0ba823e29102930eb2d9ae4c52a`.
- The full old cover was replayed at the requested seven excesses at the
  original mesh 1024 and H = 16. In trial order, the highest integer ceilings in
  millionths and counts of nonnegative rows were
  `17/100 (−631, 0)`, `1701/10000 (−485, 0)`, `213/1250 (−47, 0)`,
  `341/2000 (+99, 3)`, `171/1000 (+881, 16)`, `7/40 (+10213, 173)` and
  `9/50 (+21914, 253)`. At `341/2000`, zero-based rows 103, 333 and 341
  had ceilings +44, +71 and +99. Exact ranking uses the rational upper bounds
  before ceiling to millionths.
- At cursor 2, H = 16 and mesh 1536 close all three rows at `341/2000` with the
  original weights. The 406-row cover exhausts `64^7` cells and its worst
  ceiling is −103 millionths. At cursor 3, H = 24 and mesh 1536 at `171/1000`
  leave one of 411 rows with ceiling +608 millionths after 211 LP calls.
  [Portable \(B=1.1705\) witness](manifests/q-11705.json) SHA-256
  `515da5e546842432b498e1a82d3be8712b344cc8926db2df60700d24b6ad0ae7`.
- The main \(d=7/40\) stage committed cursor 4 at 19:05:09. At H = 32 and
  mesh 3072 it started with 171 nonnegative rows and finished with 168
  on a 414-row cover, with worst ceiling +9162 millionths. The stage
  reached its 650-call budget.
- The \(d=9/50\) stage started from the cursor 4 tree. It finished
  at 19:11:32 with 253 nonnegative rows on a 415-row cover, worst
  +20,893 millionths at row 306, and 650 LP calls. The final
  backup `snapshots/q-jensen-shell-final.sqlite` sealed cursor 5/5,
  1,003,520 bytes, integrity `ok`, SHA-256
  `6e0aa2ef194e312e1b7a8ee84355fa20010e5f7c44a8e859b3dec8814bd2faed`.
  [Main packet and exact rankings](manifests/q-jensen-shell-final.json)
  SHA-256 `53e1f703ad215a2fa91988245638f9e4abde071b3aa810edfc539481b8d8a896`.
- Repair PID `1510919`, run `c74b4efa68354a039a53ab777115335f`, launched at
  18:59:08. At 19:01:10 a separate SSH session saw PPID 1, nice 10, CPU 6,
  RSS 494,656 KiB and cursor 2. The direct attempt with the original replay
  mesh reweighted first and then bisected old rows 103 and 333. The
  four children and the full 408-row partition passed their checks.
  Old row 341's sector stayed at +99 millionths at that mesh.
- The repair job completed cursor 3 at 19:04:25. At \(d=171/1000\),
  H = 32 and mesh 3072, it reduced six nonnegative rows to one on a
  410-row cover after 266 LP calls. The remaining ceiling is
  +493 millionths at row 345 (the old row 341 sector). Its center/half-width
  pairs are `[[14,2],[26,2],[34,2],[50,2],[0,8],[16,8],[16,8]]`.
  The final backup `snapshots/q-jensen-shell-repair-final.sqlite`
  sealed cursor 3, 462,848 bytes, integrity `ok`, with SHA-256
  `ed8f649eb9be61810962e0028f1014b1b3e11e8451558a15351be51613b613ec`.
  [Repair packet and exact rankings](manifests/q-jensen-shell-repair-final.json)
  SHA-256 `2dd9dc18bbd7adbc248da1ccc4e2d059020ece958147366073f9b3c4f63393da`.
- A bounded exact follow-up used the 410-row repair cover. The limiting
  row first ruled out the trial bounds at \(d=427/2500\) and \(1707/10000\).
  The complete cover then passed at \(d=3413/20000\), ceiling −19 millionths
  at row 345. This promotes \(B=23413/20000\). It reused the sealed repair
  packet, with no additional LP calls. [Promoted witness](manifests/q-near-frontier.json)
  SHA-256 `b83cd70c212664535bb344e522081ae73705523d7a7fbcf6f299f144bf2682db`.

## P55-E-OpenBranches

- The first Euler launch, PID `1510278`, committed its controls and stopped
  at cursor 1. Its calibration incorrectly required the true pre-anchor
  ternary index to survive a Jacobi test for later indices. The second launch,
  PID `1510918`, corrected the sign domain and committed the ternary join at
  cursor 2. Its dyadic check compared a projected residue modulo 3 with the
  literal index 4. The third launch uses the actual positive denominators for
  the finite early solutions and compares each projected residue with
  `4 % p`. The failed attempts' logs and checkpoints are in
  `jobs/euler-open-branches` and `jobs/euler-open-branches-v2`.
- Final Euler PID `1511453`, run `dbb7b1772c9a4b9d805c496bd77137bc`, launched at
  19:00:37. The 19:01:10 SSH observation found PPID 1, nice 10, CPU 5,
  RSS 37,580 KiB, and cursor 2.
- The ternary stage covered 9,761,706 exponent classes in the selected leaf
  with 32,207 component-class visits. It leaves 307,122 classes with a
  common index residue modulo 13. The exact early witness \(k=3,n=4\) is
  preserved. At \(k\ge1731\), the exponent class \(n\equiv4\bmod78093648\)
  has no shared index residue.
- Cursor 3 committed at 19:01:13. The \(r=9\) even-index column at
  59,308,553 yields only index residue 4 for the seed target 4096.
  The companion residues 1 modulo 3 and 4 modulo 173 force a negative
  moving symbol, contradicting the even power. The exact excluded class is
  \(N\equiv12\bmod188716089073105440\) on the late leaf.
- Cursor 4 committed at 19:01:52. Two of 173 multiplier slices covered
  3,685,358 joint exponent classes in 85,749 component-class visits. The
  packet records 968,735 compatible joint classes. The remaining slices are
  2 through 172. Cursor 5 records the conditional \(r=7\) seed fallback
  as deferred after \(r=9\) excluded its own seed class. The job closed at
  19:01:52, cursor 5/5, with empty worker stderr.
- `snapshots/euler-open-branches-final.sqlite` sealed cursor 5 with 917,504
  bytes, integrity `ok`, and SHA-256
  `0d4a16ba28ec6b325464b9672e2216b83ff5f16fe57ae9b2c3e4cc3361e75e8d`.
  [Exact export](manifests/euler-open-branches-final.json) SHA-256
  `fb450d01ad6c1c0f3bbd4d0e45c3e764f5ca23954e789bba2fa586dd3d0e5ba9`.
  [Literal \(r=9\) symbol](manifests/euler-r9-literal-symbol.json) SHA-256
  `1423c951b3ada7a8ca6b0e1b6ab76184e8d56d8f012b560da4365e0ed4f91a9b`.
- A direct comparison used a second representative of each large-prime
  mask and all 306 small-period classes. All 1,224 literal positive-CRT
  joins agreed with the factorized packet. [Cross-check output](manifests/euler-ternary-orthogonal-check.json)
  SHA-256 `d3a426152df52d8961ecc7d76f6bb83ac07592c4aaa3d5303d1a7011d8a05936`.
- The corresponding dyadic check verified both multiplier partitions and
  compared 16 literal positive-CRT joins, one from each pair of sign masks.
  All agreed with the packet. [Dyadic cross-check](manifests/euler-dyadic-orthogonal-check.json)
  SHA-256 `ff915203a0fc84aaa7cf651873cac5048721edb47dbb1ef3f924b552a4e06663`.

## Paired-log control

Run the control from `src-9407400e`.

```bash
python3 -B scripts/arithmetic_research_engine.py paired-log replay \
  notes/phase54/manifests/paired-log-wave2.json notes/phase54/manifests/paired-log-results.json
```

Exit 0, empty stderr and six decisions verified in the recorded order.
`PROMOTE, REJECT, REJECT, UNDECIDED, PROMOTE, REJECT`. The stdout file
`receipts/paired-log-replay.json` has SHA-256
`9caa676b8d72eef7dbcae3a2ff6a4e8edaa7873216cfa03d51d30b2fbb42de01`,
identical to Phase 54. The pinned plan and input results also match their Phase
54 hashes `af13e4625c0022e0aa9b0b50ed65cbe663d448ec0022e92651f4ac308ac12198`
and `e68016424469bb771c9fbea15c8e9e2d448ba23f7edbebee6113d9b7c2d50e42`.
The unchanged scorer is ready for the Wave II C/B hooks.

## Exact replay receipts

The two workers replayed all four exported packets under `python3 -I -B`
and `python3 -I -B -O`. Both invocations for each packet exited 0, produced
byte-identical stdout and empty stderr, and passed the computation-audit
manifest validator. The local and Hail worker SHA-256 values match.
A nested lock attempt on Hail also confirmed single-writer rejection.
[Replay receipts and snapshot hashes](manifests/exact-replay-receipts.json)
SHA-256 `762d1f386ae6bca4838554cdaeb248e35cf344ab8a021eac8393ab45a99b0f31`.

Use the `code-v3` worker for an isolated replay. The sealed exports are
in `receipts/` on Hail and in the repository manifest directory.

```bash
r=$HOME/NormalityRuns/phase55
src=$r/src-9407400e
python3 -I -B "$r/manifests/code-v3/phase55_hail_q_worker.py" --checkout "$src" \
  replay "$r/receipts/q-near-frontier.json"
python3 -I -B -O "$r/manifests/code-v3/phase55_hail_e_worker.py" --checkout "$src" \
  replay "$r/receipts/euler-open-branches-final.json"
```

The repository also holds the exact stdout streams.
[Main quadratic replay](manifests/q-jensen-shell-replay.jsonl) · [Repair replay](manifests/q-jensen-shell-repair-replay.jsonl) · [Promoted witness replay](manifests/q-near-frontier-replay.jsonl) · [Euler replay](manifests/euler-open-branches-replay.jsonl)

At handoff all three search PIDs had exited. The dashboard and idle
`Audit.lean` PIDs were still present. The pinned checkout stayed clean.

## Receiving researchers and next checks

- **W2-Ex-Q.** Carry \(B=23413/20000\) through the Phase 54 quadratic
  reduction. The 410-row witness and its source checkpoint give the exact
  inputs. Row 345 is the first follow-up for \(B=1.171\). The higher-trial
  rankings and rejection counts are in the main packet.
- **W2-Ex-E.** Use the ternary shared residues to test a third anchor.
  Continue the dyadic join with a remaining \(t\bmod173\) slice or a
  complementary anchor on the surviving classes. The Euler packet includes
  the known positive solutions and the classes each test covers.
- **Wave II C/B.** Use the six-card replay as the equality control before
  adding scorer inputs.

## Wave II Hail search

Wave II used the pinned Phase 54 receipt checkout `src-9407400e` at
`9407400e45ae9e3b33778b608d69cd4a0f5775ef`. The local Wave II code and
read-only Wave I inputs were copied into `manifests/w2-code`. A new
virtual environment in `jobs/w2-q/venv` used CPython 3.14.4, NumPy 2.5.5
and SciPy 1.18.1. The Euler worker used the system CPython 3.14.4 and
standard library. Hail reports an AMD Ryzen 7 7730U, 16 logical CPUs and
SQLite 3.46.1. The checkpoint uses the Phase 54 lock and transaction
implementation. Its SHA-256 is
`b72710cf84fd6e907469661dfa4106148d4d1f477c5a9da3402b24ab556fa25b`.

```bash
r=$HOME/NormalityRuns/phase55
src=$r/src-9407400e
c=$r/manifests/w2-code
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1

q=$r/jobs/w2-q
nohup nice -n 10 taskset -c 4 prlimit --as=2147483648 -- \
  "$q/venv/bin/python" -I -B "$c/phase55_hail_q_w2.py" --checkout "$src" \
  run "$q" "$c/w2-q-plan.json" </dev/null >"$q/worker.log" 2>"$q/worker.stderr" &
echo "$!" >"$q/pid"

e=$r/jobs/w2-e
nohup nice -n 10 taskset -c 5 prlimit --as=1073741824 -- \
  python3 -I -B "$c/phase55_hail_e_w2.py" --checkout "$src" \
  run "$e" "$c/w2-euler-plan.json" </dev/null >"$e/worker.log" 2>"$e/worker.stderr" &
echo "$!" >"$e/pid"
```

The quadratic job started at 19:48:44 UTC, PID 1519298, with a 64 MiB
SQLite cap. The ordered plan starts at excess 171/1000, then tries a
1709/10000 fallback and excesses 343/2000, 43/250, 69/400, 173/1000
and 7/40. The 1.1715 and 1.1725 trials use exact excesses 343/2000
and 69/400. The plan
uses H = 32, F ≤ 96, replay mesh 3072 and maximum angular depth 8.
[Quadratic plan](manifests/w2-q-plan.json)

The Euler job started at 19:55:49 UTC, PID 1521163, with a 48 MiB
SQLite cap. Four ternary slices cover 100,000, 100,000, 100,000 and
7,122 inherited exponent classes. Each returned zero survivors and
committed by 19:55:52. Both dyadic early controls and the ternary seed
were verified at cursor 1. The dyadic factor scans visit at most 42,853
lifted classes per checkpointed prime. The preliminary prime discovery
used one CPU, niceness 10 and a 1 GiB address-space limit. Its bounds
and output are under `jobs/w2-e/prime-discovery.*`. The replay plan stops
at prime 46,795,477, the first discovery step after which the inherited
anchor-9 masks eliminate every remaining class.
[Euler plan](manifests/w2-euler-plan.json)

The seed SHA-256 values are
`b83cd70c212664535bb344e522081ae73705523d7a7fbcf6f299f144bf2682db`
for the Wave I quadratic cover and
`fb450d01ad6c1c0f3bbd4d0e45c3e764f5ca23954e789bba2fa586dd3d0e5ba9`
for the Wave I Euler packet. The Wave II worker digests are
`7ab3e14987d235b5abea6c4ad05abd5056291fdd81a56b63527395c8748f8c80`
for quadratic discovery and
`5aee2d27d23d25437445f6923753dd5061d6a5b7cdc96d363b683325d1efcd86`
for the first Euler worker.

The first quadratic stage promoted 1.171 at 19:51:39 after 175 seconds.
It repaired one failing leaf with 209 LP calls, including nine
nonnegative sampled objectives and one rejected rounded candidate.
Cursor 2 committed the fallback at 19:52:19 with no LP calls and a
worst ceiling of −302 millionths. The initial snapshot
`snapshots/w2-q-initial.sqlite` sealed cursor 2 with integrity `ok`,
352,256 bytes and SHA-256
`ba96c2b47a1b33d14afb056346a2015e4dece9d24eff833adfef2fb6e21a126d`.
The initial dual-mode replay of the 1.171 certificate produced matching
450-byte stdout SHA-256
`3490c433811371e508296fb14939643128138754d7236a140d92f9d49f7a3685`
and empty stderr in both modes. The packet SHA-256 was
`ec2032ab4b75a1d9fdd41f9f6af318d82f1c528a7964cfb6296cdc409b6d1040`.

The fixed-weight tightening ran as PID 1522060 from 19:59:42 using
`manifests/w2-code/w2-q-tighten.py`. With the 414 repaired weights,
the bottleneck ceilings at 1.17109, 1.171085, 1.171082 and 1.17108 were
+24, +15, +9 and +6 millionths. At 1.171075 the full partition passed
with a ceiling of −3 millionths. The discovery output has SHA-256
`74c2424a4b4f0bcbe234ac05dd52574271be23041f677f0654e5580d1b48d1e1`.

```bash
nice -n 10 taskset -c 6 prlimit --as=2147483648 -- \
  python3 -B "$c/w2-q-tighten.py" "$src" \
  "$r/receipts/w2-q-initial.json" "$r/receipts/w2-q-tight.json"

nice -n 10 taskset -c 6 prlimit --as=2147483648 -- \
  python3 -I -B "$c/phase55_hail_q_w2.py" --checkout "$src" \
  replay "$r/receipts/w2-q-tight.json"

nice -n 10 taskset -c 6 prlimit --as=2147483648 -- \
  python3 -I -B -O "$c/phase55_hail_q_w2.py" --checkout "$src" \
  replay "$r/receipts/w2-q-tight.json"
```

The two replays used PIDs 1522836 and 1522885. They ran from 20:01:57
to 20:02:32 and from 20:02:32 to 20:03:05, respectively. Both exited 0
with empty stderr and matching stdout SHA-256
`7482669479cf0dc0238fd475e5e6370b2a5fe3eed879479f0ee6caa3c1b13fc7`.
The promoted packet SHA-256 is
`5379a1f3284085f44c05cbe630160895038ca2c72e36b1ca5b8c5c71894ad7c2`.
The independent checker recomputed each rational upper bound and the
complete 64⁸ partition. Both JSON passes rejected floating-point tokens.
[Promoted cover](manifests/w2-q-best.json) · [Replay output](manifests/w2-q-best-replay.jsonl) · [Audit manifest](manifests/w2-q-audit.json)

The first Euler worker committed an empty anchor-9 join at 20:00:00.
The next stage failed because the anchor-7 record omits the optional
factor-support field used by the anchor loader. The v1 snapshot
`snapshots/w2-e-v1-cursor44.sqlite` has integrity `ok`, 466,944 bytes
and SHA-256
`63fcc416bcd52de65e30cbf1f56cf88dfe293c76b86e8d164e55548987cb6135`.
The revised worker passes the full support (2, 28189921) explicitly.
It replayed the whole search into a fresh checkpoint
`jobs/w2-e-v2/search.sqlite` with PID 1522639 from 20:01:20, keeping
v1 intact. Its SHA-256 is
`d8d23d01d560dfcb6481f10ee56f813625e5da74d281fbb5c1030ae27a9d6cf6`.
At 20:02:39, concurrent nonblocking lock attempts on the running
quadratic and revised Euler jobs both returned exit 1.

```bash
ec=$r/manifests/w2-code-v2
e=$r/jobs/w2-e-v2
w=$ec/phase55_hail_e_w2.py
nice -n 10 taskset -c 5 prlimit --as=1073741824 -- \
  python3 -I -B "$w" --checkout "$src" run "$e" "$ec/w2-euler-plan.json"
python3 -I -B "$w" --checkout "$src" snapshot "$e" \
  "$r/snapshots/w2-euler-results.sqlite"
python3 -I -B "$w" --checkout "$src" export \
  "$r/snapshots/w2-euler-results.sqlite" >"$r/receipts/w2-euler-results.json"

nice -n 10 taskset -c 5 prlimit --as=1073741824 -- \
  python3 -I -B "$w" --checkout "$src" replay "$r/receipts/w2-euler-results.json"
nice -n 10 taskset -c 7 prlimit --as=1073741824 -- \
  python3 -I -B -O "$w" --checkout "$src" replay "$r/receipts/w2-euler-results.json"

nice -n 10 taskset -c 8 prlimit --as=1073741824 -- \
  python3 -B "$ec/w2-e-orthogonal.py" "$src" \
  "$r/snapshots/w2-e-v1-cursor44.sqlite"
```

The orthogonal check traversed the ternary fixed columns by single
recurrence steps. It applied the 26 filters to all 9,761,706 exponents
in slices of at most 100,000, then joined the 12 remaining exponents
against each of the four index leaves. All 48 literal joins were empty.
It also recomputed the anchor-9 Legendre characters of all nonempty
columns. The output SHA-256 is
`c66be775ab83cec7f83a40628de8929da2cd73d2d2e1950af74d1496b19fc2b1`.
[Orthogonal check](manifests/w2-e-orthogonal.json)

The revised Euler job committed all 46 stages and exited cleanly at
20:06:29 after 309 seconds. It committed the six-class fixed projection
at 20:04:42, the empty anchor-9 join at 20:05:16, and the anchor-7
square replay at 20:06:28. The final packet rechecks the signed products
+295, −297 and +303. The sealed snapshot
`snapshots/w2-euler-results.sqlite` has integrity `ok`, 471,040 bytes
and SHA-256
`8aa3a1ddb469fbf90aacab666cc82ecbd8053ffc598ac408702575aa692e5348`.
The export SHA-256 is
`8a60bbf973c48276c8f3c70b48e5358acb663e3c3a48bc7c5667e2a1455c9a38`.
The two independent replay processes each used one logical CPU. They
started at 20:06:29. PID 1523738 exited at 20:12:23, and PID 1523739
exited at 20:11:24. Both exited 0 with empty stderr and identical
5,608-byte stdout SHA-256
`76a5c1cc396f597509f104f830e0c2b718f9b2389c27ca76945eb783966a9612`.
The worker and both replay processes have exited.
[Exact Euler packet](manifests/w2-euler-results.json) · [Replay](manifests/w2-euler-replay.jsonl) · [Audit manifest](manifests/w2-euler-audit.json)

The quadratic cursor 3 committed at 20:05:10. At 1.1715 the starting
25 failures fell to 15 after 700 LP calls and 11 changed parent leaves.
The largest outstanding ceiling was +514 millionths. The
`snapshots/w2-q-cursor3.sqlite` snapshot has integrity `ok`, 544,768
bytes and SHA-256
`9bdba66506dde8e63c123965e2fccc676137887bda1e5e11fdb5256618871704`.
The bridge search used PID 1524290 between 20:08:22 and 20:09:46 and
reused all 435 rows in that snapshot. Leaf 374 rejected the fixed-weight
trials above 1.1711 tested in that pass, through 1.171125 with ceiling
+4 millionths. The pass promoted 1.1711 with ceiling −30 millionths.
A finer fixed-weight trial, PID 1524724 between 20:10:17 and 20:12:08,
promoted 1.171122 with a strictly negative worst bound of about −0.277
millionths. The integer ceiling rounds to 0. Its exact numerator is
negative.

```bash
nice -n 10 taskset -c 6 prlimit --as=2147483648 -- \
  python3 -B "$c/w2-q-bridge.py" "$src" \
  "$r/receipts/w2-q-cursor3.checkpoint.json" "$r/receipts/w2-q-bridge.json"

nice -n 10 taskset -c 6 prlimit --as=2147483648 -- \
  python3 -B "$c/w2-q-bridge-tighten.py" "$src" \
  "$r/receipts/w2-q-bridge.json" "$r/receipts/w2-q-bridge-tight.json"

nice -n 10 taskset -c 6 prlimit --as=2147483648 -- \
  python3 -I -B "$c/phase55_hail_q_w2.py" --checkout "$src" \
  replay "$r/receipts/w2-q-bridge-tight.json"
nice -n 10 taskset -c 6 prlimit --as=2147483648 -- \
  python3 -I -B -O "$c/phase55_hail_q_w2.py" --checkout "$src" \
  replay "$r/receipts/w2-q-bridge-tight.json"
```

The strongest certificate replayed as PID 1524991 from 20:12:09 to
20:13:07 and as PID 1525408 from 20:13:07 to 20:13:43. Both exited 0
with empty stderr. Its 498-byte stdout SHA-256 is
`b9f5f67b45ccd90b4e2b30f79bc749b4d9d8f78e92ed38b4aacd7730580c0ae4`
in both modes. The packet SHA-256 is
`993430be3a374541ee26db740d4f3c7465ea4dba8a34f8cf1c82c3c78523b577`.
Both audit manifests passed the v2 validator with the repository as
their artifact root. The pinned Hail checkout was clean.

At 20:14:19 the main quadratic search was live at cursor 3/7, PID
1519298, on CPU 4 with niceness 10 and 550,452 KiB RSS. It was trying
1.172. The queued 1.1725, 1.173 and 1.175 stages are bounded but had
no committed results at handoff. The Euler run completed cleanly.
[Strongest quadratic cover](manifests/w2-q-best.json) · [Quadratic replay](manifests/w2-q-best-replay.jsonl)

## Wave III/IV final seal

- **Main quadratic search `w2-q` completed cleanly at cursor `7/7`** at
  `2026-12-07T20:42:08Z` (PID `1519298` exited 0 with empty `worker.stderr`).
  Stages 4–7 tested excesses `43/250` (`1.172`), `69/400` (`1.1725`),
  `173/1000` (`1.173`), and `7/40` (`1.175`) under the fixed 600–800 LP
  per-stage budget (`H = 32`, `F <= 96`, replay mesh `3072`, angular depth 8).
  At stage 7 (`d = 7/40`), `192` leaves remained nonnegative with worst ceiling
  `+7032` millionths, empirically confirming that clearing `7/40` requires a
  richer dual dictionary or higher harmonic/depth budget beyond the Phase 55
  per-stage LP cap (`BA-256`).
- **Final sealed snapshot:** `/home/eldernos/NormalityRuns/phase55/snapshots/w2-q-final-7of7.sqlite`
  (`1,585,152` bytes, SQLite `integrity_check: ok`, SHA-256
  `c52fe5d36a4900ecbc194e2b19b53c4f58e64ec3a125323605adbe27a8d908e5`).
- **Active Hail search jobs at Phase 55 delivery:** **0** (all Wave I and
  Wave II search PIDs exited cleanly and are sealed; no live background search
  runs remain open across phases). The promoted Phase 55 quadratic certificate
  remains **$\beta_2 > 585561/500000 = 1.171122$** (`manifests/w2-q-best.json`,
  435 leaves, full $64^8$ partition).
- **Phase 56 successor search backlog:** (1) richer harmonic/pointwise-Jensen
  dual dictionary for $\beta_2 > 7/40 = 1.175$ (`BA-256`); (2) moving-modulus
  reciprocity closure of Euler's surviving dyadic branch `-321 = (3, 107)` on
  $N \equiv 7 \pmod{110880}$ (to lift global dyadic floor from `321/2` toward
  `351/2`); (3) 1-block convex-functional optimization for the smallest
  base-3 sub-$1/2$ discrepancy forcing prime in `{17, 19, 23, 29}` bypassing
  `BA-255`.
