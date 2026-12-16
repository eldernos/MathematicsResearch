#!/usr/bin/env python3
"""Refresh and check the source lock of the offline proof index.

The proof index (scripts/arithmetic_engine/proof_index.py) refuses to build
unless every indexed source agrees with docs/engine/proof/sources.json.  This
tool recomputes that manifest from the Git objects of a committed input
snapshot S, reports every change against the current lock, writes the lock
files for pin S, and checks a checkout against a lock.

It uses the standard library and Git only (Python 3.11 or newer).  It never
imports the engine, never reads private rulebooks and never contacts a network
service.  Digests follow the engine exactly: file digests are SHA-256 of the
bytes with CRLF replaced by LF, and the notes digest is SHA-256 of the compact
sorted-key ASCII JSON encoding of the map from sorted note paths to file
digests.

Commands (run from any directory; REPO is the project checkout):

  plan    REPO S                 report the changes a refresh to pin S makes
  apply   REPO S --out DIR       write refreshed lock files under DIR
  apply   REPO S --write         rewrite the lock files in REPO in place
  check   REPO [--snapshot S]    verify a checkout against its lock
          [--baseline REV] [--only-lock-diff]

A refresh never alters the private allowlist, the rule statements, the notes
or any indexed source.  Exit status 0 means success, 1 a rejected check and
2 a usage or environment error.
"""
import argparse
import difflib
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tomllib

LOCK = "docs/engine/proof/sources.json"
RULES = "docs/engine/proof/rules.json"
README = "docs/engine/proof/README.md"
ENGINE = "scripts/arithmetic_engine/proof_index.py"
TEST = "scripts/test_proof_index.py"
LOCK_FILES = (LOCK, RULES, README, ENGINE, TEST)
KINDS = ("result", "barrier", "expansion", "constant", "occurrence", "family", "problem")
COUNT_KEYS = ("barrier", "constant", "declaration", "expansion", "family", "note",
              "occurrence", "problem", "result")
# Permanent benchmark memberships.  A refresh may not change these counts.
FIXED = {"constant": 50, "family": 27, "occurrence": 28, "problem": 15}
DECLARATIONS = "docs/data/declarations.json"
FAMILY_FILE = re.compile(r"docs/registry/[A-Z]{2}\.toml")
HEX40 = re.compile(r"[0-9a-f]{40}")
HEX64 = re.compile(r"[0-9a-f]{64}")
PIN_LINE = re.compile(r'^PIN = "([0-9a-f]{40})"$', re.M)
README_PIN = re.compile(r"source digest manifest at ([0-9a-f]{40})\.")
TEST_COUNTS = re.compile(
    r'\("result",(\d+)\),\("barrier",(\d+)\),\("declaration",(\d+)\),\n'
    r'(\s+)\("constant",(\d+)\),\("family",(\d+)\),\("problem",(\d+)\),\("occurrence",(\d+)\)\):')


class Reject(Exception):
    """A lock, snapshot or checkout failed a check."""


def require(ok, message):
    if not ok:
        raise Reject(message)


# ---------------------------------------------------------------- encodings

def lf_sha(data):
    return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()


def encode(value):
    """The engine's canonical encoding (verifier.encode) for plain JSON data."""
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def digest(value):
    return hashlib.sha256(encode(value).encode("utf-8")).hexdigest()


def strict_json(data):
    def pairs(items):
        out = {}
        for key, val in items:
            require(key not in out, "duplicate JSON key: " + key)
            out[key] = val
        return out

    def inexact(text):
        raise Reject("inexact JSON number: " + text)

    text = data.decode("utf-8-sig")
    return json.loads(text, object_pairs_hook=pairs, parse_float=inexact,
                      parse_constant=inexact)


def lock_bytes(lock):
    """Layout of sources.json: two-space indent, sorted keys, ASCII, final LF."""
    return (json.dumps(lock, indent=2, sort_keys=True) + "\n").encode("ascii")


def rules_bytes(rules):
    """Layout of rules.json: one-space indent, sorted keys, UTF-8, final LF."""
    return (json.dumps(rules, indent=1, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")


# --------------------------------------------------------------------- git

class Snapshot:
    """Read-only access to the tree of one commit through Git plumbing."""

    def __init__(self, repo, rev):
        self.repo = Path(repo)
        out = self.git("rev-parse", "--verify", "--end-of-options", rev + "^{commit}")
        self.commit = out.decode("ascii").strip()
        require(HEX40.fullmatch(self.commit), "snapshot is not a SHA-1 commit: " + rev)
        self.entries = {}
        raw = self.git("ls-tree", "-r", "-z", "--full-tree", self.commit)
        for item in raw.split(b"\0"):
            if not item:
                continue
            head, path = item.split(b"\t", 1)
            mode, kind, obj = head.decode("ascii").split()
            self.entries[path.decode("utf-8")] = (mode, kind, obj)
        self._cache = {}

    def git(self, *args, data=None):
        env = dict(os.environ, GIT_CONFIG_NOSYSTEM="1", LC_ALL="C",
                   GIT_NO_REPLACE_OBJECTS="1")
        env.pop("GIT_DIR", None)
        env.pop("GIT_WORK_TREE", None)
        try:
            proc = subprocess.run(["git", "-C", str(self.repo), *args], input=data,
                                  capture_output=True, env=env, check=False)
        except FileNotFoundError as exc:
            raise SystemExit("error: git executable not found") from exc
        if proc.returncode:
            raise Reject("git %s failed: %s" % (args[0], proc.stderr.decode("utf-8", "replace").strip()))
        return proc.stdout

    def blob(self, path):
        require(path in self.entries, "missing from snapshot %s: %s" % (self.commit, path))
        mode, kind, obj = self.entries[path]
        require(kind == "blob" and mode in ("100644", "100755"),
                "not a regular file in snapshot: %s (mode %s)" % (path, mode))
        return self.blobs([path])[path]

    def blobs(self, paths):
        want = [p for p in paths if p not in self._cache]
        if want:
            ids = []
            for path in want:
                mode, kind, obj = self.entries[path]
                require(kind == "blob" and mode in ("100644", "100755"),
                        "not a regular file in snapshot: %s (mode %s)" % (path, mode))
                ids.append(obj)
            out = self.git("cat-file", "--batch", data=("\n".join(ids) + "\n").encode("ascii"))
            pos = 0
            for path, obj in zip(want, ids):
                end = out.index(b"\n", pos)
                header = out[pos:end].decode("ascii").split()
                require(header[:2] == [obj, "blob"], "unexpected object for " + path)
                size = int(header[2])
                self._cache[path] = out[end + 1:end + 1 + size]
                pos = end + 2 + size
        return {p: self._cache[p] for p in paths}


# ------------------------------------------------------------- manifests

def note_paths(paths):
    return sorted(p for p in paths if p.startswith("notes/") and p.endswith(".md"))


def link_digests(snapshot, files):
    """Cover every local reference and declaration file hashed or cited by the index."""
    paths = set()
    data = snapshot.blobs(sorted(files))
    for name in sorted(files):
        if not name.endswith(".toml"):
            continue
        rows = tomllib.loads(data[name].decode("utf-8"))
        for kind in KINDS:
            for obj in rows.get(kind, []):
                for field in ("proof", "sources", "computation"):
                    for item in obj.get(field, []):
                        if isinstance(item, str) and item.startswith((
                                "notes/", "scripts/", "NormalityChecker/", "docs/",
                                "papers/", "reviews/", "assets/")):
                            paths.add(item.split("#")[0])
    paths.update(item["file"] for item in strict_json(data[DECLARATIONS]))
    missing = paths.difference(snapshot.entries)
    require(not missing, "missing linked sources: " + ", ".join(sorted(missing)))
    return {n: lf_sha(blob) for n, blob in snapshot.blobs(sorted(paths)).items()}


def compute(snapshot, files):
    """Recompute files, notes_hash and counts from the snapshot's Git objects."""
    data = snapshot.blobs(sorted(files))
    digests = {name: lf_sha(data[name]) for name in sorted(files)}
    seen = {}
    counts = dict.fromkeys(COUNT_KEYS, 0)
    for name in sorted(files):
        if not name.endswith(".toml"):
            continue
        try:
            rows = tomllib.loads(data[name].decode("utf-8"))
        except (UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
            raise Reject("unreadable TOML %s: %s" % (name, exc)) from exc
        for kind in KINDS:
            for obj in rows.get(kind, []):
                ident = obj.get("id")
                require(isinstance(ident, str) and ident, "record without id in " + name)
                key = (kind, name, encode_toml(obj))
                if ident in seen:
                    require(seen[ident] == key, "ID collision or changed source: " + ident)
                    continue
                seen[ident] = key
                counts[kind] += 1
    decls = strict_json(data[DECLARATIONS])
    require(isinstance(decls, list), "declaration index is not a list")
    names = {}
    for d in decls:
        require(isinstance(d, dict) and isinstance(d.get("name"), str) and isinstance(d.get("file"), str),
                "malformed declaration entry")
        key = "lean:" + d["name"]
        require(key not in seen, "ID collision with declaration: " + key)
        if key in names:
            require(names[key] == encode(d), "ID collision or changed source: " + key)
            continue
        names[key] = encode(d)
    counts["declaration"] = len(names)
    notes = note_paths(snapshot.entries)
    blobs = snapshot.blobs(notes)
    note_map = {}
    for path in notes:
        require(len(blobs[path]) <= 64 * 2**20, "oversized note " + path)
        try:
            blobs[path].decode("utf-8")
        except UnicodeDecodeError as exc:
            raise Reject("note is not UTF-8: " + path) from exc
        note_map[path] = lf_sha(blobs[path])
    counts["note"] = len(note_map)
    return digests, digest(note_map), counts, note_map


def encode_toml(obj):
    def plain(v):
        if isinstance(v, dict):
            return {k: plain(x) for k, x in v.items()}
        if isinstance(v, list):
            return [plain(x) for x in v]
        if isinstance(v, (int, str, bool)) or v is None:
            return v
        return repr(v)
    return encode(plain(obj))


def source_set(snapshot, old_files, add, drop):
    files = set(old_files)
    for path in add:
        require(path.endswith((".toml", ".json")) and not PurePosixPath(path).is_absolute()
                and ".." not in PurePosixPath(path).parts, "unsupported source path: " + path)
        files.add(path)
    for path in drop:
        require(path in files, "cannot drop an unlisted source: " + path)
        require(path != DECLARATIONS, "the declaration index is a required source")
        files.discard(path)
    unlisted = sorted(p for p in snapshot.entries if FAMILY_FILE.fullmatch(p) and p not in files)
    require(not unlisted, "registry family files outside the lock (use --add-source after review): "
            + ", ".join(unlisted))
    missing = sorted(p for p in files if p not in snapshot.entries)
    require(not missing, "listed sources absent from snapshot (use --drop-source after review): "
            + ", ".join(missing))
    return files


def old_note_map(repo, baseline):
    """Note digests at the commit named by the old lock, when that commit is available."""
    try:
        snap = Snapshot(repo, baseline)
    except Reject:
        return None
    notes = note_paths(snap.entries)
    return {p: lf_sha(b) for p, b in snap.blobs(notes).items()}


def refresh(repo, rev, add=(), drop=()):
    """Return (snapshot, new lock dict, change report)."""
    root = Path(repo)
    old = strict_json((root / LOCK).read_bytes())
    require(set(old) - {"linked_hash"} == {"counts", "files", "notes_hash", "pin", "private_extensions",
                         "private_manifest", "public_manifest"}, "unexpected source lock fields")
    snap = Snapshot(repo, rev)
    files = source_set(snap, old["files"], add, drop)
    digests, notes_hash, counts, notes = compute(snap, files)
    for kind, value in FIXED.items():
        require(counts[kind] == value,
                "permanent %s membership changed: %d, expected %d" % (kind, counts[kind], value))
    rules_old_bytes = (root / RULES).read_bytes()
    rules = strict_json(rules_old_bytes)
    require(rules_bytes(rules) == rules_old_bytes.replace(b"\r\n", b"\n"),
            "rules.json is not in canonical layout; refusing to rewrite it")
    require(lf_sha(rules_old_bytes) == old["public_manifest"],
            "current rulebook does not match the current public_manifest")
    require(set(rules) == {"format", "pin", "rules"} and rules["pin"] == old["pin"],
            "rulebook pin differs from the source lock pin")
    require(all(r.get("private") is False for r in rules["rules"]),
            "public rulebook contains a private rule")
    new_rules = dict(rules, pin=snap.commit)
    linked = link_digests(snap, files)
    new = {"linked_hash": digest(linked), "counts": counts, "files": digests, "notes_hash": notes_hash, "pin": snap.commit,
           "private_extensions": list(old["private_extensions"]),
           "private_manifest": old["private_manifest"],
           "public_manifest": lf_sha(rules_bytes(new_rules))}
    require(lock_bytes(old) == (root / LOCK).read_bytes().replace(b"\r\n", b"\n"),
            "sources.json is not in canonical layout; refusing to rewrite it")
    previous = old_note_map(repo, old["pin"])
    report = {
        "snapshot": snap.commit,
        "tree": snap.git("rev-parse", snap.commit + "^{tree}").decode("ascii").strip(),
        "old_pin": old["pin"],
        "linked_sources": len(linked),
        "linked_hash": [old.get("linked_hash"), digest(linked)],
        "files": {n: [old["files"].get(n), digests.get(n)] for n in sorted(set(old["files"]) | files)
                  if old["files"].get(n) != digests.get(n)},
        "counts": {k: [old["counts"].get(k), counts[k]] for k in COUNT_KEYS
                   if old["counts"].get(k) != counts[k]},
        "notes_hash": [old["notes_hash"], notes_hash],
        "public_manifest": [old["public_manifest"], new["public_manifest"]],
        "private_allowlist": "unchanged",
    }
    if previous is None:
        report["notes"] = "old pin %s not available; per-note changes not listed" % old["pin"]
    else:
        require(digest(previous) == old["notes_hash"],
                "old pin's notes do not reproduce the old notes_hash")
        report["notes"] = {
            "added": sorted(set(notes) - set(previous)),
            "removed": sorted(set(previous) - set(notes)),
            "changed": sorted(p for p in set(notes) & set(previous) if notes[p] != previous[p]),
        }
    return snap, new, new_rules, report


def rewrite(root, new, new_rules):
    """Return {path: new bytes} for every lock file."""
    out = {LOCK: lock_bytes(new), RULES: rules_bytes(new_rules)}
    text = (root / ENGINE).read_text("utf-8")
    require(len(PIN_LINE.findall(text)) == 1, "expected one PIN assignment in " + ENGINE)
    out[ENGINE] = PIN_LINE.sub('PIN = "%s"' % new["pin"], text).encode("utf-8")
    text = (root / README).read_text("utf-8")
    require(len(README_PIN.findall(text)) == 1, "expected one pin sentence in " + README)
    out[README] = README_PIN.sub("source digest manifest at %s." % new["pin"], text).encode("utf-8")
    text = (root / TEST).read_text("utf-8")
    require(len(TEST_COUNTS.findall(text)) == 1, "expected one inventory table in " + TEST)
    c = new["counts"]
    out[TEST] = TEST_COUNTS.sub(
        lambda m: '("result",%d),("barrier",%d),("declaration",%d),\n%s'
                  '("constant",%d),("family",%d),("problem",%d),("occurrence",%d)):'
                  % (c["result"], c["barrier"], c["declaration"], m.group(4),
                     c["constant"], c["family"], c["problem"], c["occurrence"]), text).encode("utf-8")
    return out


def unified(root, outputs):
    chunks = []
    for path in LOCK_FILES:
        old = (root / path).read_bytes().replace(b"\r\n", b"\n").decode("utf-8").splitlines(True)
        new = outputs[path].decode("utf-8").splitlines(True)
        chunks.extend(difflib.unified_diff(old, new, "a/" + path, "b/" + path))
    return "".join(chunks)


# ------------------------------------------------------------------ check

def check(repo, rev=None, baseline=None, only_lock_diff=False):
    root = Path(repo)
    lock = strict_json((root / LOCK).read_bytes())
    require(lock_bytes(lock) == (root / LOCK).read_bytes().replace(b"\r\n", b"\n"),
            "sources.json is not in canonical layout")
    pin = lock["pin"]
    require(HEX40.fullmatch(pin), "malformed pin")
    require(rev is None or Snapshot(repo, rev).commit == pin, "lock pin is not the named snapshot")
    for key in ("private_manifest", "public_manifest"):
        require(HEX64.fullmatch(lock[key]), "malformed " + key)
    require(isinstance(lock["private_extensions"], list) and all(
        isinstance(x, str) and HEX64.fullmatch(x) for x in lock["private_extensions"]),
        "malformed private allowlist")
    engine = PIN_LINE.findall((root / ENGINE).read_text("utf-8"))
    require(engine == [pin], "engine PIN differs from source lock pin")
    require(README_PIN.findall((root / README).read_text("utf-8")) == [pin],
            "README pin differs from source lock pin")
    rules_raw = (root / RULES).read_bytes()
    rules = strict_json(rules_raw)
    require(rules.get("pin") == pin, "rulebook pin differs from source lock pin")
    require(lf_sha(rules_raw) == lock["public_manifest"], "changed public rulebook")
    require(all(r.get("private") is False for r in rules["rules"]), "private rule in public rulebook")
    snap = Snapshot(repo, pin)
    digests, notes_hash, counts, notes = compute(snap, set(lock["files"]))
    source_set(snap, lock["files"], (), ())
    for name, value in sorted(lock["files"].items()):
        require(digests[name] == value, "snapshot differs from lock: " + name)
        here = root / name
        require(here.is_file() and not here.is_symlink(), "missing source in checkout: " + name)
        require(lf_sha(here.read_bytes()) == value, "source pin mismatch: " + name)
    linked = link_digests(snap, lock["files"])
    require(digest(linked) == lock.get("linked_hash"), "snapshot linked sources differ from lock")
    for name, value in linked.items():
        here = root / name
        require(here.is_file() and here.resolve().is_relative_to(root.resolve()) and
                lf_sha(here.read_bytes()) == value, "linked source pin mismatch: " + name)
    require(notes_hash == lock["notes_hash"], "snapshot notes differ from lock")
    tree = {}
    for path in (root / "notes").rglob("*.md"):
        rel = path.relative_to(root).as_posix()
        require(path.is_file() and not path.is_symlink(), "unexpected note entry: " + rel)
        tree[rel] = lf_sha(path.read_bytes())
    extra = sorted(set(tree) - set(notes))
    gone = sorted(set(notes) - set(tree))
    changed = sorted(p for p in set(tree) & set(notes) if tree[p] != notes[p])
    require(not extra, "unlisted notes in checkout: " + ", ".join(extra[:20]))
    require(not gone, "notes missing from checkout: " + ", ".join(gone[:20]))
    require(not changed, "notes changed since snapshot: " + ", ".join(changed[:20]))
    require(digest(tree) == lock["notes_hash"], "notes source set differs from pin")
    require(counts == lock["counts"], "counts differ: lock %s, recomputed %s" % (lock["counts"], counts))
    for kind, value in FIXED.items():
        require(counts[kind] == value, "permanent %s membership changed" % kind)
    m = TEST_COUNTS.findall((root / TEST).read_text("utf-8"))
    require(len(m) == 1, "inventory test table not found")
    r, b, d, _, c, f, p, o = m[0]
    require((int(r), int(b), int(d), int(c), int(f), int(p), int(o)) == (
        counts["result"], counts["barrier"], counts["declaration"], counts["constant"],
        counts["family"], counts["problem"], counts["occurrence"]), "inventory test disagrees with lock")
    summary = {"pin": pin, "counts": counts, "sources": len(lock["files"]), "notes": len(notes)}
    if baseline:
        prior = Snapshot(repo, baseline)
        old = strict_json(prior.blob(LOCK))
        require(old["private_manifest"] == lock["private_manifest"]
                and old["private_extensions"] == lock["private_extensions"],
                "private allowlist differs from baseline " + prior.commit)
        old_rules = strict_json(prior.blob(RULES))
        require(dict(old_rules, pin=pin) == rules, "rule content changed beyond the pin")
        summary["baseline"] = prior.commit
    head = snap.git("rev-parse", "--verify", "HEAD^{commit}").decode("ascii").strip()
    changed_files = [x for x in snap.git("diff", "--name-only", "-z", pin, "--").decode(
        "utf-8").split("\0") if x]
    other = sorted(set(changed_files) - set(LOCK_FILES))
    summary["head"] = head
    summary["changed_since_snapshot"] = changed_files
    if only_lock_diff:
        require(not other, "files other than the lock changed since the snapshot: " + ", ".join(other))
    return summary


# -------------------------------------------------------------------- CLI

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("plan", "apply"):
        p = sub.add_parser(name)
        p.add_argument("repo")
        p.add_argument("snapshot")
        p.add_argument("--add-source", action="append", default=[], metavar="PATH")
        p.add_argument("--drop-source", action="append", default=[], metavar="PATH")
        if name == "apply":
            g = p.add_mutually_exclusive_group(required=True)
            g.add_argument("--out", metavar="DIR")
            g.add_argument("--write", action="store_true")
    p = sub.add_parser("check")
    p.add_argument("repo")
    p.add_argument("--snapshot")
    p.add_argument("--baseline", metavar="REV", help="commit holding the previous reviewed lock")
    p.add_argument("--only-lock-diff", action="store_true")
    args = parser.parse_args(argv)
    try:
        if args.command == "check":
            result = check(args.repo, args.snapshot, args.baseline, args.only_lock_diff)
            print(json.dumps({"state": "verified", **result}, indent=1, sort_keys=True))
            return 0
        root = Path(args.repo)
        snap, new, new_rules, report = refresh(args.repo, args.snapshot,
                                               args.add_source, args.drop_source)
        if args.command == "plan":
            print(json.dumps(report, indent=1, sort_keys=True))
            return 0
        outputs = rewrite(root, new, new_rules)
        patch = unified(root, outputs)
        if args.write:
            for path, body in outputs.items():
                (root / path).write_bytes(body)
        else:
            out = Path(args.out)
            require(not out.exists() or not any(out.iterdir()), "output directory is not empty")
            require(not out.resolve().is_relative_to(root.resolve()),
                    "write --out outside the checkout")
            for path, body in outputs.items():
                target = out / "files" / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(body)
            (out / "lock.patch").write_bytes(patch.encode("utf-8"))
            (out / "report.json").write_bytes(
                (json.dumps(report, indent=1, sort_keys=True) + "\n").encode("utf-8"))
        print(json.dumps({"state": "written", "pin": new["pin"], "counts": new["counts"],
                          "public_manifest": new["public_manifest"]}, indent=1, sort_keys=True))
        return 0
    except Reject as exc:
        print("rejected: %s" % exc, file=sys.stderr)
        return 1
    except (OSError, KeyError, ValueError) as exc:
        print("error: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
