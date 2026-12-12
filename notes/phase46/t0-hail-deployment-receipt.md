# Phase 46 T0 deployment receipt

Private operational record for the repository owner. Use the [generic deployment guide](../../docs/engine/hail-deployment.md) for public publication.

## T0.1–T0.3 · Host, source and configuration

Deployed on 2026-12-04 as `eldernos` on Hail via the existing `ssh -o BatchMode=yes hail` connection. The service uses `/usr/bin/python3`, which reports Python 3.14.4 and SQLite 3.46.1. Port 8764 was free. No Explorer or production search worker was observed. A separate Lean verification workload was running. The systemd user manager was available and reported degraded due to an unrelated failed Bluetooth OBEX service.

- Checkout `/home/eldernos/arithmetic-research-explorer`. Cloned from origin, detached at `ea21382f7f3ed61f2ece213874ba5a7ee8687b8d`, and verified clean before and after the smoke tests.
- Permanent data `/home/eldernos/NormalitySearch`.
- Operational state `/home/eldernos/.local/state/arithmetic-research-engine`.
- User configuration `/home/eldernos/.config/arithmetic-research-engine/config.toml`. Its three keys are `data_dir`, `state_dir` and `api_url`, with the paths above and `http://127.0.0.1:8764`. The service sets `ARITHMETIC_ENGINE_ALLOW_REQUESTS=0` and passes `--no-allow-requests` because the pinned TOML schema has no request-queue setting.

## T0.4–T0.5 · Service and access

The enabled user unit `arithmetic-research-explorer.service` is installed at `/home/eldernos/.config/systemd/user/arithmetic-research-explorer.service`. The worker has the following engine command.

```sh
/usr/bin/python3 -B /home/eldernos/arithmetic-research-explorer/scripts/arithmetic_research_engine.py \
  dashboard --dir /home/eldernos/NormalitySearch --port 8764 \
  --state-dir /home/eldernos/.local/state/arithmetic-research-engine \
  --config-file /home/eldernos/.config/arithmetic-research-engine/config.toml \
  --no-allow-requests
```

At this pin, `dashboard` binds to IPv4 loopback internally. The user manager's `ReadOnlyPaths` probe left the source writable in the transient unit's mount table, so the installed unit runs the engine under the host's existing Bubblewrap. The running worker's mount table showed the production directory mounted `ro`, the operational directory mounted `rw` and a private writable `/tmp`. The unit uses `Restart=on-failure` with a two-second delay and journals stdout and stderr.

Subsequent SSH sessions saw `enabled`, `active`, zero automatic restarts and a sole Explorer listener on `127.0.0.1:8764`. `loginctl show-user eldernos -p Linger` returned `Linger=yes` before installation. The process remained active after the installation session exited. A reboot was outside the verification window.

The exact tunnel command below was tested from Windows. The local SSH configuration had `GatewayPorts no`, and the forward appeared on IPv4 and IPv6 loopback only. The Explorer HTML and health response loaded through the browser URL `http://127.0.0.1:8764/`, as verified with HTTP requests from Windows. The tunnel is opened per client session.

```sh
ssh -N -L 8764:127.0.0.1:8764 hail
```

Once the browser URL is open, the first data-bearing overview can take longer than the initial HTML request. For unattended tunnel setup, add `-o ExitOnForwardFailure=yes`.

## T0.6 · Codex and Claude Code

The `.agents/skills/arithmetic-research-engine/SKILL.md` and `.claude/skills/arithmetic-research-engine/SKILL.md` files are byte-identical within the deployed checkout and within the Windows repository worktree. The pinned and local Git blobs both have ID `ac132329fc2421b62a09c101caa3cd5ebf6faf46`. Hail's LF files have SHA-256 `64f54d67086b1e2984ba470e57f5ee96982b9cbc008325673619f69d1d8198a3`. The Windows worktree uses CRLF for both files.

In Codex, load `$arithmetic-research-engine` from the repository. In a trusted Claude Code project, load `/arithmetic-research-engine`. Agents on Hail use the same persistent engine configuration and CLI from the dedicated checkout. From a Windows agent, use either of the following verified routes.

```powershell
ssh -o BatchMode=yes hail 'cd ~/arithmetic-research-explorer && /usr/bin/python3 -B scripts/arithmetic_research_engine.py catalog'
ssh -o BatchMode=yes hail 'cd ~/arithmetic-research-explorer && /usr/bin/python3 -B scripts/arithmetic_research_engine.py query --theorem-family GF-235 --limit 1'
```

Alternatively, start the tunnel in a separate terminal. From the Windows repository root, set the API URL for the current shell.

```powershell
$env:ARITHMETIC_ENGINE_API_URL = 'http://127.0.0.1:8764'
python -B scripts/arithmetic_research_engine.py catalog
python -B scripts/arithmetic_research_engine.py query --theorem-family GF-235 --limit 1
```

This Codex session tested the remote SSH query and the tunneled Windows CLI query. Both returned 58,200 matches for `GF-235` and the same first catalogue ID. The owner kept Claude Code workspace trust unset, so the interactive Claude Code smoke test remains pending. Its manifest and documented read-only connection routes are present.

## T0.7 · Production smoke tests

- `GET /` returned HTTP 200 with 2,543 bytes of Explorer HTML and the page title `Arithmetic Research Explorer`. `GET /api/v1/health` returned HTTP 200 with `api_version: 1`, `source_read_only: true` and `requests_enabled: false`.
- `GET /api/v1/databases` returned HTTP 200 in 35.65 seconds on its first production read. CLI `catalog` agreed with HTTP across all five top-level databases. `GET /api/v1/certificates?limit=5` returned HTTP 200 in 0.115 seconds once indexed. `GET /api/v1/problems` returned HTTP 200 in 1.206 seconds and listed 12 external problem identifiers.
- `GET /api/v1/explorer/overview` exceeded the first client's 60-second timeout while building the projection. A later request returned HTTP 200 in 2.661 seconds and reported 61,065 certificate rows and six jobs.
- CLI `query` returned 34,191 rows for `BC-09`. The exact inclusive margin threshold `88` returned one row under both `BC-09` and `ln 2`. The threshold 88 + 10⁻⁴⁰ returned zero. HTTP and CLI agreed for `GF-235` (58,200 rows) and `EOP-01` (a recognized filter with zero linked rows). Concurrent theorem, problem and health requests succeeded. The Explorer overview reported zero active search jobs during the smoke test.
- CLI `card` returned JSON and Markdown for catalogue ID `0000a5ce1c6fb56b8265a26844ceac70bebb9468144a9f941360529f062292fd`. The versioned API card agreed with the CLI, and the Explorer card projection loaded. CLI and HTTP export produced identical JSON.
- The exported `rational-log` certificate replayed with `status: verified` and `compatible: true`. Its certificate ID is `d28513eca2362c726c94f82cd72633af5a45a1e33e1c87ede9b0e862fc659cf9`. Recorded source revision `9a22456fdad3d39dd9ec19500dc11494a24fa9d7` had `dirty_scripts: false`. The recorded checker was `a83fc68f288ec3c44918269649a9623f5503f95102d765c0973a44b14071ef2d`, and the active checker was `a2d906edcd09bfd3dea56e305feb5490620bd5578410b34596bafe717e6f8b4d`. The replay receipt and export are under the operational state's `phase46-t0/` directory.
- `POST /api/v1/requests` with an empty JSON object returned HTTP 403 and `request queue requires explicit permission`.

All five catalogue sources were readable schema-2 legacy databases. The API reported zero unreadable rows and zero current-schema incomplete evaluation rows for each. The job statuses separately record interrupted search and unevaluated legacy work.

| Source | Bytes | Certificate rows | Job status |
| --- | ---: | ---: | --- |
| `ln2-grind.sqlite` | 298,409,984 | 14,931 | Completed at 1,071,612 of 1,071,612 work units |
| `log-multi.sqlite` | 600,330,240 | 43,264 | Interrupted at 29,504 of 691,866 work units. A work unit exceeded its certificate output byte budget. |
| `mixed-clocks.sqlite` | 1,478,656 | 800 | Completed at 800 of 800 work units |
| `smoke.sqlite` | 253,952 | 24 | Two jobs completed at 14 of 14 and 10 of 10 work units |
| `theta-order3.sqlite` | 3,670,016 | 2,046 | Domain enumerated at 2,048 of 2,048 work units, with evaluation unfinished |

The production tree also held these 12 regular files.

- Reports `ln2-grind-report.json`, `log-multi-report.json`, `mixed-clocks-report.json`, `theta-order3-report.json`.
- Configurations `configs/log-multi.json`, `configs/mixed-clocks.json`, `configs/theta-order3.json`.
- Logs `logs/ln2-grind.log`, `logs/log-multi.log`, `logs/mixed-clocks.log`, `logs/theta-order3.log`.
- Snapshot `snapshots/ln2-grind-1796327867.sqlite`. The Explorer catalogue scans the top-level data directory.

The recursive source manifests match byte-for-byte. They cover 17 files and four directories including the root, and record names, sizes, nanosecond mtimes and ctimes, modes, inodes and file SHA-256 hashes. Neither scan found a `-wal` or `-shm` file. Production files were read from the read-only service mount and hashed in place with `O_NOATIME`. The manifest SHA-256 is `c71afd5b9a1206c81004760b9a44874db3b4f231d27fc711f8ef2964c93bcad7`. The manifests are `source-before.json` and `source-after.json` under the operational state's `phase46-t0/` directory.

After the smoke tests, systemd reported 1,078,181,888 bytes of current service memory, a peak of 1,360,965,632 bytes and 92.05 seconds of cumulative CPU time. After the first successful overview, the Python worker's RSS was 987,872 KiB, with a 34.3% lifetime CPU average at 260 seconds of elapsed runtime. Cold indexing and projection account for part of the observed usage.

## T0.8 · Operations

Run the following on Hail as the service owner.

```sh
systemctl --user status arithmetic-research-explorer.service
systemctl --user start arithmetic-research-explorer.service
systemctl --user stop arithmetic-research-explorer.service
systemctl --user restart arithmetic-research-explorer.service
journalctl --user -u arithmetic-research-explorer.service -n 50 --no-pager
journalctl --user -u arithmetic-research-explorer.service -f
```

Use a full approved commit ID. Before stopping the service, inspect the incoming CLI and config schema and check whether any unit change is required.

```sh
cd "$HOME/arithmetic-research-explorer"
test -z "$(git status --short)" || exit 1
previous=$(git rev-parse HEAD) || exit 1
printf 'Rollback revision: %s\n' "$previous"
git fetch origin "$APPROVED_REVISION" || exit 1
test "$(git rev-parse FETCH_HEAD)" = "$APPROVED_REVISION" || exit 1
systemctl --user stop arithmetic-research-explorer.service || exit 1
git checkout --detach "$APPROVED_REVISION" || exit 1
systemctl --user start arithmetic-research-explorer.service
```

Repeat the smoke tests after upgrading. To roll back to the Phase 45 deployment, use the following commands. For later upgrades, substitute the previously recorded rollback revision. Restore the matching configuration and unit first if they changed, and run `systemctl --user daemon-reload` if the unit changed.

```sh
cd "$HOME/arithmetic-research-explorer"
systemctl --user stop arithmetic-research-explorer.service || exit 1
git checkout --detach ea21382f7f3ed61f2ece213874ba5a7ee8687b8d || exit 1
systemctl --user start arithmetic-research-explorer.service
```

Certificate rows are finite observations. Interpret the recorded status, source revision and checker within each certificate's stated scope. Cross-provider AI review is not independent human peer review.
