"""Independent exact checker for the ternary proof-graph certificate of Handoff section 3.

Claim checked (finite part).  Fix depth d, a window length p (the "prefix", 1 <= p <= d-1),
a slope s and the price 7 (price_tenths = 70).  For a ternary word w = w_1..w_d put
k(w) = sum w_j 3^(d-j), let v and w' be the first and last d-1 trits read as base-3 integers,
and let the closed cell of w be the theta-interval [k/3^d, (k+1)/3^d], c = cos(2 pi theta).
With T_n the Chebyshev polynomials, H = 36T1+11T2+2T3+5T4+4T5+2T6 and
    P(c) = 128c - 52T2(c) - 45 + H(T3(c)) - H(c),
define m(w) = [w_1 = 1], b(w) = [w_1w_2w_3 not in {002,022,220,200,111}],
a(w) = [w_1..w_p alternates between 0 and 2], a'(w) = [w_2..w_{p+1} alternates between 0 and 2].
The witness potential h (in tenths, indexed by base-3 integers of (d-1)-trit words) is accepted only if
for EVERY one of the 3^d words and EVERY c in the closed cell image,
    10(P(c) + 225m + s a c - s a' T3(c)) - price_tenths b - (h[w'] - h[v]) >= 0,
and the endpoint budget 20(60+s) + (max h - min h) <= 1750 holds.

Method (deliberately different from the pilot and the scratch reconstruction):
  * cos(2 pi k/3^j) is enclosed WITHOUT pi: starting from cos 0 = 1 it inverts the monotone
    branches of T3(c) = 4c^3 - 3c by exact integer bisection on dyadic numerators;
  * nonnegativity of the degree <= 18 integer polynomial on a dyadic interval is decided exactly:
    square-free part by primitive pseudo-remainder gcd, Sturm root isolation, and exact sign tests
    at isolating points (a root interval passes only if both ends are strictly positive).
Only integers are used: no floats, no true division, no assert.  verify() raises ValueError on
any failure.  Run standalone:  python3 -I -B proof_graph_check.py witness.json   (or a JSON string).
"""

import ast
import hashlib
import json
import sys

CHECKER = "proof_graph_check"
VERSION = "1.0.1"
H_COEFFS = ((1, 36), (2, 11), (3, 2), (4, 5), (5, 4), (6, 2))
GOOD_TRIPLES = ((0, 0, 2), (0, 2, 2), (2, 2, 0), (2, 0, 0), (1, 1, 1))
PRICE_TENTHS = 70
CONSTANT_TENTHS = 1750
BITS = 192
MAX_ABS_POTENTIAL = 10 ** 6
MAX_SPLITS = 20000
TASK_KEYS = ("depth", "prefix", "slope")
WITNESS_KEYS = ("price_tenths", "potential_tenths", "edges", "range_tenths")


# ---------------------------------------------------------------- integer polynomials

def _trim(p):
    q = list(p)
    while q and q[-1] == 0:
        q.pop()
    return q


def _add(p, q):
    n = max(len(p), len(q))
    return _trim([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)])


def _scale(p, k):
    return _trim([k * x for x in p])


def _mul(p, q):
    if not p or not q:
        return []
    out = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q):
                out[i + j] += x * y
    return _trim(out)


def _deriv(p):
    return _trim([i * p[i] for i in range(1, len(p))])


def _content(p):
    g = 0
    for x in p:
        a = x if x >= 0 else -x
        while a:
            g, a = a, g % a
    return g


def _primitive(p):
    p = _trim(p)
    if not p:
        return p
    g = _content(p)
    return [x // g for x in p]


def _pseudo_divmod(a, b):
    """Return (q, r, f) with f*a = q*b + r, f = lc(b)^(deg a - deg b + 1), deg r < deg b."""
    a = _trim(a)
    b = _trim(b)
    if not b:
        raise ValueError("division by zero polynomial")
    db = len(b) - 1
    lc = b[-1]
    if len(a) - 1 < db:
        return [], a, 1
    e = len(a) - 1 - db + 1
    f = lc ** e
    q = [0] * (len(a) - db)
    r = list(a)
    steps = 0
    while r and len(r) - 1 >= db:
        lead = r[-1]
        shift = len(r) - 1 - db
        q = [lc * x for x in q]
        q[shift] += lead
        r = _add(_scale(r, lc), _scale([0] * shift + b, -lead))
        steps += 1
    rest = e - steps
    mult = lc ** rest
    return _scale(q, mult), _scale(r, mult), f


def _gcd_poly(a, b):
    a = _primitive(a)
    b = _primitive(b)
    while b:
        _, r, _ = _pseudo_divmod(a, b)
        a, b = b, _primitive(r)
    return a


def _exact_quotient(a, b):
    q, r, _ = _pseudo_divmod(a, b)
    if r:
        raise ValueError("internal: inexact polynomial quotient")
    return _primitive(q)


def _sign(x):
    return (x > 0) - (x < 0)


def _sign_at(p, pt):
    """Sign of p(n/d) for a rational point pt = (n, d), d > 0, evaluated homogeneously."""
    n, d = pt
    if not p:
        return 0
    deg = len(p) - 1
    acc = p[deg]
    dpow = 1
    for i in range(deg - 1, -1, -1):
        dpow *= d
        acc = acc * n + p[i] * dpow
    return _sign(acc)


def _sturm(p):
    seq = [_primitive(p), _primitive(_deriv(p))]
    while seq[-1] and len(seq[-1]) > 1:
        a, b = seq[-2], seq[-1]
        _, r, f = _pseudo_divmod(a, b)
        nxt = _scale(r, -1) if f > 0 else r
        if not nxt:
            break
        seq.append(_primitive(nxt))
    return [s for s in seq if s]


def _variations(seq, pt):
    last = 0
    count = 0
    for s in seq:
        v = _sign_at(s, pt)
        if v:
            if last and v != last:
                count += 1
            last = v
    return count


def _lt(x, y):
    return x[0] * y[1] < y[0] * x[1]


def _between(x, y, num, den):
    """Point x + (num/den)(y - x) as an integer pair."""
    n = x[0] * y[1] * (den - num) + y[0] * x[1] * num
    d = x[1] * y[1] * den
    g = _content([n, d])
    return (n // g, d // g)


def _deflate(q, pt):
    n, d = pt
    return _exact_quotient(q, [-n, d])


def nonnegative_on(poly, lo, hi):
    """Exact decision: poly(c) >= 0 for every rational/real c in the closed interval [lo, hi].

    Returns (ok, touching) where on success touching indicates whether poly has a zero in [lo, hi].
    Raises ValueError if the isolation budget is exhausted (inconclusive)."""
    poly = _trim(poly)
    if not _lt(lo, hi):
        raise ValueError("empty or degenerate interval")
    if not poly:
        return True, True
    if len(poly) == 1:
        return poly[0] > 0, False
    sq = _exact_quotient(poly, _gcd_poly(poly, _deriv(poly)))
    touching = False
    for pt in (lo, hi):
        if _sign_at(sq, pt) == 0:
            sq = _deflate(sq, pt)
            touching = True
    sign_lo = _sign_at(poly, lo)
    sign_hi = _sign_at(poly, hi)
    if sign_lo < 0 or sign_hi < 0:
        return False, touching
    if len(sq) <= 1:
        if sign_lo > 0 or sign_hi > 0:
            return True, touching
        return _sign_at(poly, _between(lo, hi, 1, 2)) > 0, touching
    seq = _sturm(sq)
    stack = [(lo, hi, sign_lo, sign_hi)]
    splits = 0
    while stack:
        a, b, sa, sb = stack.pop()
        roots = _variations(seq, a) - _variations(seq, b)
        if roots < 0:
            raise ValueError("internal: negative Sturm count")
        if roots == 0:
            if sa > 0 or sb > 0:
                continue
            if _sign_at(poly, _between(a, b, 1, 2)) > 0:
                continue
            return False, touching
        if roots == 1 and sa > 0 and sb > 0:
            touching = True
            continue
        splits += 1
        if splits > MAX_SPLITS:
            raise ValueError("inconclusive: root isolation budget exhausted")
        mid = None
        for num, den in ((1, 2), (1, 3), (2, 3), (1, 5), (4, 5), (3, 7)):
            cand = _between(a, b, num, den)
            if _sign_at(sq, cand) != 0:
                mid = cand
                break
        if mid is None:
            raise ValueError("inconclusive: no admissible split point")
        sm = _sign_at(poly, mid)
        if sm < 0:
            return False, touching
        stack.append((a, mid, sa, sm))
        stack.append((mid, b, sm, sb))
    return True, touching


# ---------------------------------------------------------------- pi-free cosine enclosures

class _CosTable:
    """Dyadic enclosures lo/2^BITS <= cos(2 pi k/3^j) <= hi/2^BITS, built from cos 0 = 1."""

    def __init__(self, bits):
        self.bits = bits
        self.one = 1 << bits
        self.memo = {}
        self.max_width = 0

    def _g(self, n, y):
        # sign of T3(n/2^B) - y/2^B, scaled by 2^(3B)
        four = self.one * self.one
        return _sign(4 * n * n * n - 3 * n * four - y * four)

    def _invert(self, y, lo, hi, increasing):
        """Bracket [l, u] of the unique root of T3(c) = y/2^B with c in [lo, hi] / 2^B."""
        y = max(-self.one, min(self.one, y))
        want = 1 if increasing else -1
        l, u = lo, hi
        if self._g(l, y) == want or self._g(u, y) == -want:
            raise ValueError("internal: branch does not bracket the root")
        while u - l > 1:
            mid = (l + u) >> 1
            s = self._g(mid, y)
            if s == 0:
                return mid, mid
            if s == want:
                u = mid
            else:
                l = mid
        return l, u

    def get(self, k, j):
        while j > 0 and k % 3 == 0:
            k //= 3
            j -= 1
        key = (k, j)
        if key in self.memo:
            return self.memo[key]
        full = 3 ** j
        one = self.one
        if j == 0:
            out = (one, one)
        else:
            kk = full - k if 2 * k > full else k
            if 3 * kk == full:
                half = one >> 1
                out = (-half, -half)
            else:
                # cos(2 pi * 3 theta) with 3 theta reduced mod 1, one level down
                ylo, yhi = self.get(kk % (full // 3), j - 1)
                half = one >> 1
                if 6 * kk < full:
                    a = self._invert(ylo, half, one, True)
                    b = self._invert(yhi, half, one, True)
                    out = (a[0], b[1])
                elif 3 * kk < full:
                    a = self._invert(yhi, -half, half, False)
                    b = self._invert(ylo, -half, half, False)
                    out = (a[0], b[1])
                else:
                    a = self._invert(ylo, -one, -half, True)
                    b = self._invert(yhi, -one, -half, True)
                    out = (a[0], b[1])
        if out[0] > out[1]:
            raise ValueError("internal: inverted enclosure")
        self.max_width = max(self.max_width, out[1] - out[0])
        self.memo[key] = out
        return out

    def cell(self, k, d):
        """Dyadic interval containing cos(2 pi theta) for all theta in [k/3^d, (k+1)/3^d]."""
        full = 3 ** d
        den = self.one
        if 2 * (k + 1) <= full:
            lo = self.get(k + 1, d)[0]
            hi = self.get(k, d)[1]
        elif 2 * k >= full:
            lo = self.get(k, d)[0]
            hi = self.get(k + 1, d)[1]
        else:
            lo = -den
            hi = max(self.get(k, d)[1], self.get(k + 1, d)[1])
        return (lo, den), (hi, den)


# ---------------------------------------------------------------- the edge polynomials

def _chebyshev(n_max):
    t = [[1], [0, 1]]
    for n in range(2, n_max + 1):
        t.append(_add(_mul([0, 2], t[n - 1]), _scale(t[n - 2], -1)))
    return t


_T = _chebyshev(18)


def _h_of(shift):
    out = []
    for j, coef in H_COEFFS:
        out = _add(out, _scale(_T[shift * j], coef))
    return out


def base_polynomial():
    """Integer coefficients (low to high) of P(c)."""
    p = _add(_scale(_T[1], 128), _scale(_T[2], -52))
    p = _add(p, [-45])
    p = _add(p, _h_of(3))
    return _add(p, _scale(_h_of(1), -1))


def _alternating(word):
    if any(t == 1 for t in word):
        return False
    return all(word[i] != word[i + 1] for i in range(len(word) - 1))


def _digits(k, d):
    out = [0] * d
    for i in range(d - 1, -1, -1):
        out[i] = k % 3
        k //= 3
    return out


def _value(word):
    v = 0
    for t in word:
        v = 3 * v + t
    return v


def edge_polynomial(word, prefix, slope, price_tenths, h_diff, base=None):
    p = base if base is not None else base_polynomial()
    m = 1 if word[0] == 1 else 0
    b = 0 if tuple(word[:3]) in GOOD_TRIPLES else 1
    a = 1 if _alternating(word[:prefix]) else 0
    a2 = 1 if _alternating(word[1:prefix + 1]) else 0
    e = _add(p, [225 * m])
    e = _add(e, _scale(_T[1], slope * a))
    e = _add(e, _scale(_T[3], -slope * a2))
    e = _scale(e, 10)
    return _add(e, [-price_tenths * b - h_diff])


# ---------------------------------------------------------------- input validation

def _check_fields(obj, keys, where):
    if type(obj) is not dict or obj.keys() != set(keys):
        raise ValueError(where + " must have exactly the keys " + ", ".join(keys))
    for key in keys:
        if key != "potential_tenths" and type(obj[key]) is not int:
            raise ValueError("non-integer value at " + where + "." + key)


def _check_task(task):
    _check_fields(task, TASK_KEYS, "task")
    d, p, s = task["depth"], task["prefix"], task["slope"]
    if not 3 <= d <= 6:
        raise ValueError("depth out of range 3..6")
    if not 1 <= p <= d - 1:
        raise ValueError("prefix out of range 1..depth-1")
    if not 0 <= s <= 24:
        raise ValueError("slope out of range 0..24")
    return d, p, s


def _check_witness(witness, d):
    _check_fields(witness, WITNESS_KEYS, "witness")
    pot = witness["potential_tenths"]
    if not isinstance(pot, list) or len(pot) != 3 ** (d - 1):
        raise ValueError("potential_tenths must be a list of 3^(depth-1) integers")
    if any(type(x) is not int for x in pot):
        raise ValueError("non-integer value in potential_tenths")
    if witness["price_tenths"] != PRICE_TENTHS:
        raise ValueError("only price_tenths = 70 is supported")
    if witness["edges"] != 3 ** d:
        raise ValueError("edges must equal 3^depth")
    if any(x > MAX_ABS_POTENTIAL or x < -MAX_ABS_POTENTIAL for x in pot):
        raise ValueError("potential entry exceeds size bound")
    span = max(pot) - min(pot)
    if witness["range_tenths"] != span:
        raise ValueError("range_tenths does not equal max - min of the potential")
    return pot, span


# ---------------------------------------------------------------- syntax audit

FORBIDDEN_NAMES = ("float", "complex", "eval", "exec", "__import__", "truediv")
ALLOWED_IMPORTS = ("ast", "hashlib", "json", "sys")


def audit_source(text):
    """Return a list of violations: true division, assert, float/complex literals or calls,
    and imports outside the standard-library allow-list."""
    bad = []
    for node in ast.walk(ast.parse(text)):
        line = getattr(node, "lineno", 0)
        if isinstance(node, ast.Div):
            bad.append("true division (ast.Div) at line " + str(line))
        elif isinstance(node, ast.Assert):
            bad.append("assert at line " + str(line))
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            bad.append("float/complex literal at line " + str(line))
        elif isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES:
            bad.append("forbidden name " + node.id + " at line " + str(line))
        elif isinstance(node, ast.Attribute) and node.attr in FORBIDDEN_NAMES:
            bad.append("forbidden attribute " + node.attr + " at line " + str(line))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ALLOWED_IMPORTS:
                    bad.append("import " + alias.name + " at line " + str(line))
        elif isinstance(node, ast.ImportFrom):
            bad.append("from-import at line " + str(line))
    return bad


def _self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        text = fh.read()
    bad = audit_source(text)
    if bad:
        raise ValueError("checker syntax audit failed: " + "; ".join(bad))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------- verification

def verify(task, witness):
    """Independently verify a proof-graph witness; return a JSON-safe summary or raise ValueError."""
    source_sha = _self_audit()
    d, p, s = _check_task(task)
    pot, span = _check_witness(witness, d)
    h_abs = sum(abs(c) for _, c in H_COEFFS)
    endpoint_tenths = 10 * 2 * (h_abs + s)
    if endpoint_tenths + span > CONSTANT_TENTHS:
        raise ValueError("budget exceeded: endpoint %d + range %d > %d tenths"
                         % (endpoint_tenths, span, CONSTANT_TENTHS))
    table = _CosTable(BITS)
    base = base_polynomial()
    touching = []
    edges = 3 ** d
    for k in range(edges):
        word = _digits(k, d)
        v = _value(word[:-1])
        w2 = _value(word[1:])
        poly = edge_polynomial(word, p, s, PRICE_TENTHS, pot[w2] - pot[v], base)
        lo, hi = table.cell(k, d)
        ok, touch = nonnegative_on(poly, lo, hi)
        label = "".join(str(t) for t in word)
        if not ok:
            raise ValueError("edge %s fails: nonnegativity failed on the outward cell enclosure" % label)
        if touch:
            touching.append(label)
    pot_text = ",".join(str(x) for x in pot)
    return {
        "checker": CHECKER,
        "version": VERSION,
        "source_sha256": source_sha,
        "status": "verified",
        "task": {"depth": d, "prefix": p, "slope": s},
        "edges_checked": edges,
        "price_tenths": PRICE_TENTHS,
        "range_tenths": span,
        "endpoint_tenths": endpoint_tenths,
        "constant_tenths": endpoint_tenths + span,
        "budget_tenths": CONSTANT_TENTHS,
        "touching_edges": touching,
        "cos_enclosure_bits": BITS,
        "cos_enclosure_max_width_ulps": table.max_width,
        "potential_sha256": hashlib.sha256(pot_text.encode("ascii")).hexdigest(),
        "method": "pi-free T3-branch inversion for cos(2 pi k/3^j); square-free part + Sturm "
                  "isolation with exact integer sign tests on each closed cell image",
        "statement": "For all words w of length depth and all theta in the closed cell of w: "
                     "10(P(c)+225m+s*a*c-s*a'*T3(c)) - 70 b - (h[w']-h[v]) >= 0, c = cos(2 pi theta); "
                     "summing over N starts gives Phi_N + 225 C_1(N) >= 7 D_N - constant_tenths/10.",
        "missing": [
            "the telescoping/counting reduction from the edge inequalities to (A) is a paper argument, "
            "not machine-checked",
            "for prefix != 3 the alternating-window reading of a_i is this checker's interpretation",
        ],
    }


def _load(arg):
    def bad_number(text):
        raise ValueError("non-integer JSON number " + text)
    if arg.lstrip().startswith("{"):
        text = arg
    else:
        with open(arg, "r", encoding="utf-8") as fh:
            text = fh.read(65537)
    if len(text) > 65536:
        raise ValueError("input exceeds 65536 characters")
    def unique(pairs):
        obj = dict(pairs)
        if len(obj) != len(pairs):
            raise ValueError("duplicate JSON key")
        return obj
    try:
        return json.loads(text, parse_float=bad_number, parse_constant=bad_number,
                          object_pairs_hook=unique)
    except RecursionError as exc:
        raise ValueError("excessive JSON nesting") from exc


def main(argv):
    if len(argv) != 2:
        sys.stderr.write("usage: proof_graph_check.py WITNESS_JSON_FILE_OR_STRING\n")
        return 2
    try:
        doc = _load(argv[1])
        if not isinstance(doc, dict) or sorted(doc) != ["task", "witness"]:
            raise ValueError("input must be an object with keys task and witness")
        summary = verify(doc["task"], doc["witness"])
    except ValueError as exc:
        sys.stdout.write(json.dumps({"status": "rejected", "error": str(exc)}, sort_keys=True) + "\n")
        return 1
    sys.stdout.write(json.dumps(summary, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
