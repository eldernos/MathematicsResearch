# Arithmetic research engine skill

The skill lets an agent look up exact arithmetic evidence, identify missing hypotheses, export a certificate, and replay it with the repository's checker. Queries are safe to run against owner-configured research data. The optional request queue requires the owner's explicit permission.

## Discovery

- **Codex.** Open the repository or a subdirectory in Codex. The repository search walks from the session working directory up to the Git root and checks `.agents/skills/` at each level. The root entry is `.agents/skills/arithmetic-research-engine/SKILL.md`. Reference `$arithmetic-research-engine` in a prompt or select the skill by name. [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)
- **Claude Code.** Start Claude Code in the checkout or one of its subdirectories. It searches `.claude/skills/` in those directories up to the checkout root. The project entry is `.claude/skills/arithmetic-research-engine/SKILL.md`. Invoke `/arithmetic-research-engine` after accepting workspace trust if prompted. Managed settings and higher-priority skills with the same name can affect selection. [Claude Code skills](https://code.claude.com/docs/en/skills#load-skills-in-monorepos-and-subdirectories)
- Both manifests are regular files with identical content. Commit both when updating the skill. The regression suite checks both discovery locations, frontmatter and reference paths. For a harness that lacks skill discovery, read either manifest directly and run the same commands from the repository root.

## Configure a data source

Use Python 3.11 or newer, with SQLite 3.37 or newer. The shared CLI accepts `--data-dir`, `--api-url`, `--state-dir` and `--config-file`. Each setting resolves in this order.

1. CLI flag.
2. Environment variable.
3. Optional TOML config. Select it with `--config-file` or `ARITHMETIC_ENGINE_CONFIG`. If neither is set, the engine checks `$XDG_CONFIG_HOME/arithmetic-research-engine/config.toml`, with `~/.config` as the default config home.
4. Safe default.

The settings are `data_dir` (`ARITHMETIC_ENGINE_DATA_DIR`, default `~/NormalitySearch`), `api_url` (`ARITHMETIC_ENGINE_API_URL`, default `http://127.0.0.1:8764`), and `state_dir` (`ARITHMETIC_ENGINE_STATE_DIR`, default `$XDG_STATE_HOME/arithmetic-research-engine` with `~/.local/state` as the default state home). Explicitly setting the API URL makes the CLI use HTTP. Otherwise the CLI reads local files. `--local` explicitly selects local files. Listener address and port are set by `api-serve --host` and `--port`.

```toml
data_dir = "~/NormalitySearch"
state_dir = "~/.local/state/arithmetic-research-engine"
```

`~` uses the current account's home directory. TOML-relative paths resolve from the config file's directory. CLI-relative paths and environment-relative paths resolve from the current working directory. Use forward slashes in TOML paths on Windows. Values in TOML support the tilde form above. For shell variables, interpolate in the shell before passing the value.

### Linux and macOS with bash or zsh

```sh
export ARITHMETIC_ENGINE_DATA_DIR="$HOME/NormalitySearch"
python3 scripts/arithmetic_research_engine.py catalog
python3 scripts/arithmetic_research_engine.py query --target-constant "ln 2" --min-margin 1/16
```

### Windows with PowerShell

```powershell
$env:ARITHMETIC_ENGINE_DATA_DIR = Join-Path $HOME 'NormalitySearch'
python scripts/arithmetic_research_engine.py catalog
python scripts/arithmetic_research_engine.py query --target-constant 'ln 2' --min-margin 1/16
```

Use `py -3` in place of `python` on Windows if the Python launcher is the available command. On a remote research host, use its own data directory or an owner-approved SSH tunnel to a loopback listener. For example, `ssh -N -L 127.0.0.1:8764:127.0.0.1:8764 HOST` exposes a session on the SSH host through local loopback. Set `ARITHMETIC_ENGINE_API_URL` to `http://127.0.0.1:8764` in the client shell. Use a separate local port only if the service accepts that forwarded Host authority.

## Evaluate the evidence

Use `catalog` first to identify absent and unavailable databases. A successful query covers the available databases in that response. Follow its cursor to collect additional pages, then inspect a result with `card ID --format markdown`. Read the exact result scope and preserve the mathematical evidence label, including distinctions among finite certificates, paper proofs, Lean-supported paper proofs and kernel-verified statements.

The card lists recorded missing hypotheses. A null entry means the field was absent from the source. An empty list means the source recorded no missing hypothesis for that result's scope. Incomplete evaluation receipts explain which computations were skipped or failed. Use `jobs` for legacy deferred evaluations and aggregate reasons when older rows lack standalone inputs. Exhausted domain enumeration and finished mathematical evaluation are separate facts.

Export the chosen certificate to a fresh file, share the original JSON with the checker source revision, and run `verify` against the recorded checker. The export carries the exact input, result, replay command and original source record. A successful replay reports both the active and recorded checker hashes, the recorded revision and whether compatibility mode was used. An incompatible source fingerprint requires a checkout with that checker. Preserve each open obligation, and report finite digit statistics at the measured range.

## Submit a bounded proposal

The owner must expressly authorize the search and enable requests with `--allow-requests` or `ARITHMETIC_ENGINE_ALLOW_REQUESTS=1` on the interface handling the request. Use `request-submit REQUEST.json` and `request-list`. These commands publish and read receipts under the operational state directory. The query service performs no search execution. Owner-operated jobs and snapshot ingestion use separately authorized working databases. [API routes, filters, and request format](query-api.md)

For a separately authorized working database, the owner can use `retry-incomplete` to revisit recorded evaluation receipts. Its options include `--max-half-period` for theta re-evaluation. Check `retry-incomplete --help` for its options, which differ from those of `run`.
