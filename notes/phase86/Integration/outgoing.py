#!/usr/bin/env python3
"""Offline, read-only disclosure audit of every commit in BASE..HEAD.

    python3 -I -B outgoing.py --repo . --base <sha> --head <sha> \
        [--published <sha>] [--private-refs refs/heads/local]

Every blob that any commit introduces is scanned, so a value added and later
removed is still reported. Matched values are never printed: a hit shows its
rule, path and a SHA-256 prefix. --private-refs compares object IDs only and
never reads the contents of private blobs.

Exit status: 0 no BLOCK finding, 1 at least one BLOCK finding, 2 the audit
could not run. REVIEW findings need a person to read them and do not change
the status. A clean run is not proof that nothing sensitive is present: the
script matches fixed patterns and cannot read PDF page text.
"""

import argparse
import hashlib
import os
import re
import subprocess
import sys
import zlib

BLOCK, REVIEW = "BLOCK", "REVIEW"

# (name, severity, cheap prefilter, pattern)
CONTENT_RULES = [
    ("private-key", BLOCK, b"PRIVATE KEY", rb"BEGIN [A-Z ]*PRIVATE KEY"),
    ("known-token", BLOCK, None,
     rb"\b(?:sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_\w{20,}"
     rb"|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35}|xox[abprs]-[A-Za-z0-9-]{10,}"
     rb"|axv[0-9]?_[A-Za-z0-9_-]{16,})"),
    ("jwt", BLOCK, b"eyJ", rb"eyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\."),
    ("signed-url", BLOCK, None,
     rb"(?i)(?:X-Amz-(?:Signature|Credential|Security-Token)=|X-Goog-Signature[=]"
     rb"|[?&](?:sig|signature|token|access_token)=[A-Za-z0-9%_-]{16,})"),
    ("bearer-literal", BLOCK, None, rb"(?i)\bbearer[ \t]+[A-Za-z0-9._~+/-]{12,}"),
    ("credential-literal", BLOCK, None,
     rb"(?i)(?:api[_-]?key|secret|token|password|passwd)[\"']?[ \t]*[:=][ \t]*[\"'][^\"'\s]{8,}[\"']"),
    ("url-userinfo", BLOCK, b"://",
     rb"\b[a-z][a-z0-9+.-]{1,15}://[^/\s:@\"'`]{1,64}:[^/\s@\"'`]{1,64}@"),
    ("email", REVIEW, b"@", rb"[A-Za-z0-9._%+-]{1,64}@[A-Za-z0-9.-]{1,80}\.[A-Za-z]{2,12}\b"),
    ("home-path", REVIEW, None,
     rb"(?:\b[A-Za-z]:[\\/]{1,2}[Uu]sers[\\/]{1,2}|(?<![A-Za-z0-9])/(?:home|Users)/)[A-Za-z0-9._-]+"),
    ("local-file-link", REVIEW, b"file:", rb"file:" + rb"///[^\s\"'<>)]*(?:Users|home)/[^\s\"'<>)]*"),
    ("private-lineage-name", REVIEW, None,
     rb"local/phase-?\d[\w-]*|phase\d\d-(?:manuscript[-]delivery|private)[\w-]*"),
]

PERSONAL_MAIL = re.compile(
    rb"@(?:gmail|googlemail|outlook|hotmail|live|yahoo|icloud|me|proton|protonmail)\.[a-z.]+$", re.I)
EXEMPT_MAIL = re.compile(
    rb"(?:@users\.noreply\.github\.com|^noreply@[a-z.]+|@example\.[a-z]+|@[a-z.]*\.invalid)$", re.I)
# Certificate file names such as q-3_20@8.json are not addresses.
NOT_MAIL = re.compile(rb"\.(?:json|txt|py|md|lean)$", re.I)

# Synthetic test values reviewed at 043f1d06, by SHA-256 prefix of the matched
# bytes. A new value in the same file is reported again.
TEST = "scripts/test_alphaxiv_publish.py"
ALLOWED = {
    "bearer-literal": {TEST: {"15d681d1352e"}},
    "credential-literal": {TEST: {"04773d4a05f2", "26f11656f979", "75ecbcac1506",
                                  "7b53e929fa48", "7cbae782255e"}},
    "url-userinfo": {TEST: {"46ffbb8379e2", "fbddae166ead"}},
}

BAD_PATH = re.compile(
    r"(?:^\.github/|^papers/|(?:^|/)phase\d\d-private/|(?:^|/)Manuscript/|manuscript-delivery"
    r"|(?:^|/)\.env(?:\.|$)|(?:^|/)pending-[^/]*\.json$|(?:^|/)(?:id_rsa|id_ed25519|credentials)[^/]*$"
    r"|\.(?:tex|zip|gz|tgz|tar|7z|pem|key|p12|pfx|sqlite|db)$)", re.I)
ALLOWED_PDF = re.compile(r"^review/(?:Review\.pdf|snapshots/[^/]+/Review\.pdf)$")
PUSH_TRIGGER = re.compile(r"^(?:\.github/|papers/|assets/figures/)")


class AuditError(Exception):
    pass


def digest(value):
    return hashlib.sha256(value).hexdigest()[:12]


def git(repo, *args, data=None, check=True):
    env = dict(os.environ, GIT_NO_REPLACE_OBJECTS="1", GIT_NO_LAZY_FETCH="1",
               GIT_OPTIONAL_LOCKS="0", LC_ALL="C")
    result = subprocess.run(["git", "-C", repo, "-c", "core.quotepath=false", *args],
                            input=data, capture_output=True, env=env)
    if check and result.returncode:
        raise AuditError("git %s failed with status %d" % (args[0], result.returncode))
    return result


def out(repo, *args, data=None):
    return git(repo, *args, data=data).stdout


def resolve(repo, name):
    return out(repo, "rev-parse", "--verify", "--end-of-options", name + "^{commit}").decode().strip()


def introduced(repo, commits):
    """Return (commit, path, mode, oid, status) for each change against each parent."""
    if not commits:
        return []
    raw = out(repo, "diff-tree", "--stdin", "-r", "-m", "-z", "--root", "--no-renames",
              data="".join(c + "\n" for c in commits).encode())
    tokens, rows, commit, i = raw.split(b"\0"), [], None, 0
    while i < len(tokens):
        token = tokens[i]
        if token.startswith(b":"):
            fields = token.split()
            rows.append((commit, tokens[i + 1].decode("utf-8", "replace"),
                         fields[1].decode(), fields[3].decode(), fields[4].decode()))
            i += 2
        else:
            if token:
                commit = token.split()[0].decode()
            i += 1
    return rows


def blobs(repo, oids):
    for start in range(0, len(oids), 100):
        chunk = oids[start:start + 100]
        raw = out(repo, "cat-file", "--batch", data="".join(o + "\n" for o in chunk).encode())
        at = 0
        for oid in chunk:
            newline = raw.index(b"\n", at)
            header = raw[at:newline].split()
            if len(header) != 3 or header[1] != b"blob":
                raise AuditError("object %s is missing or is not a blob" % oid)
            size = int(header[2])
            yield oid, raw[newline + 1:newline + 1 + size]
            at = newline + size + 2


def inflated(pdf):
    parts = [pdf]
    for match in re.finditer(rb"stream\r?\n", pdf):
        try:
            parts.append(zlib.decompressobj().decompress(pdf[match.end():], 1 << 24))
        except zlib.error:
            pass
    return b"\n".join(parts)


def scan(data):
    for name, severity, needle, pattern in CONTENT_RULES:
        if needle is not None and needle not in data:
            continue
        for value in set(m.group(0) for m in re.finditer(pattern, data)):
            level = severity
            if name == "email":
                if EXEMPT_MAIL.search(value) or NOT_MAIL.search(value):
                    continue
                if PERSONAL_MAIL.search(value):
                    level = BLOCK
            yield name, level, digest(value)


def audit(options):
    repo = options.repo
    if out(repo, "rev-parse", "--is-shallow-repository").strip() != b"false":
        raise AuditError("full history is required; this clone is shallow")
    base, head = resolve(repo, options.base), resolve(repo, options.head)
    if git(repo, "merge-base", "--is-ancestor", base, head, check=False).returncode:
        raise AuditError("base is not an ancestor of head")
    commits = out(repo, "rev-list", "--reverse", "--topo-order", base + ".." + head).decode().split()
    merges = out(repo, "rev-list", "--merges", base + ".." + head).decode().split()
    published = set()
    if options.published:
        published = set(out(repo, "rev-list", base + ".." + resolve(repo, options.published))
                        .decode().split()) & set(commits)

    findings = {}

    def report(severity, rule, path, commit, value=""):
        state = "published" if commit in published else "new"
        findings.setdefault((severity, rule, path, value), set()).add(state)

    rows = introduced(repo, commits)
    where = {}
    for commit, path, mode, oid, status in rows:
        if status != "D":
            where.setdefault(oid, set()).add((path, commit))
        if mode not in ("000000", "100644", "100755"):
            report(BLOCK, "non-regular-mode", path, commit, mode)
        if mode == "100755":
            report(REVIEW, "executable-mode", path, commit)
        if BAD_PATH.search(path):
            report(BLOCK, "forbidden-path", path, commit)
        if PUSH_TRIGGER.search(path):
            report(REVIEW, "push-triggered-workflow-path", path, commit)
        if path.lower().endswith(".pdf"):
            if ALLOWED_PDF.search(path):
                report(REVIEW, "pdf-page-text-unread", path, commit)
            else:
                report(BLOCK, "unexpected-pdf", path, commit)
        for name, severity, value in scan(path.encode()):
            report(severity, name + "-in-path", "path:" + digest(path.encode()), commit, value)

    gitlinks = {r[3] for r in rows if r[2] == "160000"}
    zero = {r[3] for r in rows if set(r[3]) == {"0"}}
    for oid, data in blobs(repo, sorted(set(where) - gitlinks - zero)):
        is_pdf = data.startswith(b"%PDF-")
        if not is_pdf and b"\0" in data:
            for path, commit in where[oid]:
                report(REVIEW, "binary-file", path, commit)
        hits = list(scan(inflated(data) if is_pdf else data))
        for path, commit in where[oid]:
            for name, severity, value in hits:
                if value not in ALLOWED.get(name, {}).get(path, ()):
                    report(severity, name, path, commit, value)
            if path.endswith(".gitattributes") and re.search(rb"(?:filter|diff|merge)=", data):
                report(BLOCK, "gitattributes-driver", path, commit)

    for commit in commits:
        message = out(repo, "log", "-1", "--format=%an <%ae>%n%cn <%ce>%n%B", commit)
        for name, severity, value in scan(message):
            report(severity, name, "<commit metadata>", commit, value)

    in_range = set(commits)
    for line in out(repo, "for-each-ref", "--format=%(refname)", "refs/tags").decode().splitlines():
        target = git(repo, "rev-parse", "--verify", "-q", line + "^{commit}", check=False)
        if target.stdout.decode().strip() in in_range:
            report(BLOCK, "tag-on-outgoing-commit", line, target.stdout.decode().strip())

    private = "not run"
    if options.private_refs:
        refs = out(repo, "for-each-ref", "--format=%(refname)", options.private_refs).decode().split()
        if not refs:
            private = "no matching refs, nothing compared"
        else:
            exclude = ["--not", head, base]
            exclude += out(repo, "for-each-ref", "--format=%(objectname)", "refs/remotes").decode().split()
            own = out(repo, "rev-list", *refs, *exclude).decode().split()
            objects = {r[3] for r in introduced(repo, own) if r[4] != "D"}
            shared = objects & set(where)
            for oid in shared:
                for path, commit in where[oid]:
                    report(BLOCK, "object-shared-with-private-ref", path, commit, oid[:12])
            private = "%d refs, %d private-only commits, %d shared objects" % (len(refs), len(own), len(shared))

    changed = {r[1] for r in rows}
    final = set(out(repo, "diff", "--name-only", "--no-renames", "-z", base, head)
                .decode("utf-8", "replace").split("\0")) - {""}
    print("base %s" % base)
    print("head %s" % head)
    print("commits %d, merges %d, already in --published %d" % (len(commits), len(merges), len(published)))
    print("paths touched %d, paths in final diff %d, touched then restored or removed %d"
          % (len(changed), len(final), len(changed - final)))
    for path in sorted(changed - final):
        print("  transient %s" % path)
    print("blob versions scanned %d" % len(set(where) - gitlinks))
    print("private-ref object comparison: %s" % private)
    for severity in (BLOCK, REVIEW):
        keys = sorted(k for k in findings if k[0] == severity)
        print("%s findings %d" % (severity, len(keys)))
        groups = {}
        for key in keys:
            groups.setdefault(key[1], []).append(key)
        for rule in sorted(groups):
            paths = sorted({k[2] for k in groups[rule]})
            new = sorted({k[2] for k in groups[rule] if "new" in findings[k]})
            print("  %s: %d hits in %d paths, %d paths with unpublished commits"
                  % (rule, len(groups[rule]), len(paths), len(new)))
            shown = groups[rule] if options.all or severity == BLOCK else [
                k for k in groups[rule] if k[2] in new]
            for key in shown:
                print("    %s %s [%s]" % (key[2], key[3], ",".join(sorted(findings[key]))))
    return 1 if any(k[0] == BLOCK for k in findings) else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--repo", default=".")
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", required=True)
    parser.add_argument("--published", help="commit already on the remote; labels older hits")
    parser.add_argument("--private-refs", help="ref prefix whose objects must not be outgoing")
    parser.add_argument("--all", action="store_true", help="list REVIEW hits from published commits too")
    try:
        return audit(parser.parse_args())
    except (AuditError, OSError, ValueError, IndexError) as error:
        print("audit could not run: %s" % error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
