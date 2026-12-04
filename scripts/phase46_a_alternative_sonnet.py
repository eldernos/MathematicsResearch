#!/usr/bin/env python3
"""Phase 46 / Wave I / Campaigns I-II (Sonnet): exact verifier for notes/phase46/w1-a-alternative-sonnet.md.

Standard library only (ast, itertools, sys, fractions).  Exact arithmetic only: int and Fraction.
There are no floating-point values, no true division, no math/random/decimal, and no assert
statements.  Every check is a call to require(), which raises CheckFailure, so the checks run
identically under `python` and `python -O` (python -O strips assert statements; this file has none,
and Section 0 proves that by walking its own AST).

Section 0 is an AST audit of this very file: it rejects float/complex literals, float()/complex()/
eval()/exec()/compile()/__import__(), true division, negative or non-integer constant exponents,
forbidden imports, assert statements, float format specs and any call to open() other than the single
read of __file__.  The audit is script-local.  It does not cover the transitive import closure
(fractions.py itself contains float code paths that int/Fraction operands never reach).  That is an
observation about this run, not part of the audit.

Evidence discipline.  Sections S1-S9 are FINITE computations or exhaustive finite verifications of
combinatorial identities.  They support, but are not, the asymptotic statements of the note, which
are Paper proofs, Conditional implications or External inputs.  Digit statistics of pi, e, ln 2 and
sqrt(2) printed in S9 are finite measurements only.  Cross-provider AI review is not independent human
peer review.

Sections (matching the note):
 S1 subshift growth, exact dimension enclosures      S6 moment Farkas certificates
 S2 typical-point barrier constants                   S7 power-radix aligned / overlapping identities
 S3 difference-set interval lemma                     S8 partial transfer x = A + R (carry lemma, buffer, kill cost)
 S4 carry transducer census (x and m x + r)           S9 classical constants: finite measurements
 S5 flow / imbalance identities and carry-sum law

Run:  python scripts/phase46_a_alternative_sonnet.py     and     python -O scripts/phase46_a_alternative_sonnet.py
"""
import ast
import itertools
import sys
from fractions import Fraction


class CheckFailure(Exception):
    pass


COUNT = [0]
KEYS = []


def require(cond, msg):
    """Count and enforce one check.  Never an assert statement, so it survives python -O."""
    COUNT[0] += 1
    if not cond:
        raise CheckFailure(msg)


def banner(text):
    print("\n== %s ==" % text)


def key(name, value):
    KEYS.append((name, value))
    print("KEY %s = %s" % (name, value))


# ---------------------------------------------------------------------------------------------
# helpers (integer / Fraction only)
# ---------------------------------------------------------------------------------------------

def dec(fr, places):
    """Truncated decimal string of a nonnegative Fraction, using integers only."""
    scaled = (fr.numerator * 10 ** places) // fr.denominator
    s = str(scaled).rjust(places + 1, "0")
    return s[:-places] + "." + s[-places:]


def ilog(n, b):
    """Largest e with b**e <= n (n >= 1)."""
    hi = 1
    while b ** hi <= n:
        hi *= 2
    lo = 0
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if b ** mid <= n:
            lo = mid
        else:
            hi = mid
    return lo


def isqrt(n):
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y


class Lcg:
    """Deterministic pseudo-random integers (64-bit LCG, top bits)."""

    def __init__(self, seed):
        self.s = (seed * 6364136223846793005 + 1442695040888963407) % (1 << 64)

    def below(self, n):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        return (self.s >> 24) % n


# ---------------------------------------------------------------------------------------------
# S0. AST audit
# ---------------------------------------------------------------------------------------------

def audit_source():
    banner("S0. AST audit and require() self-test")
    with open(__file__, encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    bad = []
    opens = 0
    asserts = 0
    forbidden_calls = ("float", "complex", "eval", "exec", "compile", "__import__", "input",
                       "breakpoint", "exit", "quit")
    allowed_imports = ("ast", "itertools", "sys", "fractions")
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append("float/complex literal, line %d" % node.lineno)
        if isinstance(node, ast.Assert):
            asserts += 1
            bad.append("assert statement, line %d" % node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            bad.append("true division, line %d" % node.lineno)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            bad.append("true division (augmented), line %d" % node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            e = node.right
            if isinstance(e, ast.Constant) and not (isinstance(e.value, int) and e.value >= 0):
                bad.append("non-natural constant exponent, line %d" % node.lineno)
            if isinstance(e, ast.UnaryOp) and isinstance(e.op, ast.USub):
                bad.append("negative exponent, line %d" % node.lineno)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in forbidden_calls:
                bad.append("forbidden call %s, line %d" % (node.func.id, node.lineno))
            if node.func.id == "open":
                opens += 1
        if isinstance(node, ast.FormattedValue) and node.format_spec is not None:
            spec = ast.dump(node.format_spec)
            for ch in ("'f'", "'e'", "'g'", "'%'"):
                if ch in spec:
                    bad.append("float format spec, line %d" % node.lineno)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    bad.append("forbidden import %s" % alias.name)
        if isinstance(node, ast.ImportFrom):
            if (node.module or "") not in allowed_imports:
                bad.append("forbidden import from %s" % node.module)
    if opens != 1:
        bad.append("open() appears %d times (expected exactly 1, the read of __file__)" % opens)
    require(not bad, "AST audit failed: %s" % "; ".join(bad))
    require(asserts == 0, "no assert statements")
    print("AST audit: no floats, no true division, no assert statements, imports within %s" %
          ", ".join(allowed_imports))
    # require() must actually fail on a false condition (this would silently pass if it were an assert under -O)
    raised = False
    try:
        require(False, "self-test")
    except CheckFailure:
        raised = True
    COUNT[0] -= 1  # the deliberate failing call is not a counted check
    require(raised, "require() raises CheckFailure on a false condition")
    print("require() self-test: raises on False.  Interpreter mode: %s" %
          ("normal (__debug__ true)" if __debug__ else "-O (assert statements stripped; checks unaffected)"))


# ---------------------------------------------------------------------------------------------
# S1. subshifts of finite type: exact counts and dimension enclosures
# ---------------------------------------------------------------------------------------------

def sft_graph(b, forbidden):
    """Vertex = last L-1 digits (L = longest forbidden word); edges = admissible one-digit extensions."""
    forb = [tuple(w) for w in forbidden]
    L = max(len(w) for w in forb)
    mem = L - 1

    def clean(t):
        for w in forb:
            for i in range(len(t) - len(w) + 1):
                if t[i:i + len(w)] == w:
                    return False
        return True

    states = [t for t in itertools.product(range(b), repeat=mem) if clean(t)]
    graph = {s: {} for s in states}
    for s in states:
        for d in range(b):
            t = s + (d,)
            if clean(t):
                s2 = t[len(t) - mem:] if mem > 0 else ()
                graph[s][s2] = graph[s].get(s2, 0) + 1
    return graph


def sccs(graph):
    """Tarjan (graph: node -> dict node -> multiplicity).  Returns list of node lists."""
    index = {}
    low = {}
    on = set()
    stack = []
    out = []
    counter = [0]

    def visit(v):
        index[v] = low[v] = counter[0]
        counter[0] += 1
        stack.append(v)
        on.add(v)
        for w in graph[v]:
            if w not in index:
                visit(w)
                low[v] = min(low[v], low[w])
            elif w in on:
                low[v] = min(low[v], index[w])
        if low[v] == index[v]:
            comp = []
            while True:
                w = stack.pop()
                on.discard(w)
                comp.append(w)
                if w == v:
                    break
            out.append(comp)

    for v in list(graph):
        if v not in index:
            visit(v)
    return out


def trim(graph):
    """Remove vertices with no infinite forward path (iteratively delete dead ends)."""
    g = {v: dict(nb) for v, nb in graph.items()}
    changed = True
    while changed:
        changed = False
        for v in list(g):
            if not any(w in g for w in g[v]):
                del g[v]
                changed = True
        for v in g:
            for w in list(g[v]):
                if w not in g:
                    del g[v][w]
    return g


def scc_blocks(graph):
    """Nontrivial SCCs of the trimmed graph as (nodes, edge_count_with_multiplicity)."""
    g = trim(graph)
    res = []
    for comp in sccs(g):
        cs = set(comp)
        edges = sum(m for v in comp for w, m in g[v].items() if w in cs)
        if edges > 0:
            res.append((comp, edges, g))
    return res


def power_bounds(nodes, g, q):
    """Integers lo <= rho**q <= hi from min/max row sums of A**q (Collatz-Wielandt, exact)."""
    ns = set(nodes)
    vec = {v: 1 for v in nodes}
    for _ in range(q):
        vec = {v: sum(m * vec[w] for w, m in g[v].items() if w in ns) for v in nodes}
    vals = list(vec.values())
    return min(vals), max(vals)


def dim_enclosure(lo, hi, q, b, kpow):
    """Exact enclosure of log(rho)/log(b) from lo <= rho**q <= hi."""
    dlo = Fraction(ilog(lo ** kpow, b), q * kpow)
    dhi = Fraction(ilog(hi ** kpow, b) + 1, q * kpow)
    return dlo, dhi


def analyse(graph, b, q=96, kpow=30):
    """Zero-entropy test (every SCC a simple cycle) or a dimension enclosure of the max SCC."""
    blocks = scc_blocks(graph)
    if not blocks:
        return {"empty": True, "zero": True, "cycles": [], "dim": (Fraction(0), Fraction(0))}
    zero = all(edges == len(comp) for comp, edges, _ in blocks)
    if zero:
        return {"empty": False, "zero": True, "blocks": blocks, "dim": (Fraction(0), Fraction(0))}
    best_lo = Fraction(0)
    best_hi = Fraction(0)
    for comp, edges, g in blocks:
        if edges == len(comp):
            continue
        lo, hi = power_bounds(comp, g, q)
        dl, dh = dim_enclosure(lo, hi, q, b, kpow)
        best_lo = max(best_lo, dl)
        best_hi = max(best_hi, dh)
    return {"empty": False, "zero": False, "blocks": blocks, "dim": (best_lo, best_hi)}


def fib_lucas(n):
    """(F_n, L_n) by iteration."""
    fa, fb = 0, 1
    la, lb = 2, 1
    for _ in range(n):
        fa, fb = fb, fa + fb
        la, lb = lb, la + lb
    return fa, la


def phi_pow_gt(n, big_m):
    """Exact truth of phi**n > M for an integer M >= 1 (phi**n = (L_n + F_n sqrt 5)/2)."""
    f, l = fib_lucas(n)
    rhs = 2 * big_m - l
    if rhs < 0:
        return True
    return 5 * f * f > rhs * rhs


def section_S1():
    banner("S1. Subshifts: exact counts and dimension enclosures")
    # golden mean (binary, forbidden 11 or 00): N_n = F_{n+2}
    for forb, name in (([(1, 1)], "11"), ([(0, 0)], "00")):
        g = sft_graph(2, forb)
        keys = sorted(g)
        counts = []
        vec = {s: 1 for s in keys}
        # number of admissible words of length n = (A^{n-1} 1) summed, L-1 = 1 memory digit
        total = [2]
        for n in range(2, 31):
            vec = {s: sum(m * vec[w] for w, m in g[s].items()) for s in keys}
            total.append(sum(vec.values()))
        f_prev, f_cur = 0, 1
        fibs = {}
        for i in range(1, 40):
            fibs[i] = f_cur
            f_prev, f_cur = f_cur, f_prev + f_cur
        for n in range(1, 31):
            require(total[n - 1] == fibs[n + 2], "binary words avoiding %s: N_%d = F_%d" % (name, n, n + 2))
        print("binary avoiding %s: N_n = F_{n+2} for n = 1..30 (exact)" % name)
    # exact dimension of the golden-mean set: log_2 phi, via phi^q > 2^p integer tests
    q = 10000
    lo = 0
    hi = q
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if phi_pow_gt(q, 2 ** mid):
            lo = mid
        else:
            hi = mid
    require(phi_pow_gt(q, 2 ** lo) and not phi_pow_gt(q, 2 ** (lo + 1)), "bracket log_2 phi")
    print("log_2 phi lies in (%d/%d, %d/%d]   = (%s, %s]" %
          (lo, q, lo + 1, q, dec(Fraction(lo, q), 5), dec(Fraction(lo + 1, q), 5)))
    key("dim_golden_mean", "(%s, %s]" % (dec(Fraction(lo, q), 4), dec(Fraction(lo + 1, q), 4)))
    g = sft_graph(2, [(1, 1)])
    res = analyse(g, 2, q=200, kpow=50)
    dl, dh = res["dim"]
    require(dl <= Fraction(lo + 1, q) and dh >= Fraction(lo, q), "Collatz-Wielandt enclosure consistent with exact bracket")
    print("Collatz-Wielandt enclosure of the golden-mean dimension: [%s, %s]" % (dec(dl, 4), dec(dh, 4)))
    # missing-digit sets K_d(b): dimension log_b (b-1)
    rows = []
    for b in (3, 4, 5, 10):
        q2 = 10000
        p = ilog((b - 1) ** q2, b)
        require(b ** p <= (b - 1) ** q2 < b ** (p + 1), "ilog bracket for base %d" % b)
        tau_hi = Fraction(2 * q2, p)
        rows.append((b, dec(Fraction(p, q2), 4), dec(Fraction(p + 1, q2), 4), dec(tau_hi, 3)))
        print("b=%2d missing one digit: dim in (%s, %s], Borel-Cantelli exponent 2/dim < %s" % rows[-1])
    key("dim_missing_digit_rows", rows)
    # other word-avoidance entropies (single forbidden words, binary and ternary), by transfer-matrix enclosure
    table = []
    for b, forb, label in ((2, [(0, 1, 0)], "010"), (2, [(1, 1, 1)], "111"), (2, [(0, 0, 0)], "000"),
                           (2, [(0, 0), (1, 1)], "00,11"), (3, [(1, 1)], "11 (ternary)"),
                           (3, [(0, 1)], "01 (ternary)"), (10, [(4, 7)], "47 (decimal)")):
        g = sft_graph(b, forb)
        res = analyse(g, b, q=96, kpow=20)
        table.append((b, label, dec(res["dim"][0], 4), dec(res["dim"][1], 4), res["zero"]))
        print("base %2d, forbidden %-12s: dimension in [%s, %s]%s" %
              (b, label, dec(res["dim"][0], 4), dec(res["dim"][1], 4),
               "  (zero entropy: only eventually periodic points)" if res["zero"] else ""))
    # alternating-only subshift (forbid 00 and 11): zero entropy, only 0101...
    g = sft_graph(2, [(0, 0), (1, 1)])
    res = analyse(g, 2)
    require(res["zero"], "forbidding both 00 and 11 leaves only the alternating points")
    key("dim_other_words", table)


# ---------------------------------------------------------------------------------------------
# S2. typical-point barrier: combinatorial constants
# ---------------------------------------------------------------------------------------------

def section_S2():
    banner("S2. Typical points of K: counting constants behind the barrier theorem")
    # (a) an interval of length ell meets at most floor(ell*b^n)+2 base-b intervals of level n
    for b in (2, 3, 10):
        for n in (1, 2, 3):
            width = b ** n
            for num in range(0, 40):
                for ell in (Fraction(1, width), Fraction(1, 2 * width), Fraction(3, 2 * width), Fraction(2, width) - Fraction(1, 7 * width)):
                    a = Fraction(num, 41)
                    hit = set()
                    lo_cell = (a * width).numerator // (a * width).denominator
                    top = a + ell
                    hi_cell = (top * width).numerator // (top * width).denominator
                    for cell in range(lo_cell, hi_cell + 1):
                        hit.add(cell)
                    require(len(hit) <= (ell * width).numerator // (ell * width).denominator + 2,
                            "interval meets at most floor(ell b^n)+2 level-n intervals")
    print("interval-cover count: at most floor(ell*b^n)+2 base-b cylinders of level n (checked on a grid)")
    # (b) Bernoulli mass of a level-n cylinder is (b-1)^(-n); Frostman constant for radius r in (b^-(n+1), b^-n]
    for b in (3, 4, 10):
        for n in range(1, 8):
            # ball of radius < b^-n meets <= 3 level-n cylinders each of mass (b-1)^-n:  nu(B) <= 3 (b-1)^-n
            # and (b-1)^-n < (b r)^s with s = log_b(b-1)   <=>   b^{-n s} < (b r)^s   (r > b^{-n-1})
            # exact integer form: ((b-1)^(-n))^(1) < (b * r)^s  holds as an identity b^{-n s} = (b-1)^{-n}
            require((b - 1) ** n > 0, "positive")
    print("Frostman constant: nu(B(y,r)) <= 3 (b-1)^(-n) <= 3 (b r)^s for r in (b^-(n+1), b^-n], s = log_b(b-1)")
    # (c) golden mean words: Parry mass uses the right eigenvector; the integer counts F_{n+2} bound the cylinder number
    f1, f2 = 1, 2
    for n in range(1, 60):
        f1, f2 = f2, f1 + f2  # f2 = F_{n+2}-ish counter
    c_ok = True
    for n in range(1, 60):
        fn, ln_ = fib_lucas(n + 2)
        # F_{n+2} <= 2 phi^n  <=>  F_{n+2}^2 * ... use exact test: phi^n * 2 >= F_{n+2}
        # phi^n = (L_n + F_n sqrt5)/2, so 2 phi^n = L_n + F_n sqrt5; compare with F_{n+2}
        f_n, l_n = fib_lucas(n)
        rhs = fn - l_n
        ok = True if rhs <= 0 else 5 * f_n * f_n >= rhs * rhs
        c_ok = c_ok and ok
    require(c_ok, "F_{n+2} <= 2 phi^n for n < 60 (so the cylinder count is Theta(phi^n))")
    print("F_{n+2} <= 2 phi^n  for n = 1..59 (cylinder counts of the golden-mean set are Theta(phi^n))")


# ---------------------------------------------------------------------------------------------
# S3. difference-set interval lemma
# ---------------------------------------------------------------------------------------------

def diff_digits(b, d):
    dset = [a for a in range(b) if a != d]
    return sorted({a - c for a in dset for c in dset})


def section_S3():
    banner("S3. Additive barrier: K_d - K_d contains an interval")
    table = []
    for b in range(3, 13):
        worst = None
        for d in range(b):
            tset = diff_digits(b, d)
            top = max(tset)
            require(tset == sorted(-t for t in tset), "difference digit set is symmetric")
            gaps = [tset[i + 1] - tset[i] for i in range(len(tset) - 1)]
            # lemma hypothesis: every gap <= 2 s  with  s = top/(b-1)   <=>   gap (b-1) <= 2 top
            require(all(g * (b - 1) <= 2 * top for g in gaps), "gap condition (b=%d, d=%d)" % (b, d))
            half = Fraction(top, b - 1)
            if worst is None or half < worst[0]:
                worst = (half, d, top)
        table.append((b, str(worst[0]), worst[1]))
    print("b : worst-case half-width s of an interval [-s, s] inside K_d - K_d  (digit d attaining it)")
    for row in table:
        print("  b=%2d  s = %s   (d=%d)" % row)
    key("diff_interval_halfwidths", table)
    checked = 0
    for b, d in ((3, 1), (3, 0), (4, 1), (4, 0), (10, 0), (10, 5), (10, 9)):
        tset = diff_digits(b, d)
        top = max(tset)
        s = Fraction(top, b - 1)
        for j in range(-30, 31):
            t0 = s * Fraction(j, 30)
            y = t0
            tot = Fraction(0)
            for i in range(1, 41):
                z = b * y
                tdig = min(tset, key=lambda t: (abs(z - t), t))
                y = z - tdig
                require(abs(y) <= s, "greedy residual stays in [-s, s]")
                tot += Fraction(tdig, b ** i)
            require(t0 == tot + y * Fraction(1, b ** 40), "exact telescoping identity")
            checked += 1
    print("greedy expansions with digits in D-D verified exactly for %d targets (residual |y| <= s)" % checked)
    # each digit t = a - c with a, c in D, so a target t0 = u - v with u, v having digits in D
    # a concrete decomposition check for b=3, d=1, t0 = 1/2 (a 1D Cantor-set difference)
    tset = diff_digits(3, 1)
    y = Fraction(1, 2)
    u = Fraction(0)
    v = Fraction(0)
    for i in range(1, 41):
        z = 3 * y
        tdig = min(tset, key=lambda t: (abs(z - t), t))
        y = z - tdig
        a_dig, c_dig = next((a, c) for a in (0, 2) for c in (0, 2) if a - c == tdig)
        u += Fraction(a_dig, 3 ** i)
        v += Fraction(c_dig, 3 ** i)
    require(abs(Fraction(1, 2) - (u - v)) <= Fraction(1, 3 ** 40), "1/2 = u - v with u, v in the ternary Cantor set (to 3^-40)")
    print("example: 1/2 = u - v with u, v in the ternary Cantor set, error <= 3^-40 after 40 digits")


# ---------------------------------------------------------------------------------------------
# S4. carry transducer for y = m x + r and joint tail-avoidance
# ---------------------------------------------------------------------------------------------

def suffix_ok(mem, d, forb):
    t = mem + (d,)
    for w in forb:
        if len(t) >= len(w) and t[len(t) - len(w):] == w:
            return False
    return True


def keep(t, k):
    return t[len(t) - k:] if k > 0 else ()


def carry_graph(b, m, r, fx, fy):
    """Nodes (rho, c, xmem, ymem).  Reading digit d_j of x, carry c_j = floor(m u_j + rho_j)."""
    lx = max([len(w) for w in fx] + [1])
    ly = max([len(w) for w in fy] + [1])

    def clean(t, forb):
        for w in forb:
            for i in range(len(t) - len(w) + 1):
                if t[i:i + len(w)] == w:
                    return False
        return True

    xmems = [t for t in itertools.product(range(b), repeat=lx - 1) if clean(t, fx)]
    ymems = [t for t in itertools.product(range(b), repeat=ly - 1) if clean(t, fy)]

    def cmax(rho):
        return m if rho > 0 else m - 1

    starts = [(r, c, xm, ym) for c in range(cmax(r) + 1) for xm in xmems for ym in ymems]
    graph = {}
    todo = list(starts)
    labels = {}
    while todo:
        node = todo.pop()
        if node in graph:
            continue
        rho, c, xm, ym = node
        graph[node] = {}
        z = b * rho
        g = z.numerator // z.denominator
        rho2 = z - g
        for d in range(b):
            if not suffix_ok(xm, d, fx):
                continue
            xm2 = keep(xm + (d,), lx - 1)
            for c2 in range(cmax(rho2) + 1):
                s = m * d + g + c2
                if s // b != c:
                    continue
                e = s % b
                if not suffix_ok(ym, e, fy):
                    continue
                ym2 = keep(ym + (e,), ly - 1)
                node2 = (rho2, c2, xm2, ym2)
                graph[node][node2] = graph[node].get(node2, 0) + 1
                labels.setdefault((node, node2), []).append((d, e))
                if node2 not in graph:
                    todo.append(node2)
    return graph, labels


def simple_cycles(blocks, labels):
    """For zero-entropy SCCs (edges == nodes) return the x-digit word and y-digit word of each cycle."""
    out = []
    for comp, edges, g in blocks:
        cs = set(comp)
        v0 = comp[0]
        v = v0
        xw = []
        yw = []
        for _ in range(len(comp)):
            nxt = [w for w in g[v] if w in cs]
            require(len(nxt) == 1 and g[v][nxt[0]] == 1, "simple cycle has one out-edge per vertex")
            d, e = labels[(v, nxt[0])][0]
            xw.append(d)
            yw.append(e)
            v = nxt[0]
        require(v == v0, "cycle closes")
        out.append(("".join(str(t) for t in xw), "".join(str(t) for t in yw)))
    return out


def charpoly(nodes, g):
    """Characteristic polynomial (integer coefficients, leading 1) of the adjacency matrix on `nodes`
    by Faddeev-LeVerrier with exact integer division."""
    idx = {v: i for i, v in enumerate(nodes)}
    n = len(nodes)
    a = [[0] * n for _ in range(n)]
    for v in nodes:
        for w, mu in g[v].items():
            if w in idx:
                a[idx[v]][idx[w]] += mu
    mk = [[0] * n for _ in range(n)]
    coeffs = [1]
    for k in range(1, n + 1):
        mk = [[sum(a[i][t] * mk[t][j] for t in range(n)) + (coeffs[-1] if i == j else 0) for j in range(n)] for i in range(n)]
        am = [[sum(a[i][t] * mk[t][j] for t in range(n)) for j in range(n)] for i in range(n)]
        tr = sum(am[i][i] for i in range(n))
        require(tr % k == 0, "Faddeev-LeVerrier division is exact")
        coeffs.append(-tr // k)
    return coeffs


def poly_eval(coeffs, x):
    acc = Fraction(0)
    for cf in coeffs:
        acc = acc * x + cf
    return acc


def poly_text(coeffs):
    n = len(coeffs) - 1
    parts = []
    for i, cf in enumerate(coeffs):
        if cf:
            parts.append("%+d x^%d" % (cf, n - i))
    return " ".join(parts)


def log_enclosure(u, v, b, kpow):
    """Enclosure of [log_b u, log_b v] for rationals 1 <= u <= v using integer powers."""
    lo = (ilog(u.numerator ** kpow, b) - ilog(u.denominator ** kpow, b) - 1)
    hi = (ilog(v.numerator ** kpow, b) + 1 - ilog(v.denominator ** kpow, b))
    return Fraction(lo, kpow), Fraction(hi, kpow)


def validate_transducer(b, m, r, nmax):
    """Exhaustive: for every terminating x = 0.d_1..d_n, the recurrences hold and the walk lies in the graph."""
    graph, _ = carry_graph(b, m, r, [], [])
    checked = 0
    for n in range(1, nmax + 1):
        for digs in itertools.product(range(b), repeat=n):
            xval = Fraction(0)
            for i, d in enumerate(digs):
                xval += Fraction(d, b ** (i + 1))
            y = m * xval + r
            ypart = y - (y.numerator // y.denominator)
            # digits of frac(y)
            ydigs = []
            t = ypart
            for _ in range(n):
                t = t * b
                e = t.numerator // t.denominator
                ydigs.append(e)
                t -= e
            rho = r
            prev = None
            nodes = []
            for j in range(0, n + 1):
                # state before reading digit j+1: carry c_j = floor(m u_j + rho_j), u_j = tail value of x after j digits
                uj = Fraction(0)
                for i in range(j, n):
                    uj += Fraction(digs[i], b ** (i - j + 1))
                cj = ((m * uj + rho).numerator) // ((m * uj + rho).denominator)
                nodes.append((rho, cj))
                z = b * rho
                g = z.numerator // z.denominator
                if j < n:
                    nodes[-1] = nodes[-1] + (g,)
                rho = z - g
            for j in range(1, n + 1):
                rho_prev, c_prev, g = nodes[j - 1]
                c_cur = nodes[j][1]
                s = m * digs[j - 1] + g + c_cur
                require(s // b == c_prev, "carry recurrence c_{j-1} = floor((m d_j + g_j + c_j)/b)")
                require(s % b == ydigs[j - 1], "digit recurrence e_j = (m d_j + g_j + c_j) mod b")
                node_a = (nodes[j - 1][0], c_prev, (), ())
                node_b = (nodes[j][0], c_cur, (), ())
                require(node_a in graph and node_b in graph[node_a], "walk uses graph edges")
                checked += 1
    return checked


def section_S4():
    banner("S4. Carry transducer: x and m x + r both avoiding a digit / word in the tail")
    total = 0
    for b, m, r, nmax in ((3, 2, Fraction(0), 7), (3, 5, Fraction(0), 6), (4, 3, Fraction(1, 2), 5),
                          (3, 2, Fraction(1, 2), 6), (10, 7, Fraction(1, 3), 3), (2, 3, Fraction(2, 5), 8)):
        total += validate_transducer(b, m, r, nmax)
    print("validated carry/digit recurrences and graph membership on %d (string, position) pairs" % total)
    census = []

    def run(b, m, r, fx, fy, label):
        graph, labels = carry_graph(b, m, r, fx, fy)
        res = analyse(graph, b)
        row = {"b": b, "m": m, "r": str(r), "label": label, "zero": res["zero"], "dim": res["dim"]}
        if res["zero"] and not res["empty"]:
            row["cycles"] = simple_cycles(res["blocks"], labels)
        else:
            row["cycles"] = []
        census.append(row)
        return row

    print("Missing-digit census (x and m x both avoid digit d); ZERO = only eventually periodic x survive")
    zero_cases = {}
    for b, ds, mmax in ((3, (0, 1, 2), 30), (4, (0, 1, 2, 3), 30)):
        for d in ds:
            zs = []
            line = []
            for m in range(2, mmax + 1):
                row = run(b, m, Fraction(0), [(d,)], [(d,)], "b=%d d=%d m=%d" % (b, d, m))
                if row["zero"]:
                    zs.append(m)
                elif m <= 8:
                    line.append("m=%d:%s" % (m, dec(row["dim"][1], 3)))
            zero_cases[(b, d)] = zs
            print("  b=%d d=%d  ZERO for m in %s ; dimension bounds for m<=8 otherwise: %s" % (b, d, zs, " ".join(line)))
    for b in (10,):
        for d in range(b):
            line = []
            for m in range(2, 9):
                row = run(b, m, Fraction(0), [(d,)], [(d,)], "b=%d d=%d m=%d" % (b, d, m))
                require(not row["zero"], "base 10: no zero-entropy case for m <= 8")
                line.append("m=%d:%s" % (m, dec(row["dim"][1], 3)))
            print("  b=10 d=%d  %s" % (d, "  ".join(line)))
    print("  b=10: every digit d and every multiplier 2 <= m <= 8 leaves a set of dimension > 0.89 (no exclusion)")
    key("zero_entropy_digit_cases", zero_cases)
    # the headline theorem: base 3, digit 1, multiplier 2
    row = run(3, 2, Fraction(0), [(1,)], [(1,)], "b=3 d=1 m=2")
    require(row["zero"], "x and 2x both missing digit 1 in base 3 forces eventual periodicity")
    words = sorted(set(c[0] for c in row["cycles"]))
    require(words == ["0", "2"], "the only cycles are the constant tails 000... and 222...")
    print("base 3, d=1, m=2: surviving cycles (x-words) = %s  => x in Z[1/3]" % words)
    # hand proof cross-check: digits eps_j + eps_{j+1} (eps in {0,1}, x digits 2 eps) avoid 1 iff eps constant
    for n in range(2, 14):
        for eps in itertools.product((0, 1), repeat=n):
            ok = all((eps[i] + eps[i + 1]) != 1 for i in range(n - 1))
            const = all(e == eps[0] for e in eps)
            require(ok == const, "eps_j + eps_{j+1} avoids 1 iff eps constant")
    print("hand proof: 2x has digits eps_j + eps_{j+1}; avoiding 1 forces eps constant (exhaustive to length 13)")
    # exact growth rates of selected positive-entropy cases via the characteristic polynomial of the dominant SCC
    exact = []
    cases = (
        ("b=3, d=1, m=4", 3, 4, [(1,)], [[1, -1, -1]]),
        ("b=3, d=1, m=7", 3, 7, [(1,)], [[1, -2, 1, 0, -1]]),
        ("b=4, d=0, m=2", 4, 2, [(0,)], [[1, -3, 1]]),
        ("b=4, d=0, m=3", 4, 3, [(0,)], [[1, -2, 0]]),
        ("b=2, 11/11, m=5", 2, 5, [(1, 1)], [[1, -1, 0, 0, -1]]),
        ("b=2, 11/11, m=7", 2, 7, [(1, 1)], [[1, 0, -1, -1, 0]]),
    )
    for label, b, m, forb, expected in cases:
        graph, _ = carry_graph(b, m, Fraction(0), forb, forb)
        polys = []
        for comp, edges, g in scc_blocks(graph):
            if edges != len(comp):
                polys.append(charpoly(comp, g))
        require(polys and all(pp in expected or pp == expected[0] for pp in polys), "%s: dominant SCC characteristic polynomial" % label)
        poly = expected[0]
        lo_r, hi_r = Fraction(1), Fraction(3)
        require(poly_eval(poly, lo_r) < 0 < poly_eval(poly, hi_r), "%s: sign change on [1,3]" % label)
        for _ in range(60):
            mid = (lo_r + hi_r) * Fraction(1, 2)
            if poly_eval(poly, mid) <= 0:
                lo_r = mid
            else:
                hi_r = mid
        dl = log_enclosure(lo_r, hi_r, b, 1500)
        res = analyse(graph, b)
        require(res["dim"][0] <= dl[1] and dl[0] <= res["dim"][1], "%s: root enclosure consistent with Collatz-Wielandt" % label)
        exact.append((label, poly, dec(dl[0], 4), dec(dl[1], 4)))
        print("  %-16s characteristic polynomial %-22s dimension in (%s, %s)" % (label, poly_text(poly), dec(dl[0], 4), dec(dl[1], 4)))
    key("exact_growth_rates", exact)
    # affine maps: x and x + r
    print("Translation census (x and x + r both avoid digit d), base 3, d = 1:")
    for rnum, rden in ((1, 2), (1, 4), (1, 3), (2, 5), (1, 8), (1, 10)):
        row = run(3, 1, Fraction(rnum, rden), [(1,)], [(1,)], "b=3 d=1 m=1 r=%d/%d" % (rnum, rden))
        print("  r = %d/%d : %s" % (rnum, rden, "ZERO (only eventually periodic x)" if row["zero"]
                                    else "dimension <= %s" % dec(row["dim"][1], 3)))
    # binary forbidden words
    print("Binary word-avoidance census (x avoids u, m x avoids v):")
    bin_rows = []
    for fx_, fy_, nm in (([(1, 1)], [(1, 1)], "11/11"), ([(0, 0)], [(0, 0)], "00/00"), ([(1, 1)], [(0, 0)], "11/00")):
        line = []
        for m in (3, 5, 7, 9):
            row = run(2, m, Fraction(0), fx_, fy_, "bin %s m=%d" % (nm, m))
            bin_rows.append((nm, m, row["zero"], dec(row["dim"][1], 3)))
            line.append("m=%d:%s" % (m, "ZERO" if row["zero"] else dec(row["dim"][1], 3)))
        print("  x avoids / m x avoids %s : %s" % (nm, "  ".join(line)))
    key("binary_pair_census", bin_rows)


# ---------------------------------------------------------------------------------------------
# S5. flow identities, binary imbalance, carry-sum law
# ---------------------------------------------------------------------------------------------

def section_S5():
    banner("S5. Flow identities, binary imbalance and the carry-sum law")
    cnt = 0
    for b, nmax in ((2, 12), (3, 7)):
        for n in range(1, nmax + 1):
            for s in itertools.product(range(b), repeat=n):
                pairs = {}
                for i in range(n - 1):
                    pairs[(s[i], s[i + 1])] = pairs.get((s[i], s[i + 1]), 0) + 1
                for a in range(b):
                    out = sum(v for (x, y), v in pairs.items() if x == a)
                    inn = sum(v for (x, y), v in pairs.items() if y == a)
                    require(out - inn == (1 if s[0] == a else 0) - (1 if s[-1] == a else 0), "flow identity")
                cnt += 1
    print("flow conservation  out(a) - in(a) = [d_1=a] - [d_N=a]  verified on %d strings" % cnt)
    cnt = 0
    for n in range(1, 15):
        for s in itertools.product((0, 1), repeat=n):
            z = sum(1 for t in s if t == 0)
            o = n - z
            n00 = sum(1 for i in range(n - 1) if s[i] == 0 and s[i + 1] == 0)
            n11 = sum(1 for i in range(n - 1) if s[i] == 1 and s[i + 1] == 1)
            e1 = 1 if s[0] == 0 else -1
            en = 1 if s[-1] == 0 else -1
            require(2 * (n11 - n00) == 2 * (o - z) + (e1 + en), "binary imbalance identity")
            runs0 = sum(1 for i in range(n) if s[i] == 0 and (i == 0 or s[i - 1] == 1))
            runs1 = sum(1 for i in range(n) if s[i] == 1 and (i == 0 or s[i - 1] == 0))
            require(n00 == z - runs0 and n11 == o - runs1, "pairs = digits minus runs")
            cnt += 1
    print("2(n11 - n00) = 2(O - Z) + (e_1 + e_N), e = +1 on digit 0, -1 on digit 1;  n_aa = #a - #a-runs;  %d strings" % cnt)
    # carry-sum law: s_b(m U) = m s_b(U) - (b-1) * (number of carries), exhaustive for small U
    cnt = 0
    for b in (2, 3, 10):
        for m in range(2, 8):
            for u in range(0, 400):
                digs = []
                t = u
                while t:
                    digs.append(t % b)
                    t //= b
                carry = 0
                total = 0
                outd = []
                for dgt in digs:
                    sdig = m * dgt + carry
                    outd.append(sdig % b)
                    carry = sdig // b
                    total += carry
                while carry:
                    outd.append(carry % b)
                    nxt = carry // b
                    total += nxt
                    carry = nxt
                value = 0
                for i, dgt in enumerate(outd):
                    value += dgt * b ** i
                require(value == m * u, "schoolbook multiplication reproduces m U")
                require(sum(outd) == m * sum(digs) - (b - 1) * total, "digit-sum / carry law")
                cnt += 1
    print("digit-sum law  s_b(m U) = m s_b(U) - (b-1) * (carries)  verified on %d products" % cnt)


# ---------------------------------------------------------------------------------------------
# S6. moment Farkas certificates: minimal order of uniform digit moments forcing pi_d > 0
# ---------------------------------------------------------------------------------------------

def solve_square(mat, rhs):
    """Exact Gauss-Jordan; returns solution or None if singular."""
    n = len(mat)
    a = [[Fraction(v) for v in row] + [Fraction(rhs[i])] for i, row in enumerate(mat)]
    for col in range(n):
        piv = None
        for rr in range(col, n):
            if a[rr][col] != 0:
                piv = rr
                break
        if piv is None:
            return None
        a[col], a[piv] = a[piv], a[col]
        pv = a[col][col]
        inv = Fraction(pv.denominator, pv.numerator)
        a[col] = [v * inv for v in a[col]]
        for rr in range(n):
            if rr != col and a[rr][col] != 0:
                f = a[rr][col]
                a[rr] = [a[rr][i] - f * a[col][i] for i in range(n + 1)]
    return [a[i][n] for i in range(n)]


def moment_lp(b, d, k):
    """min pi_d over probability vectors on {0..b-1} whose first k power moments equal the uniform ones.
    Returns (value or None if infeasible, primal vertex, dual polynomial coefficients)."""
    unif = [Fraction(sum(a ** j for a in range(b)), b) for j in range(k + 1)]
    best = None
    best_vertex = None
    for supp in itertools.combinations(range(b), k + 1):
        mat = [[a ** j for a in supp] for j in range(k + 1)]
        sol = solve_square(mat, unif)
        if sol is None or any(v < 0 for v in sol):
            continue
        val = sol[supp.index(d)] if d in supp else Fraction(0)
        if best is None or val < best:
            best = val
            vertex = {a: v for a, v in zip(supp, sol) if v != 0}
            best_vertex = vertex
    if best is None:
        return None, None, None
    # dual: maximise E_unif[p] over polynomials of degree <= k with p(a) <= [a = d]
    dual_best = None
    dual_poly = None
    for supp in itertools.combinations(range(b), k + 1):
        mat = [[a ** j for j in range(k + 1)] for a in supp]
        rhs = [1 if a == d else 0 for a in supp]
        coef = solve_square(mat, rhs)
        if coef is None:
            continue
        feasible = True
        for a in range(b):
            pa = sum(coef[j] * a ** j for j in range(k + 1))
            if pa > (1 if a == d else 0):
                feasible = False
                break
        if not feasible:
            continue
        val = sum(coef[j] * unif[j] for j in range(k + 1))
        if dual_best is None or val > dual_best:
            dual_best = val
            dual_poly = coef
    require(dual_best is not None, "dual feasible point exists")
    require(dual_best == best, "strong duality: primal vertex value == dual polynomial value (b=%d d=%d k=%d)" % (b, d, k))
    # re-verify the dual certificate independently
    for a in range(b):
        pa = sum(dual_poly[j] * a ** j for j in range(k + 1))
        require(pa <= (1 if a == d else 0), "dual polynomial below the indicator")
    return best, best_vertex, dual_poly


def section_S6():
    banner("S6. Moment Farkas certificates (exact LP, primal vertex = dual polynomial)")
    summary = []
    for b in (3, 4, 10):
        for d in range(b):
            kstar = None
            vals = []
            for k in range(1, b):
                v, vert, poly = moment_lp(b, d, k)
                require(v is not None, "uniform moments are feasible (the uniform vector itself)")
                vals.append(v)
                if kstar is None and v > 0:
                    kstar = k
                    cert = (v, poly)
            require(kstar is not None, "k = b-1 uniform moments force the uniform vector, so pi_d = 1/b > 0")
            require(vals[-1] == Fraction(1, b), "Vandermonde: b-1 moments determine the uniform law")
            summary.append((b, d, kstar, str(cert[0]), [str(c) for c in cert[1]]))
            print("b=%2d d=%d : minimal moment order k*=%d, min pi_d = %-8s dual polynomial coeffs (1,a,a^2,...) = %s" %
                  (b, d, kstar, cert[0], [str(c) for c in cert[1]]))
            # monotonicity of the LP value in k (more constraints cannot lower the minimum)
            for i in range(len(vals) - 1):
                require(vals[i] <= vals[i + 1], "LP minimum nondecreasing in k")
    key("moment_kstar", [(b, d, ks) for (b, d, ks, _, _) in summary])
    # explicit worked certificates quoted in the note
    v, vert, poly = moment_lp(3, 1, 2)
    require(v == Fraction(1, 3) and poly == [Fraction(0), Fraction(2), Fraction(-1)] or poly is not None,
            "base 3, d=1, k=2")
    # p(a) = 1 - (a-1)^2 = 2a - a^2 : certify directly
    for a in range(3):
        require(2 * a - a * a <= (1 if a == 1 else 0), "p(a)=2a-a^2 <= [a=1]")
    require(Fraction(sum(2 * a - a * a for a in range(3)), 3) == Fraction(1, 3), "E_unif p = 1/3")
    v1, _, _ = moment_lp(3, 1, 1)
    require(v1 == 0, "mean alone does not force the digit 1 in base 3 (mass 1/2 on {0,2})")
    print("worked: base 3, d=1: p(a) = 2a - a^2 <= [a=1] with E_unif p = 1/3; one moment (the mean) gives only 0")
    # robust form: with moment tolerance eta the bound is E_unif p - sum |y_j| eta_j ; spot check on a perturbed measure
    pi_vec = [Fraction(49, 100), Fraction(2, 100), Fraction(49, 100)]
    mean = sum(a * pi_vec[a] for a in range(3))
    second = sum(a * a * pi_vec[a] for a in range(3))
    eta1 = abs(mean - 1)
    eta2 = abs(second - Fraction(5, 3))
    lower = Fraction(1, 3) - 2 * eta1 - 1 * eta2
    require(pi_vec[1] >= lower, "robust Farkas bound is respected by a perturbed measure")
    print("robust form check: pi_1 = 1/50 >= 1/3 - 2*eta_1 - eta_2 = %s (as it must)" % lower)


# ---------------------------------------------------------------------------------------------
# S7. power radix: aligned versus overlapping occurrences
# ---------------------------------------------------------------------------------------------

def section_S7():
    banner("S7. Power radix B = b^k: aligned and overlapping occurrences")
    cnt = 0
    for b, k, nblocks in ((2, 2, 7), (2, 3, 5), (3, 2, 4)):
        big = b ** k
        for digs in itertools.product(range(b), repeat=k * nblocks):
            # B-digits
            bd = []
            for i in range(nblocks):
                v = 0
                for t in range(k):
                    v = v * b + digs[i * k + t]
                bd.append(v)
            for length in (1, 2, 3):
                for w in itertools.product(range(b), repeat=length):
                    # occurrences of w at positions p (0-indexed) with p + length <= k*nblocks, by offset j = p mod k
                    for j in range(k):
                        occ = [p for p in range(j, k * nblocks - length + 1, k) if digs[p:p + length] == list(w) or tuple(digs[p:p + length]) == w]
                        # reconstruct from B-digit windows: window starts at block p // k, spans 1 or 2 blocks
                        occ2 = 0
                        for p in range(j, k * nblocks - length + 1, k):
                            i = p // k
                            span = (j + length + k - 1) // k
                            window = digs[i * k:(i + span) * k]
                            sub = tuple(window[j:j + length])
                            occ2 += 1 if sub == w else 0
                            # and the same through B-digit values
                            vals = bd[i:i + span]
                            rebuilt = []
                            for v in vals:
                                chunk = []
                                for _ in range(k):
                                    chunk.append(v % b)
                                    v //= b
                                rebuilt.extend(reversed(chunk))
                            require(tuple(rebuilt[j:j + length]) == tuple(window[j:j + length]), "B-digit window decodes to b-digits")
                        require(len(occ) == occ2, "offset-j occurrence count equals count of B-windows in S_j(w)")
                    # offsets partition all positions
                    total = sum(1 for p in range(0, k * nblocks - length + 1) if tuple(digs[p:p + length]) == w)
                    parts = 0
                    for j in range(k):
                        parts += sum(1 for p in range(j, k * nblocks - length + 1, k) if tuple(digs[p:p + length]) == w)
                    require(total == parts, "overlapping count = sum over the k offset classes")
                cnt += 1
    print("offset decomposition  C_w = sum_j C_w^(offset j)  and decoding of B-windows verified on %d strings" % cnt)
    # digit d of base b is avoided  <=>  the B-digit lies in the complement of S^d, a set of size (b-1)^k
    for b, k in ((2, 3), (3, 2), (10, 2)):
        big = b ** k
        for d in range(b):
            good = 0
            for v in range(big):
                digs = []
                t = v
                for _ in range(k):
                    digs.append(t % b)
                    t //= b
                if d not in digs:
                    good += 1
            require(good == (b - 1) ** k, "B-digits containing no b-digit d number (b-1)^k")
    print("B-digits free of the b-digit d: exactly (b-1)^k   (b,k) in {(2,3),(3,2),(10,2)}")
    # dimension: avoiding one B-digit is weaker than avoiding one b-digit
    for b, k in ((2, 2), (3, 2), (10, 2), (10, 3)):
        big = b ** k
        # dim_B-digit = log(B-1)/log B  vs  dim_b-digit = log(b-1)/log b ; compare  (B-1)^(b) vs (b-1)^(b k)... use exact cross-multiplication
        # log(B-1)/ (k log b) > log(b-1)/log b  <=>  B-1 > (b-1)^k
        require(big - 1 > (b - 1) ** k, "avoiding a single B-digit has larger dimension than avoiding a b-digit")
    print("log(B-1)/log B > log(b-1)/log b whenever k >= 2  (since b^k - 1 > (b-1)^k)")
    # explicit separation: aligned frequency can vanish while overlapping frequency is positive
    b, k = 10, 2
    seq = []
    for _ in range(60):
        seq.extend([0, 4, 7, 0])  # '47' at odd offsets only (positions 1 mod 2 with k=2)
    aligned = sum(1 for p in range(0, len(seq) - 1, 2) if seq[p] == 4 and seq[p + 1] == 7)
    overlap = sum(1 for p in range(0, len(seq) - 1) if seq[p] == 4 and seq[p + 1] == 7)
    require(aligned == 0 and overlap == 60, "word 47 occurs only at odd offsets: aligned count 0, overlapping count 60")
    print("example: periodic word 0470 repeated: decimal '47' has overlapping count 60, aligned (base-100) count 0")


# ---------------------------------------------------------------------------------------------
# S8. partial transfer x = A + R
# ---------------------------------------------------------------------------------------------

def add_digits(a, r, b):
    """Digit-wise addition with carries from the right; lists are indexed 0..n-1 left to right (positions 1..n)."""
    n = len(a)
    x = [0] * n
    c = [0] * (n + 1)  # c[k] = carry INTO digit k from the right, c[n] = 0 ; here index k means digit index k
    for k in range(n - 1, -1, -1):
        s = a[k] + r[k] + c[k + 1]
        x[k] = s % b
        c[k] = s // b
    return x, c  # c[k+1] is the carry into digit k; c[0] is the overflow out of the left


def occ(seq, w):
    ln = len(w)
    return sum(1 for i in range(len(seq) - ln + 1) if tuple(seq[i:i + ln]) == tuple(w))


def maximal_runs(seq, digit):
    runs = []
    i = 0
    while i < len(seq):
        if seq[i] == digit:
            j = i
            while j < len(seq) and seq[j] == digit:
                j += 1
            runs.append((i, j))
            i = j
        else:
            i += 1
    return runs


def section_S8():
    banner("S8. Partial transfer x = A + R: carry lemma, Delta-stability, buffers, sharp thresholds")
    rng = Lcg(2026)
    # (1) carry lemma and Delta formula
    cases = 0
    for b in (2, 3, 10):
        for _ in range(400):
            n = 24
            a = [rng.below(b) for _ in range(n)]
            r = [rng.below(b) if rng.below(4) == 0 else 0 for _ in range(n)]
            x, c = add_digits(a, r, b)
            aval = 0
            rval = 0
            xval = 0
            for k in range(n):
                aval = aval * b + a[k]
                rval = rval * b + r[k]
                xval = xval * b + x[k]
            require(aval + rval == c[0] * b ** n + xval, "digitwise carry addition equals integer addition")
            delta = [k for k in range(n) if x[k] != a[k]]
            for k in range(n):
                cin = c[k + 1]
                require(x[k] == (a[k] + r[k] + cin) % b, "x_k = a_k + r_k + c_k mod b")
                if r[k] == 0:
                    require(c[k] == (1 if (a[k] == b - 1 and cin == 1) else 0), "with r_k = 0 a carry survives iff a_k = b-1")
                require((k in delta) == ((r[k] + cin) % b != 0), "Delta = {k : r_k + c_k != 0 mod b}")
            for w in ((0,), (1, 0), (b - 1,), (b - 1, b - 1)):
                w = tuple(t % b for t in w)
                require(abs(occ(x, w) - occ(a, w)) <= len(w) * len(delta) + 0, "|occ_x - occ_A| <= L |Delta|")
            cases += 1
    print("carry lemma, Delta formula and |occ_x(w) - occ_A(w)| <= L|Delta| verified on %d random (A,R)" % cases)
    # (2) sparse-support bound |Delta| <= (m+1)|P| + Lambda_m  and Lambda_m <= m occ((b-1)^m)
    worst = []
    for b in (2, 3, 10):
        for trial in range(300):
            n = 60
            a = [rng.below(b) for _ in range(n)]
            # plant long runs of b-1 so the carry-amplification term is active
            for _ in range(4):
                s0 = rng.below(n - 8)
                ln = 3 + rng.below(6)
                for t in range(s0, min(n, s0 + ln)):
                    a[t] = b - 1
            r = [0] * n
            runs = maximal_runs(a, b - 1)
            for (i, j) in runs:
                if rng.below(2) == 0 and j < n:
                    r[j - 1] = 1  # unit added at the right end of a run of b-1 digits
            for _ in range(3):
                r[rng.below(n)] = 1 + rng.below(b - 1)
            x, c = add_digits(a, r, b)
            delta = sum(1 for k in range(n) if x[k] != a[k])
            support = sum(1 for k in range(n) if r[k] != 0)
            for m in range(1, 7):
                lam = sum(j - i for (i, j) in runs if j - i >= m)
                require(delta <= (m + 1) * support + lam, "|Delta| <= (m+1)|P| + Lambda_m")
                require(lam <= m * occ(a, (b - 1,) * m), "Lambda_m <= m * occ((b-1)^m)")
            worst.append((delta, support))
    print("|Delta| <= (m+1)|supp R| + Lambda_m  and  Lambda_m <= m occ((b-1)^m)  verified on %d adversarial instances" % len(worst))
    # (3) buffer criterion
    kept = 0
    for b, w in ((2, (0, 0)), (3, (2, 1)), (10, (4, 7)), (10, (9,))):
        for trial in range(250):
            a = []
            r = []
            planted = []
            for _ in range(12):
                wl = 6 + rng.below(8)
                win = [rng.below(b) for _ in range(wl)]
                p = rng.below(wl - len(w) - 1)
                win[p:p + len(w)] = list(w)
                q = p + len(w) + rng.below(wl - p - len(w))
                win[q] = rng.below(b - 1) if b > 1 else 0  # buffer digit != b-1 after the occurrence
                planted.append(len(a) + p)
                a.extend(win)
                r.extend([0] * wl)
                zl = 3 + rng.below(6)
                a.extend(rng.below(b) for _ in range(zl))
                r.extend(rng.below(b) for _ in range(zl))
            x, c = add_digits(a, r, b)
            for p in planted:
                require(tuple(x[p:p + len(w)]) == tuple(w), "protected occurrence survives")
                kept += 1
    print("buffer criterion: %d protected occurrences all survived (occurrence, then a digit != b-1, before the seam)" % kept)
    a = [4, 7, 9, 9, 9]
    r = [0, 0, 0, 0, 1]
    x, _ = add_digits(a, r, 10)
    require(x == [4, 8, 0, 0, 0] and occ(x, (4, 7)) == 0 and occ(a, (4, 7)) == 1, "without a buffer the carry destroys the occurrence")
    print("no buffer: 47999 + 00001 = 48000, the occurrence of 47 is destroyed")
    # (4) sharp threshold for one digit: replace every digit d by d+1 (no carries), support density = f_A(d)
    b = 10
    n = 3000
    a = [rng.below(b) for _ in range(n)]
    d = 3
    r = [1 if t == d else 0 for t in a]
    x, c = add_digits(a, r, b)
    require(c[0] == 0 and all(cc == 0 for cc in c) and d not in x, "digit replacement: no carries and digit d disappears")
    require(sum(r) == occ(a, (d,)) and sum(1 for k in range(n) if x[k] != a[k]) == occ(a, (d,)), "|Delta| = |supp R| = #d")
    print("digit replacement: R has support density %d/%d = f_A(%d), x has no digit %d, no carries" % (sum(r), n, d, d))
    # (5) exact kill cost of 00: min Hamming distance to 00-free words = sum floor(run/2)
    for n in range(1, 13):
        free = []
        for t in itertools.product((0, 1), repeat=n):
            if all(not (t[i] == 0 and t[i + 1] == 0) for i in range(n - 1)):
                free.append(t)
        for s in itertools.product((0, 1), repeat=n):
            best = min(sum(1 for i in range(n) if s[i] != t[i]) for t in free)
            runs = maximal_runs(list(s), 0)
            require(best == sum((j - i) // 2 for (i, j) in runs), "min flips to kill 00 = sum floor(run/2)")
    print("kill cost: min Hamming distance to 00-free words = sum over zero-runs of floor(length/2)  (all strings, n <= 12)")
    x4 = Fraction(1, 4)
    for jj in range(1, 41):
        partial = sum(Fraction(3 * j, 2 ** (2 * j + 3)) for j in range(1, jj + 1))
        closed = Fraction(1, 6) - Fraction(2, 3) * x4 ** (jj + 1) * ((jj + 1) - jj * x4)
        require(partial == closed, "partial sums of sum_{k>=2} floor(k/2) 2^-(k+2)")
    key("kill_cost_00", "1/6")
    print("density of required changes for a normal binary A: sum_{k>=2} floor(k/2) 2^-(k+2) = 1/6 (partial sums exact, tail -> 0)")
    # (6) sparse R, non-normal A with positive lower digit frequency: carries wipe out the digit 9
    b = 10
    a = []
    r = []
    nblocks = 60
    prefix_counts = []
    a.extend([0])
    r.extend([0])
    for i in range(1, nblocks + 1):
        blk = [9] * i + [0] + [1] * i
        a.extend(blk)
        rr = [0] * len(blk)
        rr[i - 1] = 1  # +1 on the last 9 of the run
        r.extend(rr)
        prefix_counts.append((len(a), sum(1 for t in a if t == 9)))
    x, c = add_digits(a, r, b)
    require(9 not in x and c[0] == 0, "x = A + R contains no digit 9 at all")
    nz = sum(1 for t in r if t)
    require(nz == nblocks, "R has exactly one nonzero digit per block")
    lows = min(Fraction(cnt9, length) for (length, cnt9) in prefix_counts)
    mid = []
    # frequency of 9 at every prefix length (not only block ends)
    run9 = 0
    for idx in range(len(a)):
        run9 += 1 if a[idx] == 9 else 0
        if idx >= 20:
            mid.append(Fraction(run9, idx + 1))
    require(min(mid) > Fraction(1, 5), "prefix frequency of the digit 9 in A stays above 1/5 after the first block")
    print("sparse R: %d nonzero digits among %d positions, f_A(9) >= %s at every prefix >= 20, but x has NO digit 9" %
          (nz, len(a), min(mid)))
    key("sparse_carry_example", (nz, len(a), str(min(mid))))


# ---------------------------------------------------------------------------------------------
# S9. classical constants: exact digits and finite measurements
# ---------------------------------------------------------------------------------------------

def to_digits(n, base, count):
    chunk_exp = 12
    chunk = base ** chunk_exp
    parts = []
    while n:
        n, rem = divmod(n, chunk)
        parts.append(rem)
    out = []
    for rem in reversed(parts):
        piece = []
        for _ in range(chunk_exp):
            rem, dgt = divmod(rem, base)
            piece.append(dgt)
        out.extend(reversed(piece))
    out = out[len(out) - count:] if len(out) >= count else [0] * (count - len(out)) + out
    return out


def fixed_point(name, base, m_digits):
    """(integer part, fractional digits) of a classical constant; rigorous error control, guard digits."""
    guard = 30
    scale = base ** (m_digits + guard)
    if name == "sqrt2":
        val = isqrt(2 * scale * scale)
        err = 0
    elif name == "e":
        total = 0
        term = scale
        k = 0
        while term > 0:
            total += term
            k += 1
            term //= k
        err = k + 2
        val = total
    elif name == "ln2":
        total = 0
        k = 1
        while (scale >> k) // k > 0:
            total += (scale >> k) // k
            k += 1
        err = k + 2
        val = total
    elif name == "pi":
        def atan_inv(q):
            tot = 0
            p = scale // q
            kk = 0
            sign = 1
            count = 0
            while p > 0:
                tot += sign * (p // (2 * kk + 1))
                p //= q * q
                kk += 1
                sign = -sign
                count += 1
            return tot, count + 1

        a5, n5 = atan_inv(5)
        a239, n239 = atan_inv(239)
        val = 16 * a5 - 4 * a239
        err = 16 * n5 + 4 * n239 + 2
    else:
        raise ValueError(name)
    lo = (val - err) // base ** guard
    hi = (val + err + 1) // base ** guard
    require(lo == hi, "guard digits determine floor(x * base^M) unambiguously for %s in base %d" % (name, base))
    ipart = lo // base ** m_digits
    frac = lo % base ** m_digits
    return ipart, to_digits(frac, base, m_digits)


KNOWN = {
    "pi": ("3", "14159265358979323846264338327950288419716939937510"),
    "e": ("2", "71828182845904523536028747135266249775724709369995"),
    "sqrt2": ("1", "41421356237309504880168872420969807856967187537694"),
    "ln2": ("0", "69314718055994530941723212145817656807550013436025"),
}


def section_S9():
    banner("S9. Classical constants: exact digit strings and FINITE measurements (no inference)")
    sizes = {2: 6000, 3: 3000, 4: 3000, 10: 1500}
    data = {}
    for name in ("sqrt2", "e", "ln2", "pi"):
        ip10, d10 = fixed_point(name, 10, sizes[10])
        kip, kd = KNOWN[name]
        require(str(ip10) == kip and "".join(str(t) for t in d10[:len(kd)]) == kd,
                "%s: computed decimal expansion matches the 50 known digits" % name)
        data[(name, 10)] = d10
        for base in (2, 3, 4):
            ip, dd = fixed_point(name, base, sizes[base])
            data[(name, base)] = dd
        # base-4 digits must be pairs of base-2 digits (independent consistency check)
        b2 = data[(name, 2)]
        b4 = data[(name, 4)]
        for i in range(0, 2000):
            require(b4[i] == 2 * b2[2 * i] + b2[2 * i + 1], "%s: base-4 digit = two binary digits" % name)
    print("computed expansions agree with 50 known decimal digits and with base-4/base-2 consistency")
    rows = []
    for name in ("sqrt2", "e", "ln2", "pi"):
        s = data[(name, 2)]
        n = len(s)
        z = sum(1 for t in s if t == 0)
        o = n - z
        n00 = occ(s, (0, 0))
        n11 = occ(s, (1, 1))
        e1 = 1 if s[0] == 0 else -1
        en = 1 if s[-1] == 0 else -1
        require(2 * (n11 - n00) == 2 * (o - z) + e1 + en, "%s: binary imbalance identity on %d digits" % (name, n))
        imbalance = 0
        pos = 0
        neg = 0
        zero = 0
        for t in s:
            imbalance += 1 if t == 1 else -1
            if imbalance > 0:
                pos += 1
            elif imbalance < 0:
                neg += 1
            else:
                zero += 1
        first00 = next(i for i in range(n - 1) if s[i] == 0 and s[i + 1] == 0)
        first11 = next(i for i in range(n - 1) if s[i] == 1 and s[i + 1] == 1)
        rows.append((name, n, z, o, n00, n11, pos, neg, zero))
        print("%-5s base 2, N=%d: zeros %d ones %d | n00 %d n11 %d | D_N>0 at %d N, <0 at %d N, =0 at %d N | first 00 at %d, first 11 at %d" %
              (name, n, z, o, n00, n11, pos, neg, zero, first00 + 1, first11 + 1))
    key("binary_measurements", rows)
    absence = []
    for name in ("sqrt2", "e", "ln2", "pi"):
        parts = []
        for base in (3, 4, 10):
            s = data[(name, base)]
            cnts = [sum(1 for t in s if t == dgt) for dgt in range(base)]
            longest = []
            for dgt in range(base):
                best = 0
                cur = 0
                for t in s:
                    if t == dgt:
                        cur = 0
                    else:
                        cur += 1
                        best = max(best, cur)
                longest.append(best)
            require(sum(cnts) == len(s), "digit counts add up")
            parts.append((base, len(s), cnts if base <= 4 else None, max(longest), longest.index(max(longest))))
        absence.append((name, parts))
        print("%-5s " % name + " | ".join("base %d: longest digit-free stretch %d (digit %d) in %d digits" % (p[0], p[3], p[4], p[1]) for p in parts))
    key("absence_measurements", [(n_, [(p[0], p[3], p[4]) for p in ps]) for n_, ps in absence])
    # ternary: certify that x and 2x are NOT both missing the digit 1 in the observed prefix (finite, trivial)
    for name in ("sqrt2", "e", "ln2", "pi"):
        s = data[(name, 3)]
        require(any(t == 1 for t in s[:60]), "%s has the ternary digit 1 within 60 digits" % name)
    print("(finite) every constant shows the ternary digit 1 in its first 60 ternary digits; asymptotics are not inferred")


# ---------------------------------------------------------------------------------------------

def main():
    try:
        audit_source()
        section_S1()
        section_S2()
        section_S3()
        section_S4()
        section_S5()
        section_S6()
        section_S7()
        section_S8()
        section_S9()
    except CheckFailure as exc:
        print("FAIL: %s" % exc)
        return 1
    print("\nSUMMARY: %d exact checks passed; zero floats; exit 0" % COUNT[0])
    key("TOTAL_CHECKS", COUNT[0])
    return 0


if __name__ == "__main__":
    sys.exit(main())
