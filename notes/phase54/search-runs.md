# Phase 54 Hail Search Runs Ledger

This ledger tracks every Hail calibration, pilot, novel search job, checkpoint snapshot, and continuing run executed on `hail` during Phase 54 (`research/phase-54-arithmetic-certificate-search`).

- **Base receipt SHA:** `7e0812e972c416fdc47b9e98d7b6292c8d66d113`
- **Base verified math SHA:** `32ce9883496669e1594c01d1efb2aee69c071e50`
- **Hail Search Engine Owner:** `W1-Hail` (`gpt-6.2-sol`, Wave I through handoff)
- **Wave II Search Engine Owner:** `W2-Hail-Sol`
- **Phase 54 Hail working root:** `$HOME/NormalityRuns/phase54` (`manifests/`, `jobs/`, `receipts/`, `snapshots/`)
- **Permanent read-only catalogue (never modified in place):** `$HOME/NormalitySearch` / existing owner databases discovered via `catalog --local`

All relative paths for Hail artifacts below are under `/home/eldernos/NormalityRuns/phase54`. Run shell snippets on the `hail` SSH host with LF line endings.

## Host inventory

At 2026-12-07 01:55:03 UTC, host `Hail` reported Linux `7.0.0-43-generic` x86-64, CPython 3.14.4, and 16 logical CPUs. Memory was 57 GiB total, 29 GiB used, 12 GiB free, 8.2 GiB shared, 24 GiB buffered or cached, and 28 GiB available. Swap was 8.0 GiB with 4.5 MiB free.

| Mount | Size | Used | Available | Use |
|---|---:|---:|---:|---:|
| `/` | 1.8T | 572G | 1.2T | 33% |
| `/run` | 12G | 14M | 12G | 1% |
| `/dev/shm` | 29G | 34M | 29G | 1% |
| `/sys/firmware/efi/efivars` | 128K | 43K | 81K | 35% |
| `/run/credentials/systemd-journald.service` | 1.0M | 0 | 1.0M | 0% |
| `/run/credentials/systemd-resolved.service` | 1.0M | 0 | 1.0M | 0% |
| `/boot/efi` | 1.1G | 6.4M | 1.1G | 1% |
| `/tmp` | 29G | 10G | 19G | 35% |
| `/run/user/1000` | 5.8G | 13M | 5.8G | 1% |
| `/run/user/60578` | 5.8G | 68K | 5.8G | 1% |
| `/srv/shares/Elements` | 3.7T | 649G | 3.1T | 18% |
| `/srv/shares/CCLONE` | 500G | 169G | 332G | 34% |
| `/srv/shares/Temp` | 500G | 145G | 356G | 29% |
| `/srv/shares/Shared-Generic` | 500G | 145G | 356G | 29% |
| `/srv/shares/Catch-All` | 4.5T | 3.5T | 1019G | 78% |
| `/srv/shares/Windows-Archive` | 466G | 62G | 404G | 14% |
| `/srv/shares/Old-Lenovo-Y510` | 1.1T | 623G | 461G | 58% |

The initial arithmetic engine `ops ps` returned `[]`. The active process inventory showed the owner's desktop services, file indexer, SpaceTimeDB instances and T3 sessions. At 01:55:23 UTC the targeted gate check found `lake` PID `3928718` and its `lean` child PID `3928787`, both sleeping and up for about 4 days 18 hours. A later check reported 0.0% CPU for both. The gate checkout `~/phase38-full-gate` was clean on `phase53-final` at `32ce9883496669e1594c01d1efb2aee69c071e50`. The targeted search found no gate lock file within two directory levels. The complete command outputs are in `receipts/inventory.txt` (SHA-256 `026a9a559a9c3fafa4de989d4e56dfdf618507bcef0b0c01d84039d04468c05d`) and `receipts/gates.txt` (SHA-256 `a8336c7f8af4a761f28df711c7b800725e9e5a0c615a2e1c652b9aa1159f0deb`).

The permanent local catalogue was available. All five databases were readable, with zero incomplete or unreadable entries.

| Owner database | Schema | Candidates | Catalogue ID |
|---|---:|---:|---|
| `ln2-grind.sqlite` | 2 | 14,931 | `2f7c2e1350da2aad5775df0686788ecccd2e27249bcae60f6d5be9f195dcd498` |
| `log-multi.sqlite` | 2 | 43,264 | `ad4510f350c8bfa368a69c59cfa4dfe6d731d7b8e6bee98a97811a3b7f24ec15` |
| `mixed-clocks.sqlite` | 2 | 800 | `23a4eff118cc70a5dcf44d55e90e0001054bc5a3d4f51aa865aba0aabf37de9b` |
| `smoke.sqlite` | 2 | 24 | `0f9fa7dd7bac6d8390f73289a8309c315de7cd178c1af84988365a473562ce62` |
| `theta-order3.sqlite` | 2 | 2,046 | `9d90d3be047bd450cef4e392735cfdcae4e51dbad2b1605cec2efc27dd0efe7c` |

The dedicated `src-7e0812e9` checkout used a shared-object clone of the existing gate and an incremental bundle requiring `32ce9883`. The bundle verified and detached HEAD is `7e0812e972c416fdc47b9e98d7b6292c8d66d113`, with clean porcelain status. The bundle is `manifests/base-7e0812e9.bundle` (SHA-256 `8c9e8c699ec40726ee812b195e8e4d11e509c72bafa3d3dc8705a9389a96fe4b`). The Phase 52 checker SHA-256 is `678a3909a421fbeaf5421481ff74744437e0e241d7cfff1dffa43eb74002a45b`.

## P54-Q-Calib · completed

**Finite certificate.** Two foreground exact replays used `python3 -I -B` and the pinned checker. The four 85-row scans at excesses `297/2000, 743/5000, 149/1000, 3/20` returned ceilings `−1302, −880, +808, +5027` millionths, respectively. The depth-4 eight-sector cover checked exhaustively. Row 56 controlled all four thresholds. At excess `149/1000`, row 33 was also nonnegative. [Exact row diagnostics](w1-hail-engine-sol.md#p54-q-calib)

- `receipts/q-calibration.txt` SHA-256 `e0e14f77ce802a8e150e086ad47230f237a960db0796ee36ba94fc4ccd836305`.
- `receipts/q-rows.json` SHA-256 `62deb1a9061b8450112e45fbf2ffbe5776c86cc23e3c7aca2d7499e586d5a1d9`.
- `manifests/phase54_hail_q_diagnostics.py` SHA-256 `45c6196ff27a32f7199783597ddf8e2bf037c78832cebc319cd156d8737b6384`.

~~~sh
export PATH="$HOME/.TinyTeX/bin/x86_64-linux:$HOME/.elan/bin:$HOME/.nvm/versions/node/v24.22.1/bin:$PATH"
root="$HOME/NormalityRuns/phase54"
python3 -I -B "$root/manifests/phase54_hail_q_diagnostics.py" "$root/src-7e0812e9"
~~~

## P54-Log-Legendre-Pilot · completed

**Finite certificate.** The permanent catalogue returned one `ln 2` Legendre card, `ab002c1ff828ab8dde82308836ee186616c604c14383e77578f032f492837c7e`, at order 18 using the base-2 default. The base-4 grid was submitted into a new schema-4 database. `ops start` printed PID `1311576`, run `3f378089de2a48e5931db5709238256c`, and job `da3ea0ae506ed2cb9ec8f750c953b271b138604358df54ddef2ecec89c540d56`. It returned exit code 0 with empty stderr. The stdout, stderr and exit code are `receipts/legendre-start.{stdout,stderr,exit}`. The stdout SHA-256 is `2db1a9891bb027fff215b1bded6122c760acfd067b47772dfb05cfecd9d31b1d`.

- The coordinator confirmed that [the literal grid manifest](manifests/legendre-controls.json) matches §III verbatim. The repository and Hail copies have SHA-256 `f663185fced79b62f780ad64412ed09348a2a17bc111c55b105907761599b05f`. Stock checker SHA-256 `32dc53f435aef3f0723dc4c69f9edc0c20a11bd3b1fc9d3510939a64e03194c5`.
- Live database `jobs/legendre-controls.sqlite`, catalogue ID `a1e633df2b9ff9913ed698ae473ef0114d3fe3598f75c0fec7b6001363327a11`, SHA-256 `72a57de209fb23bd3dde443de344299573cdb586805242dca22a9f589380234f`. Log `jobs/legendre-controls.log`, SHA-256 `1cd560733a2f7867dec04eea89a15b84a54ab32acf542e2663a981688263a27a`. Registry `jobs/engine-state`.
- Budgets `--workers 1 --memory-mib 512 --disk-mib 128 --batch 1 --seconds-per-batch 120 --max-tasks 8`. Effective memory 256 MiB per process, disk usage 159,744 bytes, certificate output ceiling 32 MiB per unit, DELETE journal.
- Both `status` and `resources` recorded completed cursor `8/8`, sub-offset 0, eight generated and eight verified units, eight distinct certificates, and zero incomplete evaluations. The two JSON receipts have SHA-256 `4f18a42d2ea142f9943382f303f42a5b310b895356f70fd930f8e08cf3de7678`.
- Stock `snapshot` sealed `snapshots/legendre-controls-sealed.sqlite`. SHA-256 `a994a4b5e71bdf6180a6287b7f5d904ad0fdab631d47ea1267bbc068ef1e004e`, catalogue ID `d0e9729de65e7bd30d68bbf06f0be2bc41b74b703cd3613122a8c756aadef6ef`, SQLite integrity `ok`.
- Eight exports and eight verification results are in `receipts/legendre-cards`, indexed by `receipts/legendre-exports.sha256` (SHA-256 `4a4cf00df0042b3cbb6a6acd5492eaae55273ef26b1b78bd49faf11caa6962a6`). Every replay returned `verified` with the pinned checker.
- The corresponding eight catalogue card JSON files are indexed by `receipts/legendre-cards.sha256` (SHA-256 `72d3e91d3a6519086e7c2e5b2d31d51bd4834e6d5ea6261225621de663d289ac`).
- Paired replay `receipts/legendre-matched.json` SHA-256 `8ef2be4eba1e8052bd6131716ef381ba47e65823f7182fd91e45931284e5291e`. It verified the four gcds at each level and records all 95 head-shift comparisons. [Approximants and shift diagnostics](w1-hail-engine-sol.md#p54-log-legendre-pilot)

~~~sh
export PATH="$HOME/.TinyTeX/bin/x86_64-linux:$HOME/.elan/bin:$HOME/.nvm/versions/node/v24.22.1/bin:$PATH"
root="$HOME/NormalityRuns/phase54"
cd "$root/src-7e0812e9"
job=da3ea0ae506ed2cb9ec8f750c953b271b138604358df54ddef2ecec89c540d56
python3 -B scripts/arithmetic_research_engine.py ops ps --state-dir "$root/jobs/engine-state"
python3 -B scripts/arithmetic_research_engine.py status "$root/jobs/legendre-controls.sqlite" "$job"
python3 -B scripts/arithmetic_research_engine.py resources "$root/jobs/legendre-controls.sqlite" "$job"
python3 -I -B "$root/manifests/phase54_hail_legendre.py" "$PWD" "$root/receipts/legendre-cards"
~~~

## P54-Q-Sector-Opt · completed

**Finite certificate.** The worker and the stage manifest are in Hail `manifests/`. Worker SHA-256 `2d21132adcc71d92d007e4352ba19ed79122192bb419d5aa051bd6c894a1fd54`, stage manifest SHA-256 `c90d8cb53bd53d5cb41d3c3f53e223a2ccca1ee85282375b1c184a3549718119`. Custom job ID `P54-Q-Sector-Opt` and the manifest SHA identify the run domain. Python 3.14.4 uses NumPy 2.5.5 and SciPy 1.18.1 for discovery in `jobs/q-sector-opt-venv`. Exact replay uses system Python and the Phase 52 checker.

- **Benchmark and resume check.** `jobs/q-sector-opt-bench/search.sqlite` SHA-256 `99ae374fb627665926f2049dbd786ddd5cc1d70b28f2f1f372df4ff8a2f89116`, with `baseline.{log,time}` and `novel.{log,time}`. The first invocation committed cursor 1 and exited 0 after 1.54 s and 48,940 KiB maximum RSS. A new invocation resumed at 1 and committed cursor 2 with exit code 0 after 2.87 s and 102,376 KiB maximum RSS. The attained excesses were `93/625` and `149/1000`, with ceilings −36 and −56 millionths. Run IDs `b91cf9d1fd374b2bbbcde993b8832d20` and `811a77cffb74454693445dce8ebc2909`.
- **Continuing invocation.** Launched 02:02:59 UTC with `nohup`, nice 10 and affinity CPU 0, PID `1312924`, run `67abe68c4e2a430a86d2677d6a603b6e`. Bounds are 68 manifest stages, 1 GiB address space, 96 MiB per-file limit, 48 MiB SQLite main database limit, numerical LP call limit 2 seconds and at most 24 cutting-plane iterations per solve. Each stage's configuration, rejections and exact bounds commit together. Files under `jobs/q-sector-opt` are `search.sqlite`, `worker.log`, `checkpoint.json`, `heartbeat.json`, `pid`, and `writer.lock`.
- **Detached observations.** Separate SSH sessions found the same PID with PPID 1 and advanced committed cursor `5 → 15` between 02:03:13 and 02:04:37 UTC. The heartbeat later displayed cursor 15 at 02:04:39. The SQLite receipts `receipts/q-sector-observation-{1,2}.json` have SHA-256 `a9b603b37c8a2e9e1d58d8dad2c7554e2560249ec93e2c1f1e021f0a721bb8f1` and `8a15cbb6e9edf548cc7535870429fea753ab1a7cce72141a0a650c2d0a27c258`. Separate `q-sector-heartbeat-{1,2}.json` and `q-sector-process-{1,2}.txt` capture liveness and identity.
- **Exact checkpoint.** SQLite backup sealed `snapshots/q-sector-wave1.sqlite` at cursor 15, integrity `ok`, SHA-256 `2c3cf68e4d923cbedf49850079915e135e0a5b9adaa9dafe2e043f6a9d409b4c`. Seven witnesses exported from this snapshot under `receipts/q-witnesses` with exact replay receipts. Their hash inventory `receipts/q-witnesses.sha256` has SHA-256 `d2fe74400f4841c756cbf61426424cadceb1131232946dc4e5a6d352cb8bb291`. The strongest witness in this snapshot is `d=31/200`, 148 rows, depth 5, ceiling −264 millionths. At `d=7/50`, 36 rows, depth 3, and 16-bit weights passed.

<!-- BEGIN Q LIVE JOB UPDATE -->

- A third read-only observation found cursor 25 committed at 02:07:36 UTC and a running heartbeat at 02:08:04 UTC for the same PID. `receipts/q-sector-observation-3.json` SHA-256 `a569907fd20650f2c7ab1a609547606b6158e0325de4e8b2b398cb5e31b0fb60`. It recorded an improved `d=7/50` witness with 36 rows, depth 3 and 13-bit raw weights at cursor 18. At cursor 20 the 99-row `d=3/20` witness kept depth 5 and improved total raw weight bit length.
- **Quadrant probe completed.** `jobs/q-lean-kinds-probe/search.sqlite` SHA-256 `993873a3112a0ea56c2da46650a66325e9d106841b194ec5bd02318bef6980de`, run `e9edb052429b4413ade07c62eb326535`, PID `1313664`, cursor `6/6`. [Probe manifest](manifests/q-lean-kinds-probe.json) SHA-256 `a653ebf57bef5768c4b0a05f53813051f77d17359b43c3800dc5ee7daa892084`. One CPU at nice 10, 1 GiB address space, 32 MiB file cap and 16 MiB SQLite main cap. Log `jobs/q-lean-kinds-probe/worker.log` SHA-256 `46dcd17e6710204f1a2793fe9202a95d3754efb1d0834a313dc7430a9aeee554`. Receipt `receipts/q-lean-kinds-status.json` SHA-256 `d890699610f854edc265dc1aa6d86eb0b4a571fd5d92356c38e95ca7d84978e2`. The best tried quadrant witness is `d=14/125`, 7 rows, depth 2, max 10 bits, ceiling −1 millionth. The five higher excesses failed.
- **Handoff checkpoint.** At 02:10:34 UTC, PID `1312924` was still running, with PPID 1 and 121,088 KiB RSS. Committed cursor `29/68` was observed in `receipts/q-sector-handoff-status.json` (SHA-256 `d3edd72ff55031d8b2db291b9b7cb5f130f4d2fb553f8dbebf726dd66d1f0a16`). SQLite backup sealed the same cursor in `snapshots/q-sector-handoff.sqlite`, size 3,993,600 bytes, integrity `ok`, SHA-256 `33fcbb5097a94b391cd99ac9e801655952712db47046381ad30ab451f7a6e2d4`. Trials 26 and 27 at `4/25` and `33/200` failed with ceilings +1663 and +3525 millionths. The highest accepted excess stayed `31/200`.
- **Portable handoff.** Six accepted witnesses and their replays are in `receipts/q-handoff`, with checksums in `receipts/q-handoff.sha256` (SHA-256 `cb66fd4023dbdbce35772ad3191726196febd8b25575ffeeef92b3608df942c8`). The witness inputs are also in the repository. [Witness statistics and exact replay commands](w1-hail-engine-sol.md#p54-q-sector-opt)

- [q-149_1000@8.json](manifests/q-149_1000@8.json) SHA-256 `1ee6ea363b9610b97f33431cc123e554704e0dedb355deb20c2f77c73fcd5074`.
- [q-31_200@8.json](manifests/q-31_200@8.json) SHA-256 `e914536d81e4e244f1d02d30bda58ddda7e81e4b4f435a7f53a8df45b779943c`.
- [q-7_50@8.json](manifests/q-7_50@8.json) SHA-256 `dd7aab74f542e17a5fbbf8e2083d6e85508b4d168ad6a61ccef994355a8646bf`.
- [q-743_5000@8.json](manifests/q-743_5000@8.json) SHA-256 `7daee300bddb4e9445986a9b825e44ec499a482edb92d8357e13cf5b61cb14d2`.
- [q-3_20@8.json](manifests/q-3_20@8.json) SHA-256 `57af11aae2abf656bf5d8aea0790de89bf033950935090578309b752a4592a42`.
- [q-14_125@4-lean-kinds.json](manifests/q-14_125@4-lean-kinds.json) SHA-256 `50e588d57cbb30a3e13a807edd088c20be401ea1f9727d0de1bbe243d8ccf41d` comes from the probe database.

- **Wave II seal.** At 02:38:05 UTC PID `1312924` was live at cursor 67. Its final heartbeat at 02:38:08 recorded cursor `68/68` and completion. The 02:39:07 process check found the PID had exited. `receipts/q-sector-w2-20261207T023907.status.json` SHA-256 `e7bcb55fe4462193362e4075bd0c7ebe285f8aa7029c04b8d9d6e7d7f74ec9d2`. The paired `.process.txt` receipt SHA-256 is `2546fbae14e98b12346fd7a4819f799df97979143e0eff897a414960d670590b`. The SQLite backup `snapshots/q-sector-w2-final.sqlite` has cursor 68, integrity `ok`, SHA-256 `25846f48fba211e6df6be62d27b40a1132684ba11cd42c26fb5cc65d23cb1022`.
- **New best export from cursor 30.** At excess `3/20`, the 92-row depth-4 cover uses 1,697 terms and max 16-bit raw weights; its exact bound is negative. [Witness](manifests/q-3_20@8-wave2.json) SHA-256 `e88a766066066f040aceb3c95e476d0432947bf88ada8aa6ef7dcd75fdd7874c`. Hail replay in `receipts/q-sector-w2-exports/q-3_20@8-wave2.replay.json` SHA-256 `b22d4bcadfa3efdde1cdd6b1f43f5c86e78a47d8f8a1a86d1d1bd43845d09520`. The highest accepted excess remained `31/200`.

<!-- END Q LIVE JOB UPDATE -->

~~~sh
export PATH="$HOME/.TinyTeX/bin/x86_64-linux:$HOME/.elan/bin:$HOME/.nvm/versions/node/v24.22.1/bin:$PATH"
root="$HOME/NormalityRuns/phase54"
worker="$root/manifests/phase54_hail_q_worker.py"
python3 -I -B "$worker" status "$root/jobs/q-sector-opt"
python3 -I -B "$worker" status "$root/jobs/q-lean-kinds-probe"
cat "$root/jobs/q-sector-opt/heartbeat.json"
tail -n 12 "$root/jobs/q-sector-opt/worker.log"
python3 -I -B "$worker" replay "$root/src-7e0812e9" "$root/receipts/q-witnesses/q-31_200@8.json"
~~~

To resume an interrupted invocation, use the same worker, manifest and job directory with the original limits. The worker resumes at the SQLite cursor and rejects overlapping writers or changed inputs.

~~~sh
export PATH="$HOME/.TinyTeX/bin/x86_64-linux:$HOME/.elan/bin:$HOME/.nvm/versions/node/v24.22.1/bin:$PATH"
root="$HOME/NormalityRuns/phase54"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
nice -n 10 taskset -c 0 prlimit --as=1073741824 --fsize=100663296 -- "$root/jobs/q-sector-opt-venv/bin/python" -I -B "$root/manifests/phase54_hail_q_worker.py" run "$root/src-7e0812e9" "$root/manifests/q-sector-opt.json" "$root/jobs/q-sector-opt" --batches 68
~~~

## P54-E-MovingMod · Wave II batch input

[The repaired batch manifest](manifests/euler-moving-mod-batch.json) includes anchors −3 and 3 and has SHA-256 `08ce6cae0f3010de2e99538eb2ffcbb9f02752b88dfe3710e7089170e26844a5`. Its `completed` field records W1-E's earlier coverage. Wave II execution is recorded below.

## Computation audit receipts

The exact replays below completed with exit code 0, unchanged input hashes and byte-identical results relative to their first archived outputs. The v2 validator checked the manifests and the files they reference relative to the Phase 54 Hail root.

- `receipts/p54-q-calib.audit-manifest.json` SHA-256 `50f52df5cbb8a2d7afe6437d273903b22857259600bedd5f0fa647424b729964`. Timed replay 4.638 s.
- `receipts/p54-legendre-matched.audit-manifest.json` SHA-256 `4f8330f019dacc5986aeae3fbec40da5b0935c5087e93f5e37e6f0091995c5fe`. Timed replay 0.082 s.
- `receipts/p54-quadratic-31-200.audit-manifest.json` SHA-256 `da5336525466dbdda324f228b5521a60cf1a7ae8362ebc0419526f02dd53b5fc`. Timed replay 2.546 s.

## Wave II Hail receipts

All times below are UTC on 2026-12-07. CPython 3.14.4 ran on Linux `7.0.0-43-generic`, x86-64. Hail had 16 logical CPUs and 28 GiB available at the start. The Wave II jobs used private directories under `jobs/`; the shared verification checkout and owner catalogue databases stayed untouched. The common checkpoint module has SHA-256 `b72710cf84fd6e907469661dfa4106148d4d1f477c5a9da3402b24ab556fa25b`. [Wave II mathematical results](w2-hail-engine-sol.md)

### P54-Q-Jensen-Opt

- The pinned [v2 worker](../../scripts/phase54_hail_q_jensen_worker.py) SHA-256 is `ec0b64a27ea054526975b034b75dbaf02e57ec2bfb85214e7345694b416e2b78`. W1-Q checker SHA-256 `8426bb69a2fb483481a89ba6c534ce6fb09b73c01744a5a074265e279a274c9c`. The [main manifest](manifests/q-jensen-opt.json) SHA-256 is `6a7a79acd712fd6c1e047466b6833caedfaf48c9768a20371490aac6193fdf5d`. Discovery used SciPy 1.18.1 and NumPy 2.5.5. Exact replays used system Python and the pinned integer/rational checker.
- `jobs/q-jensen-bench` committed cursor 1 at 02:42:36, then resumed from 1 and committed cursor 2 at 02:43:51. Run IDs `4038b9a79d384590872e23cf5442521e` and `7262d50e936942fcaf39eb5989f7ea92`, elapsed 5.29 and 74.48 seconds, peak RSS 50,176 and 136,456 KiB, exits 0. The baseline had 139 rows, depth 4 and ceiling −151 millionths. The novel stage used 89 LP solves and had 23 nonnegative rows. The run and timing receipts are `receipts/w2/q-{baseline,resume}.{log,time}`. Committed status `receipts/w2/q-bench-status.json` SHA-256 `4032fc57e0d44a48713c401bca9c9c1a52aba607431409ae4de441a278aa7998`.
- `jobs/q-jensen-opt` launched at 02:44:43, detached PID `1319512`, run `0af6e24c8fc240c098569de1cb725b3b`, PPID 1 on observation. It committed cursors 1, 2 and 3 at 02:44:48, 02:46:25 and 02:50:27. Independent `receipts/w2/q-observation-{1,2,3}.json` SHA-256 values are `721d78f3450a2bc8f3fc11767d82c76e7258e1317efd2e0e152ef7d9f2398d42`, `f56ca03a0a052c539bf9fe1eaa61979e241f88ab388e781c5fd53fc6bd3a4b10`, and `6981d3a2ad8aade99dbd9f2e349f26cc6a710f7ee2ae2fd162724d161897cc9f`. Cursors 2 and 3 both targeted excess `83/500`. The number of nonnegative rows fell from 23 to 15. `snapshots/q-jensen-w2-checkpoint.sqlite` sealed cursor 2 with 172,032 bytes, integrity `ok` and SHA-256 `f1f54765afaa8f1634d4f2ca4395f62510a505fcc6e5a03327aff40be0f53096`. The baseline export and optimized-mode replay SHA-256 values are `7cd64f478254ff8875a89c9b5444a16322483fcf06189f06111409a3a115394b` and `1a1aa0f58efd676ea04719fc8b653e599c0986107f9035eda2fc866d0aeb8f34`.
- `jobs/q-jensen-refine` launched at 02:51:50, detached PID `1329810`, run `8b5944c8c6bd4f45a85b0dd2ca191ca8`. [Refinement manifest](manifests/q-jensen-refine.json) SHA-256 `6592e33c64f16592b0097a27f1e05628e924fff5e949f68a80d3aab2d7db7106`. At cursor 2, 02:52:06, the 139-row, 16-shell, depth-4 exact cover accepted excess `1631/10000`, ceiling −252 millionths. Cursor 3 tried excess `41/250` and left 6 nonnegative rows, the worst at +210 millionths. `snapshots/q-jensen-refine-w2.sqlite` sealed cursor 3 with 241,664 bytes, integrity `ok` and SHA-256 `e03dcfab5e06f01260629c45401c2db85017001efb6b308186b2e9f64f965077`. [Portable strict improvement](manifests/q-jensen-11631_10000.json) SHA-256 `0d54fe80305e461ec10b4424749c85aca7d823ad5407b006f96260b67891cb76`. `receipts/w2/q-11631-replay.json` SHA-256 `448628e2e7aadde2b36f67860d50e31910a18a875b85ecbc8c10d5321b79ae32`. Hail `-O` and Windows `status`, `export`, and `replay` reproduced the exact result.
- The compact probe `jobs/q-jensen-compact` ran at nice 10 on CPU 4 with 1.5 GiB address space, a 96 MiB file cap and 8 MiB SQLite cap. PID `1340730`, run `89a75773443345d3b07d3a97c63fe027`, 02:57:30 to 02:57:39, cursor `3/3`, exit 0, 9.51 s and 131,176 KiB peak RSS. [Compact manifest](manifests/q-jensen-compact.json) SHA-256 `2c04c9dc395de2c80cd7c9960b1075239ac51011264dd022df9eca1f06f5060d`. At excess `283/2000` the 18-row cover had 320 terms, depth 3, 10-bit maximum normalized weights and ceiling −321 millionths. Excesses `71/500` and `143/1000` had ceilings +508 and +2388. The checkpoint `snapshots/q-jensen-compact-w2.sqlite` has integrity `ok`, SHA-256 `488cd38a5a4533333f93ae352ac373a6f0792f47da321bc33abf7fd1019cfcef`. [Compact export](manifests/q-jensen-compact-283_2000.json) SHA-256 `03cb1265e6b34bc61589c963ee3db06f8cf9ced3e84c954a2bfdaca2de582a5f`; Hail replay SHA-256 `e503bab5a1e4be8002afb1612a52ba3d3dae6df47bf756f93232d69fff6a1f90`. Windows `-O` reproduced the exact bound.
- An isolated checkpoint test observed explicit lock rejection, SIGTERM allowing the active stage to commit at cursor 1, a recorded failure at stage 2, and retry ending with exactly cursors 1 and 2. `receipts/w2/q-checkpoint-edge-cases.json` SHA-256 `8d65215adeb3ddbc8f04bfe88fcd684a654185c6e98e37990cccf111ecaf108b`.
- At 02:59:27 the main and refinement writers were both live under PPID 1 at committed cursors `4/11` and `3/5`. The main stage targeting `17/100` had ceiling +3255 millionths. `receipts/w2/q-jensen-opt-handoff-status.json` and `q-jensen-opt-handoff-process.txt` SHA-256 values `8617f9046919e570866e5235c55556ee0499cc0a19a8b5701c882f3a5ae5d72d` and `6cca93847461222054c86b29452f16843f94d8fc3a7bf03c5dcefc847539e9aa`. The corresponding refinement status and process hashes are `2df4c405409fd82b6fe27e1f7984d0b479a67043371e1aebc390ddf4e802f003` and `c98190c469836909bc717b9783e6c661a0445ca8bbc5400691b251933b6a388e`.
- The refinement run finished at 03:00:38 at `5/5`. Cursor 4 targeted `1651/10000` and left six nonnegative rows, ceiling +566 millionths. Cursor 5 reproduced the accepted compact run, 18 rows and −321 millionths. Final refinement status SHA-256 `ba1c3cdfffb027d321aed776d0b68f69f1ee5caa8007919f80b643998cac910b`. `snapshots/q-jensen-refine-w2-final.sqlite` sealed cursor 5 with 348,160 bytes, integrity `ok`, SHA-256 `9bdb6b8894c2cc22fca583338e268dc608611e05b3c29e7cbe2869694307bf92`. At 03:01:29 the main PID `1319512` remained active. `snapshots/q-jensen-w2-handoff.sqlite` sealed cursor 4 with 372,736 bytes, integrity `ok`, SHA-256 `c9f6312c4dd2755ee7939e25cd332a19d8258ac5cdea9f62051b649eb930c4da`.
- Restarts use the same directory and pinned input bytes. The main and refinement jobs are bounded by nice 10, a single CPU each, BLAS thread caps of 1, 1.5 GiB address space, a 96 MiB file cap, and SQLite caps of 48 MiB and 16 MiB respectively. **Responsible owner:** `W1-Hail` / Phase 55 coordinator (`gpt-6.2-sol`). **Next scheduled inspection:** Wave IV final gate check (and after completion of `jobs/q-jensen-opt`, at least within 24 hours of handoff, to decide whether to promote any new witness above `11631/10000` or switch Hail capacity to `manifests/q-jensen-shell-hail-spec.json` targeting `7/40 = 1.175` and `9/50 = 1.18`).

~~~sh
cd "$HOME/NormalityRuns/phase54"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
worker=w2-code/scripts/phase54_hail_q_jensen_worker.py
runner=jobs/q-sector-opt-venv/bin/python
nice -n 10 taskset -c 0 prlimit --as=1610612736 --fsize=100663296 -- "$runner" -I -B "$worker" run w2-code manifests/q-jensen-opt.json jobs/q-jensen-opt --batches 11
nice -n 10 taskset -c 2 prlimit --as=1610612736 --fsize=100663296 -- "$runner" -I -B "$worker" run w2-code manifests/q-jensen-refine.json jobs/q-jensen-refine --batches 5
~~~

### P54-E-MovingMod

- PID `1319707`, time wrapper PID `1319705`, run `e8624e3ae2f840edac15f5ece9f8c8a4`. The job ran at nice 10 on CPU 1 with a 1 GiB address-space cap, 96 MiB file cap, a 48 MiB SQLite cap, and at most 150,000 simultaneously lifted exponent classes. Launched at 02:45:17 and passed mandatory controls at cursor 1 at 02:45:20. Cursor 9 eliminated the late `(31,−9)` class. Cursor 56 was live at 02:47:57. Final cursor `109/109` committed at 02:48:45. Timed exit 0, elapsed 208.76 s, RSS 112,256 KiB. Discovery worker SHA-256 `fa1a227cfd6c45345aefafc355cf9e7d04487e5b2348b9edec61abcfebc615fd`, preserved under `w2-code/scripts/` on Hail. Worker log SHA-256 `1c0d80a0654cbae7598f57542cff330cf5e820d9b7b730266a5651a21325b5b4`.
- [All 109 committed stages and complete replay tuples](manifests/euler-hail-wave2.json) SHA-256 `9710bc8e27921e69abea934aff835a5ebd41be7c63626a45bafbfcdad4e8d63e`. Hail's `receipts/w2/e-status.json` SHA-256 is `347d9f022c641b23e2f9c164f95e2d0a204bf4201fe3240c0e3c8d2cb83f0e79`. `snapshots/euler-moving-mod-w2.sqlite` sealed cursor 109 with 3,776,512 bytes, integrity `ok`, SHA-256 `50e8c7e8c1a78986937c2757ad6a6f0fdba0dfcc8f3e2c40135e017bb6d5eb91`.
- The first replay encountered a JSON sorting mismatch between numeric and serialized prime keys. The corrected replay compares parsed JSON objects; note that the repository's updated [Replay worker](../../scripts/phase54_hail_euler_worker.py) is replay-only against the completed `109/109` run under discovery worker SHA-256 `fa1a227c...` (and expects the full `euler-hail-wave2.json` stage packet; the standalone closure summary `euler-hail-31-minus9-closure.json` is independently verified by composing its three `stage_9_tuples` against `scripts/phase54_w1_e_astra.py`). The Hail replay verified all 109 stages with exit 0 in 231.65 s, RSS 122,196 KiB. `receipts/w2/e-replay.json` SHA-256 `b45b0b40b0da3e1ed75de1c7386319b9e0c05faea022ffeac904d16bd6fd4e4b`.
- The original Python recurrence independently checked the three closure tuples. [Closure receipt](manifests/euler-hail-31-minus9-closure.json) SHA-256 `9e9cef9007439804a96977e8d9837ad3be84afcd8697dc4c81c4899c33650cca`. [Remaining branch receipt](manifests/euler-hail-7-minus41-partial.json) SHA-256 `053b53f6403c90d7aa20fe20fbd9366d18ec9298d3ba1c8aeca268bde17644f2`. It records the singleton exponent LCM, the common seed index assignment, and both blocked joint lifts.

~~~sh
cd "$HOME/NormalityRuns/phase54"
nice -n 10 taskset -c 1 prlimit --as=1073741824 --fsize=100663296 -- python3 -I -B w2-code/scripts/phase54_hail_euler_worker.py run w2-code manifests/euler-moving-mod-batch.json jobs/e-moving-mod --batches 128
python3 -I -B w2-clean-replay/overlay/phase54_hail_euler_worker.py replay w2-code manifests/euler-moving-mod-batch.json receipts/w2/euler-hail-wave2.json
~~~

### P54-Paired-Log

- [Evaluation manifest](manifests/paired-log-wave2.json) SHA-256 `af13e4625c0022e0aa9b0b50ed65cbe663d448ec0022e92651f4ac308ac12198`. Scorer SHA-256 `bc480c0a9b8b66303c7ababa67a4e8b4bcb131e4d33ac05157daeb00ac70b466`, CLI SHA-256 `b894dfd54e84e534e1818272b59c0295ade987fea4269966f2711e44978f1e6a`, test SHA-256 `a172440f28ea1f8b3afef2564b3fb2e368921225e32f306cbc2f8e202c6addc8`. The detached checkout `w2-clean-replay/base` stayed clean at `7e0812e9` before and after the test. An external import overlay supplied the uncommitted Wave II code.
- The two CLI invocations (`paired-log run` into `$HOME/NormalityRuns/phase54/jobs/paired-log`) committed cursors `2/6` at 02:52:02 and `6/6` at 02:52:05 (run IDs recorded inside `receipts/w2/log-observation-{1,2}.json`). `receipts/w2/log-observation-{1,2}.json` SHA-256 values `611ca594b420d8e43ab4061dd5760c54583c5229c6d8829b05fa94bd150bac8b` and `cbf269e598c5023e36a27a68ba6ab1bd6bc4ffd85ae8aa4e68a58df8dde95bdd`. Start and resume logs SHA-256 `46a0bd7631208d060ddcc3b7e3ee434a8bb805c9b8cecba5e04bf576a23bfe24` and `1e02358ffee747f889a9e0a63f63cb82323be60bb73be1f212321286e2ecbb8e`.
- The sealed `snapshots/paired-log-w2.sqlite` has cursor 6, 1,343,488 bytes, integrity `ok`, SHA-256 `baab0bab06b2b3dfa9cf1f4edabc92d563bdf13797dd2092db4166a722e42e7b`. [Portable export](manifests/paired-log-results.json) SHA-256 `e68016424469bb771c9fbea15c8e9e2d448ba23f7edbebee6113d9b7c2d50e42`. `receipts/w2/log-replay.json` verified all six decisions, SHA-256 `9caa676b8d72eef7dbcae3a2ff6a4e8edaa7873216cfa03d51d30b2fbb42de01`.
- All six new tests passed in 9.363 s on Hail and also passed on Windows. They check the predicate, integrality, bounded evaluation, disjoint word sets, valid and forged replay receipts, and exactly-once committed cursors after resume. Hail `receipts/w2/log-tests.txt` SHA-256 `c1f7b515bf70ac8e72a608aad2ef6e58d2b4f464511de6284148c8c6a4426c86`.
- The existing arithmetic-engine suite derives its repository root from the imported package. The first overlay run failed that repository lookup. The rerun in `w2-regression`, a separate checkout with the scoped source edits, passed all 157 existing tests in 215.495 s. `receipts/w2/engine-regression-retry.txt` SHA-256 `cc37b80451bd047a473f057a2ae17cd6cb16e10ff3aeec6082be310a770b6940`.

~~~sh
root="$HOME/NormalityRuns/phase54"
base="$root/w2-clean-replay/base"
overlay="$root/w2-clean-replay/overlay"
export PYTHONPATH="$overlay:$base/scripts"
export P54_TEST_ENGINE="$base/scripts/arithmetic_research_engine.py"
cd "$root"
python3 -P -B "$P54_TEST_ENGINE" paired-log replay manifests/paired-log-wave2.json receipts/w2/paired-log-results.json
python3 -P -B -m unittest discover -s "$overlay" -p test_phase54_engine_paired_log.py -v
~~~

### Wave II computation audits

- `receipts/w2/p54-q-jensen-11631.audit-manifest.json` SHA-256 `109d449245849567204bf8e85e6fb6c0ed942666c110f5475a3cf6bd7382a027`. Timed replay 8.917 s.
- `receipts/w2/p54-paired-log.audit-manifest.json` SHA-256 `dea3fd4db3e8a0bed2b87843ac9bc3dd4cbcefbec615ef5099eb4c7a5abdf3fd`. Timed replay 2.040 s.
- `receipts/w2/p54-e-moving-mod.audit-manifest.json` SHA-256 `d127c66a898091fd244395d664e5654de7bb03c36c99f009fa2f1f3a4557974c`. Timed replay 231.65 s.
- All three audit records validated with unchanged input hashes. The quadratic and paired-log reruns reproduced the first successful replays byte for byte. The Euler closure also passed the original Python recurrence.

## Wave IV final seal and continuing-run handoff

### `P54-Q-Jensen-Opt` · completed (`11/11`)

- **Final completion:** PID `1319512` (`jobs/q-jensen-opt`) completed all `11/11` manifest stages cleanly at `2026-12-07 03:46:53 UTC` (exit `0`).
- **Final sealed snapshot:** `snapshots/q-jensen-opt-final-11of11.sqlite`, size `1,044,480` bytes, SQLite `PRAGMA integrity_check` = `ok`, SHA-256 `366ee45aee4a3f6c3d3dc693bee34989c125fd512e965362b9174a18af57d3d8`.
- **Notable final cursor finding:** cursor `11` produced an improved compact witness with `319` terms and exact ceiling `−432` millionths (while the strongest certified excess from the Wave II Hail runs remains `1631/10000` in `P54-Q-Jensen-Refine`, superseded mathematically by `W2-Ex-Q`'s 406-row `17/100` exact certificate in `scripts/phase54_w2_ex_q_astra.py`).
- **Active Hail search processes at Wave IV handoff:** `0` running jobs (all 8 Phase 54 batches completed and sealed cleanly; Hail CPUs free for the Wave IV full release gate).

### Justified continuing-run handoff (next phase)

| Batch | Manifest (repository path) | Mathematical target | Resource caps (single-host Hail) | Responsible owner & next check |
| --- | --- | --- | --- | --- |
| `P55-Q-Jensen-Shell` | [`manifests/q-jensen-shell-hail-spec.json`](manifests/q-jensen-shell-hail-spec.json) (SHA-256 `4d2321d8…`) | Push $\beta_2$ beyond `117/100` to `7/40` (`1.175`) and `9/50` (`1.18`) via 64⁷-cell pointwise Jensen + joint sum–difference shells | `nice -n 10`, 1–2 CPUs (`OPENBLAS_NUM_THREADS=1`), `prlimit --as=2G`, SQLite cap 64 MiB | Hail Search Engine owner (`Sol`); inspect within 24 h of Phase 55 start |
| `P55-E-OpenBranches` | [`manifests/euler-w2-hail-batch.json`](manifests/euler-w2-hail-batch.json) | Attack remaining dyadic branch `(7, −41)` (past `287/2` toward `295/2`–`297/2`) and ternary branch `(1, 13)` for $e$ | `nice -n 10`, 1 CPU, `prlimit --as=1G`, max 150,000 lifted exponent classes, SQLite cap 48 MiB | Euler / Hail owner (`Sol` / `Astra`); inspect within 24 h of Phase 55 start |
