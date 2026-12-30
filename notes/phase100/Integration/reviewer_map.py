"""Export the evidence added since a pinned base, without modifying the checkout."""
import argparse
import json
import re
import runpy
import tomllib
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote

inventory = runpy.run_path(str(Path(__file__).with_name("inventory.py")))
MAIN, git, indexed = (inventory[k] for k in ("MAIN", "git", "indexed"))


def catalogue(pin, files):
    rows = []
    for f in sorted(files):
        if f.startswith("docs/registry/") and f.endswith(".toml"):
            rows.extend(tomllib.loads(git("show", pin + ":" + f)).get("result", []))
    return indexed(rows)


def page_order(filename):
    """Chronological phase numbers, alphabetical module names."""
    stem = Path(filename).stem
    if stem.startswith("phase-"):
        return (0, int(stem.removeprefix("phase-")))
    return (1, stem)


def render(base, pin):
    files = set(git("ls-tree", "-r", "--name-only", pin).splitlines())
    before = set(git("ls-tree", "-r", "--name-only", base).splitlines())
    old, new = catalogue(base, before), catalogue(pin, files)
    if old.keys() - new.keys():
        raise ValueError("missing permanent results")
    phase_data = tomllib.loads(git("show", pin + ":docs/data/phases.toml"))["phase"]
    phase = {r: p["number"] for p in phase_data if "number" in p for r in p.get("results", [])}
    manifest = ":docs/data/declarations.json"
    declarations = {d["name"]: d for d in json.loads(git("show", pin + manifest))}
    existing = {d["name"] for d in json.loads(git("show", base + manifest))}
    url = f"https://github.com/eldernos/MathematicsResearch/blob/{pin}/"
    lines = {}

    def link(label, path):
        file, _, anchor = path.partition("#")
        if file not in files:
            raise ValueError(f"absent at {pin}: {file}")
        return f"[{label}]({url}{quote(file)}" + ("#" + quote(anchor) if anchor else "") + ")"

    def lean(name):
        d = declarations[name]
        file, line = d["file"], d["line"]
        if file not in lines:
            lines[file] = git("show", pin + ":" + file).splitlines()
        if not 1 <= line <= d["endLine"] <= len(lines[file]):
            raise ValueError(f"invalid source span for {name}")
        return link(f"`{name}`", file + "#L" + str(line))

    pages = defaultdict(list)
    added = sorted(new.keys() - old.keys(), key=lambda k: (phase[k], k.split("-")[0], int(k.split("-")[1])))
    for rid in added:
        row = new[rid]
        page = pages[f"phase-{phase[rid]}.md"]
        page.append(f"## {rid} · {row['title']}\n")
        page.append(f"Evidence **{row['status']}**\n")
        if row.get("blurb"):
            page.append(row["blurb"] + "\n")
        for key, label in (("proof", "Proof"), ("computation", "Finite check")):
            for n, path in enumerate(row.get(key, []), 1):
                page.append("- " + link(f"{label} {n}", path))
        page.extend("- " + lean(name) for name in row.get("lean", []))
        page.append("")
    for name in sorted(declarations.keys() - existing):
        d = declarations[name]
        pages["lean-" + d["module"].split(".")[-1] + ".md"].append("- " + lean(name))
    receipt_only = git("diff", "--name-only", pin + "^", pin) == "reviews/phase100/Verification.md"
    proof = git("rev-parse", pin + "^") if receipt_only else pin
    role = "Receipt R" if receipt_only else "Research tip"
    counts = git("rev-list", "--left-right", "--count", base + "..." + pin).split()
    index = ["# Reviewer map", "", f"Base `{base}`", "", f"{role} `{pin}`", "",
             f"Commits unique to the base and tip respectively: {counts[0]} and {counts[1]}.",
             f"Changed paths between the two trees: {len(git('diff', '--name-only', base, pin).splitlines())}.", "",
             f"{len(added)} added results and {len(declarations.keys() - existing)} added public theorems and lemmas.",
             "Source links need network access. Each link names the exact revision used here.", "",
             "## Reproduce the checks", "", "Use a full-history clone with the release tags and pinned Lean toolchain.", "",
             "```sh", f"git switch --detach {proof}", "python3 scripts/lean_units.py check",
             "VERIFY_JOBS=6 bash scripts/verify.sh --tier full --no-cache",
             f"bash scripts/owner_replay.sh --expected-rev {proof} --run-negative-fixtures",
             "python3 -B -m unittest discover -s scripts -p 'test_*.py'", "```", "",
             "For exact verification pins, use the linked phase receipts.", "", "## Results by phase", ""]
    for group in ("phase-", "lean-"):
        if group == "lean-":
            index.extend(["", "## New Lean declarations by module", ""])
        for filename in sorted((k for k in pages if k.startswith(group)), key=page_order):
            label = filename[len(group):-3]
            item = f"- [{label}]({quote(filename)})"
            receipt = f"reviews/phase{label}/Verification.md"
            if group == "phase-" and receipt in files:
                item += " · " + link("Verification receipt", receipt)
            index.append(item)
    for filename, content in pages.items():
        if not re.fullmatch(r"[\w.-]+", filename):
            raise ValueError(filename)
        yield filename, "\n".join(["[Reviewer map](README.md)", "", f"# {filename[:-3]}", "", *content]) + "\n"
    yield "README.md", "\n".join(index) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tip")
    parser.add_argument("out", type=Path)
    parser.add_argument("--base", default=MAIN)
    args = parser.parse_args()

    def resolve(ref):
        return git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}")

    content = dict(render(resolve(args.base), resolve(args.tip)))
    args.out.mkdir(parents=True, exist_ok=False)
    for path, body in content.items():
        (args.out / path).write_text(body, encoding="utf-8", newline="\n")
    print(f"Exported {len(content)} reviewer pages.")
