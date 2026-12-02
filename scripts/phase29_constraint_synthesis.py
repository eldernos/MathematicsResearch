#!/usr/bin/env python3
"""Phase 29 Track A: Distributional Constraint Synthesis & Systematic Barrier Atlas.

Exact zero-float certificates for notes/phase29/distributional-constraint-synthesis.md,
and mechanical validator of docs/atlas/barriers.toml against docs/atlas/BARRIERS_SCHEMA.md.

Standard library only.  Every numeric assertion passes through typed comparators that reject
any operand other than int or fractions.Fraction (a runtime float trap).  An AST audit of
this entire file (Section 0) proves that the source contains no float or complex literal,
no call to float() or complex(), no true division '/' outside the single exact helper `fdiv`
(other than Path joins), no negative literal exponent, imports only exact integer functions
from math, and reads the clock only through the integer time.monotonic_ns().

Labels:
  [exact]  an exact identity, LP/Farkas duality certificate, Markov/Hierholzer extension,
           or schema validation between integers and Fractions.

No finite digit statistic is treated as asymptotic evidence, no benchmark status in
BC-01–BC-50 or BF-01–BF-27 is changed, and cross-model review is not independent human
peer review.

Run:  python -B scripts/phase29_constraint_synthesis.py      (exit code 0 = all passed)
"""
import ast
import re
import sys
import time
import tomllib
from fractions import Fraction as Fr
from math import gcd, isqrt, lcm
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BARRIERS_TOML = ROOT / "docs" / "atlas" / "barriers.toml"
BARRIERS_SCHEMA = ROOT / "docs" / "atlas" / "BARRIERS_SCHEMA.md"
EXPANSIONS_TOML = ROOT / "docs" / "atlas" / "expansions.toml"

PATH_NAMES = {"ROOT", "bdir", "reg_dir"}
MATH_OK = {"gcd", "isqrt", "lcm"}

# ---------------------------------------------------------------------------
# Typed comparators (runtime float trap) and exact rational helpers
# ---------------------------------------------------------------------------
COUNTS = {}
SECTION = ["init"]


def section(name):
    SECTION[0] = name
    print("\n== %s" % name)


def _tick(kind):
    key = (SECTION[0], kind)
    COUNTS[key] = COUNTS.get(key, 0) + 1


def _typed(*xs):
    for x in xs:
        if not (type(x) is int or type(x) is Fr):
            raise TypeError("non-exact operand %r of type %s" % (x, type(x).__name__))


def ok(kind, cond, msg):
    if kind != "exact":
        raise ValueError(kind)
    if type(cond) is not bool:
        raise TypeError("condition must be bool: %s" % msg)
    if not cond:
        raise AssertionError("[%s] FAIL: %s" % (kind, msg))
    _tick(kind)


def eq(kind, a, b, msg):
    _typed(a, b)
    ok(kind, a == b, "%s (%r != %r)" % (msg, a, b))


def le(kind, a, b, msg):
    _typed(a, b)
    ok(kind, a <= b, "%s (%r > %r)" % (msg, a, b))


def lt(kind, a, b, msg):
    _typed(a, b)
    ok(kind, a < b, "%s (%r >= %r)" % (msg, a, b))


def fdiv(a, b):
    """The only true division in this file: exact Fraction quotient."""
    _typed(a, b)
    return Fr(a) / Fr(b)


def dec(x, k=6):
    """Exact decimal rendering of a Fraction (zero floats)."""
    x = Fr(x)
    sgn = "-" if x < 0 else ""
    x = abs(x)
    n = (x.numerator * (10 ** k) + x.denominator // 2) // x.denominator
    return "%s%d.%0*d" % (sgn, n // (10 ** k), k, n % (10 ** k))


# ---------------------------------------------------------------------------
# Section 0: AST zero-float audit across the entire script
# ---------------------------------------------------------------------------
def ast_audit():
    section("0. AST zero-float audit")
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    parents = {}
    for node in ast.walk(tree):
        for ch in ast.iter_child_nodes(node):
            parents[ch] = node

    def enclosing_function(node):
        while node in parents:
            node = parents[node]
            if isinstance(node, ast.FunctionDef):
                return node.name
        return None

    n_nodes = 0
    bad = []
    for node in ast.walk(tree):
        n_nodes += 1
        line = getattr(node, "lineno", "?")
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append("float/complex literal at line %s" % line)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            bad.append("float()/complex() call at line %s" % line)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div) and enclosing_function(node) != "fdiv":
            base = node
            while isinstance(base, ast.BinOp) and isinstance(base.op, ast.Div):
                base = base.left
            path_join = isinstance(base, ast.Name) and base.id in PATH_NAMES
            if not path_join:
                bad.append("true division outside fdiv at line %s" % line)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            bad.append("augmented true division at line %s" % line)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            r = node.right
            if isinstance(r, ast.UnaryOp) and isinstance(r.op, ast.USub):
                bad.append("negative literal exponent at line %s" % line)
            if isinstance(r, ast.Constant) and isinstance(r.value, int) and r.value < 0:
                bad.append("negative constant exponent at line %s" % line)
        if isinstance(node, ast.ImportFrom) and node.module == "math":
            bad.extend("math import %s" % al.name for al in node.names if al.name not in MATH_OK)
        if isinstance(node, ast.Import):
            bad.extend("module import %s" % al.name for al in node.names
                       if al.name in ("math", "random", "decimal", "cmath"))
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "math":
            if node.attr not in MATH_OK:
                bad.append("math.%s at line %s" % (node.attr, line))
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "time":
            if node.attr != "monotonic_ns":
                bad.append("time.%s (float clock) at line %s" % (node.attr, line))
    ok("exact", len(bad) == 0, "AST audit violations: " + "; ".join(bad[:8]))
    print("  [exact] audited %d AST nodes: 0 floats, 0 complex, 0 stray '/', integer math & clock only" % n_nodes)


# ---------------------------------------------------------------------------
# Section 1: Mechanical validation of docs/atlas/barriers.toml against BARRIERS_SCHEMA.md
# ---------------------------------------------------------------------------
def parse_schema_table(text, heading):
    m = re.search(r"^## %s\s*$(.*?)(?=^## |\Z)" % re.escape(heading), text, re.S | re.M)
    if not m:
        raise AssertionError("BARRIERS_SCHEMA.md lacks section %r" % heading)
    rows = []
    for line in m.group(1).splitlines():
        line = line.strip()
        if not line.startswith("| `"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        name = cells[0].strip("`")
        typ = cells[1].strip("`")
        allowed = re.findall(r"`([^`]+)`", cells[2])
        rows.append((name, typ, allowed))
    return rows


def load_registry_ids():
    ids = set()
    reg_dir = ROOT / "docs" / "registry"
    for f in sorted(reg_dir.glob("*.toml")):
        if f.name == "papers.toml":
            continue
        data = tomllib.loads(f.read_text(encoding="utf-8"))
        for entry in data.get("result", []):
            ids.add(entry["id"])
    return ids


def load_expansion_ids():
    data = tomllib.loads(EXPANSIONS_TOML.read_text(encoding="utf-8"))
    return {e["id"] for e in data["expansion"]}


def load_benchmark_ids():
    ids = set()
    bdir = ROOT / "docs" / "benchmarks"
    c = tomllib.loads((bdir / "classical-constants.toml").read_text(encoding="utf-8"))
    ids.update(e["id"] for e in c["constant"])
    f = tomllib.loads((bdir / "arithmetic-families.toml").read_text(encoding="utf-8"))
    ids.update(e["id"] for e in f["family"])
    return ids


def validate_barrier_atlas():
    section("1. Barrier atlas validation (docs/atlas/barriers.toml against BARRIERS_SCHEMA.md)")
    schema_text = BARRIERS_SCHEMA.read_text(encoding="utf-8")
    meta_fields = parse_schema_table(schema_text, "Meta fields")
    rec_fields = parse_schema_table(schema_text, "Record fields")
    eq("exact", len(meta_fields), 4, "schema defines 4 meta fields")
    eq("exact", len(rec_fields), 14, "schema defines 14 record fields")

    data = tomllib.loads(BARRIERS_TOML.read_text(encoding="utf-8"))
    reg_ids = load_registry_ids()
    ea_ids = load_expansion_ids()
    bench_ids = load_benchmark_ids()

    meta = data["meta"]
    eq("exact", len(meta), len(meta_fields), "meta table has exact schema key count")
    for name, typ, allowed in meta_fields:
        ok("exact", name in meta, "meta key %s present" % name)
        if typ == "int":
            ok("exact", type(meta[name]) is int, "meta.%s is int" % name)
        elif typ == "string":
            ok("exact", type(meta[name]) is str, "meta.%s is str" % name)
        if allowed:
            ok("exact", str(meta[name]) in allowed, "meta.%s=%r allowed" % (name, meta[name]))

    recs = data["barrier"]
    eq("exact", meta["record_count"], len(recs), "meta.record_count equals barrier record count")

    cat_enum = None
    seen_ids = set()
    seen_names = set()
    cat_counts = {}
    covered_reg = set()
    covered_ea = set()
    has_stephan_2610 = False

    for k, r in enumerate(recs, start=1):
        rid = r.get("id", "?")
        eq("exact", len(r), len(rec_fields), "%s has exact schema field count" % rid)
        for name, typ, allowed in rec_fields:
            ok("exact", name in r, "%s has field %s" % (rid, name))
            v = r[name]
            if typ == "id":
                ok("exact", re.fullmatch(r"BA-\d{2,3}", v) is not None, "%s id format BA-NN/BA-NNN" % rid)
                eq("exact", int(v[3:]), k, "%s sequential id" % rid)
            elif typ == "string":
                ok("exact", type(v) is str and len(v.strip()) > 0, "%s.%s nonempty string" % (rid, name))
            elif typ == "enum":
                ok("exact", type(v) is str and v in allowed, "%s.%s=%r in enum" % (rid, name, v))
                if name == "category":
                    cat_enum = allowed
            elif typ.startswith("list:"):
                ok("exact", type(v) is list and all(type(x) is str for x in v), "%s.%s list[str]" % (rid, name))
                kind = typ[5:]
                for x in v:
                    if kind == "registry":
                        ok("exact", x in reg_ids, "%s registry id %s exists in docs/registry/*.toml" % (rid, x))
                        covered_reg.add(x)
                    elif kind == "expansion":
                        ok("exact", x in ea_ids, "%s expansion id %s exists in docs/atlas/expansions.toml" % (rid, x))
                        covered_ea.add(x)
                    elif kind == "benchmark":
                        ok("exact", x in bench_ids, "%s benchmark id %s exists in docs/benchmarks/*.toml" % (rid, x))
                    elif kind == "source":
                        repo_paths = re.findall(r"(?:notes|NormalityChecker|scripts)/[A-Za-z0-9_./-]+\.(?:md|lean|py)", x)
                        for rp in repo_paths:
                            ok("exact", (ROOT / rp).exists(), "%s source path %s exists on disk" % (rid, rp))
                        has_year = re.search(r"\b(1[6-9]\d\d|20[0-2]\d)\b", x) is not None
                        ok("exact", len(repo_paths) > 0 or has_year,
                           "%s source %r has repo path or 4-digit year" % (rid, x[:50]))
                    else:
                        raise AssertionError("unknown list kind %s" % kind)
                if kind == "source":
                    le("exact", 1, len(v), "%s has at least one source" % rid)
            else:
                raise AssertionError("unknown schema type %s" % typ)

        if len(r["registry_ids"]) == 0:
            ok("exact", r["evidence_level"] == "External input",
               "%s with empty registry_ids must be External input" % rid)
        if "2610.21899" in r["name"] or "2610.21899" in r["statement"]:
            has_stephan_2610 = True
            ok("exact", r["evidence_level"] == "External input", "Stephan arXiv:2610.21899 labeled External input")
            ok("exact", "Lean 4" in r["lean_scope"] and "NOT in this repository" in r["lean_scope"],
               "Stephan arXiv:2610.21899 explicitly scopes external Lean 4 verification")

        ok("exact", rid not in seen_ids, "%s id unique" % rid)
        seen_ids.add(rid)
        ok("exact", r["name"] not in seen_names, "%s name unique" % rid)
        seen_names.add(r["name"])
        cat_counts[r["category"]] = cat_counts.get(r["category"], 0) + 1

    eq("exact", meta["category_count"], len(cat_enum), "meta.category_count matches enum size")
    for cat in cat_enum:
        le("exact", 5, cat_counts.get(cat, 0), "category %s has >= 5 records" % cat)

    # Verify every landmark barrier required in Phase 29 Track A Section A2 is present
    required_reg = [
        "AC-10", "AC-11", "CC-02", "CC-42", "CC-43", "CC-49", "CC-50", "OP-11",
        "GF-06", "GF-08", "GF-17", "GF-18", "GF-24", "GF-27", "GF-28", "GF-33",
        "GF-36", "GF-38", "GF-40", "GF-41", "GF-42", "GF-44", "GF-47", "GF-49",
        "GF-50", "GF-51", "GF-53", "GF-54", "GF-55", "GF-59", "GF-62", "GF-65",
        "GF-71", "GF-72", "GF-73", "GF-74", "ST-11",
    ]
    for req in required_reg:
        ok("exact", req in covered_reg, "required barrier registry id %s is catalogued" % req)
    ok("exact", has_stephan_2610, "Ralf Stephan arXiv:2610.21899 (Condition TU) is catalogued")

    print("  [exact] validated %d barrier records across 5 categories: %s" % (
        len(recs), ", ".join("%s=%d" % (c, cat_counts[c]) for c in cat_enum)))
    print("  [exact] cross-checked %d distinct registry IDs and %d distinct EA-* expansion IDs" % (
        len(covered_reg), len(covered_ea)))
    return recs


# ---------------------------------------------------------------------------
# Exact Rational LP Solver (Two-Phase Simplex, Bland's Rule) + Independent Verifier
# ---------------------------------------------------------------------------
def simplex_min(A_eq, b_eq, A_ge, b_ge, c):
    """Exact Fraction two-phase simplex:
       min c^T x  subject to  A_eq x = b_eq,  A_ge x >= b_ge,  x >= 0.
       Returns ('optimal', val, x, u, y) or ('infeasible', None, None, u, y).
    """
    n = len(c)
    m_eq = len(b_eq)
    m_ge = len(b_ge)
    n_orig = n + m_ge

    rows = []
    rhs = []
    row_meta = []
    for i in range(m_eq):
        r = [Fr(v) for v in A_eq[i]] + [Fr(0)] * m_ge
        b = Fr(b_eq[i])
        sgn = 1
        if b < 0:
            r = [-v for v in r]
            b = -b
            sgn = -1
        rows.append(r)
        rhs.append(b)
        row_meta.append(("eq", i, sgn))
    for i in range(m_ge):
        r = [Fr(v) for v in A_ge[i]] + [Fr(0)] * m_ge
        r[n + i] = Fr(-1)
        b = Fr(b_ge[i])
        sgn = 1
        if b < 0:
            r = [-v for v in r]
            b = -b
            sgn = -1
        rows.append(r)
        rhs.append(b)
        row_meta.append(("ge", i, sgn))

    m = len(rows)
    n_tot = n_orig + m
    tab = [rows[i] + [Fr(1 if j == i else 0) for j in range(m)] + [rhs[i]] for i in range(m)]
    obj = [Fr(0)] * n_orig + [Fr(1)] * m + [Fr(0)]
    basis = [n_orig + i for i in range(m)]
    for i in range(m):
        for j in range(n_tot + 1):
            obj[j] -= tab[i][j]
    tab.append(obj)

    def pivot(pr, pc):
        piv = tab[pr][pc]
        tab[pr] = [fdiv(v, piv) for v in tab[pr]]
        for r in range(len(tab)):
            if r == pr:
                continue
            fac = tab[r][pc]
            if fac != 0:
                tab[r] = [tab[r][j] - fac * tab[pr][j] for j in range(n_tot + 1)]
        basis[pr] = pc

    def solve_phase(num_vars):
        while True:
            pc = -1
            for j in range(num_vars):
                if tab[-1][j] < 0:
                    pc = j
                    break
            if pc == -1:
                return "optimal"
            pr = -1
            best = None
            for i in range(m):
                a = tab[i][pc]
                if a > 0:
                    rat = fdiv(tab[i][-1], a)
                    if pr == -1 or rat < best or (rat == best and basis[i] < basis[pr]):
                        pr = i
                        best = rat
            if pr == -1:
                return "unbounded"
            pivot(pr, pc)

    solve_phase(n_tot)
    if -tab[-1][-1] > 0:
        y_std = [Fr(1) - tab[-1][n_orig + i] for i in range(m)]
        u = [Fr(0)] * m_eq
        y = [Fr(0)] * m_ge
        for i, (tp, idx, sgn) in enumerate(row_meta):
            if tp == "eq":
                u[idx] = sgn * y_std[i]
            else:
                y[idx] = sgn * y_std[i]
        return ("infeasible", None, None, u, y)

    # Drive any zero-valued artificial variables out of the basis when possible
    for i in range(m):
        if basis[i] >= n_orig:
            found = -1
            for j in range(n_orig):
                if tab[i][j] != 0:
                    found = j
                    break
            if found != -1:
                pivot(i, found)

    # Phase II: artificial columns track B^{-1} for exact dual extraction
    c_full = [Fr(v) for v in c] + [Fr(0)] * (m_ge + m) + [Fr(0)]
    tab[-1] = c_full[:]
    for i in range(m):
        cb = c_full[basis[i]]
        if cb != 0:
            tab[-1] = [tab[-1][j] - cb * tab[i][j] for j in range(n_tot + 1)]
    st = solve_phase(n_orig)
    ok("exact", st == "optimal", "Phase II bounded optimal")

    x = [Fr(0)] * n
    for i in range(m):
        if basis[i] < n:
            x[basis[i]] = tab[i][-1]
    val = -tab[-1][-1]
    y_std = [-tab[-1][n_orig + i] for i in range(m)]
    u = [Fr(0)] * m_eq
    y = [Fr(0)] * m_ge
    for i, (tp, idx, sgn) in enumerate(row_meta):
        if tp == "eq":
            u[idx] = sgn * y_std[i]
        else:
            y[idx] = sgn * y_std[i]
    return ("optimal", val, x, u, y)


def verify_lp_optimal(A_eq, b_eq, A_ge, b_ge, c, val, x, u, y, label):
    """Independent zero-trust verifier of primal feasibility, dual feasibility and strong duality."""
    n = len(c)
    eq("exact", len(x), n, "%s: primal dimension" % label)
    for j in range(n):
        le("exact", Fr(0), x[j], "%s: x[%d] >= 0" % (label, j))
    for i, row in enumerate(A_eq):
        s = sum((Fr(row[j]) * x[j] for j in range(n)), Fr(0))
        eq("exact", s, Fr(b_eq[i]), "%s: eq row %d" % (label, i))
    for i, row in enumerate(A_ge):
        s = sum((Fr(row[j]) * x[j] for j in range(n)), Fr(0))
        le("exact", Fr(b_ge[i]), s, "%s: ge row %d" % (label, i))
    primal_obj = sum((Fr(c[j]) * x[j] for j in range(n)), Fr(0))
    eq("exact", primal_obj, Fr(val), "%s: primal obj == val" % label)

    for i in range(len(b_ge)):
        le("exact", Fr(0), y[i], "%s: dual y[%d] >= 0" % (label, i))
    for j in range(n):
        lhs = sum((u[i] * Fr(A_eq[i][j]) for i in range(len(b_eq))), Fr(0))
        lhs += sum((y[i] * Fr(A_ge[i][j]) for i in range(len(b_ge))), Fr(0))
        le("exact", lhs, Fr(c[j]), "%s: dual col %d <= c[%d]" % (label, j, j))
    dual_obj = sum((u[i] * Fr(b_eq[i]) for i in range(len(b_eq))), Fr(0))
    dual_obj += sum((y[i] * Fr(b_ge[i]) for i in range(len(b_ge))), Fr(0))
    eq("exact", dual_obj, Fr(val), "%s: strong duality dual_obj == primal_obj" % label)


def verify_lp_infeasible(A_eq, b_eq, A_ge, b_ge, u, y, label):
    """Independent zero-trust verifier of an exact Farkas infeasibility certificate."""
    n = len(A_eq[0]) if A_eq else len(A_ge[0])
    for i in range(len(b_ge)):
        le("exact", Fr(0), y[i], "%s: Farkas y[%d] >= 0" % (label, i))
    for j in range(n):
        lhs = sum((u[i] * Fr(A_eq[i][j]) for i in range(len(b_eq))), Fr(0))
        lhs += sum((y[i] * Fr(A_ge[i][j]) for i in range(len(b_ge))), Fr(0))
        le("exact", lhs, Fr(0), "%s: Farkas col %d <= 0" % (label, j))
    rhs = sum((u[i] * Fr(b_eq[i]) for i in range(len(b_eq))), Fr(0))
    rhs += sum((y[i] * Fr(b_ge[i]) for i in range(len(b_ge))), Fr(0))
    lt("exact", Fr(0), rhs, "%s: Farkas contradiction rhs > 0" % label)
    return rhs


# ---------------------------------------------------------------------------
# Symbolic Shift Polytope, Stationary Markov Extension & Hierholzer Realization
# ---------------------------------------------------------------------------
def all_words(b, L):
    res = [()]
    for _ in range(L):
        res = [w + (d,) for w in res for d in range(b)]
    return res


def shift_polytope(b, L):
    """Returns (W, idx, A_eq, b_eq) for shift-consistent word distributions on Sigma_b^L."""
    W = all_words(b, L)
    idx = {w: i for i, w in enumerate(W)}
    A_eq = [[Fr(1)] * len(W)]
    b_eq = [Fr(1)]
    if L >= 2:
        U = all_words(b, L - 1)
        for u in U[:-1]:  # last equation is minus the sum of the first b^{L-1}-1 equations
            row = [Fr(0)] * len(W)
            for a in range(b):
                row[idx[(a,) + u]] += 1
                row[idx[u + (a,)]] -= 1
            A_eq.append(row)
            b_eq.append(Fr(0))
    return W, idx, A_eq, b_eq


def verify_markov_extension(b, L, p_vec, label):
    """Verifies Theorem A3.1 (Stationary Markov Extension) exactly in Fraction arithmetic
    at lengths L, L+1 and L+2.
    """
    W = all_words(b, L)
    p = {W[i]: Fr(p_vec[i]) for i in range(len(W))}
    eq("exact", sum(p.values(), Fr(0)), Fr(1), "%s: sum p = 1" % label)
    U = all_words(b, L - 1)
    q = {}
    for u in U:
        s_out = sum((p[u + (a,)] for a in range(b)), Fr(0))
        s_in = sum((p[(a,) + u] for a in range(b)), Fr(0))
        eq("exact", s_out, s_in, "%s: shift consistency at %s" % (label, u))
        q[u] = s_out

    # Canonical order-(L-1) Markov kernel P(u, a)
    P = {}
    for u in U:
        for a in range(b):
            P[(u, a)] = fdiv(p[u + (a,)], q[u]) if q[u] > 0 else fdiv(1, b)

    # Extend to length L+1 and L+2 and check BOTH right-marginal and left-marginal (shift invariance)
    mu_cur = dict(p)
    for m in (L + 1, L + 2):
        Wm = all_words(b, m)
        mu_next = {}
        for w in Wm:
            pref = w[:-1]
            u_tail = w[m - L:m - 1]
            a_last = w[-1]
            mu_next[w] = mu_cur[pref] * P[(u_tail, a_last)]
            le("exact", Fr(0), mu_next[w], "%s: mu_%d(%s) >= 0" % (label, m, w))
        eq("exact", sum(mu_next.values(), Fr(0)), Fr(1), "%s: sum mu_%d = 1" % (label, m))
        for v in mu_cur:
            r_sum = sum((mu_next[v + (a,)] for a in range(b)), Fr(0))
            l_sum = sum((mu_next[(a,) + v] for a in range(b)), Fr(0))
            eq("exact", r_sum, mu_cur[v], "%s: right consistency len %d at %s" % (label, m, v))
            eq("exact", l_sum, mu_cur[v], "%s: shift invariance len %d at %s" % (label, m, v))
        mu_cur = mu_next


def hierholzer_decompose(b, L, p_vec, label):
    """Exact Hierholzer cycle decomposition of a rational p in P_b(L) into directed cycles on B(b, L-1)."""
    W = all_words(b, L)
    M = 1
    for v in p_vec:
        M = lcm(M, Fr(v).denominator)
    counts = {}
    adj = {}
    for i, w in enumerate(W):
        c = int(Fr(p_vec[i]) * M)
        if c > 0:
            u = w[:-1]
            v = w[1:]
            counts[w] = c
            adj.setdefault(u, []).extend([v] * c)
    # Extract Eulerian cycles component by component
    cycles = []
    remaining = {u: list(vs) for u, vs in adj.items()}
    while True:
        start = next((u for u, vs in remaining.items() if vs), None)
        if start is None:
            break
        stack = [start]
        circuit = []
        while stack:
            u = stack[-1]
            if remaining.get(u):
                stack.append(remaining[u].pop())
            else:
                circuit.append(stack.pop())
        circuit.reverse()
        # circuit has vertices v_0, v_1, ..., v_k with v_k == v_0; edges are (v_i, v_{i+1})
        edges = [circuit[i] + (circuit[i + 1][-1],) for i in range(len(circuit) - 1)]
        cycles.append(edges)
    # Verify exact reconstruction of p_vec
    recon = {w: Fr(0) for w in W}
    tot_edges = 0
    for cyc in cycles:
        tot_edges += len(cyc)
        for w in cyc:
            recon[w] += fdiv(1, M)
    eq("exact", tot_edges, M, "%s: Hierholzer total edge count == M" % label)
    for i, w in enumerate(W):
        eq("exact", recon[w], Fr(p_vec[i]), "%s: Hierholzer reconstructs p[%s]" % (label, w))
    return M, cycles


def verify_exact_ldlt_psd(mat, label):
    """Exact rational LDL^T verification for symmetric PSD matrices (zero floats!)."""
    n = len(mat)
    A = [[Fr(mat[i][j]) for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            eq("exact", A[i][j], A[j][i], "%s: symmetric (%d,%d)" % (label, i, j))
    L = [[Fr(1 if i == j else 0) for j in range(n)] for i in range(n)]
    D = [Fr(0)] * n
    for j in range(n):
        s = A[j][j] - sum((L[j][k] * L[j][k] * D[k] for k in range(j)), Fr(0))
        le("exact", Fr(0), s, "%s: pivot D[%d] >= 0" % (label, j))
        D[j] = s
        for i in range(j + 1, n):
            num = A[i][j] - sum((L[i][k] * L[j][k] * D[k] for k in range(j)), Fr(0))
            if D[j] == 0:
                eq("exact", num, Fr(0), "%s: zero-pivot consistency (%d,%d)" % (label, i, j))
                L[i][j] = Fr(0)
            else:
                L[i][j] = fdiv(num, D[j])
    # Reconstruct L D L^T and check exact identity
    for i in range(n):
        for j in range(n):
            val = sum((L[i][k] * D[k] * L[j][k] for k in range(n)), Fr(0))
            eq("exact", val, A[i][j], "%s: LDL^T exact reconstruction (%d,%d)" % (label, i, j))
    return L, D


def exact_det(mat):
    """Exact rational Bareiss/Gaussian determinant (zero floats)."""
    n = len(mat)
    A = [[Fr(mat[i][j]) for j in range(n)] for i in range(n)]
    det = Fr(1)
    for k in range(n):
        piv = -1
        for i in range(k, n):
            if A[i][k] != 0:
                piv = i
                break
        if piv == -1:
            return Fr(0)
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            det = -det
        det *= A[k][k]
        for i in range(k + 1, n):
            fac = fdiv(A[i][k], A[k][k])
            for j in range(k, n):
                A[i][j] -= fac * A[k][j]
    return det


def exact_orbit_discrepancy(pts):
    """Exact extreme discrepancy D = sup_{0 <= u < v <= 1} |nu([u, v)) - (v - u)| for finite rational orbit."""
    n = len(pts)
    xs = sorted(Fr(t) for t in pts)
    best = Fr(0)
    # Supremum over [u, v) is attained at endpoints in {0, 1} union xs (from left or right)
    # Using exact order-statistic formula:
    # max(v - u - count/n) and max(count/n - (v - u))
    for i in range(n):
        for j in range(i, n):
            # [xs[i], xs[j]+eps): mass >= (j - i + 1)/n, len -> xs[j] - xs[i]
            d1 = fdiv(j - i + 1, n) - (xs[j] - xs[i])
            if d1 > best:
                best = d1
            # (xs[i], xs[j]): mass <= (j - i - 1)/n (for j > i), len -> xs[j] - xs[i]
            if j > i:
                d2 = (xs[j] - xs[i]) - fdiv(j - i - 1, n)
                if d2 > best:
                    best = d2
    # Also check intervals touching 0 and 1: [0, xs[0]) and (xs[-1], 1) and [0, xs[i]) and (xs[i], 1)
    for i in range(n):
        d_left = xs[i] - fdiv(i, n)
        d_right = (Fr(1) - xs[i]) - fdiv(n - 1 - i, n)
        for d in (d_left, d_right):
            if d > best:
                best = d
    # Complement of [0, xs[0]) union [xs[-1]+eps, 1): empty gap of length xs[0] + (1 - xs[-1]) if wrapped,
    # on [0, 1) the largest empty open interval is max(xs[0], 1 - xs[-1], max_i (xs[i+1] - xs[i]))
    return best


# ---------------------------------------------------------------------------
# Section 2: A1 & A3 Core Engine Verification
# ---------------------------------------------------------------------------
def verify_section_a1_a3():
    section("2. A1 & A3: Exact Simplex, Markov Extension, Hierholzer, Rational SOS & Discrepancy Bridge")

    # 2.1 Stationary Markov Extension + Hierholzer on nonuniform shift-consistent distributions
    W3, idx3, A_eq3, b_eq3 = shift_polytope(2, 3)
    # Test distribution: 1/3*(0)^inf + 1/3*(01)^inf + 1/3*(001)^inf
    p_mix = [Fr(0)] * 8
    p_mix[idx3[(0, 0, 0)]] += Fr(1, 3)
    p_mix[idx3[(0, 1, 0)]] += Fr(1, 6)
    p_mix[idx3[(1, 0, 1)]] += Fr(1, 6)
    for w in ((0, 0, 1), (0, 1, 0), (1, 0, 0)):
        p_mix[idx3[w]] += Fr(1, 9)
    verify_markov_extension(2, 3, p_mix, "A3.1 mixed L=3 distribution")
    M_mix, cycs_mix = hierholzer_decompose(2, 3, p_mix, "A3.1 Hierholzer mixed L=3")
    eq("exact", M_mix, 18, "A3.1 common denominator M=18")
    # Multi-component Hierholzer test: E_2 = 1/2*delta_{0^inf} + 1/2*delta_{1^inf} has 2 disconnected components
    p_e2_3 = [Fr(1, 2) if i in (0, 7) else Fr(0) for i in range(8)]
    M_e2, cycs_e2 = hierholzer_decompose(2, 3, p_e2_3, "A3.1 Hierholzer multi-component E_2")
    eq("exact", M_e2, 2, "A3.1 E_2 denominator M=2")
    eq("exact", len(cycs_e2), 2, "A3.1 E_2 decomposes into 2 disconnected Eulerian cycles")

    # Also test a genuine non-binary base b=3 distribution at L=2
    W3_2, idx3_2, _, _ = shift_polytope(3, 2)
    # 1/2*(0)^inf + 1/2*(1)^inf in base 3: witness that B_{D^+=1}^{(3)} is strictly smaller than B_trans^{(3)}!
    p_b3 = [Fr(0)] * 9
    p_b3[idx3_2[(0, 0)]] = Fr(1, 2)
    p_b3[idx3_2[(1, 1)]] = Fr(1, 2)
    verify_markov_extension(3, 2, p_b3, "A1 base-3 zero-transition D=1/2 witness")
    tau_b3 = sum((p_b3[idx3_2[(a, c)]] for a in range(3) for c in range(3) if a != c), Fr(0))
    eq("exact", tau_b3, Fr(0), "base-3 1/2*delta_0 + 1/2*delta_1 has zero transitions")
    disc_b3 = exact_orbit_discrepancy([Fr(0), Fr(1, 2)])
    eq("exact", disc_b3, Fr(1, 2), "base-3 1/2*delta_0 + 1/2*delta_1 has D = 1/2 < 1 (strictly outside B_{D^+=1}^{(3)})")

    # 2.2 Symbolic-to-circle adjacent-pair discrepancy upper bound on rational orbits 1/3, 1/5, 1/7
    for denom, orbit in [(3, [Fr(1, 3), Fr(2, 3)]),
                         (5, [Fr(1, 5), Fr(2, 5), Fr(4, 5), Fr(3, 5)]),
                         (7, [Fr(1, 7), Fr(2, 7), Fr(4, 7)])]:
        D_exact = exact_orbit_discrepancy(orbit)
        L = 3
        counts = [Fr(0)] * (1 << L)
        for t in orbit:
            k = int(t * (1 << L))
            counts[k] += fdiv(1, len(orbit))
        adj_max = max(counts[k] + counts[(k + 1) % (1 << L)] for k in range(1 << L))
        upper = max(Fr(1) - fdiv(1, 1 << L), adj_max)
        le("exact", D_exact, upper, "D(1/%d; 2) <= max(1 - 2^-3, adj_max)" % denom)
        lt("exact", upper, Fr(1), "adjacent-pair L=3 bound certifies D(1/%d; 2) < 1" % denom)

    # 2.3 Exact rational SOS / LDL^T certificate for 2x2 Toeplitz Gram constraint
    # If |S(1)| <= 3/5 (so S^2 <= 9/25), then det G_2(1) = 1 - S^2 >= 16/25 = gamma.
    # Exact rational Schur-complement PSD matrix M = [[1, S], [S, 1 - gamma]] at S = 3/5, gamma = 16/25:
    L_sos, D_sos = verify_exact_ldlt_psd([[Fr(1), Fr(3, 5)], [Fr(3, 5), Fr(9, 25)]], "A3 rational SOS Schur")
    eq("exact", D_sos[0], Fr(1), "exact boundary PSD pivot D[0] == 1")
    eq("exact", D_sos[1], Fr(0), "exact boundary PSD pivot D[1] == 0")
    # Strict interior example: S = 1/2, gamma = 1/2 -> M = [[1, 1/2], [1/2, 1/2]] strictly PD
    _, D_sos2 = verify_exact_ldlt_psd([[Fr(1), Fr(1, 2)], [Fr(1, 2), Fr(1, 2)]], "A3 rational SOS interior")
    eq("exact", D_sos2[0], Fr(1), "strict PD pivot D[0] == 1")
    eq("exact", D_sos2[1], Fr(1, 4), "strict PD pivot D[1] == 1/4")

    print("  [exact] Markov extension (L->L+1->L+2), Hierholzer (M=%d, %d cycles), base-3 separation, "
          "L=3 adjacent-pair discrepancy and exact LDL^T SOS all certified" % (M_mix, len(cycs_mix)))


# ---------------------------------------------------------------------------
# Section 3 (A4): Exact Coupled-Orbit Rational-Scaling Automaton G_{b,q}
# ---------------------------------------------------------------------------
def build_coupling_automaton(b, q):
    """Carry transducer b * c + dx = q * dy + c' for q * {b^n y} == {b^n x} (mod 1)."""
    edges = []
    for c in range(q):
        for dx in range(b):
            val = b * c + dx
            dy, c2 = divmod(val, q)
            edges.append((c, dx, dy, c2))
    return edges


def verify_section_a4():
    section("3. A4: Coupled-Orbit Rational-Scaling Transducers G_{b,q} & Grid-Switching Separation")

    # 3.1 Verify determinism, exact equation and digit-complement symmetry for (2,3), (2,5), (2,7), (3,2)
    for b, q in [(2, 3), (2, 5), (2, 7), (3, 2)]:
        edges = build_coupling_automaton(b, q)
        eq("exact", len(edges), b * q, "G_{%d,%d} has b*q edges" % (b, q))
        edge_set = set(edges)
        for c, dx, dy, c2 in edges:
            eq("exact", b * c + dx, q * dy + c2, "carry equation in G_{%d,%d}" % (b, q))
            ok("exact", 0 <= dy < b and 0 <= c2 < q, "range check in G_{%d,%d}" % (b, q))
            # Complement symmetry: (q - 1 - c, b - 1 - dx, b - 1 - dy, q - 1 - c2)
            sym = (q - 1 - c, b - 1 - dx, b - 1 - dy, q - 1 - c2)
            ok("exact", sym in edge_set, "complement automorphism in G_{%d,%d}" % (b, q))

    # 3.2 Exhaustive analysis of all 24 length-3 paths in G_{2,3}
    edges23 = build_coupling_automaton(2, 3)
    paths2 = [(e1, e2) for e1 in edges23 for e2 in edges23 if e1[3] == e2[0]]
    paths3 = [(e1, e2, e3) for (e1, e2) in paths2 for e3 in edges23 if e2[3] == e3[0]]
    eq("exact", len(paths2), 12, "G_{2,3} has 12 length-2 paths")
    eq("exact", len(paths3), 24, "G_{2,3} has 24 length-3 paths")

    by_wy = {}
    for e1, e2, e3 in paths3:
        wy = (e1[2], e2[2], e3[2])
        wx = (e1[1], e2[1], e3[1])
        by_wy.setdefault(wy, []).append(wx)

    # Pointwise exact theorem: wy in {001, 110} => dx[0] != dx[1] (SAME-INDEX x-transition!)
    for wy in [(0, 0, 1), (1, 1, 0)]:
        for wx in by_wy[wy]:
            ok("exact", wx[0] != wx[1], "G_{2,3}: wy=%s forces same-index x-transition (%s)" % (wy, wx))
    # wy in {011, 100} => x-transition at index 0 or 1
    for wy in [(0, 1, 1), (1, 0, 0)]:
        for wx in by_wy[wy]:
            ok("exact", (wx[0] != wx[1]) or (wx[1] != wx[2]),
               "G_{2,3}: wy=%s forces x-transition within 1 step (%s)" % (wy, wx))
    # wy in {000, 010, 101, 111} admit zero-transition x-paths (3-torsion grid Gamma_3!)
    for wy in [(0, 0, 0), (0, 1, 0), (1, 0, 1), (1, 1, 1)]:
        has_zero_xtr = any((wx[0] == wx[1] == wx[2]) for wx in by_wy[wy])
        ok("exact", has_zero_xtr, "G_{2,3}: wy=%s admits zero-transition x-path on Gamma_3" % (wy,))

    # 3.3 Exact stationary path LP on G_{2,3}: verify tau(x) >= p_y(001) + p_y(110) = tau(y) - p_y(010) - p_y(101)
    p2_idx = {p: i for i, p in enumerate(paths2)}
    A_eq = [[Fr(1)] * len(paths3)]
    b_eq = [Fr(1)]
    for p2 in paths2[:-1]:
        row = [Fr(0)] * len(paths3)
        for i, (e1, e2, e3) in enumerate(paths3):
            if (e2, e3) == p2:
                row[i] += 1
            if (e1, e2) == p2:
                row[i] -= 1
        A_eq.append(row)
        b_eq.append(Fr(0))

    tau_x = [Fr(1 if e1[1] != e2[1] else 0) for (e1, e2, e3) in paths3]
    tau_y = [Fr(1 if e1[2] != e2[2] else 0) for (e1, e2, e3) in paths3]
    alt_y = [Fr(1 if (e1[2], e2[2], e3[2]) in ((0, 1, 0), (1, 0, 1)) else 0) for (e1, e2, e3) in paths3]
    c_diff = [tau_x[i] - (tau_y[i] - alt_y[i]) for i in range(len(paths3))]
    st, val, x_opt, u_opt, y_opt = simplex_min(A_eq, b_eq, [], [], c_diff)
    ok("exact", st == "optimal", "G_{2,3} gap LP optimal")
    eq("exact", val, Fr(0), "exact sharp bound min[tau(x) - (tau(y) - f_010(y) - f_101(y))] == 0")
    verify_lp_optimal(A_eq, b_eq, [], [], c_diff, val, x_opt, u_opt, y_opt, "A4 G_{2,3} exact bridge")

    print("  [exact] G_{2,3} 24-path automaton certified: wy in {001,110} => same-index x-transition; "
          "LP proves sharp tau(x) >= tau(y) - (f_010(y) + f_101(y))")
    return paths2, paths3, A_eq, b_eq, tau_x, tau_y, alt_y


# ---------------------------------------------------------------------------
# Section 4 (A5): Solved Controls
# ---------------------------------------------------------------------------
def verify_solved_controls():
    section("4. A5: Solved Controls (Stoneham, E(8), E_2, E_2^2, GF-45, Bernoulli/Markov, Resets, NAF)")

    # Control 1: Stoneham alpha(2, 3) -> lambda_2 at L = 2, 3, 4
    for L in (2, 3, 4):
        W, _, A_eq, b_eq = shift_polytope(2, L)
        lam = [fdiv(1, 1 << L)] * (1 << L)
        verify_markov_extension(2, L, lam, "Control 1 Stoneham lambda_2 L=%d" % L)
        M_lam, _ = hierholzer_decompose(2, L, lam, "Control 1 Hierholzer lambda_2 L=%d" % L)
        eq("exact", M_lam, 1 << L, "de Bruijn period 2^%d" % L)

    # Control 2: Disjunctive nonnormal E(8) (GF-36 kernel-verified f_1 <= 29/60)
    W3, idx3, A_eq3, b_eq3 = shift_polytope(2, 3)
    f1_3 = [Fr(1 if w[0] == 1 else 0) for w in W3]
    tau_3 = [Fr(1 if w[0] != w[1] else 0) for w in W3]
    # 2a. G_1 (f_1 = 1/2) + (f_1 <= 29/60) is Farkas-infeasible!
    st, _, _, u_f, y_f = simplex_min(
        A_eq3 + [f1_3], b_eq3 + [Fr(1, 2)],
        [[-v for v in f1_3]], [Fr(-29, 60)],
        [Fr(0)] * 8
    )
    ok("exact", st == "infeasible", "Control 2 E(8): G_1 cap {f_1 <= 29/60} infeasible")
    verify_lp_infeasible(A_eq3 + [f1_3], b_eq3 + [Fr(1, 2)], [[-v for v in f1_3]], [Fr(-29, 60)], u_f, y_f,
                         "Control 2 E(8) non-simple-normality")
    # 2b. Exact lower discrepancy gap: min (1/2 - f_1) >= 1/60
    c_gap = [Fr(1, 2) - f1_3[i] for i in range(8)]
    st, val, x_e8, u_e8, y_e8 = simplex_min(A_eq3, b_eq3, [[-v for v in f1_3]], [Fr(-29, 60)], c_gap)
    eq("exact", val, Fr(1, 60), "Control 2 E(8): D^-(E(8); 2) >= 1/60 from GF-36")
    verify_lp_optimal(A_eq3, b_eq3, [[-v for v in f1_3]], [Fr(-29, 60)], c_gap, val, x_e8, u_e8, y_e8, "Control 2 E(8) D^-")
    # 2c. f_1 <= 29/60 ALONE cannot exclude K_2 (min tau = 0 at delta_{0^inf})
    st, val_tau, x_tau, u_tau, y_tau = simplex_min(A_eq3, b_eq3, [[-v for v in f1_3]], [Fr(-29, 60)], tau_3)
    eq("exact", val_tau, Fr(0), "Control 2 E(8): f_1 <= 29/60 alone allows tau = 0 (K_2)")
    verify_lp_optimal(A_eq3, b_eq3, [[-v for v in f1_3]], [Fr(-29, 60)], tau_3, val_tau, x_tau, u_tau, y_tau, "Control 2 E(8) K_2 witness")

    # Control 3: Euler products E_2 (GF-03) and E_2^2 (GF-74 c_* >= 114825293/10^9)
    W4, idx4, A_eq4, b_eq4 = shift_polytope(2, 4)
    p_e2 = [Fr(0)] * 16
    p_e2[idx4[(0, 0, 0, 0)]] = Fr(1, 2)
    p_e2[idx4[(1, 1, 1, 1)]] = Fr(1, 2)
    verify_markov_extension(2, 4, p_e2, "Control 3 E_2 limit measure")
    f1_4 = [Fr(1 if w[0] == 1 else 0) for w in W4]
    tau_4 = [Fr(1 if w[0] != w[1] else 0) for w in W4]
    eq("exact", sum(f1_4[i] * p_e2[i] for i in range(16)), Fr(1, 2), "E_2 is simply normal (f_1 = 1/2)")
    eq("exact", sum(tau_4[i] * p_e2[i] for i in range(16)), Fr(0), "E_2 has tau = 0 (in K_2)")

    c_star = Fr(114825293, 1000000000)
    e0000 = [Fr(1 if i == 0 else 0) for i in range(16)]
    e1111 = [Fr(1 if i == 15 else 0) for i in range(16)]
    # 3a. G_4 (p_w = 1/16) + (p_0000 >= c_star, p_1111 >= c_star) is Farkas-infeasible!
    A_eq_g4 = A_eq4 + [[Fr(1 if j == i else 0) for j in range(16)] for i in range(16)]
    b_eq_g4 = b_eq4 + [Fr(1, 16)] * 16
    st, _, _, u_e22, y_e22 = simplex_min(A_eq_g4, b_eq_g4, [e0000, e1111], [c_star, c_star], [Fr(0)] * 16)
    ok("exact", st == "infeasible", "Control 3 E_2^2: GF-74 c_* excludes G_4 (non-4-normal)")
    verify_lp_infeasible(A_eq_g4, b_eq_g4, [e0000, e1111], [c_star, c_star], u_e22, y_e22, "Control 3 E_2^2 non-4-normal")
    # 3b. Constant-block bounds c_* <= f_{0^4}, f_{1^4} <= 1 - c_* ALONE admit E_2 (tau = 0, K_2!)
    A_ge_e22 = [e0000, e1111, [-v for v in e0000], [-v for v in e1111]]
    b_ge_e22 = [c_star, c_star, -(Fr(1) - c_star), -(Fr(1) - c_star)]
    st, val_t22, x_t22, u_t22, y_t22 = simplex_min(A_eq4, b_eq4, A_ge_e22, b_ge_e22, tau_4)
    eq("exact", val_t22, Fr(0), "Control 3 E_2^2: constant-block bounds alone allow tau = 0 (E_2 witness)")
    verify_lp_optimal(A_eq4, b_eq4, A_ge_e22, b_ge_e22, tau_4, val_t22, x_t22, u_t22, y_t22, "Control 3 E_2^2 K_2 witness")

    # Control 4: GF-45 prescribed reciprocal mixtures (1 - alpha)*lambda_2 + alpha*delta_{0^inf}
    for alpha in (Fr(0), Fr(1, 4), Fr(1, 2), Fr(3, 4), Fr(1)):
        p_a = [(Fr(1) - alpha) * Fr(1, 8) + (alpha if i == 0 else Fr(0)) for i in range(8)]
        verify_markov_extension(2, 3, p_a, "Control 4 GF-45 mixture alpha=%s" % alpha)
        for r in (2, 3, 4, 5):
            G_r = [[Fr(1) if i == j else alpha for j in range(r)] for i in range(r)]
            det_g = exact_det(G_r)
            expected = ((Fr(1) - alpha) ** (r - 1)) * (Fr(1) + (r - 1) * alpha)
            eq("exact", det_g, expected, "GF-45/GF-49 mixture Toeplitz det (alpha=%s, r=%d)" % (alpha, r))

    # Control 5: Biased Bernoulli(1/3) & 2-state symmetric Markov chains (p = 1/4, 3/4)
    p_bern = [Fr(1, 3) ** sum(w) * Fr(2, 3) ** (3 - sum(w)) for w in W3]
    verify_markov_extension(2, 3, p_bern, "Control 5 Bern(1/3)")
    tau_bern = sum((tau_3[i] * p_bern[i] for i in range(8)), Fr(0))
    eq("exact", tau_bern, Fr(4, 9), "Bern(1/3) has tau = 4/9 > 0 (D^+ < 1 while a_* = 0)")
    # Exact dyadic [0, 1/4) mass of Bern(1/3) is 4/9 -> D >= 4/9 - 1/4 = 7/36
    m00_bern = p_bern[idx3[(0, 0, 0)]] + p_bern[idx3[(0, 0, 1)]]
    eq("exact", m00_bern - Fr(1, 4), Fr(7, 36), "Bern(1/3) [0,1/4) excess = 7/36")
    for p_tr in (Fr(1, 4), Fr(3, 4)):
        p_mk = []
        for w in W3:
            prob = Fr(1, 2)
            for j in range(2):
                prob *= p_tr if w[j] != w[j + 1] else (Fr(1) - p_tr)
            p_mk.append(prob)
        verify_markov_extension(2, 3, p_mk, "Control 5 symmetric Markov p=%s" % p_tr)
        eq("exact", sum(f1_3[i] * p_mk[i] for i in range(8)), Fr(1, 2), "Markov p=%s simply normal" % p_tr)
        eq("exact", sum(tau_3[i] * p_mk[i] for i in range(8)), p_tr, "Markov p=%s tau == p" % p_tr)

    # Control 6: Reset countermodel (GF-47 / GF-50 / GF-55): geometric resets at 2^k
    for K in (6, 10, 14):
        N = 1 << K
        # Digit 1 only at positions 2^j - 1 for 1 <= j <= K -> at most 2*K transitions in [0, N)
        bits = [0] * (N + 1)
        for j in range(1, K + 1):
            bits[(1 << j) - 1] = 1
        tr_cnt = sum(1 for n in range(N) if bits[n] != bits[n + 1])
        le("exact", tr_cnt, 2 * K, "Control 6 reset countermodel N=2^%d transitions <= 2K" % K)
        le("exact", fdiv(tr_cnt, N), fdiv(2 * K, N), "Control 6 transition freq <= 2K/2^K -> 0")

    # Control 7: Sparse signed-digit / NAF controls (GF-44 order-3 barrier & E_+(8) non-4-normality)
    naf4 = [Fr(1 if 3 <= i <= 12 else 0) for i in range(16)]
    # 7a. Exact 3-normal 4-cycle witness attaining GF-44 g_bar_3 = 1/4 (naf4 = 1/2)
    p_naf3 = [Fr(0)] * 16
    for w in [(0, 0, 0, 0), (1, 1, 1, 1), (0, 0, 1, 0), (0, 1, 0, 0),
              (1, 0, 0, 1), (1, 1, 0, 1), (1, 0, 1, 1), (0, 1, 1, 0)]:
        p_naf3[idx4[w]] = Fr(1, 8)
    verify_markov_extension(2, 4, p_naf3, "Control 7 GF-44 order-3 NAF witness")
    hierholzer_decompose(2, 4, p_naf3, "Control 7 Hierholzer order-3 NAF witness")
    for u in all_words(2, 3):
        eq("exact", p_naf3[idx4[u + (0,)]] + p_naf3[idx4[u + (1,)]], Fr(1, 8),
           "Control 7 witness 3-normal at %s" % (u,))
    eq("exact", sum(naf4[i] * p_naf3[i] for i in range(16)), Fr(1, 2),
       "Control 7 witness attains naf4 = 1/2 = 2 * g_bar_3 (rho = 1/4)")

    # 7b. Exact Farkas infeasibility of G_4 under E_+(8)'s kernel-verified GF-44 bound naf4 <= 937/1500
    rho_e8 = Fr(937, 3000)
    st, _, _, u_n8, y_n8 = simplex_min(A_eq_g4, b_eq_g4, [[-v for v in naf4]], [-2 * rho_e8], [Fr(0)] * 16)
    ok("exact", st == "infeasible", "Control 7 E_+(8): GF-44 naf4 <= 937/1500 excludes G_4")
    verify_lp_infeasible(A_eq_g4, b_eq_g4, [[-v for v in naf4]], [-2 * rho_e8], u_n8, y_n8,
                         "Control 7 E_+(8) non-4-normal")
    # 7c. Pure NAF lower bound on p_0000 + p_1111 for E_+(64) (rho = 937/6000 < 1/4): >= 1 - 4*rho = 563/1500
    rho_e64 = Fr(937, 6000)
    c_ends = [Fr(1 if i in (0, 15) else 0) for i in range(16)]
    st, val_ends, x_ends, u_ends, y_ends = simplex_min(A_eq4, b_eq4, [[-v for v in naf4]], [-2 * rho_e64], c_ends)
    eq("exact", val_ends, Fr(1) - 4 * rho_e64, "Control 7 E_+(64): min (p_0000 + p_1111) == 1 - 4*rho = 563/1500")
    verify_lp_optimal(A_eq4, b_eq4, [[-v for v in naf4]], [-2 * rho_e64], c_ends, val_ends, x_ends, u_ends, y_ends,
                      "Control 7 E_+(64) ends")

    print("  [exact] all 7 solved control families certified (Stoneham, E(8), E_2/E_2^2, GF-45, "
          "Bernoulli/Markov, resets, GF-44 NAF)")


# ---------------------------------------------------------------------------
# Section 5 (A5): Three Genuine Combined-Constraint Theorems + Redundant Control
# ---------------------------------------------------------------------------
def verify_combined_theorems(g23_data):
    section("5. A5: Three Genuine Combined-Constraint Theorems (Separate Insufficiency + Farkas Synergy)")

    # -----------------------------------------------------------------------
    # Theorem A5.1: Digit-Mass Upper Bound (f_1 <= alpha) + Zero-Run Exclusion
    # (f_{0^L} <= 1 - beta) with alpha < beta  ==>  tau >= 2(beta - alpha)/(L - 1) > 0  ==>  D^+ < 1
    # -----------------------------------------------------------------------
    for L, alpha, beta in [(3, Fr(1, 3), Fr(1, 2)),
                           (3, Fr(29, 60), Fr(3, 5)),
                           (4, Fr(1, 4), Fr(1, 2)),
                           (5, Fr(1, 5), Fr(3, 5))]:
        W, idx, A_eq, b_eq = shift_polytope(2, L)
        n = len(W)
        f1 = [Fr(1 if w[0] == 1 else 0) for w in W]
        f0L = [Fr(1 if i == 0 else 0) for i in range(n)]
        tau = [Fr(1 if w[0] != w[1] else 0) for w in W]

        # Separate insufficiency 1: f_1 <= alpha alone admits delta_{0^inf} (tau = 0, K_2)
        st1, v1, x1, u1, y1 = simplex_min(A_eq, b_eq, [[-v for v in f1]], [-alpha], tau)
        eq("exact", v1, Fr(0), "Thm A5.1 (L=%d): C1 alone allows tau = 0" % L)
        verify_lp_optimal(A_eq, b_eq, [[-v for v in f1]], [-alpha], tau, v1, x1, u1, y1, "Thm A5.1 C1 alone L=%d" % L)

        # Separate insufficiency 2: f_{0^L} <= 1 - beta alone admits delta_{1^inf} (tau = 0, K_2)
        st2, v2, x2, u2, y2 = simplex_min(A_eq, b_eq, [[-v for v in f0L]], [-(Fr(1) - beta)], tau)
        eq("exact", v2, Fr(0), "Thm A5.1 (L=%d): C2 alone allows tau = 0" % L)
        verify_lp_optimal(A_eq, b_eq, [[-v for v in f0L]], [-(Fr(1) - beta)], tau, v2, x2, u2, y2, "Thm A5.1 C2 alone L=%d" % L)

        # Joint synergy: min tau == 2(beta - alpha)/(L - 1) > 0!
        expected = fdiv(2 * (beta - alpha), L - 1)
        A_ge = [[-v for v in f1], [-v for v in f0L]]
        b_ge = [-alpha, -(Fr(1) - beta)]
        st, val, x_opt, u_opt, y_opt = simplex_min(A_eq, b_eq, A_ge, b_ge, tau)
        eq("exact", val, expected, "Thm A5.1 (L=%d): joint min tau == 2(beta - alpha)/(L - 1)" % L)
        lt("exact", Fr(0), val, "Thm A5.1 (L=%d): strict positivity => D^+ < 1" % L)
        verify_lp_optimal(A_eq, b_eq, A_ge, b_ge, tau, val, x_opt, u_opt, y_opt, "Thm A5.1 joint L=%d" % L)
        verify_markov_extension(2, L, x_opt, "Thm A5.1 sharp minimizer Markov L=%d" % L)
        hierholzer_decompose(2, L, x_opt, "Thm A5.1 sharp minimizer Hierholzer L=%d" % L)

    # Exhaustive Lean-4-ready finite-sample identity check for Theorem A5.1 at L = 3:
    # For every w in Sigma_2^3: tau(w) + f1(w) + f000(w) - 1 + (Psi(w1 w2) - Psi(w0 w1)) >= 0
    # where Psi(00)=0, Psi(01)=0, Psi(10)=0, Psi(11)=0? Wait: check explicit shift potential:
    # 1 = 1_{000} + 1_{w0=1} + 1_{01*} + 1_{001}; and 1_{001} <= 1_{w1=0,w2=1} = 1_{01}(shift)!
    # With potential Psi(01) = 1, Psi(other) = 0:
    # 1_{01}(w0 w1) + 1_{10}(w0 w1) + (Psi(w1 w2) - Psi(w0 w1)) + 1_{w0=1} + 1_{000} - 1:
    # Wait: let Psi(00)=0, Psi(01)=-1, Psi(10)=0, Psi(11)=0 -> Psi(w1 w2) - Psi(w0 w1) = 1_{w0 w1 = 01} - 1_{w1 w2 = 01}!
    # Then tau(w) + (Psi(w1 w2) - Psi(w0 w1)) = (1_{01}+1_{10}) + (1_{01} - 1_{w1 w2 = 01}) -> wait:
    # we want 2*1_{01} - 1_{w1 w2 = 01} = 1_{01} + (1_{01} - 1_{w1 w2 = 01}) >= 1_{01} + 1_{001} - ...
    # Simpler: tau(w) - (1_{01}(w) + 1_{001}(w)) + (1_{01}(w1 w2) - 1_{01}(w0 w1))?
    # Wait: 1_{01}(w0 w1) + 1_{10}(w0 w1) + [1_{01}(w0 w1) - 1_{01}(w1 w2)]? No, shift-invariance says sum(1_{01} - 1_{10}) = 0!
    # With Phi_A51(u in Sigma_2^2): Phi(00)=0, Phi(01)=1, Phi(10)=0, Phi(11)=0:
    # Wait: we need sum_w (tau - (1 - f000 - f1)) = sum_w (1_{01} + 1_{10} - 1_{01*} - 1_{001}) = sum_w (1_{10} - 1_{001})
    # = sum_w (1_{01} - 1_{001}) = sum_w 1_{101} >= 0!
    # Check pointwise using 1-bit potential Phi(0)=0, Phi(1)=1 (for 1_{01} - 1_{10}) and 2-bit potential Psi(01)=1 (for 1_{01}(w0w1) - 1_{01}(w1w2)):
    # Combined potential theta(u0 u1) = (1 if u0 == 1 else 0) + (1 if u == (0,1) else 0) in {0, 1}:
    # Check: theta(w1 w2) - theta(w0 w1) = (w1 - w0) + (1_{w1 w2=01} - 1_{w0 w1=01})!
    # Note w1 - w0 = 1_{01} - 1_{10}!
    # So tau(w) + [theta(w1 w2) - theta(w0 w1)]? Let's test directly!
    # tau(w) - (w1 - w0) - (1_{w1w2=01} - 1_{w0w1=01})? No:
    # tau(w) + (w1 - w0) = (1_{01}+1_{10}) + (1_{01}-1_{10}) = 2*1_{01}!
    # And 2*1_{01} + (1_{w1w2=01} - 1_{w0w1=01}) = 1_{01} + 1_{w1w2=01} = 1_{01*} + 1_{001} + 1_{101} >= 1_{01*} + 1_{001} = 1 - 1_{000} - 1_{w0=1}!!
    def theta_a51(u):
        return (1 if u[0] == 1 else 0) + (1 if u == (0, 1) else 0)

    W3_all = all_words(2, 3)
    for w in W3_all:
        tau_w = 1 if w[0] != w[1] else 0
        f1_w = 1 if w[0] == 1 else 0
        f000_w = 1 if w == (0, 0, 0) else 0
        # Check exact integer identity: tau_w + (theta(w1 w2) - theta(w0 w1)) - (1 - f000_w - f1_w) == 1_{101}(w) >= 0!
        lhs = tau_w + (theta_a51(w[1:]) - theta_a51(w[:2])) - (1 - f000_w - f1_w)
        eq("exact", lhs, 1 if w == (1, 0, 1) else 0, "Thm A5.1 Lean-ready identity at w=%s" % (w,))

    # Verify sharp periodic witness (0^8 1^4)^inf (period 12) attains exact equality at L=3, alpha=1/3, beta=1/2
    per12 = [0] * 8 + [1] * 4
    f1_12 = fdiv(sum(per12), 12)
    f000_12 = fdiv(sum(1 for i in range(12) if per12[i] == per12[(i + 1) % 12] == per12[(i + 2) % 12] == 0), 12)
    tau_12 = fdiv(sum(1 for i in range(12) if per12[i] != per12[(i + 1) % 12]), 12)
    eq("exact", f1_12, Fr(1, 3), "Thm A5.1 sharp witness (0^8 1^4)^inf: f_1 == 1/3")
    eq("exact", f000_12, Fr(1, 2), "Thm A5.1 sharp witness (0^8 1^4)^inf: f_000 == 1/2")
    eq("exact", tau_12, Fr(1, 6), "Thm A5.1 sharp witness (0^8 1^4)^inf: tau == 1/6 (exact equality!)")

    # -----------------------------------------------------------------------
    # Theorem A5.2: Coupled-Orbit Rational Scaling 3*{2^n y} == {2^n x} (mod 1):
    # tau(y) >= tau_0  AND  f_010(y) + f_101(y) <= gamma (gamma < tau_0)
    #   ==>  tau(x) >= tau_0 - gamma > 0  ==>  D^+(x; 2) < 1
    # -----------------------------------------------------------------------
    paths2, paths3, A_eq_g, b_eq_g, tau_x, tau_y, alt_y = g23_data
    for tau0, gamma in [(Fr(1, 2), Fr(1, 4)), (Fr(1, 2), Fr(0)), (Fr(3, 5), Fr(1, 5))]:
        # Separate insufficiency 1: tau(y) >= tau0 alone allows tau(x) = 0 (y = 1/3 on 3-torsion grid!)
        st1, v1, x1, u1, y1 = simplex_min(A_eq_g, b_eq_g, [tau_y], [tau0], tau_x)
        eq("exact", v1, Fr(0), "Thm A5.2 (%s,%s): C1 alone allows tau(x) = 0" % (tau0, gamma))
        verify_lp_optimal(A_eq_g, b_eq_g, [tau_y], [tau0], tau_x, v1, x1, u1, y1, "Thm A5.2 C1 alone")

        # Separate insufficiency 2: f_010(y) + f_101(y) <= gamma alone allows tau(x) = 0 (y = 0!)
        st2, v2, x2, u2, y2 = simplex_min(A_eq_g, b_eq_g, [[-v for v in alt_y]], [-gamma], tau_x)
        eq("exact", v2, Fr(0), "Thm A5.2 (%s,%s): C2 alone allows tau(x) = 0" % (tau0, gamma))
        verify_lp_optimal(A_eq_g, b_eq_g, [[-v for v in alt_y]], [-gamma], tau_x, v2, x2, u2, y2, "Thm A5.2 C2 alone")

        # Joint synergy: min tau(x) == tau0 - gamma > 0!
        A_ge_g = [tau_y, [-v for v in alt_y]]
        b_ge_g = [tau0, -gamma]
        st, val, x_opt, u_opt, y_opt = simplex_min(A_eq_g, b_eq_g, A_ge_g, b_ge_g, tau_x)
        eq("exact", val, tau0 - gamma, "Thm A5.2 (%s,%s): joint min tau(x) == tau0 - gamma" % (tau0, gamma))
        lt("exact", Fr(0), val, "Thm A5.2 (%s,%s): strict positivity => D^+(x; 2) < 1" % (tau0, gamma))
        verify_lp_optimal(A_eq_g, b_eq_g, A_ge_g, b_ge_g, tau_x, val, x_opt, u_opt, y_opt, "Thm A5.2 joint")

    # Verify sharp rational orbit y = 1/5 (period 4: 0011), x = 3/5 (period 4: 1001):
    # tau(y) = 1/2, alt(y) = 0, tau(x) = 1/2 (exact equality!)
    y_per = [0, 0, 1, 1]
    x_per = [1, 0, 0, 1]
    eq("exact", fdiv(sum(1 for i in range(4) if y_per[i] != y_per[(i + 1) % 4]), 4), Fr(1, 2), "y=1/5 tau == 1/2")
    eq("exact", sum(1 for i in range(4) if (y_per[i], y_per[(i + 1) % 4], y_per[(i + 2) % 4]) in ((0, 1, 0), (1, 0, 1))),
       0, "y=1/5 has zero 010/101")
    eq("exact", fdiv(sum(1 for i in range(4) if x_per[i] != x_per[(i + 1) % 4]), 4), Fr(1, 2), "x=3/5 tau == 1/2 (sharp)")

    # Direct finite-sample verification of Theorems A5.1 (general L) and A5.2 on exact rational orbits
    # For y = a/q, x = 3*y (mod 1), check exact finite-sample inequalities for N = 25, 60
    for y0 in (Fr(1, 5), Fr(1, 7), Fr(1, 11), Fr(1, 13), Fr(2, 17)):
        x0 = (3 * y0) - int(3 * y0)
        for N in (25, 60):
            # Generate N+5 exact binary digits of y0 and x0
            dy, dx = [], []
            uy, ux = y0, x0
            for _ in range(N + 5):
                by = 1 if 2 * uy >= 1 else 0
                bx = 1 if 2 * ux >= 1 else 0
                dy.append(by)
                dx.append(bx)
                uy = 2 * uy - by
                ux = 2 * ux - bx
            # Check Theorem A5.2 exact finite-sample bound:
            # tau_N(x) >= tau_N(y) - f_010(N; y) - f_101(N; y) - 2/N
            tau_x_N = fdiv(sum(1 for n in range(N) if dx[n] != dx[n + 1]), N)
            tau_y_N = fdiv(sum(1 for n in range(N) if dy[n] != dy[n + 1]), N)
            alt_y_N = fdiv(sum(1 for n in range(N) if (dy[n], dy[n + 1], dy[n + 2]) in ((0, 1, 0), (1, 0, 1))), N)
            le("exact", tau_y_N - alt_y_N - fdiv(2, N), tau_x_N,
               "Thm A5.2 finite-sample check y=%s N=%d" % (y0, N))
            # Check Theorem A5.1 exact finite-sample bound for L = 3, 4, 5:
            # tau_N(x) >= 2/(L - 1) * (1 - f_{0^L}(N; x) - f_1(N; x)) - (L - 1)/N
            f1_x_N = fdiv(sum(dx[:N]), N)
            for L_chk in (3, 4, 5):
                f0L_x_N = fdiv(sum(1 for n in range(N) if all(dx[n + j] == 0 for j in range(L_chk))), N)
                rhs_a51 = fdiv(2, L_chk - 1) * (Fr(1) - f0L_x_N - f1_x_N) - fdiv(L_chk - 1, N)
                le("exact", rhs_a51, tau_x_N, "Thm A5.1 finite-sample check x=3*%s L=%d N=%d" % (y0, L_chk, N))

    # -----------------------------------------------------------------------
    # Theorem A5.3: NAF Signed-Weight Upper Bound (mu([3/16, 13/16)) <= 2*rho) +
    # Binary Digit-1 Lower Bound (f_1 >= alpha) with alpha > 3*rho
    #   ==>  f_1111 >= alpha - 3*rho > 0
    # -----------------------------------------------------------------------
    W4, idx4, A_eq4, b_eq4 = shift_polytope(2, 4)
    naf4 = [Fr(1 if 3 <= i <= 12 else 0) for i in range(16)]
    naf3 = [Fr(1 if 6 <= i <= 9 else 0) for i in range(16)]
    tau4 = [Fr(1 if 4 <= i <= 11 else 0) for i in range(16)]
    f1_4 = [Fr(1 if i >= 8 else 0) for i in range(16)]
    c_1111 = [Fr(1 if i == 15 else 0) for i in range(16)]

    for label_case, rho, alpha in [
        ("generic (rho=1/10, alpha=1/2)", Fr(1, 10), Fr(1, 2)),
        ("E_+(64) Lean rho=937/6000, alpha=1/2", Fr(937, 6000), Fr(1, 2)),
        ("biased (rho=1/6, alpha=2/3)", Fr(1, 6), Fr(2, 3)),
    ]:
        # Separate insufficiency 1: NAF <= 2*rho alone allows p_1111 = 0 (delta_{0^inf})
        st1, v1, x1, u1, y1 = simplex_min(A_eq4, b_eq4, [[-v for v in naf4]], [-2 * rho], c_1111)
        eq("exact", v1, Fr(0), "Thm A5.3 (%s): NAF alone allows p_1111 = 0" % label_case)
        verify_lp_optimal(A_eq4, b_eq4, [[-v for v in naf4]], [-2 * rho], c_1111, v1, x1, u1, y1, "Thm A5.3 C1 alone")

        # Separate insufficiency 2: f_1 >= alpha alone allows p_1111 = 0 (for alpha <= 3/4, witness (0111)^inf!)
        st2, v2, x2, u2, y2 = simplex_min(A_eq4, b_eq4, [f1_4], [alpha], c_1111)
        eq("exact", v2, Fr(0), "Thm A5.3 (%s): f_1 >= alpha alone allows p_1111 = 0" % label_case)
        verify_lp_optimal(A_eq4, b_eq4, [f1_4], [alpha], c_1111, v2, x2, u2, y2, "Thm A5.3 C2 alone")

        # Joint synergy: min p_1111 == alpha - 3*rho > 0 with dual multipliers y = [3/2, 1]!
        A_ge3 = [[-v for v in naf4], f1_4]
        b_ge3 = [-2 * rho, alpha]
        st, val, x_opt, u_opt, y_opt = simplex_min(A_eq4, b_eq4, A_ge3, b_ge3, c_1111)
        eq("exact", val, alpha - 3 * rho, "Thm A5.3 (%s): joint min p_1111 == alpha - 3*rho" % label_case)
        lt("exact", Fr(0), val, "Thm A5.3 (%s): strict positivity of p_1111" % label_case)
        eq("exact", y_opt[0], Fr(3, 2), "Thm A5.3 (%s): exact Farkas dual y[0] == 3/2" % label_case)
        eq("exact", y_opt[1], Fr(1), "Thm A5.3 (%s): exact Farkas dual y[1] == 1" % label_case)
        verify_lp_optimal(A_eq4, b_eq4, A_ge3, b_ge3, c_1111, val, x_opt, u_opt, y_opt, "Thm A5.3 joint")
        # The period 0111 visits four length-four cylinders with equal weight.
        witness = [Fr(0) for _ in W4]
        witness[0] = 1 - alpha - rho
        witness[15] = alpha - 3 * rho
        for index in (7, 14, 13, 11):
            witness[index] = rho
        for row, expected in ((naf4, 2 * rho), (f1_4, alpha), (c_1111, val)):
            eq("exact", sum(p * c for p, c in zip(witness, row)), expected,
               "A5.3: three-component equality witness")
        verify_markov_extension(2, 4, x_opt, "Thm A5.3 sharp minimizer Markov")
        hierholzer_decompose(2, 4, x_opt, "Thm A5.3 sharp minimizer Hierholzer")

    # Exhaustive 16-word verification of the Lean-4-ready integer potential identity for Theorem A5.3:
    # 2*1_{1111}(w) - 2*1_{w0=1}(w) + 3*1_{[3/16,13/16)}(w) - (Phi(w1 w2 w3) - Phi(w0 w1 w2)) >= 0
    phi_a53 = {
        (0, 0, 0): 0, (0, 0, 1): -3, (0, 1, 0): -3, (0, 1, 1): -3,
        (1, 0, 0): -1, (1, 0, 1): -4, (1, 1, 0): -2, (1, 1, 1): 0,
    }
    zero_slack_count = 0
    for i, w in enumerate(W4):
        lhs = (2 if i == 15 else 0) - (2 if i >= 8 else 0) + (3 if 3 <= i <= 12 else 0)
        lhs -= (phi_a53[w[1:]] - phi_a53[w[:3]])
        le("exact", 0, lhs, "Thm A5.3 Lean-4 integer potential residual >= 0 at w=%s" % (w,))
        if lhs == 0:
            zero_slack_count += 1
    eq("exact", zero_slack_count, 10, "Thm A5.3 exact potential has 10 tight (zero-slack) words out of 16")

    # -----------------------------------------------------------------------
    # Theorem A5.4: Redundant-Constraint Control (Zero Synergy Benchmark)
    # Adding derived tau <= 2*rho OR ell=1 NAF mu([011]+[100]) <= rho to Theorem A5.3
    # yields exact dual weight 0 and zero gain (1/5 -> 1/5).
    # -----------------------------------------------------------------------
    rho_c, alpha_c = Fr(1, 10), Fr(1, 2)
    for red_name, red_row, red_rhs in [
        ("derived tau <= 2*rho", [-v for v in tau4], -2 * rho_c),
        ("ell=1 NAF [011]+[100] <= rho", [-v for v in naf3], -rho_c),
    ]:
        A_ge_red = [[-v for v in naf4], f1_4, red_row]
        b_ge_red = [-2 * rho_c, alpha_c, red_rhs]
        st, val_r, x_r, u_r, y_r = simplex_min(A_eq4, b_eq4, A_ge_red, b_ge_red, c_1111)
        eq("exact", val_r, Fr(1, 5), "Thm A5.4 redundant control (%s): zero gain (1/5)" % red_name)
        eq("exact", y_r[2], Fr(0), "Thm A5.4 redundant control (%s): exact dual multiplier y_3 == 0" % red_name)
        verify_lp_optimal(A_eq4, b_eq4, A_ge_red, b_ge_red, c_1111, val_r, x_r, u_r, y_r, "Thm A5.4 %s" % red_name)

    print("  [exact] Theorems A5.1 (D^+<1 via f_1 + f_{0^L}), A5.2 (D^+<1 via G_{2,3} scaling + 3-torsion), "
          "A5.3 (f_1111 via NAF + f_1) & A5.4 (zero-gain redundant control) all Farkas-certified")


# ---------------------------------------------------------------------------
# Section 6 (A6): Quantitative Checks of Honest Framework Limitations
# ---------------------------------------------------------------------------
def verify_section_a6():
    section("6. A6: Quantitative Checks of Honest Limits (Sublinear Vanishing, Non-UI Escape, Disjunctive K_2)")

    # 6.1 Sublinear transition perturbation of 0^inf: inserting 1s at squares k^2 (k >= 2)
    # Count changes between adjacent digits in the prefix at positions [0,N).
    for N in (100, 10000, 1000000):
        k_max = isqrt(N)
        digits = bytearray(N)
        for k in range(2, isqrt(N - 1) + 1):
            digits[k * k] = 1
        transitions = sum(a != b for a, b in zip(digits, digits[1:]))
        eq("exact", transitions, 2 * (isqrt(N - 1) - 1), "A6.1: isolated square positions")
        le("exact", k_max, transitions, "A6.1 N=%d: transitions >= sqrt(N)" % N)
        le("exact", fdiv(transitions, N), fdiv(2, k_max), "A6.1 N=%d: tau_N <= 2/sqrt(N) -> 0" % N)

    # 6.2 Non-uniformly-integrable mark escape: height M at density 1/M, 0 elsewhere
    for M in (10, 100, 1000):
        # Mean is (1/M)*M + (1 - 1/M)*0 = 1, while weak limit is delta_0 (mass 1 - 1/M at 0)
        mean_val = fdiv(1, M) * M + (Fr(1) - fdiv(1, M)) * Fr(0)
        eq("exact", mean_val, Fr(1), "A6.2 non-UI mark M=%d has exact mean 1" % M)
        mass_zero = Fr(1) - fdiv(1, M)
        le("exact", Fr(9, 10), mass_zero, "A6.2 non-UI mark M=%d puts >= 90%% mass at 0" % M)

    # 6.3 Disjunctive K_2 finite-stage control: concatenate all words of length <= 4 padded by 0^{R^2}
    seq = []
    for stage in range(1, 5):
        for w in all_words(2, stage):
            seq.extend(w)
            seq.extend([0] * (stage * stage * 20))
    N_tot = len(seq)
    ones = sum(seq)
    # Every binary word of length <= 4 occurs, yet f_1 < 1/50!
    seen_l4 = {tuple(seq[i:i + 4]) for i in range(N_tot - 3)}
    eq("exact", len(seen_l4), 16, "A6.3 disjunctive K_2 prefix contains all 16 words of length 4")
    lt("exact", fdiv(ones, N_tot), Fr(1, 50), "A6.3 disjunctive K_2 prefix has f_1 < 1/50")

    print("  [exact] sublinear vanishing, non-UI mass escape and disjunctive-K_2 separation verified")


# ---------------------------------------------------------------------------
# Main entrypoint
# ---------------------------------------------------------------------------
def main():
    t0 = time.monotonic_ns()
    ast_audit()
    validate_barrier_atlas()
    verify_section_a1_a3()
    g23_data = verify_section_a4()
    verify_solved_controls()
    verify_combined_theorems(g23_data)
    verify_section_a6()
    elapsed_ms = (time.monotonic_ns() - t0) // 1000000

    total_exact = sum(v for (_, k), v in COUNTS.items() if k == "exact")
    print("\n== Summary")
    for (sec, kind), cnt in sorted(COUNTS.items()):
        print("  %-72s [%s]: %d" % (sec, kind, cnt))
    print("  TOTAL [exact] assertions: %d (0 floats, 0 failures, elapsed %d ms)" % (total_exact, elapsed_ms))
    return 0


if __name__ == "__main__":
    sys.exit(main())
