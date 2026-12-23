"""Build an offline site from a clean, detached copy of HEAD, outside the worktree."""
import argparse
import hashlib
import html
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import tomllib

import portal
import site_families


def landing(repo, site, revision):
    entries = []
    barriers = {b["id"]: site_families.barrier_path(b["id"]) for b in site_families.load_barriers()[1]}
    for path in sorted((repo / "papers").glob("candidate-*/metadata.toml")):
        ids = tomllib.loads(path.read_text(encoding="utf-8"))["registry_ids"]
        links = []
        for rid in ids:
            target = barriers.get(rid, f"results/{rid.lower()}/index.html")
            local, _, anchor = target.partition("#")
            if (not (portal.ID_RE.fullmatch(rid) or rid in barriers) or not (site / local).is_file()
                    or (anchor and f'id="{anchor}"' not in (site / local).read_text(encoding="utf-8"))):
                raise ValueError(f"Missing result {rid}")
            links.append(f'<a href="{target}">{html.escape(rid)}</a>')
        if not links:
            raise ValueError(f"No evidence for {path.parent.name}")
        entries.append(f'<li>{html.escape(path.parent.name)} · {", ".join(links)}</li>')
    return f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Offline result reader</title><link rel="stylesheet" href="style.css">
<main class="wrap"><h1>Offline result reader</h1>
<p><a href="reader/index.html">Search results offline</a> · <a href="groups/index.html">Browse subjects</a>
 · <a href="index.html">Site home</a> · <a href="manifest.json">File checksums</a></p>
<p>Read summaries, full statements and proof guides locally. The general site search, GitHub sources and
external publications need a connection. Source revision <a href="{portal.REPO}/commit/{revision}">{revision[:12]}</a>.</p>
<h2>Recent results</h2>
<p><a href="results/cc-79/index.html">Binary returns</a> · <a href="results/gf-618/index.html">Natural order</a>
 · <a href="results/gf-624/index.html">Sparse prime permutations</a> · <a href="results/ls-71/index.html">A normal square</a>
 · <a href="papers/index.html#public-records">Posted papers</a></p>
<h2>Evidence by candidate edition</h2>
<p>Each identifier opens a result or barrier with its evidence links where available.</p>
<ul>{"".join(entries)}</ul></main></html>
"""


def export(parent):
    parent = parent.resolve()
    root = portal.ROOT.resolve()
    if parent.is_relative_to(root):
        raise ValueError("Choose an output parent outside the checkout")
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    destination = parent / ("reader-" + revision)
    if destination.exists():
        raise FileExistsError(destination)
    parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=parent) as tmp:
        repo, site = Path(tmp) / "repo", Path(tmp) / "site"
        subprocess.run(["git", "clone", "--quiet", "--shared", "--no-checkout", str(root), str(repo)], check=True)
        subprocess.run(["git", "checkout", "--quiet", "--detach", revision], cwd=repo, check=True)
        subprocess.run([sys.executable, "scripts/site.py", "build", "--strict", "--out", str(site),
                        "--source-ref", revision], cwd=repo, check=True)
        for path in site.rglob("*.html"):
            text = path.read_text(encoding="utf-8")
            for kind in ("blob", "tree"):
                prefix = f"{portal.REPO}/{kind}/"
                text = text.replace(prefix + "main/", prefix + revision + "/")
            path.write_text(text, encoding="utf-8", newline="\n")
        subprocess.run([sys.executable, "scripts/site_acceptance.py", str(site), "--ref", revision],
                       cwd=repo, check=True)
        entry = "open.html"
        (site / entry).write_text(landing(repo, site, revision), encoding="utf-8", newline="\n")
        hashes = {p.relative_to(site).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                  for p in sorted(site.rglob("*")) if p.is_file()}
        manifest = dict(schema=1, commit=revision, entry=entry, sha256=hashes)
        (site / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n",
                                           encoding="utf-8", newline="\n")
        site.rename(destination)
    return destination / entry


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="Parent directory outside this checkout")
    print(export(parser.parse_args().out))
