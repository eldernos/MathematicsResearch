"""Reconcile the frozen Phase 98 dispatch. Supply a snapshot directory after integration."""
from collections import Counter
from functools import cache
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
import tomllib

ROOT = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parents[3]
BASE = "41e913791ff21c9ea9ff67cb8a41439a82d9032d"
PIN = "4aa99099e89dfc9a109f5653dfc657f9c062e5ced9c3331cca4b95d699f97205"
DEEP = {666, 674, 680, 684, 685, 687, 694, 695, 697, 703, 704, 705, 706}
ORDER = ("lean", "lean+paper", "paper", "computation")


class Invalid(ValueError):
    pass


def require(condition, reason):
    if not condition:
        raise Invalid(reason)


@cache
def source(path):
    return (ROOT / path).read_text(encoding="utf-8")


def fingerprint(paths):
    h = sha256()
    for path in sorted(set(paths)):
        h.update(path.encode() + b"\0" + sha256(source(path).encode()).digest())
    return h.hexdigest()


def load():
    files = [p.relative_to(ROOT).as_posix() for p in (ROOT / "docs/registry").glob("*.toml")]
    rows = {}
    locations = {}
    for f in sorted(files):
        for number, line in enumerate(lines(f), 1):
            m = re.fullmatch(r'id = "([A-Z]+-[0-9]+)"', line)
            if m:
                locations[m[1]] = f"{f}:{number}"
        for row in tomllib.loads(source(f)).get("result", []):
            key = row["id"]
            require(key not in rows, "duplicate id " + key)
            rows[key] = row
    phases = {}
    for p in tomllib.loads(source("docs/data/phases.toml"))["phase"]:
        for key in p.get("results", []):
            require(key not in phases, "duplicate phase " + key)
            phases[key] = p["key"]
    require(rows.keys() == phases.keys(), "phase join")
    manifest = json.loads(source("docs/data/declarations.json"))
    index = {d["name"]: d for d in manifest}
    require(len(index) == len(manifest), "duplicate declaration")
    require(rows.keys() == locations.keys(), "registry locators")
    return files, rows, phases, index, locations


@cache
def lines(path):
    return source(path).splitlines()


def resolve(index, name):
    require(name in index, "missing declaration")
    d = index[name]
    body = lines(d["file"])
    a, b = d["line"], d["endLine"]
    require(d["module"].replace(".", "/") + ".lean" == d["file"]
            and d["module"].startswith("NormalityChecker.")
            and d["kind"] in {"lemma", "theorem"}
            and 1 <= a <= b <= len(body)
            and d["label"] in body[a - 1], "stale locator " + name)
    return d


def signature(d):
    body = lines(d["file"])[d["line"] - 1:d["endLine"]]
    return " ".join(" ".join(body).split()).split(":= by")[0]


def check_revision(revision, digest):
    require((revision, digest) == (BASE, PIN), "wrong source revision")


def check_bridge(row, sig):
    require("(htaper :" in sig and "UpperTaperTestHypothesis" in sig,
            "missing hypothesis")
    require(row["status"] == "lean+paper" and re.search(r"\bconditional\b", row["statement"], re.I),
            "unconditional promotion")


def check_finite(row):
    require(row.get("computation") and
            set(row["quantifiers"]) <= {"finite-range", "moving-window"},
            "finite-only overclaim")


def reject(label, fn, *args):
    try:
        fn(*args)
    except Invalid as error:
        if str(error) == label:
            print("rejected", label)
            return
        raise
    raise Invalid("control accepted " + label)


def queue(row):
    if row["id"] in {f"GF-{n}" for n in DEEP}:
        return "statement"
    # Routing cues only. The scope can mention a limit just to exclude it.
    s = row["scope"] + " " + " ".join(row.get("inputs", []))
    tags = [key for key, pattern in (
        ("premise", "condition|hypoth|assum|conjectur|external input"),
        ("construction", "select|construct|diagonal|computab|algorithm|complexity"),
        ("limit", "asymptot|infinite|converg|limsup|liminf|analytic|density|decay"),
        ("finite", "certificate|finite|enumerat|computational"),
    ) if re.search(pattern, s, re.I)]
    return "structural/" + ("+".join(tags) or "other")


def main():
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    files, rows, phases, index, locations = load()
    audit = source("Audit.lean")
    for token in ("let permitted := [``propext, ``Classical.choice, ``Quot.sound]",
                  "origin.any (`NormalityChecker |>.isPrefixOf ·)",
                  "let axioms ← collectAxioms decl", "!permitted.contains a",
                  "throwError \"{decl} depends on unexpected axioms"):
        require(token in audit, "audit changed")
    integrated = set(re.findall(r"`(NormalityChecker\.\w+)",
                                audit.split("let integrated := #[")[1].split("]")[0]))
    refs = {}
    for key, row in rows.items():
        require(row["status"] in ORDER, "unexpected status")
        names = row.get("lean", [])
        require(names or row["status"] not in ORDER[:2], "no Lean core " + key)
        refs[key] = [resolve(index, n) for n in names]
        require(row["proof"] and all((ROOT / p.split("#")[0]).is_file()
                                    for p in row["proof"]), "missing proof " + key)
        if row["status"] == "computation":
            check_finite(row)
    src = {d["file"] for ds in refs.values() for d in ds}
    meta = ["docs/data/phases.toml", "docs/data/declarations.json", "Audit.lean"]
    digest = fingerprint(files + meta + list(src))
    check_revision(BASE, digest)
    print("dispatch", BASE)
    print("input fingerprint", digest)
    print("registry", fingerprint(files))
    for path in meta:
        print(path, sha256(source(path).encode()).hexdigest())
    print("referenced sources", len(src), fingerprint(src))
    print("records", len(rows), "manifest", len(index), "integrated modules", len(integrated))
    print("status rows with_lean references distinct integrated_references principal")
    for status in ORDER:
        keys = [k for k, r in rows.items() if r["status"] == status]
        ds = [d for k in keys for d in refs[k]]
        print(status, len(keys), sum(bool(refs[k]) for k in keys), len(ds),
              len({d["name"] for d in ds}), sum(d["module"] in integrated for d in ds),
              sum(bool(rows[k].get("principal")) for k in keys))
    for i in range(93, 98):
        c = Counter(rows[k]["status"] for k, p in phases.items() if p == f"phase-{i}")
        print(i, *(c[s] for s in ORDER))
    mixed = [r for r in rows.values() if r["status"] == "lean+paper"]
    require({r["id"] for r in mixed if phases[r["id"]] in
             {f"phase-{i}" for i in range(93, 98)}} == {f"GF-{n}" for n in DEEP},
            "statement queue")
    print("mixed rows with inputs", sum(bool(r.get("inputs")) for r in mixed))
    print("paper support", *(k for k in rows if rows[k]["status"] == "paper" and refs[k]))
    def bridge(key):
        d, = [d for d in refs[key] if "twoSided" in d["name"]]
        sig = signature(d)
        check_bridge(rows[key], sig)
        return d, sig

    bridge("GF-684")
    key = "GF-694"
    d, sig = bridge(key)
    require("(lit : LiteralBranch U)" in sig, "missing literal branch")
    stripped = sig[:sig.index("(htaper :")] + sig[sig.index("{U : DescriptionMachine}"):]
    reject("missing hypothesis", check_bridge, rows[key], stripped)
    reject("wrong source revision", check_revision, BASE, "0" * 64)
    reject("missing declaration", resolve, {n: v for n, v in index.items()
                                            if n != d["name"]}, d["name"])
    reject("finite-only overclaim", check_finite, dict(rows["CC-27"], quantifiers=["limit-law"]))
    reject("unconditional promotion", check_bridge,
           dict(rows[key], statement=rows[key]["statement"].replace("conditional", "unconditional")), sig)
    routes = Counter(tag for r in mixed for tag in queue(r).split("/")[-1].split("+"))
    print("mixed route counts", *[f"{k}={v}" for k, v in sorted(routes.items())])
    print("id | phase | status | registry | proof entry | first Lean locator | references | route")
    for k, r in rows.items():
        loc = "-"
        if refs[k]:
            d = refs[k][0]
            loc = f'{d["file"]}:{d["line"]} {d["name"]}'
        route = queue(r) if r["status"] == "lean+paper" else "-"
        print(k, phases[k], r["status"], locations[k], r["proof"][0], loc, len(refs[k]), route, sep=" | ")


if __name__ == "__main__":
    main()
