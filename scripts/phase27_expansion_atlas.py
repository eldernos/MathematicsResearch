#!/usr/bin/env python3
"""Phase 27 Track A: expansion atlas, carry gauges, structural barriers and engineered separations.

Exact certificates for notes/phase27/expansion-atlas-and-equivalence.md, and the mechanical
validator of docs/atlas/expansions.toml against docs/atlas/SCHEMA.md.

Standard library only.  Every numeric assertion passes through a typed comparator that rejects
any operand that is not an int or a fractions.Fraction (a runtime float trap).  An AST audit of
this file (section 0) proves that the source contains no float or complex literal, no call to
float() or complex(), no true division outside the exact helper `fdiv`, no negative literal
exponent, imports only integer functions from math, and reads the clock only through the integer
time.monotonic_ns().

Labels.
  [exact]  an exact identity or inequality between integers / Fractions.
  [encl]   a rigorous rational enclosure: an exact truncation plus a proved tail bound, or an
           exact truncated orbit plus an explicit perturbation bound.
No finite digit statistic is used as evidence for an asymptotic statement: every orbit
computation below checks a *finite* inequality that the note proves for *all* N.

Run:  python -B scripts/phase27_expansion_atlas.py      (exit code 0 = every check passed)
"""
import ast
import re
import sys
import time
import tomllib
from fractions import Fraction as Fr
from math import comb, factorial, gcd, isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS = ROOT / "docs" / "atlas" / "expansions.toml"
SCHEMA = ROOT / "docs" / "atlas" / "SCHEMA.md"
NOTE = ROOT / "notes" / "phase27" / "expansion-atlas-and-equivalence.md"

# ---------------------------------------------------------------------------
# Counters and typed comparators (runtime float trap)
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
    if kind not in ("exact", "encl"):
        raise ValueError(kind)
    if type(cond) is not bool:
        raise TypeError("condition must be bool: %s" % msg)
    if not cond:
        raise AssertionError("[%s] FAIL: %s" % (kind, msg))
    _tick(kind)


def eq(kind, a, b, msg):
    _typed(a, b)
    ok(kind, a == b, msg)


def le(kind, a, b, msg):
    _typed(a, b)
    ok(kind, a <= b, msg)


def lt(kind, a, b, msg):
    _typed(a, b)
    ok(kind, a < b, msg)


_DONE = set()


def once(fn, *args, **kw):
    """run a certificate function at most once (shared by several records / sections)."""
    if fn.__name__ in _DONE:
        return False
    _DONE.add(fn.__name__)
    fn(*args, **kw)
    return True


def fdiv(a, b):
    """The only true division in this file: exact Fraction quotient."""
    _typed(a, b)
    return Fr(a) / Fr(b)


def cdiv(a, b):
    """ceil(a/b) for integers, b > 0."""
    return -((-a) // b)


def dec(x, k=6):
    """exact decimal rendering of a Fraction (no floats)."""
    x = Fr(x)
    sgn = "-" if x < 0 else ""
    x = abs(x)
    n = (x.numerator * 10 ** k + x.denominator // 2) // x.denominator
    return "%s%d.%0*d" % (sgn, n // 10 ** k, k, n % 10 ** k)


# ---------------------------------------------------------------------------
# Rigorous interval arithmetic on a dyadic grid
# ---------------------------------------------------------------------------
PREC = 320
SCALE = 1 << PREC


def down(x):
    x = Fr(x)
    return Fr((x.numerator * SCALE) // x.denominator, SCALE)


def up(x):
    x = Fr(x)
    return Fr(cdiv(x.numerator * SCALE, x.denominator), SCALE)


class Iv:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        if hi is None:
            hi = lo
        lo, hi = Fr(lo), Fr(hi)
        _typed(lo, hi)
        if lo > hi:
            raise ValueError("empty interval")
        self.lo = down(lo)
        self.hi = up(hi)

    def __add__(self, o):
        o = iv(o)
        return Iv(self.lo + o.lo, self.hi + o.hi)

    __radd__ = __add__

    def __sub__(self, o):
        o = iv(o)
        return Iv(self.lo - o.hi, self.hi - o.lo)

    def __rsub__(self, o):
        return iv(o) - self

    def __neg__(self):
        return Iv(-self.hi, -self.lo)

    def __mul__(self, o):
        o = iv(o)
        ps = [self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi]
        return Iv(min(ps), max(ps))

    __rmul__ = __mul__

    def recip(self):
        if self.lo > 0 or self.hi < 0:
            return Iv(fdiv(1, self.hi), fdiv(1, self.lo))
        raise ZeroDivisionError("interval contains 0")

    def div(self, o):
        return self * iv(o).recip()

    def width(self):
        return self.hi - self.lo


def iv(x):
    return x if isinstance(x, Iv) else Iv(Fr(x))


def fixed_term(num, den):
    """enclosure [floor, ceil] of num/den on the dyadic grid, num >= 0, den > 0 (as integers)."""
    return (num * SCALE) // den, cdiv(num * SCALE, den)


def agree(kind, A, B, label, bits=30):
    """A and B enclose the same real to within 2^-bits: overlap and both widths small."""
    ok(kind, A.lo <= B.hi and B.lo <= A.hi, "%s: enclosures overlap" % label)
    lt(kind, A.width(), Fr(1, 2 ** bits), "%s: first enclosure narrower than 2^-%d" % (label, bits))
    lt(kind, B.width(), Fr(1, 2 ** bits), "%s: second enclosure narrower than 2^-%d" % (label, bits))


def pos_series_tail(t_next, ratio):
    """tail bound t_next/(1 - ratio) for positive terms with consecutive ratio <= ratio < 1."""
    _typed(t_next, ratio)
    if not (0 <= ratio < 1):
        raise ValueError("ratio")
    return fdiv(t_next, 1 - ratio)


# ---------------------------------------------------------------------------
# Reference enclosures of classical constants (independent of the atlas formulas)
# ---------------------------------------------------------------------------
_REF = {}


def ref(name):
    if name in _REF:
        return _REF[name]
    if name == "ln2":  # ln 2 = 2 artanh(1/3) = sum 2/((2k+1) 3^(2k+1))
        lo = hi = 0
        K = 220
        for k in range(K + 1):
            f, c = fixed_term(2, (2 * k + 1) * 3 ** (2 * k + 1))
            lo += f
            hi += c
        d = (2 * K + 3) * 3 ** (2 * K + 3)  # tail <= (2/d) * 9/8 = 9/(4d)
        hi += cdiv(9 * SCALE, 4 * d)
        v = Iv(Fr(lo, SCALE), Fr(hi, SCALE))
    elif name == "pi":  # Machin
        v = 16 * atan_inv(5, 90) - 4 * atan_inv(239, 40)
    elif name == "e":
        lo = hi = 0
        K = 90
        for k in range(K + 1):
            f, c = fixed_term(1, factorial(k))
            lo += f
            hi += c
        hi += cdiv(2 * SCALE, factorial(K + 1))
        v = Iv(Fr(lo, SCALE), Fr(hi, SCALE))
    elif name.startswith("sqrt"):
        n = int(name[4:])
        r = isqrt(n * SCALE * SCALE)
        v = Iv(Fr(r, SCALE), Fr(r + 1, SCALE))
    elif name == "zeta3":  # sum_{n<=N} 1/n^3 + [1/(2(N+1)^2), 1/(2N^2)]
        N = 4000
        lo = hi = 0
        for n in range(1, N + 1):
            f, c = fixed_term(1, n ** 3)
            lo += f
            hi += c
        lo += (SCALE) // (2 * (N + 1) ** 2)
        hi += cdiv(SCALE, 2 * N * N)
        v = Iv(Fr(lo, SCALE), Fr(hi, SCALE))
    elif name.startswith("besselI"):  # I_nu(2) = sum 1/(j!(j+nu)!)
        nu = int(name[7:])
        lo = hi = 0
        K = 80
        for j in range(K + 1):
            f, c = fixed_term(1, factorial(j) * factorial(j + nu))
            lo += f
            hi += c
        hi += cdiv(2 * SCALE, factorial(K + 1) * factorial(K + 1 + nu))
        v = Iv(Fr(lo, SCALE), Fr(hi, SCALE))
    else:
        raise KeyError(name)
    _REF[name] = v
    return v


def atan_inv(m, K):
    """enclosure of arctan(1/m) from the alternating Gregory series."""
    lo = hi = 0
    for k in range(K + 1):
        f, c = fixed_term(1, (2 * k + 1) * m ** (2 * k + 1))
        if k % 2 == 0:
            lo += f
            hi += c
        else:
            lo -= c
            hi -= f
    t = cdiv(SCALE, (2 * K + 3) * m ** (2 * K + 3))
    return Iv(Fr(lo - t, SCALE), Fr(hi + t, SCALE))


def alt_series(terms):
    """enclosure of an alternating series with |terms| decreasing to 0: partial sum +- next term.
    `terms` is the list t_0..t_K followed by t_{K+1} (Fractions, signed)."""
    s = sum(terms[:-1], Fr(0))
    t = abs(terms[-1])
    return Iv(s - t, s + t)


def cf_convergents(a):
    p0, q0, p1, q1 = 1, 0, a[0], 1
    out = [Fr(p1, q1)]
    for t in a[1:]:
        p0, q0, p1, q1 = p1, q1, t * p1 + p0, t * q1 + q0
        out.append(Fr(p1, q1))
    return out


def cf_enclosure(a):
    """the value of an infinite simple CF lies between its last two convergents."""
    c = cf_convergents(a)
    return Iv(min(c[-1], c[-2]), max(c[-1], c[-2]))


def cf_of(x):
    x = Fr(x)
    a = []
    p, q = x.numerator, x.denominator
    while q:
        t = p // q
        a.append(t)
        p, q = q, p - t * q
    return a


def cf_value(a):
    x = Fr(a[-1])
    for t in reversed(a[:-1]):
        x = t + fdiv(1, x)
    return x


# ---------------------------------------------------------------------------
# Arithmetic helpers
# ---------------------------------------------------------------------------
def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def lcm_upto(n):
    out = 1
    for i in range(1, n + 1):
        out = out * i // gcd(out, i)
    return out


def vp(n, p):
    if n == 0:
        raise ValueError
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def vp_frac(x, p):
    x = Fr(x)
    return vp(x.numerator, p) - vp(x.denominator, p)


def ord_mod(b, m):
    if gcd(b, m) != 1:
        raise ValueError
    x, k = b % m, 1
    while x != 1 % m:
        x = x * b % m
        k += 1
    return k


def popcount(m):
    return bin(m).count("1")


def divisor_sums(N, power):
    s = [0] * (N + 1)
    for d in range(1, N + 1):
        dp = d ** power
        for m in range(d, N + 1, d):
            s[m] += dp
    return s


def partitions_upto(N):
    p = [0] * (N + 1)
    p[0] = 1
    for n in range(1, N + 1):
        tot, k = 0, 1
        while True:
            g1 = k * (3 * k - 1) // 2
            if g1 > n:
                break
            sgn = 1 if k % 2 == 1 else -1
            tot += sgn * p[n - g1]
            g2 = k * (3 * k + 1) // 2
            if g2 <= n:
                tot += sgn * p[n - g2]
            k += 1
        p[n] = tot
    return p


def poly_mul(a, b, cap=None):
    n = len(a) + len(b) - 1 if cap is None else min(cap, len(a) + len(b) - 1)
    r = [0] * n
    for i, x in enumerate(a):
        if x and i < n:
            for j, y in enumerate(b):
                if i + j >= n:
                    break
                if y:
                    r[i + j] += x * y
    return r


def mul_binom(f, shift, sign, cap=None):
    """f(z) * (1 + sign z^shift), truncated below cap."""
    n = len(f) + shift if cap is None else min(cap, len(f) + shift)
    r = [0] * n
    for i, x in enumerate(f):
        if x:
            if i < n:
                r[i] += x
            if i + shift < n:
                r[i + shift] += sign * x
    return r


def mul_sparse(f, supp, cap):
    """f(z) * sum_{y in supp} z^y, truncated below cap."""
    r = [0] * cap
    for i, x in enumerate(f):
        if x:
            for y in supp:
                if i + y < cap:
                    r[i + y] += x
    return r


class LCG:
    def __init__(self, seed):
        self.s = seed % (1 << 64)

    def rand(self, a, b):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        return a + (self.s >> 33) % (b - a + 1)


# ---------------------------------------------------------------------------
# Orbit discrepancy (Kuipers-Niederreiter formula) with exact enclosures
# ---------------------------------------------------------------------------
def kn_discrepancy(Ys, B):
    """D_N of the points Y/B (integers Y in [0, B)), exactly:  1/N + max(i/N - y_(i)) - min(...)."""
    N = len(Ys)
    zs = [i * B - N * y for i, y in enumerate(sorted(Ys), start=1)]
    return Fr(B + max(zs) - min(zs), N * B)


def truncated_orbit(digits, b, N, T):
    """digits[1..N+T]; returns Y_n = sum_{j=1..T} d_{n+j} b^{T-j} for n < N (true point is
    Y_n/b^T + eps with 0 <= eps <= b^-T when all digits are <= b - 1)."""
    BT = b ** T
    Y = 0
    for j in range(1, T + 1):
        Y = Y * b + digits[j]
    out = [Y]
    for n in range(1, N):
        Y = (Y - digits[n] * b ** (T - 1)) * b + digits[n + T]
        out.append(Y)
    return out, BT


def disc_enclosure(Ys, BT):
    """true D_N lies within 2/b^T of the truncated value (each point moves by at most 1/b^T)."""
    D = kn_discrepancy(Ys, BT)
    return D - Fr(2, BT), D + Fr(2, BT)


# ---------------------------------------------------------------------------
# Section 0: AST audit of this file
# ---------------------------------------------------------------------------
MATH_OK = {"comb", "factorial", "gcd", "isqrt"}
PATH_NAMES = {"ROOT", "bdir"}  # pathlib.Path joins are the only other '/' (no numeric value)


def ast_audit():
    section("0. AST audit (zero floats in the source)")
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
            bad.append("float() call at line %s" % line)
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
    ok("exact", len(bad) == 0, "AST audit: " + "; ".join(bad[:5]))
    print("  [exact] audited %d AST nodes: no float literal, no float(), no stray '/', integer math only, "
          "integer clock only" % n_nodes)


# ---------------------------------------------------------------------------
# Section 1: atlas validation against SCHEMA.md
# ---------------------------------------------------------------------------
def parse_schema_table(text, heading):
    m = re.search(r"^## %s\s*$(.*?)(?=^## |\Z)" % re.escape(heading), text, re.S | re.M)
    if not m:
        raise AssertionError("SCHEMA.md lacks section %r" % heading)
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
    for f in sorted((ROOT / "docs" / "registry").glob("*.toml")):
        if f.name == "papers.toml":
            continue
        data = tomllib.loads(f.read_text(encoding="utf-8"))
        for entry in data.get("result", []):
            ids.add(entry["id"])
    return ids


def load_benchmark_ids():
    """all benchmark identifiers, and the entry-level `evidence` of the fixed roster BC-01..BC-50."""
    ids = set()
    bdir = ROOT / "docs" / "benchmarks"
    c = tomllib.loads((bdir / "classical-constants.toml").read_text(encoding="utf-8"))
    ids.update(e["id"] for e in c["constant"])
    bc_evidence = {e["id"]: e["evidence"] for e in c["constant"]}
    f = tomllib.loads((bdir / "arithmetic-families.toml").read_text(encoding="utf-8"))
    ids.update(e["id"] for e in f["family"])
    return ids, bc_evidence


def validate_atlas():
    section("1. Atlas validation (docs/atlas/expansions.toml against docs/atlas/SCHEMA.md)")
    schema = SCHEMA.read_text(encoding="utf-8")
    fields = parse_schema_table(schema, "Record fields")
    meta_fields = parse_schema_table(schema, "Meta fields")
    ok("exact", len(fields) >= 15, "schema lists at least the fifteen H5 fields")
    data = tomllib.loads(ATLAS.read_text(encoding="utf-8"))
    note = NOTE.read_text(encoding="utf-8")
    reg = load_registry_ids()
    bench, bc_evidence = load_benchmark_ids()
    # meta
    meta = data["meta"]
    eq("exact", len(meta), len(meta_fields), "meta table has exactly the schema keys")
    for name, typ, allowed in meta_fields:
        ok("exact", name in meta, "meta key %s present" % name)
        if typ == "int":
            ok("exact", type(meta[name]) is int, "meta %s is an integer" % name)
        if typ == "string":
            ok("exact", type(meta[name]) is str, "meta %s is a string" % name)
        if allowed:
            ok("exact", str(meta[name]) in allowed, "meta %s value allowed" % name)
    recs = data["expansion"]
    eq("exact", meta["record_count"], len(recs), "record_count matches")
    names = [f[0] for f in fields]
    family_enum = None
    seen_ids, seen_names = [], set()
    checks_used = []
    eqv = {}
    for k, r in enumerate(recs, start=1):
        rid = r.get("id", "?")
        eq("exact", len(r), len(fields), "%s has exactly the schema fields" % rid)
        for name, typ, allowed in fields:
            ok("exact", name in r, "%s has field %s" % (rid, name))
            v = r[name]
            if typ == "id":
                ok("exact", re.fullmatch(r"EA-\d\d", v) is not None, "%s id pattern" % rid)
                eq("exact", int(v[3:]), k, "%s ids are sequential" % rid)
            elif typ == "string":
                ok("exact", type(v) is str and len(v.strip()) > 0, "%s.%s nonempty string" % (rid, name))
            elif typ == "enum":
                ok("exact", type(v) is str and v in allowed, "%s.%s=%r in enum" % (rid, name, v))
                if name == "family":
                    family_enum = allowed
            elif typ == "prefixed":
                ok("exact", type(v) is str and ":" in v, "%s.%s has 'key: detail' form" % (rid, name))
                key, detail = v.split(":", 1)
                ok("exact", key.strip() in allowed, "%s.%s prefix %r allowed" % (rid, name, key))
                ok("exact", len(detail.strip()) > 0, "%s.%s detail nonempty" % (rid, name))
            elif typ.startswith("list:"):
                ok("exact", type(v) is list and all(type(x) is str for x in v), "%s.%s list of strings" % (rid, name))
                kind = typ[5:]
                for x in v:
                    if kind == "registry":
                        ok("exact", x in reg, "%s.%s registry id %s exists" % (rid, name, x))
                    elif kind == "benchmark":
                        ok("exact", x in bench, "%s.%s benchmark id %s exists" % (rid, name, x))
                    elif kind == "barrier":
                        mm = re.match(r"([A-Z]{2}-\d\d):", x)
                        mn = re.match(r"(A[1-5]\.\d+):", x)
                        if mm:
                            ok("exact", mm.group(1) in reg, "%s barrier registry id %s" % (rid, mm.group(1)))
                        elif mn:
                            pat = r"\*\*(Theorem|Lemma|Proposition|Corollary|Definition) %s[ .*(]" % re.escape(mn.group(1))
                            ok("exact", re.search(pat, note) is not None,
                               "%s barrier label %s is stated in the note" % (rid, mn.group(1)))
                        else:
                            ok("exact", x.startswith("EXT:"), "%s barrier %r has a recognised prefix" % (rid, x))
                    elif kind == "equivalence":
                        rel, _, other = x.partition(":")
                        ok("exact", rel in allowed, "%s equivalence relation %s allowed" % (rid, rel))
                        ok("exact", re.fullmatch(r"EA-\d\d", other) is not None, "%s equivalence target id" % rid)
                        eqv.setdefault(rid, set()).add((rel, other))
                    elif kind == "source":
                        ok("exact", re.search(r"\b(1[6-9]\d\d|20[0-2]\d)\b", x) is not None,
                           "%s source %r carries a year" % (rid, x[:40]))
                    else:
                        raise AssertionError("unknown list kind " + kind)
                if kind == "source":
                    ok("exact", len(v) >= 1, "%s has at least one source" % rid)
            elif typ == "check":
                ok("exact", v in CHECKS, "%s check %r implemented" % (rid, v))
                checks_used.append(v)
            elif typ == "reproduction":
                ok("exact", "scripts/phase27_expansion_atlas.py" in v, "%s reproduction names the script" % rid)
                ok("exact", r["check"] in v, "%s reproduction names its check" % rid)
                for p in re.findall(r"(scripts/[A-Za-z0-9_./-]+\.py)", v):
                    ok("exact", (ROOT / p).exists(), "%s reproduction path %s exists" % (rid, p))
            else:
                raise AssertionError("unknown schema type %s" % typ)
        ok("exact", rid not in seen_ids, "%s unique" % rid)
        seen_ids.append(rid)
        ok("exact", r["name"] not in seen_names, "%s name unique" % rid)
        seen_names.add(r["name"])
    # equivalence symmetry and target consistency
    byid = {r["id"]: r for r in recs}
    for rid, pairs in eqv.items():
        for rel, other in pairs:
            ok("exact", other in byid, "%s equivalence target %s exists" % (rid, other))
            ok("exact", other != rid, "%s not equivalent to itself" % rid)
            ok("exact", (rel, rid) in eqv.get(other, set()), "equivalence %s:%s is symmetric" % (rel, other))
            ok("exact", byid[other]["target"] == byid[rid]["target"], "%s and %s share a target" % (rid, other))
    # target cliques are complete, and records of one target carry one evidence level
    by_target = {}
    for r in recs:
        by_target.setdefault(r["target"], []).append(r["id"])
    for target, ids in by_target.items():
        for i in ids:
            linked = set(o for _, o in eqv.get(i, set()))
            for j in ids:
                if j != i:
                    ok("exact", j in linked, "%s lists %s, which has the same target %r" % (i, j, target[:30]))
            eq("exact", len(linked - set(ids)), 0, "%s links only records of its own target" % i)
            ok("exact", byid[i]["evidence_level"] == byid[ids[0]]["evidence_level"],
               "%s and %s (same target) carry the same evidence_level" % (i, ids[0]))
    # evidence against the fixed roster: a BC benchmark is open exactly when the record says Open
    n_bc = 0
    for r in recs:
        for x in r["benchmarks"]:
            if x.startswith("BC-"):
                ok("exact", (bc_evidence[x] == "open") == (r["evidence_level"] == "Open"),
                   "%s evidence_level %r agrees with the open/proved status of %s (%s)"
                   % (r["id"], r["evidence_level"], x, bc_evidence[x]))
                n_bc += 1
    # family coverage: every family has at least two records
    counts = {}
    for r in recs:
        counts[r["family"]] = counts.get(r["family"], 0) + 1
    eq("exact", meta["family_count"], len(family_enum), "family_count equals the family enum size")
    for fam in family_enum:
        le("exact", 2, counts.get(fam, 0), "family %s has at least two records" % fam)
    # every implemented record check is used by some record
    for key in CHECKS:
        ok("exact", key in checks_used, "check %s is attached to a record" % key)
    print("  [exact] %d records, %d fields each, %d families, %d registry ids, %d benchmark ids validated"
          % (len(recs), len(fields), len(family_enum), len(reg), len(bench)))
    print("  [exact] %d target cliques complete with one evidence level each; %d BC pointers agree with the "
          "open/proved roster evidence" % (len(by_target), n_bc))
    return recs


# ---------------------------------------------------------------------------
# Section 2: record certificates (one per atlas record)
# ---------------------------------------------------------------------------
def ck_ln2_taylor():
    K = 330
    lo = hi = 0
    for n in range(1, K + 1):
        f, c = fixed_term(1, n * 2 ** n)
        lo += f
        hi += c
    hi += cdiv(SCALE, (K + 1) * 2 ** K)
    agree("encl", Iv(Fr(lo, SCALE), Fr(hi, SCALE)), ref("ln2"), "ln 2 Taylor vs artanh")


E_CF = [2] + [x for k in range(1, 40) for x in (1, 2 * k, 1)]


def cf_denominators(a):
    q0, q1 = 0, 1
    out = [1]
    for t in a[1:]:
        q0, q1 = q1, t * q1 + q0
        out.append(q1)
    return out


def cf_prime_coverage(a, plimit):
    """every prime p <= plimit divides some convergent denominator q_n, n < len(a) (computed mod p)."""
    for p in primes_upto(plimit):
        q0, q1 = 0, 1
        hit = False
        for t in a[1:]:
            q0, q1 = q1, (t * q1 + q0) % p
            if q1 == 0:
                hit = True
                break
        ok("exact", hit, "prime %d divides some convergent denominator" % p)


def ck_e_cf():
    agree("encl", cf_enclosure(E_CF), ref("e"), "e: Euler continued fraction vs factorial series")
    # EA-28: after the k-th block (1, 2k, 1), q_{3k} = (2k+2) q_{3k-3} + (2k+1) q_{3k-4}, so
    # (4k+1) q_{3k-3} <= q_{3k} <= (4k+3) q_{3k-3} and 4^k k! <= q_{3k} <= 4^k (k+1)!: q_{3k} = (4k/e)^k k^{O(1)}
    q = cf_denominators(E_CF)
    for k in range(1, 40):
        if k >= 2:
            le("exact", (4 * k + 1) * q[3 * k - 3], q[3 * k], "EA-28: q_{3k} >= (4k+1) q_{3k-3}, k=%d" % k)
            le("exact", q[3 * k], (4 * k + 3) * q[3 * k - 3], "EA-28: q_{3k} <= (4k+3) q_{3k-3}, k=%d" % k)
        le("exact", 4 ** k * factorial(k), q[3 * k], "EA-28: q_{3k} >= 4^k k!, k=%d" % k)
        le("exact", q[3 * k], 4 ** k * factorial(k + 1), "EA-28: q_{3k} <= 4^k (k+1)!, k=%d" % k)
    # the convergent denominators of e meet every prime p <= 400 (finite certificate), and the steps
    # q_{3k+1} = q_{3k} + q_{3k-1} with partial quotient 1 are coprime S-unit equations
    cf_prime_coverage([2] + [x for k in range(1, 1500) for x in (1, 2 * k, 1)], 400)
    for k in range(1, 39):
        eq("exact", q[3 * k + 1], q[3 * k] + q[3 * k - 1], "EA-28: q_{3k+1} = q_{3k} + q_{3k-1}, k=%d" % k)


def ck_e_taylor():
    once(ck_e_cf)


def ck_arctan_half():
    terms = [Fr((-1) ** k, (2 * k + 1) * 2 ** (2 * k + 1)) for k in range(160)]
    A = alt_series(terms)
    B = ref("pi") * Fr(1, 4) - atan_inv(3, 120)
    agree("encl", A, B, "arctan(1/2) = pi/4 - arctan(1/3)")


def ck_pi_bbp():
    K = 82
    s = Fr(0)
    for k in range(K + 1):
        s += Fr(1, 16 ** k) * (Fr(4, 8 * k + 1) - Fr(2, 8 * k + 4) - Fr(1, 8 * k + 5) - Fr(1, 8 * k + 6))
    t = Fr(4, 15 * 16 ** K)
    agree("encl", Iv(s - t, s + t), ref("pi"), "pi BBP vs Machin")


def ck_pi_bellard():
    K = 34
    s = Fr(0)
    for n in range(K + 1):
        br = (Fr(-32, 4 * n + 1) - Fr(1, 4 * n + 3) + Fr(256, 10 * n + 1) - Fr(64, 10 * n + 3)
              - Fr(4, 10 * n + 5) - Fr(4, 10 * n + 7) + Fr(1, 10 * n + 9))
        s += Fr((-1) ** n, 2 ** (10 * n)) * br
    s = s * Fr(1, 64)
    t = Fr(362, 64) * Fr(1024, 1023) * Fr(1, 2 ** (10 * (K + 1)))
    agree("encl", Iv(s - t, s + t), ref("pi"), "pi Bellard vs Machin")


def pi2_bbp_term(k):
    return Fr(9, 8) * Fr(1, 64 ** k) * (Fr(16, (6 * k + 1) ** 2) - Fr(24, (6 * k + 2) ** 2) - Fr(8, (6 * k + 3) ** 2)
                                         - Fr(6, (6 * k + 4) ** 2) + Fr(1, (6 * k + 5) ** 2))


def ck_pi2_bbp():
    K = 56
    terms = [pi2_bbp_term(k) for k in range(K + 1)]
    s = sum(terms, Fr(0))
    t = Fr(9, 8) * 55 * Fr(64, 63) * Fr(1, 64 ** (K + 1))
    P = ref("pi")
    agree("encl", Iv(s - t, s + t), P * P, "pi^2 BBP vs Machin squared")
    # EA-06 denominators: termwise 3-depth is exactly 2 v_3(2k + 1) (the factor 9 of (6k + 3)^2 cancels
    # against 9/8); every prime p >= 5 first enters at k = floor(p/6) with prefix depth exactly 2;
    # prefix depths, being depths of sums, need not be even
    for k in range(K + 1):
        eq("exact", vp_frac(terms[k], 3), -2 * vp(2 * k + 1, 3), "EA-06 term %d has 3-depth 2 v_3(2k+1)" % k)
    pref, acc = [], Fr(0)
    for x in terms:
        acc += x
        pref.append(acc)
    for p in primes_upto(6 * K + 5):
        if p >= 5:
            k0 = p // 6
            eq("exact", vp_frac(pref[k0], p), -2, "EA-06 prime %d enters the prefix X_%d with depth 2" % (p, k0))
            for k in range(k0):
                ok("exact", pref[k].denominator % p != 0, "EA-06 prime %d absent before k=%d" % (p, k0))
    eq("exact", vp_frac(pref[8], 5), -1, "EA-06 prefix X_8 has odd 5-depth 1 (prefix depths need not be even)")


def ck_zeta3_apery():
    terms = [Fr(5 * (-1) ** (n - 1), 2 * n ** 3 * comb(2 * n, n)) for n in range(1, 120)]
    agree("encl", alt_series(terms), ref("zeta3"), "zeta(3) Apery-Markov series vs direct sum", bits=33)
    # EA-07 denominators: a single n^3 C(2n, n) misses primes (4^3 C(8,4) = 2^7 5 7 has no factor 3), but
    # for every odd prime p the prefix X_p has p-depth exactly 3 (exactly 2 for p = 5, after the factor 5/2)
    eq("exact", 4 ** 3 * comb(8, 4), 2 ** 7 * 5 * 7, "EA-07: 4^3 C(8,4) = 2^7 5 7")
    ok("exact", (4 ** 3 * comb(8, 4)) % 3 != 0, "EA-07: 4^3 C(8,4) has no factor 3 although 3 < 8")
    pref, acc = [Fr(0)], Fr(0)
    for x in terms:
        acc += x
        pref.append(acc)
    for p in primes_upto(113):
        if p >= 3:
            eq("exact", vp_frac(pref[p], p), -2 if p == 5 else -3, "EA-07: p-depth of the prefix X_%d" % p)


def ramanujan_mult(k):
    """(4k)!/(k!)^4 as the product of binomials C(4k,k) C(3k,k) C(2k,k): a multinomial coefficient."""
    return comb(4 * k, k) * comb(3 * k, k) * comb(2 * k, k)


def digit_sum(n, p):
    s = 0
    while n:
        s += n % p
        n //= p
    return s


def ck_pi_ramanujan():
    K = 30
    S = Fr(0)
    for k in range(K + 1):
        S += Fr(factorial(4 * k) * (1103 + 26390 * k), factorial(k) ** 4 * 396 ** (4 * k))
    k = K + 1
    tnext = Fr(factorial(4 * k) * (1103 + 26390 * k), factorial(k) ** 4 * 396 ** (4 * k))
    Sv = Iv(S, S + 2 * tnext)
    pi_r = Iv(9801).div(Sv * 2 * ref("sqrt2"))
    agree("encl", pi_r, ref("pi"), "pi Ramanujan 1914 vs Machin")
    # EA-08 arithmetic: (4k)!/(k!)^4 is a multinomial coefficient, so it cancels (k!)^4 completely; the
    # generating-function coefficients (4k)!/(k!)^4 (1103 + 26390k) are integers (globally bounded, A = B = 1)
    for k in range(0, 301):
        mk = ramanujan_mult(k)
        eq("exact", mk * factorial(k) ** 4, factorial(4 * k), "EA-08: (4k)! = C(4k,k)C(3k,k)C(2k,k) (k!)^4, k=%d" % k)
        if k < 300:
            # radius 1/256: the ratio (4k+1)(4k+2)(4k+3)(4k+4)/(k+1)^4 lies in [256 (1 - 3/(2(k+1))), 256)
            num = (4 * k + 1) * (4 * k + 2) * (4 * k + 3) * (4 * k + 4)
            den = (k + 1) ** 4
            lt("exact", num, 256 * den, "EA-08: coefficient ratio below 256 at k=%d" % k)
            le("exact", 256 * den * (2 * k - 1), 2 * (k + 1) * num, "EA-08: ratio >= 256(1 - 3/(2(k+1))) at k=%d" % k)
    # term denominators divide 396^{4k} = 2^{8k} 3^{8k} 11^{4k}: support {2, 3, 11}; in base 2 the radix-coprime
    # axes 3 and 11 occur in the same term with depths 8k - c_k and 4k - c'_k, c = O(log k) (Legendre)
    pref = Fr(0)
    for k in range(0, 61):
        t = Fr(ramanujan_mult(k) * (1103 + 26390 * k), 396 ** (4 * k))
        pref += t
        for x in (t, pref):
            d = x.denominator
            for p in (2, 3, 11):
                while d % p == 0:
                    d //= p
            eq("exact", d, 1, "EA-08: denominator supported on {2, 3, 11} at k=%d" % k)
        lin = 1103 + 26390 * k
        c3 = (4 * digit_sum(k, 3) - digit_sum(4 * k, 3)) // 2 + vp(lin, 3)
        c11 = (4 * digit_sum(k, 11) - digit_sum(4 * k, 11)) // 10 + vp(lin, 11)
        eq("exact", -vp_frac(t, 3), 8 * k - c3, "EA-08: 3-depth of term %d is 8k - c_k (Legendre)" % k)
        eq("exact", -vp_frac(t, 11), 4 * k - c11, "EA-08: 11-depth of term %d is 4k - c'_k (Legendre)" % k)
        if k >= 1:
            le("exact", k, min(-vp_frac(t, 3), -vp_frac(t, 11)), "EA-08: both axes in term %d with depth >= k" % k)


def ck_bessel_ratio():
    ratio = ref("besselI1").div(ref("besselI0"))
    cf = cf_enclosure([0] + list(range(1, 70)))
    agree("encl", ratio, cf, "I_1(2)/I_0(2) vs [0;1,2,3,...]")
    # EA-29: q_n = n q_{n-1} + q_{n-2} gives n! <= q_n <= 3 n!, so log_b q_n ~ n log_b n (the class of EA-02);
    # every prime p <= 400 divides some q_n (finite certificate)
    q = cf_denominators([0] + list(range(1, 70)))
    for n in range(0, 69):
        le("exact", factorial(n), q[n], "EA-29: q_%d >= n!" % n)
        le("exact", q[n], 3 * factorial(n), "EA-29: q_%d <= 3 n!" % n)
    cf_prime_coverage([0] + list(range(1, 12000)), 400)


def ck_cf_bessel():
    once(ck_bessel_ratio)


def ck_sqrt2_central():
    K = 340
    s = sum((Fr(comb(2 * n, n), 8 ** n) for n in range(K + 1)), Fr(0))
    agree("encl", Iv(s, s + Fr(1, 2 ** K)), ref("sqrt2"), "sqrt 2 = sum C(2n,n)/8^n")


def ck_catalan8():
    K = 340
    s = sum((Fr(comb(2 * n, n), (n + 1) * 8 ** n) for n in range(K + 1)), Fr(0))
    agree("encl", Iv(s, s + Fr(1, 2 ** K)), 4 - 2 * ref("sqrt2"), "sum C_n/8^n = 4 - 2 sqrt 2")


def ck_sqrt5_binomial():
    terms = [Fr(2)] + [Fr(4 * (-1) ** (n - 1) * comb(2 * n - 2, n - 1), n * 16 ** n) for n in range(1, 170)]
    # terms after the constant alternate and decrease: enclose the tail by the next term
    s = sum(terms[:-1], Fr(0))
    t = abs(terms[-1])
    agree("encl", Iv(s - t, s + t), ref("sqrt5"), "sqrt 5 binomial (Eisenstein constant 4) series")


def ck_pi_dalzell():
    # x^4 (1-x)^4 = (1 + x^2)(x^6 - 4x^5 + 5x^4 - 4x^2 + 4) - 4
    lhs = poly_mul([1, -1], [1, -1])
    lhs = poly_mul(poly_mul(lhs, lhs), [0, 0, 0, 0, 1])
    q = [4, 0, -4, 0, 5, -4, 1]
    rhs = poly_mul([1, 0, 1], q)
    rhs[0] -= 4
    eq("exact", len(lhs), len(rhs), "Dalzell division: degrees")
    for i in range(len(lhs)):
        eq("exact", lhs[i], rhs[i], "Dalzell division coefficient %d" % i)
    integral_q = sum((Fr(c, i + 1) for i, c in enumerate(q)), Fr(0))
    eq("exact", integral_q, Fr(22, 7), "integral of the polynomial part is 22/7")
    beta = Fr(factorial(4) * factorial(4), factorial(9))
    eq("exact", beta, Fr(1, 630), "integral of x^4(1-x)^4 is 1/630")
    P = ref("pi")
    lt("encl", Fr(22, 7) - beta, P.lo, "pi > 22/7 - 1/630")
    lt("encl", P.hi, Fr(22, 7) - beta * Fr(1, 2), "pi < 22/7 - 1/1260")
    # EA-13 is the family: x^{4n}(1-x)^{4n} = (1 + x^2) q_n(x) + (-4)^n with q_n in Z[x] monic of degree 8n - 2,
    # so int_0^1 x^{4n}(1-x)^{4n}/(1+x^2) = R_n + (-4)^n pi/4 with R_n = int_0^1 q_n, and X_n = -4 R_n/(-4)^n
    base = poly_mul(lhs, [1])
    primes = set(primes_upto(200))
    f = [1]
    for n in range(1, 13):
        f = poly_mul(f, base)
        g = list(f)
        g[0] -= (-4) ** n
        q = [0] * (len(g) - 2)
        for i in range(len(g) - 1, 1, -1):  # exact division by x^2 + 1 from the top
            c = g[i]
            q[i - 2] = c
            g[i] -= c
            g[i - 2] -= c
        ok("exact", not any(g), "EA-13: x^2 + 1 divides x^{4n}(1-x)^{4n} - (-4)^n (n=%d)" % n)
        eq("exact", len(q) - 1, 8 * n - 2, "EA-13: deg q_%d = 8n - 2" % n)
        eq("exact", q[-1], 1, "EA-13: q_%d is monic" % n)
        Rn = sum((Fr(c, i + 1) for i, c in enumerate(q)), Fr(0))
        Xn = fdiv(-4 * Rn, (-4) ** n)
        if n == 1:
            eq("exact", Xn, Fr(22, 7), "EA-13: the first approximant is 22/7")
        eq("exact", (Xn * 4 ** (n - 1) * lcm_upto(8 * n - 1)).denominator, 1,
           "EA-13: den X_%d divides 4^(n-1) lcm(1..8n-1)" % n)
        le("encl", max(abs(Xn - P.lo), abs(Xn - P.hi)), Fr(4, 4 ** (5 * n)), "EA-13: |pi - X_%d| <= 4^(1-5n)" % n)
        if 8 * n - 1 in primes:
            eq("exact", vp_frac(Xn, 8 * n - 1), -1, "EA-13: the prime 8n-1 = %d divides den X_%d once" % (8 * n - 1, n))


def alladi_robinson(n):
    """I_n = int_0^1 x^n(1-x)^n/(1+x)^(n+1) dx = r_n + c_n ln 2, exactly (u = 1 + x)."""
    pa = [1]
    for _ in range(n):
        pa = poly_mul(pa, [-1, 1])  # (u - 1)
    pb = [1]
    for _ in range(n):
        pb = poly_mul(pb, [2, -1])  # (2 - u)
    e = poly_mul(pa, pb)
    r = Fr(0)
    c = 0
    for k, ek in enumerate(e):
        j = k - n - 1
        if j == -1:
            c += ek
        elif j >= 0:
            r += ek * Fr(2 ** (j + 1) - 1, j + 1)
        else:
            k2 = -j - 1
            r += ek * fdiv(Fr(1, 2 ** k2) - 1, j + 1)
    return r, c


def ck_ln2_alladi_robinson():
    L2 = ref("ln2")
    s2 = ref("sqrt2")
    for n in range(1, 21):
        r, c = alladi_robinson(n)
        eq("exact", (r * lcm_upto(n) * 2 ** n).denominator, 1, "AR: 2^n d_n r_n integral (n=%d)" % n)
        I = r + c * L2
        lt("encl", Fr(0), I.lo, "AR: I_%d > 0" % n)
        bound = (3 - 2 * s2.lo) ** n * L2.hi
        le("encl", I.hi, bound, "AR: I_%d <= (3 - 2 sqrt 2)^n ln 2" % n)
    r, c = alladi_robinson(20)
    approx = fdiv(-r, c)
    lt("encl", abs(approx - L2.lo) + L2.width(), Fr(1, 10 ** 15), "AR: -r_20/c_20 approximates ln 2")
    # EA-14 rate: c_n = P_n(3) (Legendre), so |c_n| grows like (3 + 2 sqrt 2)^n and the approximant error
    # I_n/|c_n| is about (3 - 2 sqrt 2)^{2n}: about 5.09 n binary digits, not 2.54 n
    P = [Fr(1), Fr(3)]
    for n in range(1, 21):
        P.append(fdiv((2 * n + 1) * 3 * P[n] - n * P[n - 1], n + 1))
    for n in range(1, 21):
        r, c = alladi_robinson(n)
        eq("exact", Fr(c), P[n], "AR: c_%d = P_n(3)" % n)
        err = (r + c * L2) * Fr(1, abs(c))  # |ln 2 + r_n/c_n| = I_n/|c_n|
        if n >= 5:
            lt("encl", err.hi ** 10, Fr(1, 2 ** (50 * n)), "AR: error below 2^(-5n) at n=%d" % n)
            lt("encl", Fr(1, 2 ** (51 * n)), err.lo ** 10, "AR: error above 2^(-5.1n) at n=%d" % n)


def ck_erdos_borwein():
    K = 340
    lam = sum((Fr(1, 2 ** n - 1) for n in range(1, K + 1)), Fr(0))
    A = Iv(lam, lam + Fr(2, 2 ** K))
    M = 360
    tau = divisor_sums(M, 0)
    dv = sum((Fr(tau[m], 2 ** m) for m in range(1, M + 1)), Fr(0))
    B = Iv(dv, dv + Fr(M + 2, 2 ** M))
    agree("encl", A, B, "Erdos-Borwein: Lambert form vs divisor form")


def chi4(m):
    return 0 if m % 2 == 0 else (1 if m % 4 == 1 else -1)


def r2_table(N):
    r = [0] * (N + 1)
    a = 0
    while a * a <= N:
        b = 0
        while a * a + b * b <= N:
            mult = (1 if a == 0 else 2) * (1 if b == 0 else 2)
            r[a * a + b * b] += mult
            b += 1
        a += 1
    return r


def ck_lambert_chi4():
    K = 340
    lam = sum((Fr(chi4(m), 2 ** m - 1) for m in range(1, K + 1)), Fr(0))
    A = Iv(lam - Fr(2, 2 ** K), lam + Fr(2, 2 ** K))
    M = 360
    r2 = r2_table(M)
    for n in range(1, M + 1):
        eq("exact", r2[n], 4 * sum(chi4(d) for d in range(1, n + 1) if n % d == 0), "Jacobi r_2(%d)" % n)
    dv = sum((Fr(r2[n], 4 * 2 ** n) for n in range(1, M + 1)), Fr(0))
    B = Iv(dv, dv + Fr(M + 2, 2 ** M))
    agree("encl", A, B, "L_chi4(2): Lambert form vs r_2 form")
    _REF["Lchi4"] = B
    return B


def ck_sigma_lambert():
    K = 340
    lam = sum((Fr(n, 2 ** n - 1) for n in range(1, K + 1)), Fr(0))
    A = Iv(lam, lam + Fr(2 * (K + 2), 2 ** K))
    M = 360
    sig = divisor_sums(M, 1)
    dv = sum((Fr(sig[m], 2 ** m) for m in range(1, M + 1)), Fr(0))
    B = Iv(dv, dv + Fr(M * M + 4 * M + 6, 2 ** M))
    agree("encl", A, B, "sum n/(2^n-1) = sum sigma(n) 2^-n")


def euler_product_iv(K=340):
    if ("E2", K) in _REF:
        return _REF[("E2", K)]
    P = Fr(1)
    for k in range(1, K + 1):
        P *= 1 - Fr(1, 2 ** k)
    v = Iv(P * (1 - Fr(1, 2 ** K)), P)
    _REF[("E2", K)] = v
    return v


def ck_euler_pentagonal():
    K = 30
    s = Fr(1)
    for k in range(1, K + 1):
        s += Fr((-1) ** k, 2 ** (k * (3 * k - 1) // 2)) + Fr((-1) ** k, 2 ** (k * (3 * k + 1) // 2))
    k = K + 1
    t = Fr(4, 2 ** (k * (3 * k - 1) // 2))  # sum of |terms| over k > K is at most 4 2^{-(K+1)(3K+2)/2}
    agree("encl", euler_product_iv(), Iv(s - t, s + t), "E_2: product vs pentagonal series")


def ck_partition_reciprocal():
    M = 600
    p = partitions_upto(M)
    s = sum((Fr(p[n], 2 ** n) for n in range(M + 1)), Fr(0))
    # p(n) <= P(3/4) (3/4)^-n ; P(3/4) <= prod_{k<=K}(1-(3/4)^k)^-1 / (1 - 4 (3/4)^(K+1))
    Kp = 120
    P34 = Fr(1)
    for k in range(1, Kp + 1):
        P34 *= fdiv(1, 1 - Fr(3 ** k, 4 ** k))
    P34 = P34 * fdiv(1, 1 - 4 * Fr(3 ** (Kp + 1), 4 ** (Kp + 1)))
    tail = P34 * 3 * Fr(2 ** (M + 1), 3 ** (M + 1))
    A = Iv(s, s + tail)
    B = euler_product_iv().recip()
    agree("encl", A, B, "P_2 = sum p(n) 2^-n equals 1/E_2")


def ck_euler_cube_jacobi():
    terms = [Fr((-1) ** k * (2 * k + 1), 2 ** (k * (k + 1) // 2)) for k in range(60)]
    E = euler_product_iv()
    agree("encl", E * E * E, alt_series(terms), "E_2^3: Jacobi identity")


def theta3_iv():
    K = 30
    s = 1 + 2 * sum((Fr(1, 2 ** (n * n)) for n in range(1, K + 1)), Fr(0))
    return Iv(s, s + Fr(4, 2 ** ((K + 1) ** 2)))


def ck_theta3_triple():
    K = 170
    P = Fr(1)
    for m in range(1, K + 1):
        P *= (1 - Fr(1, 4 ** m)) * (1 + Fr(1, 2 ** (2 * m - 1))) ** 2
    lo_f = 1 - Fr(1, 3 * 4 ** K)
    hi_f = fdiv(1, 1 - Fr(2, 4 ** K))
    agree("encl", Iv(P * lo_f, P * hi_f), theta3_iv(), "Theta_3(1/2): Jacobi triple product")


def ck_theta_square_lambert():
    once(ck_lambert_chi4)
    L = _REF["Lchi4"]
    T = theta3_iv()
    agree("encl", T * T, 1 + 4 * L, "Theta_3(1/2)^2 = 1 + 4 L_chi4(2)")


def ck_eisenstein_e4():
    K = 400
    lam = sum((Fr(n ** 3, 2 ** n - 1) for n in range(1, K + 1)), Fr(0))
    t_next = Fr(2 * (K + 1) ** 3, 2 ** (K + 1))
    ratio = Fr((K + 2) ** 3, 2 * (K + 1) ** 3)
    A = 1 + 240 * Iv(lam, lam + pos_series_tail(t_next, ratio))
    M = 420
    s3 = divisor_sums(M, 3)
    dv = sum((Fr(s3[m], 2 ** m) for m in range(1, M + 1)), Fr(0))
    t_next = Fr((M + 1) ** 4, 2 ** (M + 1))
    ratio = Fr((M + 2) ** 4, 2 * (M + 1) ** 4)
    B = 1 + 240 * Iv(dv, dv + pos_series_tail(t_next, ratio))
    agree("encl", A, B, "E_4(1/2): Lambert vs sigma_3 forms")


def ck_kempner_mahler():
    J = 9
    for z in (2, 3, 10):
        Kz = sum((Fr(1, z ** (2 ** k)) for k in range(J + 1)), Fr(0))
        Kz2 = sum((Fr(1, (z * z) ** (2 ** k)) for k in range(J)), Fr(0))
        eq("exact", Kz, Fr(1, z) + Kz2, "Mahler equation K(z) = z + K(z^2) on truncations, 1/z = 1/%d" % z)
    # base-2 digits: 1 exactly at positions 2^k
    x = sum((Fr(1, 2 ** (2 ** k)) for k in range(11)), Fr(0))
    for n in range(1, 1025):
        d = (x.numerator * 2 ** n // x.denominator) % 2
        eq("exact", d, 1 if (n & (n - 1)) == 0 else 0, "Kempner digit %d" % n)


def ck_thue_morse_product():
    J = 12
    prod = [1]
    for j in range(J):
        prod = mul_binom(prod, 2 ** j, -1)
    for m in range(2 ** J):
        eq("exact", prod[m], (-1) ** popcount(m), "Thue-Morse product coefficient %d" % m)
    eq("exact", len(prod), 2 ** J, "Thue-Morse product degree")


def binary_partitions(N):
    bp = [0] * (N + 1)
    bp[0] = 1
    for n in range(1, N + 1):
        bp[n] = bp[n - 1] if n % 2 == 1 else bp[n - 1] + bp[n // 2]
    return bp


def ck_mahler_partition():
    N = 1024
    bp = binary_partitions(N)
    # X(z)(1 - z) = X(z^2)
    for n in range(1, N + 1):
        lhs = bp[n] - bp[n - 1]
        rhs = bp[n // 2] if n % 2 == 0 else 0
        eq("exact", lhs, rhs, "Mahler equation for binary partitions at %d" % n)
    # X * T = 1 (T = signed Thue-Morse)
    tm = [(-1) ** popcount(m) for m in range(N + 1)]
    conv = poly_mul(bp, tm, cap=N + 1)
    for n in range(N + 1):
        eq("exact", conv[n], 1 if n == 0 else 0, "X_2 * Y_2 = 1 coefficient %d" % n)


def ck_golden_minding():
    F = [0, 1]
    while len(F) < 400:
        F.append(F[-1] + F[-2])
    terms = [Fr(1)] + [Fr((-1) ** (n - 1), F[n] * F[n + 1]) for n in range(1, 380)]
    s = sum(terms[:-1], Fr(0))
    t = abs(terms[-1])
    phi = (1 + ref("sqrt5")) * Fr(1, 2)
    agree("encl", Iv(s - t, s + t), phi, "golden ratio: Euler-Minding series of the CF")
    # prefix equivalence: partial sums are the convergents F_{n+2}/F_{n+1}
    acc = Fr(1)
    for n in range(1, 60):
        acc += terms[n]
        eq("exact", acc, Fr(F[n + 2], F[n + 1]), "Minding prefix %d equals convergent" % n)
    # EA-27 constants: phi F_{n+1} + F_n = phi^{n+1} in Z[phi] (phi^2 = phi + 1), so the error is exactly
    # 1/(F_{n+1} phi^{n+1}) = sqrt5/(phi^{2n+2} - (-1)^{n+1}) ~ (sqrt5/phi^2) phi^{-2n}; and with Lucas numbers
    # 5 F_n F_{n+1} = L_{2n+1} - (-1)^n, so F_n F_{n+1} ~ (phi/5) phi^{2n}
    Lu = [2, 1]
    while len(Lu) < 400:
        Lu.append(Lu[-1] + Lu[-2])
    a_, b_ = 1, 0  # phi^1 = 1 phi + 0
    for n in range(0, 150):
        # phi^{n+1} = a_ phi + b_ ; check a_ = F_{n+1}, b_ = F_n
        eq("exact", a_, F[n + 1], "EA-27: phi^%d = F_%d phi + F_%d (phi coefficient)" % (n + 1, n + 1, n))
        eq("exact", b_, F[n], "EA-27: phi^%d = F_%d phi + F_%d (constant)" % (n + 1, n + 1, n))
        a_, b_ = a_ + b_, a_  # multiply by phi: (a phi + b) phi = (a + b) phi + a
        if n >= 1:
            eq("exact", 5 * F[n] * F[n + 1], Lu[2 * n + 1] - (-1) ** n, "EA-27: 5 F_n F_{n+1} = L_{2n+1} - (-1)^n")
    s5 = ref("sqrt5")
    pw = phi * phi
    for n in range(1, 100):
        pw = pw * phi * phi  # phi^{2n+2}
        err = phi - Fr(F[n + 2], F[n + 1])
        exact_err = s5.div(pw - (-1) ** (n + 1)) * (-1) ** n
        ok("encl", err.lo <= exact_err.hi and exact_err.lo <= err.hi,
           "EA-27: phi - F_{n+2}/F_{n+1} = (-1)^n sqrt5/(phi^{2n+2} - (-1)^{n+1}) at n=%d" % n)
        lt("encl", err.width() + exact_err.width(), abs(exact_err.lo) * Fr(1, 2 ** 60),
           "EA-27: the error identity is resolved to 60 relative bits at n=%d" % n)
    # Pareto sharpness lambda = c mu: q^2 |phi - p/q| in (2/5, 1/2) for the convergents
    for n in range(3, 120):
        p, q = F[n + 2], F[n + 1]
        err = phi - Fr(p, q)
        lo = min(abs(err.lo), abs(err.hi)) * q * q
        hi = max(abs(err.lo), abs(err.hi)) * q * q
        lt("encl", Fr(2, 5), lo, "golden convergent %d: q^2 err > 2/5" % n)
        lt("encl", hi, Fr(1, 2), "golden convergent %d: q^2 err < 1/2" % n)


def fold_cf(a):
    if (len(a) - 1) % 2 == 1:
        a = a[:-1] + [a[-1] - 1, 1]
    n = len(a) - 1
    return a + [0, 1, a[n] - 1] + list(reversed(a[1:n]))


def normalize_cf(a):
    a = list(a)
    changed = True
    while changed:
        changed = False
        for i in range(1, len(a) - 1):
            if a[i] == 0:
                a[i - 1:i + 2] = [a[i - 1] + a[i + 1]]
                changed = True
                break
    if len(a) >= 2 and a[-1] == 1:
        a = a[:-2] + [a[-2] + 1]
    return a


def ck_kempner_folding():
    for u in (2, 3, 4, 5):
        for K in range(1, 7):
            SK = sum((Fr(1, u ** (2 ** k)) for k in range(K + 1)), Fr(0))
            SK1 = SK + Fr(1, u ** (2 ** (K + 1)))
            eq("exact", SK.denominator, u ** (2 ** K), "Kempner prefix denominator u^(2^K)")
            nf = normalize_cf(fold_cf(cf_of(SK)))
            eq("exact", cf_value(nf), SK1, "folding lemma value u=%d K=%d" % (u, K))
            ok("exact", nf == cf_of(SK1), "folded CF is the canonical CF, u=%d K=%d" % (u, K))
    for K in range(1, 10):
        SK = sum((Fr(1, 2 ** (2 ** k)) for k in range(K + 1)), Fr(0))
        le("exact", max(cf_of(SK)[1:]), 6, "Kempner (u=2) partial quotients at most 6 at fold K=%d" % K)
    # EA-30 is the infinite continued fraction of S, and no fold prefix S_K is one of its convergents:
    # S - S_K > S_{K+1} - S_K = 1/q_K^2 (q_K = u^{2^K}), whereas every convergent p/q has |S - p/q| < 1/q^2.
    # Each fold keeps all partial quotients of S_K except the last.
    for u in (2, 3, 4, 5):
        for K in range(0, 7):
            SK = sum((Fr(1, u ** (2 ** k)) for k in range(K + 1)), Fr(0))
            SK2 = SK + Fr(1, u ** (2 ** (K + 1))) + Fr(1, u ** (2 ** (K + 2)))
            lt("exact", Fr(1, SK.denominator ** 2), SK2 - SK, "EA-30: S - S_K > 1/q_K^2, u=%d K=%d" % (u, K))
            a0, a1 = cf_of(SK), cf_of(SK + Fr(1, u ** (2 ** (K + 1))))
            ok("exact", a1[:len(a0) - 1] == a0[:-1], "EA-30: fold keeps the partial quotients of S_K but the last")
    u, K = 2, 10
    SK = sum((Fr(1, u ** (2 ** k)) for k in range(K + 1)), Fr(0))
    lo, hi = SK + Fr(1, u ** (2 ** (K + 1))), SK + Fr(2, u ** (2 ** (K + 1)))  # S lies strictly inside
    ca, cb = cf_of(lo), cf_of(hi)
    j = 0
    while j < min(len(ca), len(cb)) and ca[j] == cb[j]:
        j += 1
    pq = ca[:j - 1]  # certified initial partial quotients of S (u = 2)
    eq("exact", len(pq), 512, "EA-30: 512 certified partial quotients of S")
    ok("exact", pq[:2] == [0, 1], "EA-30: S = [0; 1, ...]")
    for t in pq[2:]:
        ok("exact", t in (2, 4, 6), "EA-30: partial quotients after a_1 lie in {2, 4, 6}")
    conv = cf_convergents(pq)
    qs = [c.denominator for c in conv]
    ok("exact", qs[:7] == [1, 1, 5, 11, 49, 207, 1291], "EA-30: first convergent denominators")
    for qq in qs:
        eq("exact", qq % 2, 1, "EA-30: convergent denominators are odd")
    folds = set(sum((Fr(1, 2 ** (2 ** k)) for k in range(K2 + 1)), Fr(0)) for K2 in range(0, 10))
    ok("exact", not (folds & set(conv)), "EA-30: no fold prefix S_K (K < 10) is a convergent")
    for m in range(1, 200):
        e_hi = max(abs(hi - conv[m]), abs(lo - conv[m]))
        lt("exact", e_hi, Fr(1, qs[m] ** 2), "EA-30: |S - p_m/q_m| < 1/q_m^2 at m=%d" % m)
    found = set()
    for p in primes_upto(10000):
        if p > 2 and any(qq % p == 0 for qq in qs[:40]):
            found.add(p)
    eq("exact", len(found), 32, "EA-30: exactly 32 odd primes below 10^4 divide some q_m, m < 40")
    _REF["kempner_cf_primes"] = len(found)


def apery_A(n):
    return sum(comb(n, k) ** 2 * comb(n + k, k) ** 2 for k in range(n + 1))


def apery_B(n):
    tot = Fr(0)
    h = sum((Fr(1, m ** 3) for m in range(1, n + 1)), Fr(0))
    inner = Fr(0)
    for k in range(n + 1):
        if k >= 1:
            inner += Fr((-1) ** (k - 1), 2 * k ** 3 * comb(n, k) * comb(n + k, k))
        tot += comb(n, k) ** 2 * comb(n + k, k) ** 2 * (h + inner)
    return tot


def diag_apery(nmax):
    """coefficients of (x1 x2 x3 x4)^n in 1/((1-x1-x2)(1-x3-x4) - x1x2x3x4) (Straub 2014), truncated."""
    # 1 - Q = x1 + x2 + x3 + x4 - (x1 + x2)(x3 + x4) + x1x2x3x4 ;  1/Q = sum_k (1 - Q)^k
    mons = {}
    for i in range(4):
        e = [0, 0, 0, 0]
        e[i] = 1
        mons[tuple(e)] = 1
    for i in (0, 1):
        for j in (2, 3):
            e = [0, 0, 0, 0]
            e[i] = e[j] = 1
            mons[tuple(e)] = -1
    mons[(1, 1, 1, 1)] = 1
    S = {(0, 0, 0, 0): 1}
    total = {(0, 0, 0, 0): 1}
    for _ in range(4 * nmax):
        nxt = {}
        for m, c in S.items():
            for e, s in mons.items():
                t = (m[0] + e[0], m[1] + e[1], m[2] + e[2], m[3] + e[3])
                if max(t) <= nmax:
                    nxt[t] = nxt.get(t, 0) + c * s
        S = {m: c for m, c in nxt.items() if c}
        for m, c in S.items():
            total[m] = total.get(m, 0) + c
    return [total.get((n, n, n, n), 0) for n in range(nmax + 1)]


def ck_apery_diagonal():
    d = diag_apery(5)
    for n in range(6):
        eq("exact", d[n], apery_A(n), "Apery A_%d is the diagonal coefficient" % n)
    A = [apery_A(n) for n in range(0, 61)]
    B = [apery_B(n) for n in range(0, 41)]
    for n in range(2, 61):
        eq("exact", n ** 3 * A[n], (34 * n ** 3 - 51 * n ** 2 + 27 * n - 5) * A[n - 1] - (n - 1) ** 3 * A[n - 2],
           "Apery recurrence A_%d" % n)
    for n in range(2, 41):
        eq("exact", n ** 3 * B[n], (34 * n ** 3 - 51 * n ** 2 + 27 * n - 5) * B[n - 1] - (n - 1) ** 3 * B[n - 2],
           "Apery recurrence B_%d" % n)
    for n in range(1, 41):
        eq("exact", (2 * lcm_upto(n) ** 3 * B[n]).denominator, 1, "2 d_n^3 B_%d integral" % n)
        # EA-31: the approximant B_n/A_n has denominator dividing 2 d_n^3 A_n (not d_n^3 alone), and
        # B_n/A_n - B_{n-1}/A_{n-1} = 6/(n^3 A_n A_{n-1}) (Casoratian)
        X = fdiv(B[n], A[n])
        eq("exact", (X * 2 * lcm_upto(n) ** 3 * A[n]).denominator, 1, "EA-31: den(B_%d/A_%d) | 2 d_n^3 A_n" % (n, n))
        eq("exact", A[n] * B[n - 1] - A[n - 1] * B[n], Fr(-6, n ** 3), "EA-31: Casoratian at n=%d" % n)
    X1 = fdiv(B[1], A[1])
    eq("exact", X1, Fr(6, 5), "EA-31: B_1/A_1 = 6/5")
    ok("exact", (2 * lcm_upto(1) ** 3) % X1.denominator != 0, "EA-31: den(B_1/A_1) = 5 does not divide 2 d_1^3")
    for p in primes_upto(40):
        if p >= 5:
            eq("exact", fdiv(B[p], A[p]).denominator % p, 0, "EA-31: prime %d divides den(B_p/A_p)" % p)
    Z = ref("zeta3")
    approx = fdiv(B[40], A[40])
    lt("encl", abs(approx - Z.lo) + Z.width(), Fr(1, 2 ** 33), "B_40/A_40 approximates zeta(3)")


def ck_central_binomial_diagonal():
    # coefficient of x^n y^n in sum_k (x + y)^k is C(2n, n); its generating function is (1-4z)^(-1/2)
    for n in range(0, 60):
        eq("exact", comb(2 * n, n), sum(comb(n, j) * comb(n, n - j) for j in range(n + 1)),
           "diagonal of 1/(1-x-y) at %d" % n)
        if n >= 1:
            eq("exact", n * comb(2 * n, n), 2 * (2 * n - 1) * comb(2 * n - 2, n - 1), "P-recursion C(2n,n) at %d" % n)
    once(ck_sqrt2_central)


def stoneham_prefix(c, b, n):
    return sum((Fr(1, c ** j * b ** (c ** j)) for j in range(1, n + 1)), Fr(0))


def ck_stoneham_23():
    for n in range(1, 8):
        X = stoneham_prefix(3, 2, n)
        eq("exact", X.denominator, 3 ** n * 2 ** (3 ** n), "alpha(2,3) prefix %d reduced denominator" % n)
        far = stoneham_prefix(3, 2, n + 2)
        tail = Fr(2, 3 ** (n + 3) * 2 ** (3 ** (n + 3)))
        err_lo, err_hi = far - X, far - X + tail
        lt("encl", Fr(0), err_lo, "alpha(2,3) error positive at %d" % n)
        le("encl", err_hi, Fr(2, 3 ** (n + 1) * 2 ** (3 ** (n + 1))), "alpha(2,3) error bound at %d" % n)
    for j in range(1, 9):
        eq("exact", ord_mod(2, 3 ** j), 2 * 3 ** (j - 1), "2 is a primitive root mod 3^%d" % j)


def ck_stoneham_product_interference():
    for e in range(1, 7):
        for f in range(1, 5):
            o1, o2 = ord_mod(2, 3 ** e), ord_mod(2, 5 ** f)
            eq("exact", gcd(o1, o2), 2, "interference index iota(2;3^%d,5^%d) = 2" % (e, f))
    for e, f in ((1, 1), (2, 1), (2, 2), (3, 2), (4, 2)):
        m = 3 ** e * 5 ** f
        o1, o2 = ord_mod(2, 3 ** e), ord_mod(2, 5 ** f)
        eq("exact", ord_mod(2, m), o1 * o2 // gcd(o1, o2), "orbit size of 2 mod 3^%d 5^%d is the lcm" % (e, f))
        X = Fr(1, 3 ** e) + Fr(1, 5 ** f)
        pts = set()
        for n in range(2 * o1 * o2):
            y = X * 2 ** n
            pts.add(y - (y.numerator // y.denominator))
        eq("exact", len(pts), o1 * o2 // gcd(o1, o2), "two-axis prefix orbit has lcm points (%d,%d)" % (e, f))


def ck_liouville():
    for n in range(1, 7):
        X = sum((Fr(1, 10 ** factorial(k)) for k in range(1, n + 1)), Fr(0))
        eq("exact", X.denominator, 10 ** factorial(n), "Liouville prefix denominator 10^(%d!)" % n)
        err_hi = Fr(2, 10 ** factorial(n + 1))
        Q = X.denominator
        lt("encl", err_hi, Fr(1, Q ** n), "Liouville: error < Q^-%d" % n)


def ck_valuation_schedule():
    # C = sum_i p^(-s v_p(i)) b^(-t i^d), b = 2, p = 3, t = ord_3(2) = 2, d = 2 (SY-01, SY-02)
    b, p, t, d = 2, 3, ord_mod(2, 3), 2
    for s in (1, 2):
        X = Fr(0)
        for K in range(1, 61):
            X += Fr(1, p ** (s * vp(K, p)) * b ** (t * K ** d))
            J = 0
            while p ** (J + 1) <= K:
                J += 1
            eq("exact", vp_frac(X, p), -s * J, "SY-01 prefix 3-adic valuation, s=%d, K=%d" % (s, K))


def ln2_bits(nbits):
    L = ref("ln2")
    out = []
    for n in range(1, nbits + 1):
        a = (L.lo.numerator * 2 ** n // L.lo.denominator) % 2
        c = (L.hi.numerator * 2 ** n // L.hi.denominator) % 2
        if a != c:
            raise AssertionError("ln 2 bit %d not certified" % n)
        out.append(a)
    return out


def ck_all_prime_gauge():
    once(gauge_digit_oracle, verbose=False)


def ck_op12_r_factor():
    once(op12_identities, verbose=False)


def ck_sturmian_pair():
    once(sturmian_identities, verbose=False)


def ck_sign_change_split():
    once(sign_change_identities, verbose=False)


def _poly_eval_int(coeffs, x):
    acc = 0
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc


def _poly_div_pole_int(coeffs, a):
    """Exact quotient Q(t) = (P(a) - P(t)) / (a - t) for integer polynomial P."""
    d = len(coeffs) - 1
    q = [0] * d
    rem = 0
    for j in range(d, 0, -1):
        rem = rem * a + coeffs[j]
        q[j - 1] = rem
    return q


def _poly_int01(coeffs):
    return sum((Fr(c, j + 1) for j, c in enumerate(coeffs)), Fr(0))


def _poly_int01_odd(coeffs):
    return sum((Fr(c, 2 * j + 1) for j, c in enumerate(coeffs)), Fr(0))


def _poly_int01_odd_sq(coeffs):
    return sum((Fr(c, (2 * j + 1) ** 2) for j, c in enumerate(coeffs)), Fr(0))


def _poly_pow_int(coeffs, m):
    out = [1]
    base = list(coeffs)
    e = m
    while e > 0:
        if e & 1:
            out = poly_mul(out, base)
        e >>= 1
        if e:
            base = poly_mul(base, base)
    return out


def ck_ln2_p4sym():
    # P_{4,sym}(t) = t(t - 1)(29 t^2 - 29 t + 6) = 29 t^4 - 58 t^3 + 35 t^2 - 6 t
    P = [0, -6, 35, -58, 29]
    c = _poly_eval_int(P, 2)
    eq("exact", c, 128, "EA-41: P_{4,sym}(2) = 128")
    Q = _poly_div_pole_int(P, 2)
    ok("exact", Q == [64, 35, 0, 29], "EA-41: (128 - P_{4,sym}(t))/(2 - t) = 29 t^3 + 35 t + 64")
    # Exact max on [0, 1]: u = t(t-1) in [-1/4, 0], 29 u^2 + 6 u achieves max 5/16 at u = -1/4
    eq("exact", Fr(29, 16) - Fr(6, 4), Fr(5, 16), "EA-41: norm 5/16 at t = 1/2")
    # Partial sum S_M for M = 10 agrees with ln 2 within (5/2048)^10
    M = 10
    PM = _poly_pow_int(P, M)
    HM = _poly_div_pole_int(PM, 2)
    SM = _poly_int01(HM) * Fr(1, c ** M)
    tail = Fr(5, 2048) ** M
    agree("encl", Iv(SM - tail, SM + tail), ref("ln2"), "EA-41: S_10(P_{4,sym}) matches ln 2")
    # Quiet-band check at p = 7, M = 8 (m = 1, r_0 = 1, 4*1 < 7, 7^2 > 32):
    S1 = _poly_int01(Q) * Fr(1, c)
    P8 = _poly_pow_int(P, 8)
    S8 = _poly_int01(_poly_div_pole_int(P8, 2)) * Fr(1, c ** 8)
    diff = 7 * S8 - S1
    ok("exact", vp_frac(diff, 7) >= 1, "EA-41: quiet-band 7 S_8 == S_1 (mod 7)")


def ck_ln2_adaptive_multipole():
    # Telescoping identity: sum_{a=A+1}^{2A} int_0^1 dt/(a - t) = sum_{a=A+1}^{2A} ln(a/(a-1)) = ln 2
    A = 4
    # Single-step (M_a = 1) degree-12 contracting test P_a(t) = (t(t - 1))^6 (norm 1/4096 on [0, 1])
    P = _poly_pow_int([0, -1, 1], 6)
    approx = Fr(0)
    tail = Fr(0)
    for a in range(A + 1, 2 * A + 1):
        ca = _poly_eval_int(P, a)
        Qa = _poly_div_pole_int(P, a)
        approx += _poly_int01(Qa) * Fr(1, ca)
        tail += Fr(1, 4096 * ca * (a - 1))
    agree("encl", Iv(approx - tail, approx + tail), ref("ln2"), "EA-42: telescoping multipole A=4 agrees with ln 2")
    # Check 2^N shifted approximation has error < 1/4 at N = 20
    N = 20
    d_iv = ref("ln2") * (1 << N) - approx * (1 << N)
    lt("encl", max(abs(d_iv.lo), abs(d_iv.hi)), Fr(1, 4), "EA-42: shifted 2^20 multipole error < 1/4")


def ck_ln2_decoupled_rh():
    # Decoupled prime-centered Rukhadze-Hata (a, b, c; p) = (8, 8, 5; 11): M_0 = a - c = 3, a + b - c = 11
    a, b, c = 8, 8, 5
    p = a + b - c
    eq("exact", p, 11, "EA-43: a + b - c = 11")
    # Expand t^a (1 - t)^b = sum_{j=0}^b (-1)^j C(b, j) t^{a + j}; integrate by parts c times against (2 - t)^{-(c+1)}
    # Or directly compute exact I(a, b, c) = A_0 ln 2 - B via u = 2 - t (t = 2 - u, 1 - t = u - 1, u in [1, 2])
    # (2 - u)^a (u - 1)^b = sum_{k=0}^{a+b} coeff_k u^k
    p1 = _poly_pow_int([2, -1], a)
    p2 = _poly_pow_int([-1, 1], b)
    num = poly_mul(p1, p2)
    A0 = num[c]  # coefficient of u^c -> int_1^2 u^{-1} du = ln 2
    B = Fr(0)
    for k, ck in enumerate(num):
        if k == c or ck == 0:
            continue
        pw = k - c
        # int_1^2 u^{pw - 1} du = (2^pw - 1) / pw
        val = (Fr(1 << pw) - 1) if pw > 0 else (Fr(1, 1 << (-pw)) - 1)
        B -= Fr(ck) * val * Fr(1, pw)
    # Wait: I(a, b, c) = int_1^2 (sum ck u^{k-c-1}) du = A0 ln 2 - B > 0
    eq("exact", vp_frac(B, p), -1, "EA-43: exact one-shot pole v_11(B) = -1 at (8,8,5;11)")
    I_iv = ref("ln2") * A0 - B
    lt("encl", Fr(0), I_iv.lo, "EA-43: I(8,8,5) > 0")
    lt("encl", I_iv.hi, Fr(1, 100000), "EA-43: I(8,8,5) < 10^{-5}")
    # Check 2^M translate-robustness for M = 8 (den(x) | L_8): L_11 * (A0 * 2^8 * x - 2^8 * B) integral?
    # Note 2^c clears negative 2-powers from u^{k-c-1} (k < c), and M_0 = a - c = 3 <= M = 8.
    L11 = lcm_upto(11)
    eq("exact", (L11 * (2 ** c) * B).denominator, 1, "EA-43: 2^5 L_11 B integral")


def ck_pi_machin_kernel():
    # Quadratic-kernel CC-12: pi = 24 S_inf(P_3; 3) + 28 S_inf(P_7; 7), P(u) = u(u - 1) (norm 1/4 on [0, 1])
    P = [0, -1, 1]
    M = 8
    PM = _poly_pow_int(P, M)
    tot = Fr(0)
    tail = Fr(0)
    for w, a in ((24, 3), (28, 7)):
        ca = _poly_eval_int(P, -(a * a))
        # H_M(u) = (c^M - P(u)^M) / (a^2 + u) = (P(-a^2)^M - P(u)^M) / (u - (-a^2)) * (-1)
        # Note _poly_div_pole_int(PM, -a^2) computes (P(-a^2)^M - P(u)^M) / (-a^2 - u) = -(c^M - P^M)/(a^2 + u)
        HM = [-x for x in _poly_div_pole_int(PM, -(a * a))]
        SM = _poly_int01_odd(HM) * Fr(1, ca ** M)
        tot += w * SM
        tail += Fr(abs(w), a * a) * (Fr(1, 4 * abs(ca)) ** M)
    agree("encl", Iv(tot - tail, tot + tail), ref("pi"), "EA-44: quadratic-kernel CC-12 agrees with pi")
    # Quadratic-character quiet-band check at a = 3, p = 7, M = 8 (m = 1, r_0 = 1, 2*2*1 < 7, (-1/7) = -1):
    c3 = _poly_eval_int(P, -9)
    S1 = _poly_int01_odd([-x for x in _poly_div_pole_int(P, -9)]) * Fr(1, c3)
    S8 = _poly_int01_odd([-x for x in _poly_div_pole_int(PM, -9)]) * Fr(1, c3 ** 8)
    ok("exact", vp_frac(7 * S8 + S1, 7) >= 1, "EA-44: quadratic-character quiet-band 7 S_8 == -S_1 (mod 7)")


def ck_catalan_bivariate_kernel():
    # Independent reference via Euler bivariate kernel P_E(u) = 1 - u (P_E(-1) = 2, norm 1, ratio 1/2)
    # Wait: S_M(P_E) = sum_{n=0}^{M-1} 2^{-(n+1)} sum_{j=0}^n C(n, j) (-1)^j / (2j + 1)^2, error <= 2^{-M}
    PE = [1, -1]
    ME = 40
    PME = _poly_pow_int(PE, ME)
    HME = [-x for x in _poly_div_pole_int(PME, -1)]
    SME = _poly_int01_odd_sq(HME) * Fr(1, 1 << ME)
    G_ref = Iv(SME - Fr(1, 1 << ME), SME + Fr(1, 1 << ME))
    # Bivariate quadratic kernel P_2(u) = u(u - 1), P_2(-1) = 2, norm 1/4 -> ratio 1/8
    P = [0, -1, 1]
    c = _poly_eval_int(P, -1)
    eq("exact", c, 2, "EA-45: P_2(-1) = 2")
    M = 12
    PM = _poly_pow_int(P, M)
    HM = [-x for x in _poly_div_pole_int(PM, -1)]
    SM = _poly_int01_odd_sq(HM) * Fr(1, c ** M)
    tail = Fr(1, 8 ** M)
    agree("encl", Iv(SM - tail, SM + tail), G_ref, "EA-45: bivariate P_2 partial sum agrees with Euler Catalan G")
    # Also cross-check against direct alternating partial sum sum_{k<200} (-1)^k / (2k + 1)^2
    K = 200
    s_alt = sum((Fr((-1) ** k, (2 * k + 1) ** 2) for k in range(K)), Fr(0))
    t_alt = Fr(1, (2 * K + 1) ** 2)
    ok("encl", s_alt - t_alt <= SM + tail and SM - tail <= s_alt + t_alt, "EA-45: matches alternating G sum")
    # Squared-pole quiet-band check at p = 7, M = 8 (m = 1, r_0 = 1, 2*2*1 < 7, (-1/7) = -1):
    P8 = _poly_pow_int(P, 8)
    S8 = _poly_int01_odd_sq([-x for x in _poly_div_pole_int(P8, -1)]) * Fr(1, c ** 8)
    S1 = _poly_int01_odd_sq([-x for x in _poly_div_pole_int(P, -1)]) * Fr(1, c)
    ok("exact", vp_frac(49 * S8 + S1, 7) >= 1, "EA-45: squared-pole quiet-band 49 S_8 == -S_1 (mod 7)")


CHECKS = {
    "ln2_taylor": ck_ln2_taylor,
    "e_taylor": ck_e_taylor,
    "arctan_half": ck_arctan_half,
    "pi_bbp": ck_pi_bbp,
    "pi_bellard": ck_pi_bellard,
    "pi2_bbp": ck_pi2_bbp,
    "zeta3_apery_series": ck_zeta3_apery,
    "pi_ramanujan": ck_pi_ramanujan,
    "bessel_ratio": ck_bessel_ratio,
    "sqrt2_central_binomial": ck_sqrt2_central,
    "catalan_8": ck_catalan8,
    "sqrt5_binomial": ck_sqrt5_binomial,
    "pi_dalzell": ck_pi_dalzell,
    "ln2_alladi_robinson": ck_ln2_alladi_robinson,
    "erdos_borwein": ck_erdos_borwein,
    "lambert_chi4": ck_lambert_chi4,
    "sigma_lambert": ck_sigma_lambert,
    "euler_pentagonal": ck_euler_pentagonal,
    "partition_reciprocal": ck_partition_reciprocal,
    "euler_cube_jacobi": ck_euler_cube_jacobi,
    "theta3_triple_product": ck_theta3_triple,
    "theta_square_lambert": ck_theta_square_lambert,
    "eisenstein_e4": ck_eisenstein_e4,
    "kempner_mahler": ck_kempner_mahler,
    "thue_morse_product": ck_thue_morse_product,
    "mahler_partition": ck_mahler_partition,
    "golden_minding": ck_golden_minding,
    "e_continued_fraction": ck_e_cf,
    "cf_bessel": ck_cf_bessel,
    "kempner_folding": ck_kempner_folding,
    "apery_diagonal": ck_apery_diagonal,
    "central_binomial_diagonal": ck_central_binomial_diagonal,
    "stoneham_23": ck_stoneham_23,
    "stoneham_product_interference": ck_stoneham_product_interference,
    "liouville_constant": ck_liouville,
    "op12_r_factor": ck_op12_r_factor,
    "sturmian_pair": ck_sturmian_pair,
    "sign_change_split": ck_sign_change_split,
    "valuation_schedule": ck_valuation_schedule,
    "all_prime_gauge": ck_all_prime_gauge,
    "ln2_p4sym": ck_ln2_p4sym,
    "ln2_adaptive_multipole": ck_ln2_adaptive_multipole,
    "ln2_decoupled_rh": ck_ln2_decoupled_rh,
    "pi_machin_kernel": ck_pi_machin_kernel,
    "catalan_bivariate_kernel": ck_catalan_bivariate_kernel,
}


def run_record_checks(recs):
    section("2. Record certificates (one exact or enclosure certificate per atlas record)")
    for r in recs:
        once(CHECKS[r["check"]])
    print("  [encl/exact] %d record certificates passed (shared certificates run once)" % len(recs))
    print("  [exact] EA-30: %d distinct odd primes below 10^4 divide the convergent denominators q_0..q_39 of "
          "the Kempner continued fraction" % _REF["kempner_cf_primes"])


# ---------------------------------------------------------------------------
# Section 3: A3 equivalence and carry gauges
# ---------------------------------------------------------------------------
def val(a, b):
    return sum((Fr(x, b ** n) for n, x in enumerate(a)), Fr(0))


def p_polar(x, p):
    """the p-polar part of a rational x: the element of Z[1/p] in [0,1) with x - pi in Z_(p)."""
    x = Fr(x)
    k = vp(x.denominator, p)
    if k == 0:
        return Fr(0)
    pk = p ** k
    v = x.denominator // pk
    u = x.numerator * pow(v, -1, pk) % pk
    return Fr(u, pk)


def is_p_integral(x, p):
    return Fr(x).denominator % p != 0


def gauge_apply(a, delta, b):
    """a'_n = a_n + b delta_n - delta_{n+1}; delta_0 = 0 boundary, delta finitely supported."""
    M = max(len(a), len(delta))
    a = list(a) + [0] * (M + 1 - len(a))
    d = list(delta) + [0] * (M + 2 - len(delta))
    return [a[n] + b * d[n] - d[n + 1] for n in range(M + 1)], d


def tails(a, b):
    """tau_N = sum_{n > N} a_n b^(N - n), N = 0..len(a)."""
    out = []
    for N in range(len(a) + 1):
        out.append(sum((Fr(a[n], b ** (n - N)) for n in range(N + 1, len(a))), Fr(0)))
    return out


def gauge_integer_tests():
    rng = LCG(27001)
    n_inst = 0
    for _ in range(300):
        b = rng.rand(2, 10)
        M = rng.rand(4, 26)
        Bc = rng.rand(1, 3 * b)
        a = [rng.rand(-Bc, Bc) for _ in range(M + 1)]
        delta = [0] + [rng.rand(-2 * b, 2 * b) for _ in range(M)]
        a2, d = gauge_apply(a, delta, b)
        eq("exact", val(a, b), val(a2, b), "A3.3 value preserved")
        A = list(a) + [0] * (len(a2) - len(a))
        for N in range(len(a2)):
            lhs = sum((Fr(a2[n] - A[n], b ** n) for n in range(N + 1)), Fr(0))
            eq("exact", lhs, -Fr(d[N + 1], b ** N), "A3.3 finite telescoping at N=%d" % N)
        # generating function: F' - F = (1 - b z) Delta(z), Delta = -sum_{n>=1} delta_n z^(n-1)
        Delta = [-d[n] for n in range(1, len(d))]
        rhs = poly_mul([1, -b], Delta)
        diff = [a2[n] - A[n] for n in range(len(a2))]
        L = max(len(rhs), len(diff))
        rhs += [0] * (L - len(rhs))
        diff += [0] * (L - len(diff))
        for n in range(L):
            eq("exact", diff[n], rhs[n], "A3.4 generating-function identity coefficient %d" % n)
        # uniqueness: delta is recovered from (a, a') by delta_{N+1} = sum_{n<=N} (a_n - a'_n) b^(N-n)
        for N in range(len(a2)):
            rec = sum((A[n] - a2[n]) * b ** (N - n) for n in range(N + 1))
            eq("exact", rec, d[N + 1], "A3.3 carry recovered at N=%d" % N)
        # kernel of b - S: delta_n = c b^(n-1) shifts the value by the integer -c and violates growth
        c = rng.rand(1, 5)
        kern = [0] + [c * b ** (n - 1) for n in range(1, M + 2)]
        a3 = [A[n] + b * kern[n] - kern[n + 1] for n in range(M + 1)]
        eq("exact", a3[0], A[0] - c, "kernel solution changes only the integer slot")
        for n in range(1, M + 1):
            eq("exact", a3[n], A[n], "kernel solution fixes coefficient %d" % n)
        eq("exact", fdiv(kern[M + 1], b ** (M + 1)), Fr(c, b), "kernel violates delta_N b^-N -> 0")
        n_inst += 1
    print("  [exact] A3.3/A3.4: %d random integer gauges (value, telescoping, GF identity, uniqueness, kernel)" % n_inst)


def scaled_prefixes(a, b):
    """the radix-scaled prefixes b^N X_N = sum_{n<=N} a_n b^(N-n), N = 0..len(a)-1 (rational for every x)."""
    out, s = [], Fr(0)
    for x in a:
        s = b * s + x
        out.append(s)
    return out


def check_prefix_gauges(a, b, p, ells, label, b_coprime=True):
    """Theorem A3.6(b)-(c) in prefix form on the given finite stretch a_0..a_L of a representation:
    the removal gauge delta_{N+1} = pi_p(b^N X_N) and, for p not dividing b, the creation gauge
    delta_{N+1} = p^(-1-k_N); only the rational prefixes X_N and b^N X_N are used.  Returns 1 if the
    stretch carried a p-pole before the removal."""
    S = scaled_prefixes(a, b)
    L = len(a)
    kill = [0] + [p_polar(S[N], p) for N in range(L)]
    a3, d3 = gauge_apply(a, kill, b)
    S3 = scaled_prefixes(a3, b)
    had_pole = 0
    for N in range(L):
        if not is_p_integral(S[N], p):
            had_pole = 1
        eq("exact", S3[N], S[N] - d3[N + 1], "%s: A3.5(b) b^N X'_N = b^N X_N - delta_{N+1}" % label)
        ok("exact", 0 <= d3[N + 1] < 1, "%s: A3.6(c) removal gauge in [0, 1)" % label)
        dd = d3[N + 1].denominator if type(d3[N + 1]) is Fr else 1
        while dd % p == 0:
            dd //= p
        eq("exact", dd, 1, "%s: A3.6(c) removal gauge lies in Z[1/p]" % label)
        ok("exact", is_p_integral(S3[N], p), "%s: A3.6(c) b^N X'_N is p-integral (N=%d)" % (label, N))
        ok("exact", is_p_integral(a3[N], p), "%s: A3.6(c) coefficient a'_N is p-integral (N=%d)" % (label, N))
        if b_coprime:
            ok("exact", is_p_integral(fdiv(S3[N], b ** N), p), "%s: A3.6(c) X'_N is p-integral (N=%d)" % (label, N))
        for ell in ells:
            eq("exact", p_polar(S3[N], ell), p_polar(S[N], ell), "%s: A3.6(b) pi_ell(b^N X_N) invariant" % label)
            if b % ell != 0:
                eq("exact", p_polar(fdiv(S3[N], b ** N), ell), p_polar(fdiv(S[N], b ** N), ell),
                   "%s: A3.6(b) pi_ell(X_N) invariant" % label)
    if b_coprime:
        # creation gauge delta_{N+1} = p^(-1-k_N), k_N = max(0, -v_p(X_N)) (k_N = 0 when X_N = 0)
        cre = [0]
        for N in range(L):
            XN = fdiv(S[N], b ** N)
            kN = 0 if XN == 0 else max(0, -vp_frac(XN, p))
            cre.append(Fr(1, p ** (1 + kN)))
        a4, d4 = gauge_apply(a, cre, b)
        S4 = scaled_prefixes(a4, b)
        for N in range(L):
            XN = fdiv(S[N], b ** N)
            kN = 0 if XN == 0 else max(0, -vp_frac(XN, p))
            eq("exact", vp_frac(fdiv(S4[N], b ** N), p), -1 - kN, "%s: A3.6(c) creation gives v_p(X'_N) = -1-k_N" % label)
    return had_pole


def gauge_rational_tests():
    rng = LCG(27002)
    n_inst = 0
    for _ in range(160):
        b = rng.rand(2, 10)
        primes = [p for p in (3, 5, 7, 11, 13) if b % p != 0]
        p, ell = primes[0], primes[1]
        M = rng.rand(4, 18)
        a = [Fr(rng.rand(-20, 20), p ** rng.rand(0, 3) * ell ** rng.rand(0, 2)) for _ in range(M + 1)]
        # Sigma = {p} gauge with p-power denominators
        delta = [0] + [Fr(rng.rand(-9, 9), p ** rng.rand(0, 3)) for _ in range(M)]
        a2, d = gauge_apply(a, delta, b)
        eq("exact", val(a, b), val(a2, b), "A3.5 rational gauge preserves the value")
        A1 = list(a) + [0] * (len(a2) - len(a))
        S1, S2 = scaled_prefixes(A1, b), scaled_prefixes(a2, b)
        t1, t2 = tails(A1, b), tails(a2, b)
        for N in range(len(a2)):
            eq("exact", S2[N], S1[N] - d[N + 1], "A3.5(b) b^N X'_N = b^N X_N - delta_{N+1}")
            eq("exact", t2[N], t1[N] + d[N + 1], "A3.5(b) tails shift by delta_{N+1} (real identity)")
            eq("exact", p_polar(S2[N], ell), p_polar(S1[N], ell), "A3.6(b) pi_ell(b^N X_N) invariant under p-gauge")
            eq("exact", p_polar(fdiv(S2[N], b ** N), ell), p_polar(fdiv(S1[N], b ** N), ell),
               "A3.6(b) pi_ell(X_N) invariant under p-gauge")
            # this x is rational, so its tails are rational and their polar parts are defined (remark of A3.6(b))
            eq("exact", p_polar(t2[N], ell), p_polar(t1[N], ell), "A3.6(b) rational x: pi_ell(tau_N) invariant")
        # artifact removal at p in prefix form, run E positions past the support (the removal gauge of a
        # terminating sequence does not terminate: delta_{N+1} = pi_p(b^{N-M} b^M X_M) for N >= M)
        A0 = list(a) + [0] * rng.rand(3, 8)
        check_prefix_gauges(A0, b, p, [ell], "random b=%d p=%d" % (b, p))
        a3, _ = gauge_apply(A0, [0] + [p_polar(s, p) for s in scaled_prefixes(A0, b)], b)
        eq("exact", val(a, b), val(a3, b), "A3.6(c) truncated removal gauge preserves the value")
        # partial fractions: a {p, ell}-gauge splits into a p-gauge plus an ell-gauge, both bounded
        for N in range(1, len(a)):
            r = Fr(rng.rand(-50, 50), p ** rng.rand(0, 3) * ell ** rng.rand(0, 3))
            kp = vp(r.denominator, p)
            pk = p ** kp
            rest = r.denominator // pk
            u = (r.numerator * pow(rest, -1, pk)) % pk if kp else 0
            r1 = Fr(u, pk)
            r2 = r - r1
            ok("exact", r2.denominator % p != 0, "A3.5 partial fraction: remainder p-free")
            ok("exact", r1.denominator % ell != 0, "A3.5 partial fraction: p-part ell-free")
            le("exact", abs(r2), abs(r) + 1, "A3.5 partial fraction growth control")
        n_inst += 1
    print("  [exact] A3.5/A3.6: %d rational and prime-local gauges (prefix polar invariance, prefix-form pole "
          "removal and creation, splitting)" % n_inst)


def gauge_prefix_irrational_tests():
    """Theorem A3.6(b)-(c) on non-terminating representations of irrational numbers.  Their tails
    tau_N = b^N (x - X_N) are irrational, so only the rational prefixes X_N and b^N X_N can carry polar
    parts; the tail series has no p-adic limit (the depths of its truncations are unbounded)."""
    fams = []
    for b in range(2, 11):  # ln(b/(b-1)) = sum_{n>=1} 1/(n b^n), transcendental (Hermite-Lindemann)
        cop = [p for p in (3, 5, 7, 11, 13) if b % p != 0]
        fams.append(("ln(%d/%d)" % (b, b - 1), b, [Fr(0)] + [Fr(1, n) for n in range(1, 121)], cop[:2], True))
    st = [Fr(0)] * 244  # Stoneham alpha(2, 3) = sum_j 1/(3^j 2^{3^j}) in base 2 (normal, irrational)
    for j in range(1, 6):
        st[3 ** j] = Fr(1, 3 ** j)
    fams.append(("alpha(2,3)", 2, st, [3], True))
    # the certified binary digits of ln 2 after the all-prime digit-oracle gauge of A3.7(b); a'_0..a'_199 are
    # exactly the coefficients of the infinite gauged sequence
    bits = ln2_bits(240)
    d = [0] + bits[:201]
    ag, _ = gauge_apply(d, [0] + [Fr(1, primorial_gauge_L(n)) for n in range(1, 202)], 2)
    fams.append(("ln 2 all-prime gauge", 2, ag[:200], [3, 5], False))
    n_runs = n_poles = 0
    for label, b, a, plist, tail_witness in fams:
        cop = [p for p in (3, 5, 7, 11, 13) if b % p != 0]
        for p in plist:
            ells = [q for q in cop if q != p]
            n_poles += check_prefix_gauges(a, b, p, ells, "%s, p=%d" % (label, p))
            n_runs += 1
        if tail_witness:
            # no p-adic tail: the truncations sum_{1<n<=M} a_n b^{1-n} of the tail series tau_1 at M = p^k
            # have p-depth exactly k, so their polar parts do not converge as M grows
            p = plist[0]
            k = 1
            while p ** k < len(a):
                M = p ** k
                trunc = sum((fdiv(a[n], b ** (n - 1)) for n in range(2, M + 1)), Fr(0))
                eq("exact", vp_frac(trunc, p), -k, "%s: tail truncation to %d has %d-depth %d" % (label, M, p, k))
                k += 1
    # radix primes inside the gauge set: b = 6, p = 2 and 3 (A3.6(c) for b^N X_N and the coefficients)
    a6 = [Fr(0)] + [Fr(1, n) for n in range(1, 121)]
    for p in (2, 3):
        n_poles += check_prefix_gauges(a6, 6, p, [5, 7, 11], "ln(6/5), radix prime p=%d" % p, b_coprime=False)
        n_runs += 1
    eq("exact", n_poles, n_runs, "every tested non-terminating representation carried p-poles before removal")
    # the removal gauge is bounded, so the value is preserved; check against the independent ln 2 enclosure
    S = scaled_prefixes(fams[0][2], 2)
    kill = [0] + [p_polar(s, 3) for s in S]
    a3, _ = gauge_apply(fams[0][2], kill, 2)
    Xp = fdiv(scaled_prefixes(a3, 2)[120], 2 ** 120)
    L2 = ref("ln2")
    le("encl", max(abs(Xp - L2.lo), abs(Xp - L2.hi)), Fr(2, 2 ** 120), "ln 2 after 3-removal: |x - X'_120| <= 2^-119")
    print("  [exact/encl] A3.6: prefix-form removal/creation on %d runs over %d non-terminating representations of "
          "irrational numbers (tails irrational, no p-adic tail limit)" % (n_runs, len(fams) + 1))


_ODD_P64 = [q for q in primes_upto(64) if q > 2]


def primorial_gauge_L(n):
    """L_n = product of the odd primes <= floor(log2 n) + 3 (n >= 1)."""
    lam = n.bit_length() + 2
    out = 1
    for q in _ODD_P64:
        if q <= lam:
            out *= q
    return out


def gauge_digit_oracle(verbose=True):
    bits = ln2_bits(240)
    b, M = 2, 230
    d = [0] + bits[:M]  # d_0 = integer part 0
    x_trunc = val(d, b)
    # (a) occupied density 1: delta_n = 1 for 1 <= n <= M
    a2, _ = gauge_apply(d, [0] + [1] * M, b)
    eq("exact", val(a2, b), x_trunc, "A3.7(a) occupied gauge preserves the truncated value")
    for n in range(1, M + 1):
        ok("exact", a2[n] != 0, "A3.7(a) coefficient %d nonzero" % n)
        le("exact", b - 1, a2[n], "A3.7(a) coefficient %d >= b-1" % n)
    # (b) persistent all-prime denominators: delta_n = 1/L_n, L_n = product of odd primes <= bitlen(n)+2
    P = primes_upto(64)
    Lfun = primorial_gauge_L
    delta = [0] + [Fr(1, Lfun(n)) for n in range(1, M + 1)]
    a3, dd = gauge_apply(d, delta, b)
    eq("exact", val(a3, b), x_trunc, "A3.7(b) all-prime gauge preserves the truncated value")
    # EA-40 formula: a'_0 = d_0 - 1/L_1 (boundary delta_0 = 0) and a'_n = d_n + 2/L_n - 1/L_{n+1} for n >= 1
    eq("exact", a3[0], d[0] - Fr(1, Lfun(1)), "EA-40: a'_0 = d_0 - 1/L_1")
    for n in range(1, M):
        eq("exact", a3[n], d[n] + Fr(2, Lfun(n)) - Fr(1, Lfun(n + 1)), "EA-40: a'_%d = d_n + 2/L_n - 1/L_{n+1}" % n)
    for N in range(0, M):
        XN = val(a3[:N + 1], b)
        den = XN.denominator
        for q in P:
            if 2 < q <= (N + 1).bit_length() + 2:
                eq("exact", den % q, 0, "A3.7(b) prime %d divides prefix denominator %d" % (q, N))
        le("exact", Lfun(N + 1).bit_length(), 2 * ((N + 1).bit_length() + 2), "A3.7(b) L_N = b^o(N) size")
    if verbose:
        print("  [exact] A3.7: occupied-density-1 and persistent all-prime gauges of the first %d bits of ln 2" % M)


def a3_equivalence_examples():
    # (ii) regrouping without termwise equality: 1/(b^2 - 1) = sum b^-2n regrouped vs sum (b^-2n)
    b = 3
    t1 = [Fr(1, b ** (2 * n)) for n in range(1, 41)]
    t2 = [t1[2 * k] + t1[2 * k + 1] for k in range(20)]
    acc1 = [sum(t1[:k], Fr(0)) for k in range(1, 41)]
    acc2 = [sum(t2[:k], Fr(0)) for k in range(1, 21)]
    for k in range(20):
        eq("exact", acc2[k], acc1[2 * k + 1], "A3.2 regrouped prefixes are a subsequence")
    ok("exact", t2[0] != t1[0], "A3.2 regrouping is not termwise")
    # (iii) evaluation-point equality: F' = F + (1 - bz) Delta is a different power series, equal at 1/b
    a = [0, 1, 0, 1, 1]
    a2, _ = gauge_apply(a, [0, 1, 0, 1], 2)
    ok("exact", a2 != a + [0] * (len(a2) - len(a)), "A3.2 gauge changes the formal series")
    eq("exact", val(a, 2), val(a2, 2), "A3.2 ...but not the value at z = 1/b")
    # (ii) a non-obvious regrouping: sum 2^-M regroups sum 1/(n(n+1)) over blocks [2^(M-1), 2^M - 1]
    for M in range(1, 14):
        blk = sum((Fr(1, n * (n + 1)) for n in range(2 ** (M - 1), 2 ** M)), Fr(0))
        eq("exact", blk, Fr(1, 2 ** M), "A3.2 telescoping blocks regroup the binary series (M=%d)" % M)
    # (v) equal values, genuinely different approximation sequences: sqrt 2 binomial prefixes vs Pell convergents
    Bp = []
    acc = Fr(0)
    for n in range(0, 200):
        acc += Fr(comb(2 * n, n), 8 ** n)
        Bp.append(acc)
        d = acc.denominator
        eq("exact", d & (d - 1), 0, "A3.2 binomial prefix denominators are powers of 2")
    pell = [(1, 1)]
    p0, q0, p1, q1 = 1, 0, 1, 1
    for _ in range(400):
        p0, q0, p1, q1 = p1, q1, 2 * p1 + p0, 2 * q1 + q0
        pell.append((p1, q1))
    pow2 = [i for i, (pp, qq) in enumerate(pell) if qq & (qq - 1) == 0]
    ok("exact", pow2 == [0, 1], "A3.2 Pell denominators are powers of 2 only for 1/1 and 3/2")
    conv = set(Fr(pp, qq) for pp, qq in pell)
    ok("exact", set(Bp) & conv == {Fr(1)}, "A3.2 sqrt 2: binomial prefixes and convergents share only the value 1")
    # finite record: ln 2 Taylor and artanh prefixes coincide once, T_3 = A_0 = 2/3
    T = [sum((Fr(1, n * 2 ** n) for n in range(1, N + 1)), Fr(0)) for N in range(1, 301)]
    A = [sum((Fr(2, (2 * k + 1) * 3 ** (2 * k + 1)) for k in range(K + 1)), Fr(0)) for K in range(0, 40)]
    eq("exact", T[2], A[0], "A3.2 ln 2 coincidence T_3 = A_0 = 2/3")
    for N in range(4, 301):
        eq("exact", T[N - 1].denominator % 2, 0, "A3.2 Taylor prefix T_%d has even denominator" % N)
    for x in A:
        eq("exact", x.denominator % 2, 1, "A3.2 artanh prefixes have odd denominators")
    print("  [exact] A3.2: regrouping, evaluation-point and value-only separations certified")


# ---------------------------------------------------------------------------
# Section 4: A4 structural impossibility
# ---------------------------------------------------------------------------
def gbinom(r, n):
    c = Fr(1)
    for i in range(n):
        c *= r - i
    return c * Fr(1, factorial(n))


def a4_dfinite():
    # P-recursions of integer D-finite sequences used in the atlas
    for n in range(0, 300):
        eq("exact", (n + 1) * comb(2 * n + 2, n + 1), 2 * (2 * n + 1) * comb(2 * n, n), "C(2n,n) P-recursion")
        cat = comb(2 * n, n) // (n + 1)
        cat1 = comb(2 * n + 2, n + 1) // (n + 2)
        eq("exact", (n + 2) * cat1, 2 * (2 * n + 1) * cat, "Catalan P-recursion")
    # Eisenstein constants: 4^n C(1/2, n) and 9^n C(1/3, n) are integers (algebraic => globally bounded)
    for n in range(0, 300):
        eq("exact", (4 ** n * gbinom(Fr(1, 2), n)).denominator, 1, "Eisenstein: 4^n C(1/2,%d) integral" % n)
        eq("exact", (9 ** n * gbinom(Fr(1, 3), n)).denominator, 1, "Eisenstein: 9^n C(1/3,%d) integral" % n)
    # Section 5.1 dichotomy: sqrt 2 = sum (C(2n,n)/4^n) 2^-n has globally bounded rational coefficients (A = 4)
    # that tend to 0, (C(2n,n)/4^n)^2 <= 1/(2n+1); it is the rescaled integers C(2n,n) = 4^n a_n that grow
    for n in range(0, 300):
        le("exact", fdiv(comb(2 * n, n) ** 2, 16 ** n), Fr(1, 2 * n + 1), "C(2n,n)/4^n <= 1/sqrt(2n+1) at n=%d" % n)
        if n >= 1:
            le("exact", 4 ** n, 2 * n * comb(2 * n, n), "C(2n,n) >= 4^n/(2n) at n=%d" % n)
    # minimality witnesses: 2^n C(1/2,n) and 3^n C(1/3,n) are not integral (so A=4, A=9 are needed up to n)
    ok("exact", (2 ** 2 * gbinom(Fr(1, 2), 2)).denominator != 1, "2^n does not suffice for C(1/2, n)")
    ok("exact", (3 ** 3 * gbinom(Fr(1, 3), 3)).denominator != 1, "3^n does not suffice for C(1/3, n)")
    # D-finite integer series with radius 1 is rational: sum n^2 b^-n = b(b+1)/(b-1)^3
    for b in range(2, 11):
        K = 200
        s = sum((Fr(n * n, b ** n) for n in range(1, K + 1)), Fr(0))
        t_next = Fr((K + 1) ** 2, b ** (K + 1))
        ratio = Fr((K + 2) ** 2, b * (K + 1) ** 2)
        target = Fr(b * (b + 1), (b - 1) ** 3)
        le("encl", s, target, "sum n^2 b^-n lower enclosure, b=%d" % b)
        le("encl", target, s + pos_series_tail(t_next, ratio), "sum n^2 b^-n upper enclosure, b=%d" % b)
    # -log(1 - z) is a G-function but not globally bounded: for A, B <= 40 a prime p with B A^p / p not integral
    P = primes_upto(400)
    for A in range(1, 41):
        for B in range(1, 41):
            w = next(p for p in P if (A * B) % p != 0)
            ok("exact", (B * A ** w) % w != 0, "log(1-z) not globally bounded: witness for A=%d B=%d" % (A, B))
    # Mahler contrast: natural-boundary witness for Thue-Morse (Phi_{2^k} divides the truncated product)
    J = 9
    prod = [1]
    for j in range(J):
        prod = mul_binom(prod, 2 ** j, -1)
    for k in range(1, J):
        phi = [0] * (2 ** (k - 1) + 1)
        phi[0], phi[-1] = 1, 1
        # exact division by the monic Phi_{2^k}
        rem = list(prod)
        dlen = len(phi)
        for i in range(len(rem) - dlen, -1, -1):
            c = rem[i + dlen - 1]
            if c:
                for j2 in range(dlen):
                    rem[i + j2] -= c * phi[j2]
        ok("exact", not any(rem), "Phi_{2^%d} divides the Thue-Morse truncation (zeros at 2^%d-th roots)" % (k, k))
    print("  [exact] A4.1/A4.2: P-recursions, Eisenstein constants 4 and 9, Polya-Carlson rational example, "
          "non-global-boundedness of log, Thue-Morse zero sets, globally bounded sqrt 2 coefficients tending to 0")


def a4_insertion_ratio():
    # published irrationality-measure bounds versus insertion ratios (Corollary A4.5)
    table = [("ln 2", Fr(357455391, 10 ** 8), 4), ("pi", Fr(710320534, 10 ** 8), 8),
             ("zeta(3)", Fr(5513891, 10 ** 6), 6), ("pi^2", Fr(5095412, 10 ** 6), 6), ("e", Fr(2), 3)]
    for name, mu, lam in table:
        lt("exact", mu, lam, "A4.5: mu(%s) < excluded ratio %d" % (name, lam))
    lt("exact", Fr(3), Fr(357455391, 10 ** 8), "A4.5: ratio 3 is NOT excluded for ln 2 by Marcovecchio")
    # Proposition A4.4(i): zero error kills the conclusion (x = 1/3, m_n = 4^n)
    for n in range(1, 8):
        eq("exact", Fr(1, 3) - Fr(1, 3), Fr(0), "A4.4(i) exact approximant has zero error")
        le("exact", 3, 2 ** (4 ** n), "A4.4(i) denominator hypothesis holds")
    # Proposition A4.4(ii): denominator hypothesis is necessary (x = sqrt 2, m_n = 4^n, error 2^-m_{n+1})
    for n in range(1, 6):
        mn, mn1 = 4 ** n, 4 ** (n + 1)
        P = isqrt(2 * 4 ** mn1)
        X = Fr(P, 2 ** mn1)
        Q = X.denominator
        # 0 < sqrt2 - X < 2^-m_{n+1}
        lt("exact", P * P, 2 * 4 ** mn1, "A4.4(ii) X below sqrt 2")
        lt("exact", 2 * 4 ** mn1, (P + 1) ** 2, "A4.4(ii) error below 2^-m_{n+1}")
        le("exact", 3 * mn, Q.bit_length() - 1, "A4.4(ii) reduced denominator exceeds 2^(3 m_n): H1 fails")
    # Stoneham alpha(2,3) satisfies H1 and H2 with ratio 3, hence mu(alpha(2,3)) >= 3 (Corollary A4.5)
    once(ck_stoneham_23)  # already certified in section 2 (record EA-33)
    # Ridout version: S-unit denominators; the Stoneham prefix denominators are {2,3}-units
    for n in range(1, 8):
        Q = stoneham_prefix(3, 2, n).denominator
        while Q % 2 == 0:
            Q //= 2
        while Q % 3 == 0:
            Q //= 3
        eq("exact", Q, 1, "A4.6: Stoneham prefix denominators are {2,3}-units")
    print("  [exact] A4.3-A4.6: mu-table comparisons, both necessity counterexamples, Stoneham hypotheses, S-units")


def a4_interference():
    def kappa(b, p):
        return vp(b ** ord_mod(b, p) - 1, p)
    nl = 0
    for b in (2, 3, 5, 10):
        for p in (3, 5, 7, 11, 13):
            if b % p == 0:
                continue
            o, kp = ord_mod(b, p), kappa(b, p)
            for e in range(1, 7):
                if p ** e > 400000:
                    break
                eq("exact", ord_mod(b, p ** e), o * p ** max(0, e - kp), "order lifting b=%d p^%d" % (b, e))
                nl += 1
    rows = []
    for b, p, q, iota in ((2, 3, 5, 2), (2, 5, 7, 1), (2, 3, 7, 3), (2, 3, 11, 2), (10, 3, 7, 3), (3, 5, 7, 2)):
        kp, kq = kappa(b, p), kappa(b, q)
        vals = set()
        for e in (kp + 1, kp + 2):
            for f in (kq + 1, kq + 2):
                vals.add(gcd(ord_mod(b, p ** e), ord_mod(b, q ** f)))
        eq("exact", len(vals), 1, "A4.9: interference index stabilises for (b,p,q)=(%d,%d,%d)" % (b, p, q))
        eq("exact", min(vals), iota, "A4.9: iota(%d;%d,%d) = %d" % (b, p, q, iota))
        rows.append("(%d;%d,%d)->%d" % (b, p, q, iota))
    # A4.9(d): p = 2 for odd b.  ord_{2^e}(b) is a power of 2 tending to infinity and v_2(ord_{q^f} b) =
    # v_2(ord_q b), so gcd(ord_{2^e} b, ord_{q^f} b) stabilises at 2^{v_2(ord_q b)}
    n2 = 0
    for b in (3, 5, 7, 9, 11):
        for q in (3, 5, 7, 11, 13):
            if b % q == 0:
                continue
            target = 2 ** vp(ord_mod(b, q), 2)
            for e in (12, 14, 16):
                o2 = ord_mod(b, 2 ** e)
                eq("exact", o2 & (o2 - 1), 0, "A4.9(d): ord_{2^%d}(%d) is a power of 2" % (e, b))
                for f in (1, 2):
                    eq("exact", gcd(o2, ord_mod(b, q ** f)), target, "A4.9(d): iota(%d; 2^%d, %d^%d)" % (b, e, q, f))
                    n2 += 1
    print("  [exact] A4.9: %d order-lifting identities; stabilised interference indices %s; %d checks of "
          "iota_inf(b; 2, q) = 2^v_2(ord_q b) for odd b" % (nl, ", ".join(rows), n2))


# ---------------------------------------------------------------------------
# Section 5: A5 engineered separations
# ---------------------------------------------------------------------------
def rational_orbit_period(c, d, b):
    """eventual periodic orbit of c/d (0 <= c < d) under x -> b x mod 1: list of Fractions."""
    x = Fr(c, d)
    seen = {}
    seq = []
    while x not in seen:
        seen[x] = len(seq)
        seq.append(x)
        y = x * b
        x = y - (y.numerator // y.denominator)
    return seq[seen[x]:]


def finite_set_disc(points):
    pts = sorted(points)
    N = len(pts)
    zs = [Fr(i, N) - y for i, y in enumerate(pts, start=1)]
    return Fr(1, N) + max(zs) - min(zs)


def a5_rational_kernel():
    n = 0
    for b in range(2, 11):
        for d in range(1, 37):
            for c in range(0, d):
                if gcd(c, d) != 1:
                    continue
                orb = rational_orbit_period(c, d, b)
                D = finite_set_disc(orb)
                dp = d
                while gcd(dp, b) > 1:
                    dp //= gcd(dp, b)
                crit = (b - 1) % dp == 0
                ok("exact", (D == 1) == crit, "A5.1 rational kernel lemma for %d/%d in base %d" % (c, d, b))
                if not crit:
                    lt("exact", D, Fr(1), "A5.1 D_inf < 1 off the kernel")
                n += 1
    print("  [exact] A5.1: %d reduced rationals c/d (d <= 36, b <= 10): D_inf = 1 iff d | (b-1) b^k" % n)


def a5_Rs_discrepancy():
    rows = []
    for b in range(2, 11):
        for s in range(2, 15):
            M = b ** s - 1
            orb = rational_orbit_period(1, M, b)
            eq("exact", len(orb), s, "R_s orbit has s points (b=%d, s=%d)" % (b, s))
            D = finite_set_disc(orb)
            closed = max(Fr(j + 1, s) - Fr(b ** j - 1, M) for j in range(s))
            eq("exact", D, closed, "A5.2 closed form of D_inf(b^s/(b^s-1)) for b=%d s=%d" % (b, s))
            lt("exact", D, Fr(1), "A5.2 D_inf < 1, so R_s is not in K_b (b=%d, s=%d)" % (b, s))
            # the KN value for N = 3s points (three periods) is the same
            pts3 = [Fr(b ** (n % s), M) for n in range(3 * s)]
            eq("exact", finite_set_disc(pts3), D, "A5.2 D_{3s} = D_inf exactly")
            # asymptotic bracket: floor(log_b s) - 3/2 <= s (1 - D) <= floor(log_b s) + 2
            lg = 0
            while b ** (lg + 1) <= s:
                lg += 1
            if lg + 1 <= s - 1:
                le("exact", s * (1 - D), Fr(lg + 2), "A5.2 upper bracket s(1-D) <= log_b s + 2")
            le("exact", Fr(2 * lg - 3, 2), s * (1 - D), "A5.2 lower bracket s(1-D) >= floor(log_b s) - 3/2")
            # the two steps of the lower bound: s h(k) >= k + s b^{-1-k} - 1/2 and k + s b^{-1-k} >= lg - 1
            for k in range(s):
                shk = k + fdiv(s * (b ** (s - 1 - k) - 1), M)
                le("exact", Fr(k) + fdiv(s, b ** (k + 1)) - Fr(1, 2), shk, "A5.2 s h(k) lower step (b=%d,s=%d,k=%d)" % (b, s, k))
                le("exact", Fr(lg - 1), Fr(k) + fdiv(s, b ** (k + 1)), "A5.2 k + s b^{-1-k} >= lg - 1")
            if b == 2 and s <= 5:
                rows.append((s, D))
    # the case s = 1 is in the kernel
    for b in range(2, 11):
        eq("exact", finite_set_disc(rational_orbit_period(1, b - 1, b)), Fr(1), "s = 1: b/(b-1) in K_b")
    print("  [exact] A5.2: D_inf(2^s/(2^s-1); 2) for s=2..5 = %s" % ", ".join(str(D) for _, D in rows))


def subset_set(r, T, J):
    """A_T = integers < 2^J whose binary digits lie in positions j with j mod r in T."""
    allowed = [j for j in range(J) if j % r in T]
    out = [0]
    for j in allowed:
        out = out + [x + (1 << j) for x in out]
    return sorted(out)


def op12_identities(verbose=True):
    J = 12
    for r in (2, 3, 4, 5):
        # product of the r factors truncated at 2^J: polynomial identity sum_{m < 2^J} z^m
        prod = [1]
        for i in range(r):
            for j in range(i, J, r):
                prod = mul_binom(prod, 1 << j, 1)
        eq("exact", len(prod), 1 << J, "OP-12(r=%d) truncated product degree" % r)
        for m in range(1 << J):
            eq("exact", prod[m], 1, "OP-12(r=%d) product coefficient %d" % (r, m))
        # every proper subproduct has 0/1 coefficients supported exactly on A_T
        import itertools
        for k in range(1, r):
            for T in itertools.combinations(range(r), k):
                f = [1]
                for i in T:
                    for j in range(i, J, r):
                        f = mul_binom(f, 1 << j, 1)
                supp = [m for m, c in enumerate(f) if c]
                ok("exact", all(c in (0, 1) for c in f), "OP-12 subproduct coefficients in {0,1}")
                ok("exact", supp == subset_set(r, set(T), J), "OP-12 subproduct support is A_T")
                # exact counts 2^{kL} at Y = 2^{rL}, and 2^{-k-1} Y^{k/r} < c(Y) < 2^{k+1} Y^{k/r}
                A = supp
                for L in range(1, J // r + 1):
                    eq("exact", sum(1 for x in A if x < 1 << (r * L)), 2 ** (k * L), "OP-12 count 2^{kL}")
                ptr = 0
                for Y in range(2, 1 << J):
                    while ptr < len(A) and A[ptr] < Y:
                        ptr += 1
                    cY = ptr
                    lt("exact", cY ** r, 2 ** ((k + 1) * r) * Y ** k, "OP-12 count upper bound at Y=%d" % Y)
                    lt("exact", Y ** k, 2 ** ((k + 1) * r) * cY ** r, "OP-12 count lower bound at Y=%d" % Y)
    if verbose:
        print("  [exact] A5.4: r-factor product identity (r=2..5, 2^12 coefficients), {0,1} subproducts on A_T, "
              "support counts Theta(Y^(k/r))")


def sparse_orbit_lemma(P_list, b, s, label, Nmax=2000, samples=None, tmax=22, T=64):
    """Lemma A5.3 on the digit set P (digits 1 at positions in P): for all sampled N and t,
       1 - Q_N(t) - b^-t <= D_N <= max(1 - min(Q_N(t), b^-t/2), 2/3)   when Q_N(t+1) <= 2/3."""
    Pset = set(P_list)
    top = Nmax + T + 2
    digits = [0] * (top + 1)
    for p in P_list:
        if 1 <= p <= top:
            digits[p] = 1
    Ps = sorted(Pset)
    ok("exact", Ps[-1] > Nmax, "%s digit set extends beyond the orbit window" % label)
    g = []
    j = 0
    for n in range(Nmax):
        while Ps[j] <= n:
            j += 1
        g.append(Ps[j] - n)
    Ys, BT = truncated_orbit(digits, b, Nmax, T)
    if samples is None:
        samples = [16, 32, 50, 64, 100, 128, 200, 256, 400, 512, 700, 1000, 1024, 1500, 2000]
    nchk = 0
    for N in samples:
        if N > Nmax:
            continue
        Dlo, Dhi = disc_enclosure(Ys[:N], BT)
        cnt = [0] * (tmax + 3)
        for n in range(N):
            if g[n] <= tmax + 2:
                cnt[g[n]] += 1
        cum = [0] * (tmax + 3)
        acc = 0
        for t in range(tmax + 3):
            acc += cnt[t]
            cum[t] = acc
        for t in range(1, tmax + 1):
            Q = Fr(cum[t], N)
            le("encl", 1 - Dlo, Q + Fr(1, b ** t), "%s Lemma A5.3(i) N=%d t=%d" % (label, N, t))
            if Fr(cum[t + 1], N) <= Fr(2, 3):
                bound = max(1 - min(Q, Fr(1, 2 * b ** t)), Fr(2, 3))
                le("encl", Dhi, bound, "%s Lemma A5.3(ii) N=%d t=%d" % (label, N, t))
            nchk += 1
    return nchk, g, Ys, BT


def count_lemma_checks(A_set, s, g, label, Nmax=2000):
    """exact verification of the two counting steps in the proof of the counting claim (A5.4/A5.5)."""
    A_sorted = sorted(A_set)
    nchk = 0
    for N in (100, 256, 500, 1000, 2000):
        if N > Nmax:
            continue
        for t in range(s, 21):
            NQ = sum(1 for n in range(N) if g[n] <= t)
            # lower: elements m = 0 mod 2^i (s 2^i >= t) with s m <= N give t disjoint windows each
            i = 0
            while (1 << i) * s < t:
                i += 1
            cntm = sum(1 for m in A_sorted if m > 0 and m % (1 << i) == 0 and s * m <= N)
            le("exact", t * cntm, NQ, "%s lower window count N=%d t=%d" % (label, N, t))
            # upper: blocks of length 2^i' >= t/s
            ip = 0
            while (1 << ip) * s < t:
                ip += 1
            blocks = set(m >> ip for m in A_sorted if 1 <= m and s * m <= N + t)
            le("exact", NQ, (s * (1 << ip) + t) * len(blocks), "%s upper block count N=%d t=%d" % (label, N, t))
            nchk += 2
    return nchk


def a5_op12_orbits():
    total = 0
    for (b, s, r, T) in ((2, 2, 2, (0,)), (2, 2, 2, (1,)), (2, 2, 3, (0,)), (2, 2, 3, (0, 1)),
                         (3, 2, 2, (1,)), (2, 3, 4, (0, 2)), (10, 2, 3, (2,)), (5, 2, 4, (1, 2, 3))):
        A = subset_set(r, set(T), 13)
        P = [s * m for m in A if m > 0]
        label = "OP-12(b=%d,s=%d,r=%d,T=%s)" % (b, s, r, T)
        n1, g, _, _ = sparse_orbit_lemma(P, b, s, label)
        n2 = count_lemma_checks(A, s, g, label)
        # GF-01 hypotheses: coefficient mass A(X) <= X and support S(X) = o(X) (counts)
        for X in (64, 256, 1024, 4096):
            SX = sum(1 for p in P if p <= X)
            le("exact", SX, X, "%s GF-01 linear mass at X=%d" % (label, X))
            lt("exact", SX ** r, 2 ** ((len(T) + 1) * r) * X ** len(T), "%s sublinear support at X=%d" % (label, X))
        total += n1 + n2
    print("  [encl/exact] A5.3/A5.4: sparse-digit gap lemma and counting steps on 8 OP-12 subproducts "
          "(%d inequalities)" % total)


def sturmian_classes(kind, R):
    """positions p < R with floor((p+1) a) - floor(p a) = 1, for a = (sqrt5-1)/2 or sqrt2-1."""
    def fl(p):
        if kind == "golden":
            return (isqrt(5 * p * p) - p) // 2
        return isqrt(2 * p * p) - p
    P1 = [p for p in range(R) if fl(p + 1) - fl(p) == 1]
    return P1, fl


def sturmian_identities(verbose=True):
    for kind in ("golden", "silver"):
        R = 400
        P1, fl = sturmian_classes(kind, R)
        P2 = [p for p in range(R) if p not in set(P1)]
        for Rr in range(1, R):
            eq("exact", sum(1 for p in P1 if p < Rr), fl(Rr), "Sturmian count floor(R alpha) at R=%d" % Rr)
        pref = [0]
        S1set = set(P1)
        for p in range(R):
            pref.append(pref[-1] + (1 if p in S1set else 0))
        for a0 in range(0, 200):
            for L in range(1, 120):
                if a0 + L > R:
                    break
                c = pref[a0 + L] - pref[a0]
                le("exact", fl(L), c, "Sturmian balance lower")
                le("exact", c, fl(L) + 1, "Sturmian balance upper")
        gap2 = max(P2[i + 1] - P2[i] for i in range(len(P2) - 1))
        gap1 = max(P1[i + 1] - P1[i] for i in range(len(P1) - 1))
        le("exact", gap2, 4, "complement class has bounded gaps (%s)" % kind)
        le("exact", gap1, 4, "class has bounded gaps (%s)" % kind)
        # F_{A1} F_{A2} = 1/(1 - z) truncated at 2^12
        J = 12
        S1 = set(P1[:J]) & set(range(J))
        A1 = [0]
        A2 = [0]
        for j in range(J):
            if j in S1:
                A1 = A1 + [x + (1 << j) for x in A1]
            else:
                A2 = A2 + [x + (1 << j) for x in A2]
        f1 = [0] * (1 << J)
        for x in A1:
            f1[x] = 1
        prod = mul_sparse(f1, A2, 1 << J)
        for m in range(1 << J):
            eq("exact", prod[m], 1, "Sturmian pair product coefficient %d" % m)
    if verbose:
        print("  [exact] A5.5: Sturmian counts floor(R alpha), balance, bounded gaps, F_A1 F_A2 = 1/(1-z) (golden, silver)")


def a5_sturmian_orbits():
    total = 0
    for kind in ("golden", "silver"):
        R = 14
        P1, _ = sturmian_classes(kind, R)
        S1 = set(P1)
        for cls, label in ((S1, "class1"), (set(range(R)) - S1, "class2")):
            A = [0]
            for j in range(R):
                if j in cls:
                    A = A + [x + (1 << j) for x in A]
            A = sorted(A)
            for (b, s) in ((2, 2), (3, 2)):
                P = [s * m for m in A if m > 0]
                lab = "Sturmian(%s,%s,b=%d)" % (kind, label, b)
                n1, g, _, _ = sparse_orbit_lemma(P, b, s, lab)
                n2 = count_lemma_checks(A, s, g, lab)
                total += n1 + n2
    print("  [encl/exact] A5.5: gap lemma and counting steps on 8 Sturmian-split orbits (%d inequalities)" % total)


def tm_digits(N):
    return [0] + [2 if popcount(m) % 2 == 0 else 0 for m in range(1, N + 1)]


def sign_change_identities(verbose=True):
    # product of the signed split factors is the Thue-Morse series for every r-split
    J = 12
    for r in (2, 3):
        prod = [1]
        for i in range(r):
            for j in range(i, J, r):
                prod = mul_binom(prod, 1 << j, -1)
        for m in range(1 << J):
            eq("exact", prod[m], (-1) ** popcount(m), "signed split product coefficient %d (r=%d)" % (m, r))
    # w = Y_b + b/(b-1) has digits 2 * [m evil]: check exactly on truncations
    for b in (3, 4, 5, 7, 10):
        Jt = 11
        Yt = sum((Fr((-1) ** popcount(m), b ** m) for m in range(1 << Jt)), Fr(0))
        prodv = Fr(1)
        for j in range(Jt):
            prodv *= 1 - Fr(1, b ** (2 ** j))
        eq("exact", prodv, Yt, "Y_b truncated product equals truncated signed Thue-Morse series (b=%d)" % b)
        w = Yt + sum((Fr(1, b ** m) for m in range(1 << Jt)), Fr(0))
        dg = tm_digits((1 << Jt) - 1)
        eq("exact", w, 2 + sum((Fr(dg[m], b ** m) for m in range(1, 1 << Jt)), Fr(0)), "w digits (b=%d)" % b)
    # two-cluster constants
    for b in (3, 4, 5, 6, 7, 8, 10, 16):
        al1, be1, al2, be2, gam = cluster_constants(b)
        lt("exact", Fr(0), gam, "A5.7 cluster gap gamma > 0 (b=%d)" % b)
        lt("exact", be2 - al1, Fr(1), "A5.7 beta2 - alpha1 < 1 (b=%d)" % b)
        lt("exact", be2, Fr(1), "A5.7 beta2 < 1 (b=%d)" % b)
    if verbose:
        print("  [exact] A5.7: signed split products = Thue-Morse (r=2,3), Y_b digit identity, cluster constants")


def cluster_constants(b):
    al1 = Fr(2, b ** 3)
    be1 = Fr(2, b ** 2) + Fr(2, b ** 3) + Fr(2, b ** 4 * (b - 1))
    al2 = Fr(2, b)
    be2 = Fr(2, b) + Fr(2, b ** 2) + Fr(2, b ** 3 * (b - 1))
    return al1, be1, al2, be2, al2 - be1


def a5_sign_change_orbits():
    rows = []
    for b in (3, 4, 5, 7, 10):
        Nmax, T = 3000, 64
        dg = tm_digits(Nmax + T + 2)
        Ys, BT = truncated_orbit(dg, b, Nmax, T)
        al1, be1, al2, be2, gam = cluster_constants(b)
        delta = Fr(1, BT)
        c1 = c2 = 0
        cnt1 = [0] * (Nmax + 1)
        cnt2 = [0] * (Nmax + 1)
        for n in range(Nmax):
            y_lo = Fr(Ys[n], BT)
            y_hi = y_lo + delta
            if dg[n + 1] == 2:
                le("encl", al2, y_lo, "cluster 2 lower (b=%d, n=%d)" % (b, n))
                le("encl", y_hi, be2, "cluster 2 upper (b=%d, n=%d)" % (b, n))
                c2 += 1
            else:
                le("encl", al1, y_lo, "cluster 1 lower (b=%d, n=%d)" % (b, n))
                le("encl", y_hi, be1, "cluster 1 upper (b=%d, n=%d)" % (b, n))
                c1 += 1
            cnt1[n + 1], cnt2[n + 1] = c1, c2
        for N in range(1, Nmax + 1):
            le("exact", Fr(N, 2) - 1, Fr(min(cnt1[N], cnt2[N])), "Thue-Morse balance at N=%d" % N)
        bound_inf = max(1 - min(Fr(1, 2), gam), be2 - al1)
        for N in (6, 10, 25, 64, 100, 250, 500, 1000, 2000, 3000):
            eta = Fr(min(cnt1[N], cnt2[N]), N)
            Dlo, Dhi = disc_enclosure(Ys[:N], BT)
            le("encl", Dhi, max(1 - min(eta, gam), be2 - al1), "A5.6 two-cluster bound (b=%d, N=%d)" % (b, N))
        rows.append((b, bound_inf))
    print("  [encl] A5.7: two-cluster lemma on Y_b orbits, N <= 3000; D+ bounds %s"
          % ", ".join("b=%d: %s" % (b, dec(x, 4)) for b, x in rows))


def a5_weighted_degree():
    import itertools
    rows = []
    for r, J in ((2, 5), (3, 3), (4, 3)):
        size = 1 << (r * J)
        sets = [subset_set(r, {i}, r * J) for i in range(r)]
        for e in itertools.product(range(r + 1), repeat=r):
            if sum(e) != r:
                continue
            f = [0] * size
            f[0] = 1
            for i in range(r):
                for _ in range(e[i]):
                    f = mul_sparse(f, sets[i], size)
            supp = sum(1 for c in f if c)
            mass = sum(f)
            De = set()
            for cs in itertools.product(*[range(ei + 1) for ei in e]):
                De.add(sum(c << i for i, c in enumerate(cs)))
            if all(ei == 1 for ei in e):
                eq("exact", supp, size, "A5.8 full monomial has full support (r=%d)" % r)
                ok("exact", all(c == 1 for c in f), "A5.8 full monomial is the geometric series")
            else:
                le("exact", supp, len(De) ** J, "A5.8 support <= |D_e|^J (r=%d, e=%s)" % (r, e))
                le("exact", 4 * len(De), 3 * (1 << r), "A5.8 |D_e| <= (3/4) 2^r (r=%d, e=%s)" % (r, e))
                lt("exact", supp, size, "A5.8 support density < 1 (r=%d, e=%s)" % (r, e))
            le("exact", mass, size, "A5.8 weighted degree 1: mass <= 2^{rJ} (r=%d, e=%s)" % (r, e))
            rows.append((r, e))
    # Moser-de Bruijn square: c(m) = 2^{#digit-1s in base 4} on base-4 digits {0,1,2}; mass 4^L, support 3^L
    L = 6
    A0 = subset_set(2, {0}, 2 * L)
    f = [0] * (4 ** L)
    for x in A0:
        f[x] = 1
    sq = mul_sparse(f, A0, 4 ** L)
    eq("exact", sum(sq), 4 ** L, "F_0^2 mass 4^L (linear)")
    eq("exact", sum(1 for c in sq if c), 3 ** L, "F_0^2 support 3^L (density zero)")
    for m in range(4 ** L):
        dgts = []
        mm = m
        for _ in range(L):
            dgts.append(mm % 4)
            mm //= 4
        expect = 0 if 3 in dgts else 2 ** dgts.count(1)
        eq("exact", sq[m], expect, "F_0^2 coefficient formula at %d" % m)
    cube = mul_sparse(sq, A0, 4 ** L)
    eq("exact", sum(cube), 8 ** L, "A5.8 F_0^3 mass is 8^L = (4^L)^(3/2): superlinear")
    print("  [exact] A5.8: all %d weighted-degree-1 monomials for r=2,3,4; Moser-de Bruijn square and cube laws"
          % len(rows))


def a5_Rs_F0():
    """Theorem A5.8(e): for r = 2 and s >= 2, R_s F_0 = F_0^2 F_1 lies in K_b exactly when (b, s) = (3, 2)."""
    # (i) Phi = (b^s - 1)/(b - 1) is a power of 2 (s >= 2) exactly when s = 2 and b + 1 is a power of 2
    for b in range(2, 65):
        for s in range(2, 13):
            Phi = (b ** s - 1) // (b - 1)
            ok("exact", (Phi & (Phi - 1) == 0) == (s == 2 and (b + 1) & b == 0),
               "A5.8(e) lemma: (b^s-1)/(b-1) power of 2 iff s=2, b+1 power of 2 (b=%d, s=%d)" % (b, s))
    # (ii) (b, s) = (3, 2): 8 divides (3^2+1)(3^8+1)(3^32+1), so F_0/8 and R_2 F_0 = F_0 + F_0/8 are base-3 series
    # with integer coefficients on a support of counting exponent 1/2 (GF-01 applies)
    N3 = (3 ** 2 + 1) * (3 ** 8 + 1) * (3 ** 32 + 1)
    eq("exact", N3 % 8, 0, "A5.8(e): 8 | (3^2+1)(3^8+1)(3^32+1)")
    # (iii) the cluster points z_{L,j} = {2^L b^j/M} of the gaps: at least two distinct ones in every gap, or
    # (s = 2, b = 2^k - 1, k >= 3) one per gap, distinct in consecutive gaps; for (3, 2) the single point 0
    for b in range(2, 33):
        for s in (2, 3, 4):
            M = b ** s - 1
            for L in range(4, 14):
                Z = set(Fr((2 ** L * b ** j) % M, M) for j in range(s))
                Z1 = set(Fr((2 ** (L + 1) * b ** j) % M, M) for j in range(s))
                if (b, s) == (3, 2):
                    ok("exact", Z == {Fr(0)}, "A5.8(e): (3,2) gaps cluster at 0 (L=%d)" % L)
                else:
                    ok("exact", len(Z) >= 2 or (len(Z) == 1 and Z != Z1),
                       "A5.8(e): two cluster points in gap L or across gaps L, L+1 (b=%d, s=%d, L=%d)" % (b, s, L))
    # (iv) exact truncated orbits of x = R_s F_0: every gap point lies in [z, z + 16/9 b^-K], and the two-cluster
    # lemma bound holds at the gap ends N = s 4^L - K (finite instances of the proof, not asymptotic evidence)
    rows = []
    for (b, s) in ((2, 2), (4, 2), (7, 2), (2, 3), (3, 3), (5, 2)):
        M = b ** s - 1
        Lmax, T = 5, 64
        N = s * 4 ** Lmax
        Pp = N + T + s
        A0 = subset_set(2, {0}, 2 * (Lmax + 1))
        V = sum(b ** (Pp - s * m) for m in A0 if s * m < Pp)
        Bden = M * b ** Pp
        Ys, Y = [], (b ** s * V) % Bden
        for n in range(N):
            Ys.append(Y)
            Y = (Y * b) % Bden
        K = s + 1
        eps = Fr(16, 9 * b ** K)
        pert = Fr(4, b ** T)  # each truncated point is within (16/9) b^-T of the true point, from below
        lt("encl", Fr(max(Ys), Bden) + pert, Fr(1), "A5.8(e) no truncated point within the perturbation of 1")
        member = {}
        for L in range(1, Lmax + 1):
            mL = (4 ** L - 1) // 3
            for n in range(s * mL, min(s * 4 ** L - K + 1, N)):
                z = Fr((2 ** L * b ** (n % s)) % M, M)
                y = Fr(Ys[n], Bden)
                le("encl", z, y, "A5.8(e) gap point above its cluster (b=%d,s=%d,n=%d)" % (b, s, n))
                le("encl", y + pert, z + eps, "A5.8(e) gap point within 16/9 b^-K (b=%d,s=%d,n=%d)" % (b, s, n))
                member[n] = z
        worst = Fr(0)
        for L in (3, 4, 5):
            NN = s * 4 ** L - K + 1
            cnt = {}
            for n in range(NN):
                if n in member:
                    cnt[member[n]] = cnt.get(member[n], 0) + 1
            zs = sorted(cnt)
            best = None
            for i in range(len(zs)):
                for j in range(i + 1, len(zs)):
                    a1, a2 = zs[i], zs[j]
                    eta = Fr(min(cnt[a1], cnt[a2]), NN)
                    gam = a2 - (a1 + eps)
                    bound = max(1 - min(eta, gam), a2 + eps - a1)
                    if best is None or bound < best:
                        best = bound
            ok("exact", best is not None, "A5.8(e) two clusters among the first %d points (b=%d,s=%d)" % (NN, b, s))
            lt("exact", best, Fr(1), "A5.8(e) two-cluster bound below 1 (b=%d,s=%d,L=%d)" % (b, s, L))
            D = kn_discrepancy(Ys[:NN], Bden)
            le("encl", D + 2 * pert, best, "A5.8(e) D_N(R_s F_0) <= two-cluster bound at N=%d (b=%d,s=%d)" % (NN, b, s))
            worst = max(worst, best)
        rows.append("(%d,%d): %s" % (b, s, dec(worst, 4)))
    print("  [encl/exact] A5.8(e): R_s F_0 in K_b iff (b,s) = (3,2); gap clusters and two-cluster bounds at the gap "
          "ends, max bound %s" % ", ".join(rows))


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------
def main():
    t0 = time.monotonic_ns()  # integer nanoseconds: no float anywhere in the file
    ast_audit()
    recs = validate_atlas()
    run_record_checks(recs)
    section("3. A3: representation equivalence and carry gauges")
    a3_equivalence_examples()
    gauge_integer_tests()
    gauge_rational_tests()
    gauge_prefix_irrational_tests()
    if not once(gauge_digit_oracle):
        print("  [exact] A3.7: digit-oracle gauges certified in section 2 (record EA-40)")
    section("4. A4: structural impossibility")
    a4_dfinite()
    a4_insertion_ratio()
    a4_interference()
    section("5. A5: engineered separations")
    a5_rational_kernel()
    a5_Rs_discrepancy()
    if not once(op12_identities):
        print("  [exact] A5.4: r-factor identities and support counts certified in section 2 (record EA-36)")
    a5_op12_orbits()
    if not once(sturmian_identities):
        print("  [exact] A5.5: Sturmian identities certified in section 2 (record EA-37)")
    a5_sturmian_orbits()
    if not once(sign_change_identities):
        print("  [exact] A5.7: signed-split identities and cluster constants certified in section 2 (record EA-38)")
    a5_sign_change_orbits()
    a5_weighted_degree()
    a5_Rs_F0()
    print("\nCertificate counts by section:")
    tot = {"exact": 0, "encl": 0}
    for (sec, kind) in sorted(COUNTS):
        print("   %-62s %-6s %8d" % (sec, kind, COUNTS[(sec, kind)]))
        tot[kind] += COUNTS[(sec, kind)]
    print("   %-62s %-6s %8d" % ("TOTAL", "exact", tot["exact"]))
    print("   %-62s %-6s %8d" % ("TOTAL", "encl", tot["encl"]))
    ms = (time.monotonic_ns() - t0) // 1000000
    print("All Phase 27 Track A certificates passed (%d.%03ds; zero floats anywhere, timing via monotonic_ns)."
          % (ms // 1000, ms % 1000))
    return 0


if __name__ == "__main__":
    sys.exit(main())
