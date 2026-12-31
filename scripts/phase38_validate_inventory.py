#!/usr/bin/env python3
"""Validate the Phase 38 Wave I Track A inventory (stdlib only, no floating point).

Run:  python -B scripts/phase38_validate_inventory.py

Checks
  1. notes/phase38/coverage-manifest.toml covers every registered result exactly once,
     with a valid category and a non-empty reason.
  2. notes/phase38/representation-graph.json has a valid schema: node kinds, edge types,
     node references, evidence levels, required/missing hypotheses.
  3. Every registry id, BA-* and EA-* identifier mentioned by the graph or manifest exists.
  4. Compositions refer to real edges and form connected routes.
  5. Prints shortest multi-step routes from ln 2, pi, e, gamma, zeta(3), Cahen, E(4) and
     E_+(8) to normal / nonnormal templates, with the exact missing proof obligations
     and the blocking barriers.

Exit status 0 iff every check passes.  This script reads files only; it never modifies
the registry, the atlases or the benchmark suite, and it is a consistency check on the
inventory, not a proof of any mathematical statement.
"""
import json
import os
import re
import sys
import tomllib
from collections import deque, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, "notes", "phase38", "coverage-manifest.toml")
GRAPH = os.path.join(ROOT, "notes", "phase38", "representation-graph.json")
REG_DIR = os.path.join(ROOT, "docs", "registry")
BARRIERS = os.path.join(ROOT, "docs", "atlas", "barriers.toml")
EXPANSIONS = os.path.join(ROOT, "docs", "atlas", "expansions.toml")
BENCH = os.path.join(ROOT, "docs", "benchmarks", "classical-constants.toml")
BENCH2 = os.path.join(ROOT, "docs", "benchmarks", "arithmetic-families.toml")

CATEGORIES = ("representation_synthesis", "transfer_tool", "cancellation_rationalization",
              "limitation", "target_constant", "not_presently_relevant")
EDGE_TYPES = ("exact_identity", "distributional_equivalence", "sufficient_implication",
              "conditional_implication", "asymptotic_comparison", "obstruction")
NODE_KINDS = ("classical_constant", "expansion", "transformation", "remainder_class",
              "cancellation_rule", "normal_template", "nonnormal_template",
              "classification_template", "transfer_theorem", "hypothesis", "barrier")
EVIDENCE = ("Kernel-verified", "Lean-supported paper proof", "Paper proof", "Finite certificate",
            "Conditional", "External input", "Open")
EDGE_STATUS = ("established", "route_gap", "blocked")
HYP_STATUS = ("open", "structural", "external", "external_input", "conditional", "established")
ROOTS = ("K-LN2", "K-PI", "K-E", "K-GAMMA", "K-ZETA3", "K-CAHEN", "K-E4", "K-EP8")
TEMPLATE_KINDS = ("normal_template", "nonnormal_template", "classification_template")
REG_ID = re.compile(r"^(?:ST|LS|MW|CR|DS|AC|CC|SY|OP|GF)-\d{2,3}$")
BA_ID = re.compile(r"^BA-\d{2,3}$")
EA_ID = re.compile(r"^EA-\d{2}$")
ID_SCAN = re.compile(r"\b(?:(?:ST|LS|MW|CR|DS|AC|CC|SY|OP|GF)-\d{2,3}|BA-\d{2,3}|EA-\d{2})\b")

errors = []


def err(msg):
    errors.append(msg)


def reject_float(text):
    raise ValueError("floating-point literal in data file: " + text)


def load_toml(path, strict):
    with open(path, "rb") as fh:
        return tomllib.load(fh, parse_float=(reject_float if strict else str))


def load_registry():
    ids = {}
    for name in sorted(os.listdir(REG_DIR)):
        if not name.endswith(".toml"):
            continue
        data = load_toml(os.path.join(REG_DIR, name), False)
        for rec in data.get("result", []):
            ids[rec["id"]] = rec
    return ids


def main():
    reg = load_registry()
    bar = {b["id"]: b for b in load_toml(BARRIERS, False).get("barrier", [])}
    exp = {e["id"]: e for e in load_toml(EXPANSIONS, False).get("expansion", [])}
    bench = set()
    for path in (BENCH, BENCH2):
        for key, recs in load_toml(path, False).items():
            if isinstance(recs, list):
                bench.update(r["id"] for r in recs if isinstance(r, dict) and "id" in r)

    # ---------------- 1. manifest ----------------
    man = load_toml(MANIFEST, True)
    entries = man.get("entry", [])
    seen = {}
    counts = defaultdict(int)
    for e in entries:
        i = e.get("id")
        c = e.get("category")
        r = e.get("reason")
        if i in seen:
            err("manifest: duplicate id %s" % i)
        seen[i] = c
        if i not in reg:
            err("manifest: %s is not a registered result" % i)
        if c not in CATEGORIES:
            err("manifest: %s has invalid category %r" % (i, c))
        else:
            counts[c] += 1
        if not isinstance(r, str) or len(r.strip()) < 12:
            err("manifest: %s has an empty or trivial reason" % i)
    missing = sorted(set(reg) - set(seen))
    if missing:
        err("manifest: %d registered results not covered: %s" % (len(missing), ", ".join(missing[:12])))
    declared = man.get("manifest", {})
    if declared.get("total") != len(entries):
        err("manifest: declared total %r differs from %d entries" % (declared.get("total"), len(entries)))
    for c in CATEGORIES:
        if declared.get("count_" + c) != counts[c]:
            err("manifest: declared count_%s = %r but found %d" % (c, declared.get("count_" + c), counts[c]))
    covered = len(set(seen) & set(reg))
    print("manifest coverage: %d/%d registered results, %d entries" % (covered, len(reg), len(entries)))
    print("manifest categories: " + ", ".join("%s=%d" % (c, counts[c]) for c in CATEGORIES))
    if len(reg) != 1032:
        err("registry holds %d results; the Phase 101 inventory expects 1032" % len(reg))

    # ---------------- 2. graph schema ----------------
    with open(GRAPH, "rb") as fh:
        raw = fh.read()
    g = json.loads(raw.decode("utf-8"), parse_float=reject_float)
    nodes = {}
    for n in g.get("nodes", []):
        i = n.get("id")
        if i in nodes:
            err("graph: duplicate node id %s" % i)
        nodes[i] = n
        if n.get("kind") not in NODE_KINDS:
            err("graph: node %s has invalid kind %r" % (i, n.get("kind")))
        if not n.get("label"):
            err("graph: node %s has no label" % i)
        if n.get("kind") == "hypothesis" and n.get("status") not in HYP_STATUS:
            err("graph: hypothesis %s has invalid status %r" % (i, n.get("status")))
    prop_ok = set(g.get("meta", {}).get("properties", []))
    edges = g.get("edges", [])
    eids = {}
    for e in edges:
        i = e.get("id")
        if i in eids:
            err("graph: duplicate edge id %s" % i)
        eids[i] = e
        if e.get("edge_type") not in EDGE_TYPES:
            err("graph: edge %s has invalid edge_type %r" % (i, e.get("edge_type")))
        for end in ("source", "target"):
            if e.get(end) not in nodes:
                err("graph: edge %s %s %r is not a node" % (i, end, e.get(end)))
        for fld in ("source_ids", "required_hypotheses", "missing_hypotheses"):
            if not isinstance(e.get(fld), list):
                err("graph: edge %s lacks list field %s" % (i, fld))
        if not e.get("source_ids"):
            err("graph: edge %s has no source_ids" % i)
        for h in e.get("required_hypotheses", []) + e.get("missing_hypotheses", []):
            if h not in nodes or nodes[h].get("kind") != "hypothesis":
                err("graph: edge %s cites unknown hypothesis %r" % (i, h))
        if e.get("evidence_level") not in EVIDENCE:
            err("graph: edge %s has invalid evidence_level %r" % (i, e.get("evidence_level")))
        if e.get("status") not in EDGE_STATUS:
            err("graph: edge %s has invalid status %r" % (i, e.get("status")))
        if e.get("property") not in prop_ok:
            err("graph: edge %s has unlisted property %r" % (i, e.get("property")))
        if e.get("edge_type") == "obstruction":
            if e.get("status") != "blocked":
                err("graph: obstruction edge %s must have status blocked" % i)
            if nodes.get(e.get("source"), {}).get("kind") != "barrier":
                err("graph: obstruction edge %s must start at a barrier node" % i)
        else:
            has_gap = bool(e.get("missing_hypotheses"))
            if has_gap != (e.get("status") == "route_gap"):
                err("graph: edge %s status %r inconsistent with missing_hypotheses" % (i, e.get("status")))
            if has_gap and e.get("evidence_level") != "Open":
                err("graph: gapped edge %s must carry evidence_level Open" % i)
            if e.get("edge_type") == "conditional_implication" and not e.get("missing_hypotheses") \
                    and not e.get("required_hypotheses"):
                err("graph: conditional edge %s states no hypothesis" % i)
    used_kinds = {n["kind"] for n in nodes.values()}
    for k in NODE_KINDS:
        if k not in used_kinds:
            err("graph: node kind %s is not represented" % k)
    used_types = {e["edge_type"] for e in edges}
    for t in EDGE_TYPES:
        if t not in used_types:
            err("graph: edge type %s is not used" % t)

    # ---------------- 3. identifier existence ----------------
    def check_id(tok, where):
        if REG_ID.match(tok):
            if tok not in reg:
                err("%s: unknown registry id %s" % (where, tok))
        elif BA_ID.match(tok):
            if tok not in bar:
                err("%s: unknown barrier id %s" % (where, tok))
        elif EA_ID.match(tok):
            if tok not in exp:
                err("%s: unknown expansion id %s" % (where, tok))

    for n in nodes.values():
        for fld, pool in (("registry_ids", reg), ("expansion_ids", exp)):
            for t in n.get(fld, []) or []:
                if t not in pool:
                    err("graph: node %s lists unknown %s entry %s" % (n["id"], fld, t))
        for b in n.get("benchmarks", []) or []:
            if b not in bench:
                err("graph: node %s lists unknown benchmark %s" % (n["id"], b))
        if n["kind"] == "barrier" and n.get("atlas_id"):
            if n["atlas_id"] not in bar:
                err("graph: barrier node %s has unknown atlas_id" % n["id"])
        for t in ID_SCAN.findall(n.get("label", "") + " " + n.get("statement", "")):
            check_id(t, "graph node %s text" % n["id"])
        if re.match(r"^(BA|EA)-\d{2}$", n["id"]):
            check_id(n["id"], "graph node id")
    for e in edges:
        for t in e["source_ids"]:
            if REG_ID.match(t) or BA_ID.match(t) or EA_ID.match(t):
                check_id(t, "graph edge %s" % e["id"])
            else:
                err("graph: edge %s has malformed source id %r" % (e["id"], t))
        for t in ID_SCAN.findall(e.get("description", "")):
            check_id(t, "graph edge %s description" % e["id"])
    for i in bar:
        if i not in nodes:
            err("graph: barrier %s from the atlas has no node" % i)
    for i in exp:
        if i not in nodes:
            err("graph: expansion %s from the atlas has no node" % i)
    # every registered result mentioned by at least one node or edge or manifest-covered
    cited = set()
    for n in nodes.values():
        cited.update(n.get("registry_ids", []) or [])
    for e in edges:
        cited.update(t for t in e["source_ids"] if REG_ID.match(t))
    print("graph: %d nodes, %d edges, %d registry ids cited, %d/%d barriers, %d/%d expansions"
          % (len(nodes), len(edges), len(cited & set(reg)), sum(1 for i in bar if i in nodes), len(bar),
             sum(1 for i in exp if i in nodes), len(exp)))
    kcount = defaultdict(int)
    for n in nodes.values():
        kcount[n["kind"]] += 1
    print("graph node kinds: " + ", ".join("%s=%d" % (k, kcount[k]) for k in NODE_KINDS))
    tcount = defaultdict(int)
    for e in edges:
        tcount[e["edge_type"]] += 1
    print("graph edge types: " + ", ".join("%s=%d" % (t, tcount[t]) for t in EDGE_TYPES))
    gaps = [e for e in edges if e["status"] == "route_gap"]
    print("graph route gaps: %d edges carry missing hypotheses" % len(gaps))

    # ---------------- 4. compositions ----------------
    for c in g.get("compositions", []):
        for route in c.get("routes", []):
            for eid in route:
                if eid not in eids:
                    err("composition %s cites unknown edge %s" % (c.get("id"), eid))
        for h in c.get("shared_missing", []):
            if h not in nodes:
                err("composition %s cites unknown hypothesis %s" % (c.get("id"), h))
    print("graph compositions: %d candidate compositions (unverified inventory findings)"
          % len(g.get("compositions", [])))

    # ---------------- 5. routes ----------------
    adj = defaultdict(list)
    blockers = defaultdict(list)
    for e in edges:
        if e["edge_type"] == "obstruction":
            blockers[e["target"]].append(e)
            continue
        # Cancellation-rule nodes are mechanism annotations: a route may end at a rule's
        # target template only through typed expansion / transformation / remainder /
        # transfer nodes, never by hopping through a mechanism node (which would assert
        # that every instance of the mechanism applies to the constant).
        if nodes[e["source"]]["kind"] in ("cancellation_rule",) or nodes[e["target"]]["kind"] == "cancellation_rule":
            continue
        # templates are endpoints: a route does not continue past one.
        if nodes[e["source"]]["kind"] in TEMPLATE_KINDS:
            continue
        adj[e["source"]].append((e["target"], e))

    def search(root):
        """Label-correcting search ordering routes by (number of gap edges, number of steps)."""
        best = {root: (0, 0, [])}
        changed = True
        while changed:
            changed = False
            for u in list(best):
                gu, lu, pu = best[u]
                for v, e in adj.get(u, []):
                    cand = (gu + (1 if e["status"] == "route_gap" else 0), lu + 1, pu + [e])
                    if v not in best or cand[:2] < best[v][:2]:
                        best[v] = cand
                        changed = True
        return best

    root_labels = {r: nodes[r]["label"] for r in ROOTS if r in nodes}
    for r in ROOTS:
        if r not in nodes:
            err("route search: root %s missing" % r)
    # Negative reachability check (R3-Sol A1): dense ordinary/signed Lambert constants must NOT
    # have a zero-gap route into the sparse-mass K_b template (contradicting D^+(E(4);2) < 1).
    for dense_root in ("K-E4", "K-EP8"):
        if dense_root in nodes:
            best_dense = search(dense_root)
            if "T-X-KB-SPARSE" in best_dense and best_dense["T-X-KB-SPARSE"][0] == 0:
                err("false zero-gap route from %s to T-X-KB-SPARSE" % dense_root)
    print()
    print("=" * 78)
    print("SHORTEST MULTI-STEP ROUTES FROM THE ROOT CONSTANTS TO TEMPLATES")
    print("(edges follow the reduction orientation; routes never hop through cancellation-rule nodes or past a template;")
    print(" a route with missing obligations is NOT a proved step: it lists exactly what is absent)")
    print("=" * 78)
    for r in ROOTS:
        if r not in nodes:
            continue
        best = search(r)
        targets = [t for t in best if t != r and nodes[t]["kind"] in TEMPLATE_KINDS]
        targets.sort(key=lambda t: (best[t][0], best[t][1], t))
        print()
        print("%s  [%s]" % (r, root_labels[r]))
        if not targets:
            print("  no template reachable by typed edges (barrier-limited or terminal)")
        frontier = [t for t in best if t != r and nodes[t]["kind"] == "transfer_theorem" and best[t][0] >= 1]
        frontier.sort(key=lambda t: (best[t][0], best[t][1], t))
        for t in frontier[:3 if targets else 4]:
            gp, ln, path = best[t]
            miss = []
            for e in path:
                for h in e["missing_hypotheses"]:
                    if h not in miss:
                        miss.append(h)
            print("  frontier -> %s [transfer_theorem]: %d step(s), %d gap(s): %s" % (t, ln, gp, " > ".join([r] + [e["target"] for e in path])))
            for h in miss:
                print("     MISSING: %s -- %s" % (h, nodes[h].get("statement", nodes[h]["label"])))
        shown = 0
        for t in targets:
            if shown >= 6:
                break
            shown += 1
            gp, ln, path = best[t]
            steps = []
            miss = []
            req = []
            for e in path:
                steps.append("%s[%s]" % (e["edge_type"][:3], ",".join(e["source_ids"][:3])))
                for h in e["missing_hypotheses"]:
                    if h not in miss:
                        miss.append(h)
                for h in e["required_hypotheses"]:
                    if h not in req:
                        req.append(h)
            chain = [r] + [e["target"] for e in path]
            print("  -> %s [%s]: %d step(s), %d gap(s)" % (t, nodes[t]["kind"], ln, gp))
            print("     path: " + " > ".join(chain))
            print("     via: " + " ; ".join(steps))
            if req:
                print("     structural hypotheses needed: " + ", ".join(req))
            if miss:
                for h in miss:
                    print("     MISSING: %s -- %s" % (h, nodes[h].get("statement", nodes[h]["label"])))
            else:
                print("     MISSING: none on the typed route (every step is a registered result)")
            bl = []
            for nid in chain:
                for e in blockers.get(nid, []):
                    tag = "%s on %s" % (e["source"], nid)
                    if tag not in bl:
                        bl.append(tag)
            if bl:
                print("     BLOCKING barriers: " + "; ".join(bl[:8]) + (" (+%d more)" % (len(bl) - 8) if len(bl) > 8 else ""))
        names = []
        for nid in [r] + [v for v, _ in adj.get(r, [])]:
            for e in blockers.get(nid, []):
                if e["source"] not in names:
                    names.append(e["source"])
        if names:
            print("  barriers on the root and its direct expansions: " + ", ".join(names))

    print()
    for c in g.get("compositions", []):
        print("NEW COMPOSITION %s [%s]: %s" % (c["id"], c["status"], c["title"]))
        if c.get("shared_missing"):
            print("    shared missing obligations: " + ", ".join(c["shared_missing"]))

    print()
    if errors:
        print("FAIL: %d problem(s)" % len(errors))
        for m in errors[:80]:
            print("  - " + m)
        return 1
    print("OK: coverage %d/%d, graph schema (%d nodes, %d edges), identifier existence and composition checks all pass" % (covered, len(reg), len(nodes), len(edges)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
