# Deploy the Arithmetic Research Explorer

The Explorer serves a browser dashboard and versioned query API for an existing arithmetic research catalogue. Run it on a research host with Python 3.11 or later and SQLite 3.37 or later. The example uses a systemd user service, Bubblewrap for a read-only source mount, and SSH for remote access.

## Prepare the checkout and configuration

Create a dedicated checkout and detach it at the approved engine revision. Check the full commit ID with `git rev-parse HEAD` and confirm that `git status --short` is empty. Check `python3 -B scripts/arithmetic_research_engine.py dashboard --help` at that revision. The Phase 45 dashboard binds to IPv4 loopback internally and takes a `--port` flag.

Choose absolute paths for `CHECKOUT`, `DATA`, `STATE` and `CONFIG`. Use the owner-approved source directory for `DATA`, a separate writable directory for `STATE` and the engine's per-user configuration path for `CONFIG`. Create the state directory with permissions appropriate to the account. Write the following to `${XDG_CONFIG_HOME:-$HOME/.config}/arithmetic-research-engine/config.toml`, substituting the actual paths, loopback IP and port.

```toml
data_dir = "DATA"
state_dir = "STATE"
api_url = "http://LOOPBACK_IP:PORT"
```

The URL makes supported CLI commands use HTTP by default. `--local` selects direct catalogue reads. Keep the request queue disabled with `--no-allow-requests` on the service. The configuration file accepts only the three keys shown above.

## Start the user service

Choose a free IPv4 loopback port. The example assumes Bubblewrap is already available on the host. Its bind mounts give the worker a read-only view of the checkout and source, an isolated temporary directory, and write access to operational state. Use simple absolute paths without whitespace in this example, or apply systemd argument quoting to each path.

Save the following as `${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user/arithmetic-research-explorer.service` and replace the uppercase placeholders.

```ini
[Unit]
Description=Arithmetic Research Explorer

[Service]
Type=exec
WorkingDirectory=CHECKOUT
Environment=ARITHMETIC_ENGINE_ALLOW_REQUESTS=0
UMask=0077
ExecStart=/usr/bin/bwrap --die-with-parent --ro-bind / / --ro-bind DATA DATA --bind STATE STATE --tmpfs /tmp /usr/bin/python3 -B CHECKOUT/scripts/arithmetic_research_engine.py dashboard --dir DATA --port PORT --state-dir STATE --config-file CONFIG --no-allow-requests
Restart=on-failure
RestartSec=2s
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=default.target
```

```sh
systemctl --user daemon-reload
systemctl --user enable --now arithmetic-research-explorer.service
systemctl --user status arithmetic-research-explorer.service
journalctl --user -u arithmetic-research-explorer.service -n 50
loginctl show-user "$(id -un)" -p Linger
```

Confirm that the Python worker's mount table marks the source mount read-only. Check the listening socket with `ss -tlpn` and test the service from a fresh SSH session. A user manager with lingering enabled can start at boot and persist after logout. Where lingering is unavailable, verify the host's logout behavior and record the actual persistence of the service.

## Connect and query

Set `LOOPBACK_IP` to the IPv4 loopback address and use the service port at both ends of the tunnel. Set `RESEARCH_HOST` to an authorized SSH alias. Keep the tunnel open while using the Explorer.

```sh
ssh -N -o ExitOnForwardFailure=yes \
  -L "${LOOPBACK_IP}:${PORT}:${LOOPBACK_IP}:${PORT}" "$RESEARCH_HOST"
```

Open `http://LOOPBACK_IP:PORT/` with the substituted values. The dashboard validates the request authority, so use the service port in both the tunnel and client URL.

Use the repository's shared [agent skill guide](agent-skill.md) for Codex or Claude Code. From a client checkout, set `ARITHMETIC_ENGINE_API_URL` in the session to the forwarded origin, or run the CLI inside the deployed checkout over SSH. The same read-only commands work from either harness.

```sh
python3 -B scripts/arithmetic_research_engine.py catalog
python3 -B scripts/arithmetic_research_engine.py query --open-problem EOP-01 --limit 2
python3 -B scripts/arithmetic_research_engine.py card "$CERT_ID"
python3 -B scripts/arithmetic_research_engine.py export "$CERT_ID" --output "$EXPORT_FILE"
python3 -B scripts/arithmetic_research_engine.py verify "$EXPORT_FILE"
```

Check the Explorer HTML, health response, database catalogue, filtered query, card and one real export with an independent checker replay. The [API reference](query-api.md) describes the routes and filters. Check that health reports `source_read_only: true` and `requests_enabled: false`, and that POSTing to `/api/v1/requests` returns HTTP 403. The first query can spend time building indexes. Record unavailable sources and unfinished evaluations when interpreting query coverage. Compare the source tree's file list, modification times and SHA-256 hashes before and after deployment, and check for SQLite sidecars.

## Operate and upgrade

```sh
systemctl --user stop arithmetic-research-explorer.service
systemctl --user start arithmetic-research-explorer.service
systemctl --user restart arithmetic-research-explorer.service
journalctl --user -u arithmetic-research-explorer.service -f
```

For an upgrade, record the current commit and confirm a clean checkout. Fetch the approved revision and inspect its CLI and configuration schema before stopping the service. Switch only the dedicated checkout with `git checkout --detach "$APPROVED_REVISION"`, start the service, and repeat the smoke checks. For rollback, stop the service, detach at the previously recorded revision, restore any matching user configuration and unit changes, reload the user manager if the unit changed, and start the service. Keep the data directory outside that process and retain certificate exports with their checker and source provenance.
