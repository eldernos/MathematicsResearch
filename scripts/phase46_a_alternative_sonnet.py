#!/usr/bin/env python3
"""Phase 46 / Wave I / Campaigns I-II (Sonnet): exact verifier for notes/phase46/w1-a-alternative-sonnet.md.

Standard library only (ast, itertools, sys, fractions).  Exact arithmetic only: int and Fraction.
There are no floating-point values, no true division, no ** operator (powers go through ipow, which
accepts nonnegative int exponents only), no math/random/decimal, and no assert statements.  Every check is
a call to require(), which raises CheckFailure, so the checks run identically under `python` and
`python -O` (python -O strips assert statements; this file has none, and Section 0 proves that by
walking its own AST).

Section 0 is an AST audit of this very file: it rejects float/complex literals, float()/complex()/
eval()/exec()/compile()/__import__()/format()/pow()/round(), the names float/complex wherever they appear,
true division, the ** operator and the pow builtin (every power is an ipow call, so a computed negative
exponent cannot create a float), forbidden imports, assert statements, float conversion types in %-formats,
.format() and f-string format specs (the literal spec text is parsed, not matched by substring), and any
call to open() other than the single read of __file__.  The audit is script-local and is an edit tripwire,
not a defence against deliberate evasion.  It does not cover the transitive import closure (fractions.py
itself contains float code paths that int/Fraction operands never reach).  That is an observation about
this run, not part of the audit.

Evidence discipline.  Sections S1-S9 are FINITE computations or exhaustive finite verifications of
combinatorial identities.  They support, but are not, the asymptotic statements of the note, which
are Paper proofs, Conditional implications or External inputs.  Digit statistics of pi, e, ln 2 and
sqrt(2) printed in S9 are finite measurements only.  Every displayed upper bound is rounded outward
(dec_hi) and every displayed lower bound is rounded down (dec_lo).  Cross-provider AI review is not
independent human peer review.

Sections (matching the note):
 S1 subshift growth, exact dimension enclosures      S6 moment Farkas certificates
 S2 typical-point barrier constants                   S7 power-radix aligned / overlapping identities
 S3 difference/sum-set interval lemma                 S8 partial transfer x = A + R (carry lemma, buffer, kill cost)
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

def ipow(base, e):
    """base**e for an int or Fraction base and a nonnegative int exponent, by repeated squaring.
    The audit forbids the ** operator everywhere, so no float or complex power can arise."""
    if type(e) is not int or e < 0:
        raise CheckFailure("ipow: exponent must be a nonnegative int, got %r" % (e,))
    result = 1
    sq = base
    while e:
        if e & 1:
            result = result * sq
        e >>= 1
        if e:
            sq = sq * sq
    return result


def dec_lo(fr, places):
    """Decimal string of a nonnegative Fraction rounded DOWN (a valid lower bound), integers only."""
    scaled = (fr.numerator * ipow(10, places)) // fr.denominator
    s = str(scaled).rjust(places + 1, "0")
    return s[:-places] + "." + s[-places:]


def dec_hi(fr, places):
    """Decimal string of a nonnegative Fraction rounded UP (a valid upper bound), integers only."""
    scaled = -((-fr.numerator * ipow(10, places)) // fr.denominator)
    s = str(scaled).rjust(places + 1, "0")
    return s[:-places] + "." + s[-places:]


def comb(n, k):
    """Binomial coefficient C(n, k) for integers 0 <= k <= n (exact)."""
    k = min(k, n - k)
    if k < 0:
        return 0
    out = 1
    for i in range(k):
        out = out * (n - i) // (i + 1)
    return out


def ilog(n, b):
    """Largest e with b**e <= n (n >= 1)."""
    hi = 1
    while ipow(b, hi) <= n:
        hi *= 2
    lo = 0
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if ipow(b, mid) <= n:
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

def bad_percent_conversions(text):
    """Conversion types of the %-format directives in `text` that are float presentation types."""
    found = []
    i = 0
    n = len(text)
    while i < n:
        if text[i] != "%":
            i += 1
            continue
        i += 1
        if i < n and text[i] == "%":
            i += 1
            continue
        while i < n and text[i] in "#0- +":
            i += 1
        while i < n and (text[i].isdigit() or text[i] == "*"):
            i += 1
        if i < n and text[i] == ".":
            i += 1
            while i < n and (text[i].isdigit() or text[i] == "*"):
                i += 1
        while i < n and text[i] in "hlL":
            i += 1
        if i < n and text[i] in "eEfFgG":
            found.append(text[i])
        i += 1
    return found


AUDIT_FORBIDDEN_NAMES = ("float", "complex", "eval", "exec", "compile", "__import__", "input", "breakpoint",
                         "exit", "quit", "format", "pow", "round", "getattr", "setattr", "globals", "locals")
AUDIT_FORBIDDEN_ATTRS = ("__truediv__", "__rtruediv__", "__pow__", "__rpow__", "__float__", "__builtins__",
                         "format", "as_integer_ratio")
AUDIT_ALLOWED_IMPORTS = ("ast", "itertools", "sys", "fractions")


def audit_findings(tree):
    """Apply the S0 rules to an AST.  Returns (findings, number of open() calls, number of assert statements)."""
    bad = []
    opens = 0
    asserts = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            bad.append("float/complex literal, line %d" % node.lineno)
        if isinstance(node, ast.Assert):
            asserts += 1
            bad.append("assert statement, line %d" % node.lineno)
        if isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(node.op, ast.Div):
            bad.append("true division, line %d" % node.lineno)
        if isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(node.op, ast.Pow):
            bad.append("** operator (use ipow), line %d" % node.lineno)
        if isinstance(node, ast.Name) and node.id in AUDIT_FORBIDDEN_NAMES:
            bad.append("forbidden name %s, line %d" % (node.id, node.lineno))
        if isinstance(node, ast.Attribute) and node.attr in AUDIT_FORBIDDEN_ATTRS:
            bad.append("forbidden attribute %s, line %d" % (node.attr, node.lineno))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "open":
            opens += 1
        if isinstance(node, ast.FormattedValue) and node.format_spec is not None:
            literal = ""
            for part in node.format_spec.values:
                if isinstance(part, ast.Constant) and isinstance(part.value, str):
                    literal += part.value
                else:
                    bad.append("dynamic format spec, line %d" % node.lineno)
            if literal and literal[-1] in "eEfFgG%n":
                bad.append("float format type %r in an f-string spec, line %d" % (literal[-1], node.lineno))
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod):
            if isinstance(node.left, ast.Constant) and isinstance(node.left.value, str):
                for ch in bad_percent_conversions(node.left.value):
                    bad.append("float %%-conversion %%%s, line %d" % (ch, node.lineno))
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in AUDIT_ALLOWED_IMPORTS:
                    bad.append("forbidden import %s" % alias.name)
        if isinstance(node, ast.ImportFrom):
            if (node.module or "") not in AUDIT_ALLOWED_IMPORTS:
                bad.append("forbidden import from %s" % node.module)
    return bad, opens, asserts


def audit_source():
    banner("S0. AST audit and require() self-test")
    with open(__file__, encoding="utf-8") as fh:
        src = fh.read()
    bad, opens, asserts = audit_findings(ast.parse(src))
    if opens != 1:
        bad.append("open() appears %d times (expected exactly 1, the read of __file__)" % opens)
    require(not bad, "AST audit failed: %s" % "; ".join(bad))
    require(asserts == 0, "no assert statements")
    print("AST audit: no floats, no true division, no ** operator, no assert statements, no float format types, "
          "imports within %s" % ", ".join(AUDIT_ALLOWED_IMPORTS))
    # the audit is an edit tripwire: it must actually catch the evasions it claims to catch
    probes = ("x = 1.5", "x = 2 ** -1", "x = a / b", "x = float(3)", "x = '%.2f' % 3", "x = f'{n:.2f}'",
              "x = '{:.2f}'.format(3)", "x = pow(2, 3)", "x = round(a)", "assert x", "x = 1j")
    for probe in probes:
        require(audit_findings(ast.parse(probe))[0], "audit tripwire catches: %s" % probe)
    for ok_probe in ("x = '%d %s %-5s %+d %%' % (1, 'a', 'b', 2)", "x = f'{n:d}'", "x = 2 // 3"):
        require(not audit_findings(ast.parse(ok_probe))[0], "audit accepts: %s" % ok_probe)
    # ipow accepts nonnegative int exponents only
    raised_neg = False
    try:
        ipow(2, -1)
    except CheckFailure:
        raised_neg = True
    require(raised_neg, "ipow rejects a negative exponent (int ** negative would be a float)")
    require(ipow(Fraction(3, 2), 3) == Fraction(27, 8) and ipow(0, 0) == 1 and ipow(10, 0) == 1 and
            ipow(7, 13) == 96889010407, "ipow exact on int and Fraction bases")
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
    dlo = Fraction(ilog(ipow(lo, kpow), b), q * kpow)
    dhi = Fraction(ilog(ipow(hi, kpow), b) + 1, q * kpow)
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
        if phi_pow_gt(q, ipow(2, mid)):
            lo = mid
        else:
            hi = mid
    require(phi_pow_gt(q, ipow(2, lo)) and not phi_pow_gt(q, ipow(2, lo + 1)), "bracket log_2 phi")
    # phi is irrational, so phi^q = 2^(lo+1) is impossible: both ends of the bracket are strict
    print("log_2 phi lies in (%d/%d, %d/%d)   = (%s, %s)" %
          (lo, q, lo + 1, q, dec_lo(Fraction(lo, q), 5), dec_hi(Fraction(lo + 1, q), 5)))
    key("dim_golden_mean", "(%s, %s)" % (dec_lo(Fraction(lo, q), 4), dec_hi(Fraction(lo + 1, q), 4)))
    g = sft_graph(2, [(1, 1)])
    res = analyse(g, 2, q=200, kpow=50)
    dl, dh = res["dim"]
    require(dl <= Fraction(lo + 1, q) and dh >= Fraction(lo, q), "Collatz-Wielandt enclosure consistent with exact bracket")
    print("Collatz-Wielandt enclosure of the golden-mean dimension: [%s, %s]" % (dec_lo(dl, 4), dec_hi(dh, 4)))
    # missing-digit sets K_d(b): dimension log_b (b-1)
    rows = []
    for b in (3, 4, 5, 10):
        q2 = 10000
        p = ilog(ipow(b - 1, q2), b)
        # b and b-1 are coprime and q2 > 0, so (b-1)^q2 is not a power of b: both inequalities are strict
        require(ipow(b, p) < ipow(b - 1, q2) < ipow(b, p + 1), "strict ilog bracket for base %d" % b)
        tau_hi = Fraction(2 * q2, p)  # 2/s < 2/(p/q2) because s > p/q2
        rows.append((b, dec_lo(Fraction(p, q2), 4), dec_hi(Fraction(p + 1, q2), 4), dec_hi(tau_hi, 3)))
        print("b=%2d missing one digit: dim in (%s, %s), Borel-Cantelli exponent 2/dim < %s" % rows[-1])
    key("dim_missing_digit_rows", rows)
    # sharper exponent bounds quoted in the note, by exact integer tests (no rounding):
    #   2/log_3 2 <= 3.17  <=>  2^317 >= 3^200 ;   2/log_2 phi <= 2.882  <=>  phi^1441 >= 2^1000
    require(ipow(2, 317) >= ipow(3, 200), "2/log_3 2 <= 3.17")
    require(phi_pow_gt(1441, ipow(2, 1000)), "2/log_2 phi <= 2.882 (phi^1441 > 2^1000)")
    # truncating 2/log_4 3 = 2.5237.. to 2.523 and 2/log_10 9 = 2.0959.. to 2.095 would be FALSE upper bounds:
    #   2/log_4 3 > 2.523  <=>  log_4 3 < 2000/2523  <=>  3^2523 < 4^2000 ;   <= 2.524  <=>  3^631 >= 4^500
    #   2/log_10 9 > 2.095 <=>  log_10 9 < 2000/2095 = 400/419  <=>  9^419 < 10^400 ;  <= 2.096 <=> 9^262 >= 10^250
    require(ipow(3, 2523) < ipow(4, 2000) and ipow(3, 631) >= ipow(4, 500), "2.523 < 2/log_4 3 <= 2.524")
    require(ipow(9, 419) < ipow(10, 400) and ipow(9, 262) >= ipow(10, 250), "2.095 < 2/log_10 9 <= 2.096")
    # other word-avoidance entropies (single forbidden words, binary and ternary), by transfer-matrix enclosure
    table = []
    for b, forb, label in ((2, [(0, 1, 0)], "010"), (2, [(1, 1, 1)], "111"), (2, [(0, 0, 0)], "000"),
                           (2, [(0, 0), (1, 1)], "00,11"), (3, [(1, 1)], "11 (ternary)"),
                           (3, [(0, 1)], "01 (ternary)"), (10, [(4, 7)], "47 (decimal)")):
        g = sft_graph(b, forb)
        res = analyse(g, b, q=96, kpow=20)
        table.append((b, label, dec_lo(res["dim"][0], 4), dec_hi(res["dim"][1], 4), res["zero"]))
        print("base %2d, forbidden %-12s: dimension in [%s, %s]%s" %
              (b, label, dec_lo(res["dim"][0], 4), dec_hi(res["dim"][1], 4),
               "  (zero entropy: only eventually periodic points)" if res["zero"] else ""))
    # alternating-only subshift (forbid 00 and 11): zero entropy, exactly the two alternating sequences
    g = sft_graph(2, [(0, 0), (1, 1)])
    res = analyse(g, 2)
    require(res["zero"], "forbidding both 00 and 11 leaves only the alternating points")
    for n in range(2, 13):
        words = [t for t in itertools.product((0, 1), repeat=n) if all(t[i] != t[i + 1] for i in range(n - 1))]
        require(len(words) == 2, "exactly two admissible words of each length n >= 2 when 00 and 11 are forbidden")
    print("forbidding both 00 and 11: exactly the two alternating sequences 0101... and 1010... (2 words per length)")
    # reducible subshifts: spectral radius 1 and only n+1 words; a bound C*rho^n with a constant needs a hypothesis
    g = sft_graph(2, [(1, 0)])
    require(sorted(g) == [(0,), (1,)] and g[(0,)] == {(0,): 1, (1,): 1} and g[(1,)] == {(1,): 1},
            "transfer matrix of 'avoid 10' is the reducible [[1,1],[0,1]]")
    for n in range(1, 25):
        count = sum(1 for t in itertools.product((0, 1), repeat=n)
                    if all(not (t[i] == 1 and t[i + 1] == 0) for i in range(n - 1)))
        require(count == n + 1, "binary words avoiding 10 number exactly n+1 (spectral radius 1, linear growth)")
    print("reducible example: binary words avoiding 10 number n+1 (spectral radius 1); polynomial factors need no irreducibility")
    # Parry-measure digit frequencies of the golden-mean sets, from uniform counting of admissible words:
    # words of length n avoiding 11 with k ones number C(n-k+1, k); E[#ones]/n -> 1/(1+phi^2) = (5 - sqrt 5)/10,
    # so the normalised imbalance (O - Z)/n -> -1/sqrt5.  Exact: E[Z-O] within 1 of n/sqrt5, by integer squares.
    for n in range(1, 61):
        total = 0
        weighted = 0
        for k in range(0, (n + 1) // 2 + 1):
            cnt = comb(n - k + 1, k)
            total += cnt
            weighted += cnt * (n - 2 * k)  # Z - O for that word: Z = n - k zeros, O = k ones
        require(total == fib_lucas(n + 2)[0], "words avoiding 11 are counted by C(n-k+1, k)")
        mean_zo = Fraction(weighted, total)  # E[Z - O]
        low = mean_zo - 1 if mean_zo >= 1 else Fraction(0)
        require(5 * low * low <= n * n <= 5 * (mean_zo + 1) * (mean_zo + 1),
                "E[Z-O] is within 1 of n/sqrt5 for uniform words avoiding 11 (n = %d)" % n)
    print("uniform words avoiding 11 (n <= 60): E[Z - O] within 1 of n/sqrt5, i.e. typical (O-Z)/N -> -1/sqrt5 < 0 "
          "(for avoiding 00 the sign is +)")
    key("dim_other_words", table)


# ---------------------------------------------------------------------------------------------
# S2. typical-point barrier: combinatorial constants
# ---------------------------------------------------------------------------------------------

def section_S2():
    banner("S2. Typical points of K: counting constants behind the barrier theorem")
    # (a) an interval of length ell meets at most floor(ell*b^n)+2 base-b intervals of level n
    for b in (2, 3, 10):
        for n in (1, 2, 3):
            width = ipow(b, n)
            for num in range(0, 40):
                for ell in (Fraction(1, width), Fraction(1, 2 * width), Fraction(3, 2 * width),
                            Fraction(2, width) - Fraction(1, 7 * width), Fraction(2, width)):
                    # grid with both integer and non-integer a*width
                    for a in (Fraction(num, 41), Fraction(num, width)):
                        # CLOSED cells [k/w, (k+1)/w] meeting the closed interval [a, a+ell]:
                        # k from ceil(a w) - 1 to floor((a+ell) w)
                        top = a + ell
                        kmin = -((-a.numerator * width) // a.denominator) - 1
                        kmax = (top * width).numerator // (top * width).denominator
                        hit = kmax - kmin + 1
                        floor_ell = (ell * width).numerator // (ell * width).denominator
                        require(hit <= floor_ell + 2, "interval meets at most floor(ell b^n)+2 closed level-n cells")
                        if ell == Fraction(2, width) and (a * width).denominator == 1:
                            require(hit == 4, "a ball of radius b^-n centred on a cell edge meets 4 closed cells")
    print("interval-cover count: at most floor(ell*b^n)+2 closed base-b cells of level n; a radius-b^-n ball meets up to 4")
    # (b) Bernoulli mass of a level-n cylinder is (b-1)^(-n); Frostman constant for radius r in (b^-(n+1), b^-n]
    # nu(B(y,r)) <= 4 (b-1)^-n for r <= b^-n, and (b-1)^-n <= (b r)^s for r > b^-(n+1), s = log_b (b-1) > p/Q.
    # Exact check with the rational exponent p/Q <= s (b^p < (b-1)^Q): ((b-1)^-n)^Q <= (b r)^p, i.e.
    # (b r)^p (b-1)^(Q n) >= 1 for rational r just above b^-(n+1), at b^-(n+1) * 8/7, and at r = b^-n.
    big_q = 100
    for b in (3, 4, 10):
        p100 = ilog(ipow(b - 1, big_q), b)
        require(ipow(b, p100) < ipow(b - 1, big_q), "rational exponent p/Q below log_b(b-1)")
        for n in range(1, 8):
            for r in (Fraction(1, ipow(b, n + 1)) * Fraction(1001, 1000), Fraction(1, ipow(b, n + 1)) * Fraction(8, 7),
                      Fraction(1, ipow(b, n))):
                require(ipow(b * r, p100) * ipow(b - 1, big_q * n) >= 1,
                        "mass bound (b-1)^-n <= (b r)^(p/Q) on r in (b^-(n+1), b^-n]")
    print("Frostman constant: nu(B(y,r)) <= 4 (b-1)^(-n) <= 4 (b r)^s for r in (b^-(n+1), b^-n], s = log_b(b-1) "
          "(checked with a rational exponent p/Q <= s)")
    # (c) golden mean words: Parry mass uses the right eigenvector; the integer counts F_{n+2} bound the cylinder number
    f1, f2 = 1, 2
    for n in range(1, 60):
        f1, f2 = f2, f1 + f2  # f2 = F_{n+2}-ish counter
    c_ok = True  # finite check; for all n it follows from Binet: F_{n+2} <= (phi^(n+2) + 1)/sqrt5 <= 2 phi^n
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


def sum_digits(b, d):
    dset = [a for a in range(b) if a != d]
    return sorted({a + c for a in dset for c in dset})


def interval_gap_ok(sset, b):
    """Lemma 2.5 hypothesis for a digit set S with min m1 < max m2: every gap (b-1)*gap <= m2 - m1."""
    m1 = sset[0]
    m2 = sset[-1]
    return all((sset[i + 1] - sset[i]) * (b - 1) <= m2 - m1 for i in range(len(sset) - 1))


def greedy_expand(sset, b, target, steps):
    """Greedy expansion of `target` in I = [m1/(b-1), m2/(b-1)] with digits from S (Lemma 2.5): at each step pick a digit
    in the window [b t - m2/(b-1), b t - m1/(b-1)] (the one nearest its centre); the residual stays in I.
    Returns (digits, residual)."""
    m1 = sset[0]
    m2 = sset[-1]
    lo_t = Fraction(m1, b - 1)
    hi_t = Fraction(m2, b - 1)
    t = target
    digits = []
    for _ in range(steps):
        z = b * t
        window_lo = z - hi_t
        window_hi = z - lo_t
        cand = [x for x in sset if window_lo <= x <= window_hi]
        require(bool(cand), "window of length (m2-m1)/(b-1) contains a digit of S")
        mid = (window_lo + window_hi) * Fraction(1, 2)
        pick = min(cand, key=lambda x: (abs(x - mid), x))
        digits.append(pick)
        t = z - pick
        require(lo_t <= t <= hi_t, "residual stays in [m1/(b-1), m2/(b-1)]")
    return digits, t


def section_S3():
    banner("S3. Additive barrier: K_d - K_d and K_d + K_d contain intervals (b >= 3)")
    table = []
    for b in range(3, 13):
        worst = None
        for d in range(b):
            tset = diff_digits(b, d)
            top = max(tset)
            require(tset == sorted(-t for t in tset), "difference digit set is symmetric")
            # lemma hypothesis: every gap <= 2 s  with  s = top/(b-1)   <=>   gap (b-1) <= 2 top
            require(interval_gap_ok(tset, b), "difference gap condition (b=%d, d=%d)" % (b, d))
            # the sum-set digit set D + D satisfies the same gap condition around its own midpoint
            uset = sum_digits(b, d)
            require(interval_gap_ok(uset, b), "sum gap condition (b=%d, d=%d)" % (b, d))
            if 0 < d < b - 1:
                require(top == b - 1 and uset[0] == 0 and uset[-1] == 2 * (b - 1), "interior d: M = b-1, D+D spans [0, 2(b-1)]")
                gaps = [tset[i + 1] - tset[i] for i in range(len(tset) - 1)]
                require(max(gaps) <= 2, "interior d: all gaps of D-D are at most 2 = 2s")
                ugaps = [uset[i + 1] - uset[i] for i in range(len(uset) - 1)]
                require(max(ugaps) <= 2, "interior d: all gaps of D+D are at most 2")
            else:
                require(tset == list(range(-(b - 2), b - 1)), "endpoint d: D-D is consecutive")
                require(uset == list(range(uset[0], uset[-1] + 1)), "endpoint d: D+D is consecutive")
            half = Fraction(top, b - 1)
            if worst is None or half < worst[0]:
                worst = (half, d, top)
        table.append((b, str(worst[0]), worst[1]))
    print("gap hypothesis holds for every b in 3..12 and every d (by hand for all b >= 3: see note, Theorem 2.5)")
    print("b : smallest half-width s = M/(b-1) of the interval [-s, s] inside K_d - K_d (digit d attaining it)")
    for row in table:
        print("  b=%2d  s = %s   (d=%d)" % row)
    key("diff_interval_halfwidths", table)
    # reflection a -> b-1-a carries K_d to K_{b-1-d} (not K_d to itself): check on digit sets
    for b in range(3, 9):
        for d in range(b):
            dset = sorted(a for a in range(b) if a != d)
            refl = sorted(b - 1 - a for a in dset)
            require(refl == sorted(a for a in range(b) if a != b - 1 - d), "reflection maps the digit set of K_d to that of K_{b-1-d}")
            require((refl == dset) == (2 * d == b - 1), "K_d is reflection-symmetric only for d = (b-1)/2")
    checked = 0
    for b, d in ((3, 1), (3, 0), (4, 1), (4, 0), (10, 0), (10, 5), (10, 9)):
        for sset, name in ((diff_digits(b, d), "difference"), (sum_digits(b, d), "sum")):
            lo_t = Fraction(sset[0], b - 1)
            hi_t = Fraction(sset[-1], b - 1)
            for j in range(0, 61):
                t0 = lo_t + (hi_t - lo_t) * Fraction(j, 60)
                digits, y = greedy_expand(sset, b, t0, 40)
                tot = sum((Fraction(dg, ipow(b, i + 1)) for i, dg in enumerate(digits)), Fraction(0))
                require(t0 == tot + y * Fraction(1, ipow(b, 40)), "exact telescoping identity (%s set)" % name)
                checked += 1
    print("greedy expansions with digits in D-D and D+D verified exactly for %d targets (residual stays in the interval)" % checked)
    # each digit t = a - c with a, c in D, so a target t0 = u - v with u, v having digits in D.
    # b=3, d=1, t0 = 1/2: exact representatives 3/4 = 0.2020..._3 and 1/4 = 0.0202..._3, both in the ternary Cantor set
    def ternary_digits(x, n):
        out = []
        t = x
        for _ in range(n):
            t = 3 * t
            dg = t.numerator // t.denominator
            out.append(dg)
            t -= dg
        return out, t

    for x, per in ((Fraction(3, 4), [2, 0]), (Fraction(1, 4), [0, 2])):
        dgs, rem = ternary_digits(x, 2)
        require(dgs == per and rem == x, "%s has the purely periodic ternary expansion %s (state returns after 2 steps)" % (x, per))
    require(Fraction(3, 4) - Fraction(1, 4) == Fraction(1, 2), "1/2 = 3/4 - 1/4 exactly, both in the ternary Cantor set")
    print("exact example: 1/2 = 3/4 - 1/4 with 3/4 = 0.(20)_3 and 1/4 = 0.(02)_3 in the ternary Cantor set")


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


def forward_phases(b, r):
    """The forward orbit {b^j r} (fractional parts) of the rational r, in order, without repetition."""
    seen = []
    rho = r
    while rho not in seen:
        seen.append(rho)
        z = b * rho
        rho = z - z.numerator // z.denominator
    return seen


def carry_graph(b, m, r, fx, fy, all_phases=True):
    """Nodes (rho, c, xmem, ymem).  Reading digit d_j of x, carry c_j = floor(m u_j + rho_j).

    TAIL graph (all_phases=True, the default and the graph the theorems use): the start nodes carry EVERY phase
    rho in the forward orbit of r, every carry in range, and every clean memory.  A point of J has digit tails that avoid
    from some position N0 on; after N0 (plus L-1 positions for the memory) the pair (phase, carry, memory) is such a
    node, whatever happened earlier.  STRICT graph (all_phases=False): start only at the initial phase r, which demands
    avoidance already in the transient prefix; it is kept only to exhibit the discrepancy (a counterexample in S4)."""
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

    phases = forward_phases(b, r) if all_phases else [r]
    starts = [(rho, c, xm, ym) for rho in phases for c in range(cmax(rho) + 1) for xm in xmems for ym in ymems]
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
    lo = (ilog(ipow(u.numerator, kpow), b) - ilog(ipow(u.denominator, kpow), b) - 1)
    hi = (ilog(ipow(v.numerator, kpow), b) + 1 - ilog(ipow(v.denominator, kpow), b))
    return Fraction(lo, kpow), Fraction(hi, kpow)


def validate_transducer(b, m, r, nmax):
    """Exhaustive: for every terminating x = 0.d_1..d_n, the recurrences hold and the walk lies in the graph."""
    graph, _ = carry_graph(b, m, r, [], [])
    checked = 0
    for n in range(1, nmax + 1):
        for digs in itertools.product(range(b), repeat=n):
            xval = Fraction(0)
            for i, d in enumerate(digs):
                xval += Fraction(d, ipow(b, i + 1))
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
                    uj += Fraction(digs[i], ipow(b, i - j + 1))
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
            if r == 0:
                # fractional carry-sum law (Lemma 3.4): sum e_j = m sum d_j - (b-1) sum_{j=1..n} c_j + b (c_n - c_0)
                carries = [nd[1] for nd in nodes]
                require(sum(ydigs) == m * sum(digs) - (b - 1) * sum(carries[1:]) + b * (carries[n] - carries[0]),
                        "fractional carry-sum law with bounded boundary term")
    return checked


def iroot_floor(n, q):
    """Largest integer x with x^q <= n (n >= 0), by bisection with exact integer powers."""
    lo = 0
    hi = 1
    while ipow(hi, q) <= n:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if ipow(mid, q) <= n:
            lo = mid
        else:
            hi = mid
    return lo


def poly_trim(c):
    c = list(c)
    while len(c) > 1 and c[0] == 0:
        c.pop(0)
    return c


def poly_derivative(c):
    n = len(c) - 1
    return poly_trim([Fraction(cf) * (n - i) for i, cf in enumerate(c[:-1])]) if n > 0 else [Fraction(0)]


def poly_remainder(a, b):
    """Remainder of a divided by b (coefficients highest degree first, Fractions)."""
    a = [Fraction(v) for v in a]
    b = poly_trim([Fraction(v) for v in b])
    while len(a) >= len(b) and any(v != 0 for v in a):
        f = a[0] * Fraction(b[0].denominator, b[0].numerator)  # a[0] times the inverse of the leading coefficient
        for i in range(len(b)):
            a[i] -= f * b[i]
        a.pop(0)
    return poly_trim(a) if a else [Fraction(0)]


def sturm_count(poly, lo, hi):
    """Number of DISTINCT real roots of the integer polynomial in (lo, hi], neither endpoint a root (exact Sturm)."""
    chain = [poly_trim([Fraction(v) for v in poly])]
    chain.append(poly_derivative(chain[0]))
    while any(v != 0 for v in chain[-1]):
        rem = poly_remainder(chain[-2], chain[-1])
        chain.append([-v for v in rem])
    chain.pop()  # drop the zero polynomial
    require(poly_eval(poly, lo) != 0 and poly_eval(poly, hi) != 0, "Sturm endpoints are not roots")

    def variations(x):
        signs = []
        for cf in chain:
            val = poly_eval(cf, x)
            if val != 0:
                signs.append(1 if val > 0 else -1)
        return sum(1 for i in range(len(signs) - 1) if signs[i] != signs[i + 1])

    return variations(lo) - variations(hi)


def perron_bracket(nodes, g, poly, b, q=96, scale_digits=6):
    """Rigorous bracket [lo_r, hi_r] of the Perron root rho of the component, from its characteristic polynomial.
    Collatz-Wielandt gives a < rho < beta with exact integer q-th powers; an exact Sturm count then shows that the
    polynomial has exactly ONE real root in (a, beta], so the root found by bisection is rho (not another root)."""
    lo, hi = power_bounds(nodes, g, q)
    scale = ipow(10, scale_digits)
    a = Fraction(iroot_floor(lo * ipow(scale, q), q) - 1, scale)
    beta = Fraction(iroot_floor(hi * ipow(scale, q), q) + 1, scale)
    require(ipow(a, q) < lo <= hi < ipow(beta, q), "q-th powers bracket the Perron root")
    require(sturm_count(poly, a, beta) == 1, "exactly one real root of the characteristic polynomial in the Perron bracket")
    lo_r, hi_r = a, beta
    require(poly_eval(poly, lo_r) * poly_eval(poly, hi_r) < 0, "simple root: sign change on the bracket")
    for _ in range(60):
        mid = (lo_r + hi_r) * Fraction(1, 2)
        if poly_eval(poly, mid) * poly_eval(poly, lo_r) > 0:
            lo_r = mid
        else:
            hi_r = mid
    return lo_r, hi_r


def dimension_from_blocks(graph, b, kpow=1500):
    """For every non-simple-cycle SCC: characteristic polynomial and a rigorous dimension enclosure of log_b(rho).
    Returns (list of (poly, (lo, hi))), maximal enclosure (lo, hi))."""
    out = []
    best = (Fraction(0), Fraction(0))
    for comp, edges, g in scc_blocks(graph):
        if edges == len(comp):
            continue
        poly = charpoly(comp, g)
        lo_r, hi_r = perron_bracket(comp, g, poly, b)
        dl, dh = log_enclosure(lo_r, hi_r, b, kpow)
        out.append((poly, (dl, dh)))
        best = (max(best[0], dl), max(best[1], dh))
    return out, best


def canon_pair(xw, yw):
    """Canonical rotation of a cycle's (x-word, y-word): the lexicographically least simultaneous rotation."""
    n = len(xw)
    return min((xw[i:] + xw[:i], yw[i:] + yw[:i]) for i in range(n))


def digits_of_fraction(y, count, b):
    """First `count` base-b digits of the fractional part of the nonnegative Fraction y."""
    t = y - y.numerator // y.denominator
    out = []
    for _ in range(count):
        t = t * b
        e = t.numerator // t.denominator
        out.append(e)
        t -= e
    return out


def last_violation_end(digs, forb):
    """Smallest N0 such that no forbidden word lies inside digs[N0:] (digs is a long finite stretch)."""
    end = 0
    for w in forb:
        for i in range(len(digs) - len(w) + 1):
            if tuple(digs[i:i + len(w)]) == tuple(w):
                end = max(end, i + 1)
    return end


def tail_walk_check(b, m, r, fx, fy, wmax, vmax):
    """For every eventually periodic x = 0.w v^inf (|w| <= wmax, 1 <= |v| <= vmax, v not all b-1), compute x and
    y = m x + r EXACTLY, find the first position N0 after which both digit streams avoid their forbidden words
    (over a long finite window), and check that every observed transition (phase, carry, memories, d, e) after N0 is an
    edge of the TAIL graph.  This tests the graph against the true orbit, including the transient before N0."""
    graph, labels = carry_graph(b, m, r, fx, fy)
    lx = max([len(w) for w in fx] + [1])
    ly = max([len(w) for w in fy] + [1])
    checked = 0
    for lw in range(0, wmax + 1):
        for w in itertools.product(range(b), repeat=lw):
            wval = 0
            for dg in w:
                wval = wval * b + dg
            for lv in range(1, vmax + 1):
                for v in itertools.product(range(b), repeat=lv):
                    if all(dg == b - 1 for dg in v):
                        continue
                    vval = 0
                    for dg in v:
                        vval = vval * b + dg
                    x = Fraction(wval, ipow(b, lw)) + Fraction(vval, ipow(b, lw) * (ipow(b, lv) - 1))
                    y = m * x + r
                    depth = lw + 3 * lv + 12 + len(forward_phases(b, r))
                    xd = digits_of_fraction(x, depth, b)
                    yd = digits_of_fraction(y, depth, b)
                    n0 = max(last_violation_end(xd, fx) if fx else 0, last_violation_end(yd, fy) if fy else 0)
                    j0 = n0 + max(lx, ly)
                    if j0 + 3 >= depth:
                        continue
                    for j in range(j0, depth - 1):
                        nodes = []
                        for jj in (j, j + 1):
                            u = ipow(b, jj) * x
                            u -= u.numerator // u.denominator
                            rho = ipow(b, jj) * r
                            rho -= rho.numerator // rho.denominator
                            z = m * u + rho
                            c = z.numerator // z.denominator
                            xm = tuple(xd[jj - lx + 1:jj]) if lx > 1 else ()
                            ym = tuple(yd[jj - ly + 1:jj]) if ly > 1 else ()
                            nodes.append((rho, c, xm, ym))
                        require(nodes[0] in graph and nodes[1] in graph[nodes[0]] and
                                (xd[j], yd[j]) in labels[(nodes[0], nodes[1])],
                                "observed tail transition is an edge of the tail graph (b=%d m=%d r=%s)" % (b, m, r))
                        checked += 1
    return checked


def section_S4():
    banner("S4. Carry transducer: x and m x + r both avoiding a digit / word in the tail")
    total = 0
    for b, m, r, nmax in ((3, 2, Fraction(0), 7), (3, 5, Fraction(0), 6), (4, 3, Fraction(1, 2), 5),
                          (3, 2, Fraction(1, 2), 6), (10, 7, Fraction(1, 3), 3), (2, 3, Fraction(2, 5), 8),
                          (4, 1, Fraction(1, 2), 6), (2, 3, Fraction(0), 10)):
        total += validate_transducer(b, m, r, nmax)
    print("validated carry/digit recurrences, graph membership and the fractional carry-sum law on %d (string, position) pairs" % total)

    # The graph used by the theorems must contain the true orbit of every eventually periodic x whose digit tails avoid
    # the forbidden words, including the transient before the tails start (phases in the forward orbit of r).
    walks = 0
    for b, m, r, fx, fy, wmax, vmax in (
            (3, 2, Fraction(0), [(1,)], [(1,)], 3, 3), (3, 1, Fraction(1, 2), [(1,)], [(1,)], 3, 3),
            (3, 1, Fraction(1, 3), [(1,)], [(1,)], 3, 3), (3, 1, Fraction(1, 4), [(1,)], [(1,)], 3, 3),
            (4, 1, Fraction(1, 2), [(2,), (3,)], [(2,), (3,)], 3, 3), (4, 3, Fraction(1, 2), [(0,)], [(0,)], 2, 3),
            (2, 3, Fraction(0), [(1, 1)], [(1, 1)], 4, 5), (2, 3, Fraction(0), [(0, 0)], [(0, 0)], 4, 5),
            (2, 3, Fraction(0), [(1, 1)], [(0, 0)], 4, 5), (2, 3, Fraction(1, 6), [(1, 1)], [(1, 1)], 4, 5)):
        walks += tail_walk_check(b, m, r, fx, fy, wmax, vmax)
    print("true orbits of eventually periodic x (|w| <= 4 prefix, |v| <= 5 period) stay inside the tail graph: %d transitions" % walks)

    # CRITICAL case (phase reachability).  b = 4, m = 1, r = 1/2, both streams avoid the digits 2 and 3.
    # Strict reachability from phase r = 1/2 demands avoidance already at position 1, where y = x + 1/2 has first digit
    # 2 or 3: the strict graph has no infinite path.  But the tails after one digit are x in {0,1}^inf with y = x there.
    fx3 = [(2,), (3,)]
    strict, _ = carry_graph(4, 1, Fraction(1, 2), fx3, fx3, all_phases=False)
    require(scc_blocks(strict) == [], "strict-prefix graph (start at phase r only) has no infinite path")
    tail_graph, _ = carry_graph(4, 1, Fraction(1, 2), fx3, fx3)
    cblocks, cbest = dimension_from_blocks(tail_graph, 4)
    require([poly for poly, _ in cblocks] == [[1, -2]], "tail graph: one loop of multiplicity 2 (x in {0,1}^inf), polynomial x - 2")
    require(cbest[0] <= Fraction(1, 2) <= cbest[1], "tail graph dimension is exactly log_4 2 = 1/2")
    for n in range(1, 7):
        for digs in itertools.product((0, 1), repeat=n):
            xv = sum((Fraction(dg, ipow(4, i + 1)) for i, dg in enumerate(digs)), Fraction(0))
            yd = digits_of_fraction(xv + Fraction(1, 2), n, 4)
            require(yd[0] == 2 + digs[0] and list(yd[1:]) == list(digs[1:]), "y = x + 1/2: first digit 2 or 3, then y_j = x_j")
    print("critical case b=4, m=1, r=1/2, avoid {2,3} on both: strict graph is EMPTY, tail graph has dimension log_4 2 = 1/2")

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
    expected_zero = {(3, 0): [2, 5, 6, 8, 11, 14, 15, 17, 18, 23, 24, 26], (3, 1): [2, 5, 6, 8, 11, 14, 15, 18, 24, 26],
                     (3, 2): [2, 5, 6, 8, 11, 14, 15, 17, 18, 23, 24, 26], (4, 0): [], (4, 1): [2, 8], (4, 2): [2, 8], (4, 3): []}
    for b, ds, mmax in ((3, (0, 1, 2), 30), (4, (0, 1, 2, 3), 30)):
        for d in ds:
            zs = []
            line = []
            for m in range(2, mmax + 1):
                row = run(b, m, Fraction(0), [(d,)], [(d,)], "b=%d d=%d m=%d" % (b, d, m))
                if row["zero"]:
                    zs.append(m)
                elif m <= 8:
                    line.append("m=%d:%s" % (m, dec_hi(row["dim"][1], 3)))
            zero_cases[(b, d)] = zs
            require(zs == expected_zero[(b, d)], "zero-entropy multiplier list for b=%d d=%d matches the note" % (b, d))
            print("  b=%d d=%d  ZERO for m in %s ; dimension upper bounds for m<=8 otherwise: %s" % (b, d, zs, " ".join(line)))
    dims10 = []
    for b in (10,):
        for d in range(b):
            line = []
            for m in range(2, 9):
                row = run(b, m, Fraction(0), [(d,)], [(d,)], "b=%d d=%d m=%d" % (b, d, m))
                require(not row["zero"], "base 10: no zero-entropy case for m <= 8")
                require(row["dim"][0] > Fraction(89, 100) and row["dim"][1] <= Fraction(932, 1000),
                        "base 10 d=%d m=%d: 0.89 < dim <= 0.932 (exact integer power comparisons)" % (d, m))
                dims10.append(row["dim"])
                line.append("m=%d:%s" % (m, dec_hi(row["dim"][1], 3)))
            print("  b=10 d=%d  %s" % (d, "  ".join(line)))
    require(len(dims10) == 70, "70 base-10 cases")
    print("  b=10: all 70 cases (every digit d, every 2 <= m <= 8) satisfy 0.89 < dim <= 0.932 (no exclusion)")
    # the cases d in {0, 9}, m in {2, 5} have Perron radius (9 + sqrt 65)/2 > 8.531128, hence dimension > 0.931: "<= 0.931" is false
    for d in (0, 9):
        for m in (2, 5):
            graph, _ = carry_graph(10, m, Fraction(0), [(d,)], [(d,)])
            polys = sorted(tuple(pp) for pp, _ in dimension_from_blocks(graph, 10)[0])
            require(polys in ([(1, -9, 4)], [(1, -9, 4, 0, 0, 0)]), "b=10 d=%d m=%d: dominant polynomial is x^k (x^2 - 9x + 4)" % (d, m))
    r_lo = Fraction(8531128, 1000000)
    require(r_lo * r_lo - 9 * r_lo + 4 < 0 and r_lo > Fraction(9, 2), "(9 + sqrt 65)/2 > 8.531128")
    require(ipow(r_lo, 1000) > ipow(10, 931), "8.531128^1000 > 10^931, so the dimension of those four cases exceeds 0.931")
    print("  b=10, d in {0,9}, m in {2,5}: Perron radius (9+sqrt65)/2 > 8.531128, dimension > 0.931 (the bound 0.931 would be false)")
    key("zero_entropy_digit_cases", zero_cases)

    # the headline theorem: base 3, digit 1, multiplier 2
    row = run(3, 2, Fraction(0), [(1,)], [(1,)], "b=3 d=1 m=2")
    require(row["zero"], "x and 2x both missing digit 1 in base 3 forces eventual periodicity")
    words = sorted(set(c[0] for c in row["cycles"]))
    require(words == ["0", "2"], "the only cycles are the constant tails 000... and 222...")
    require(sorted(canon_pair(*c) for c in row["cycles"]) == [("0", "0"), ("2", "2")], "cycle label pairs 0/0 and 2/2")
    print("base 3, d=1, m=2: surviving cycles (x-word/y-word) = 0/0 and 2/2 => x in Z[1/3] (the 2/2 cycle is a formal "
          "non-canonical all-2 tail: a terminating rational)")
    # hand proof cross-check: digits eps_j + eps_{j+1} (eps in {0,1}, x digits 2 eps) avoid 1 iff eps constant
    for n in range(2, 14):
        for eps in itertools.product((0, 1), repeat=n):
            ok = all((eps[i] + eps[i + 1]) != 1 for i in range(n - 1))
            const = all(e == eps[0] for e in eps)
            require(ok == const, "eps_j + eps_{j+1} avoids 1 iff eps constant")
    print("hand proof: 2x has digits eps_j + eps_{j+1} for all j > N; avoiding 1 forces eps constant (exhaustive to length 13)")
    # exact growth rates of selected positive-entropy cases via the characteristic polynomial of the dominant SCC
    exact = []
    cases = (
        ("b=3, d=1, m=4", 3, 4, [(1,)], [1, -1, -1]),
        ("b=3, d=1, m=7", 3, 7, [(1,)], [1, -2, 1, 0, -1]),
        ("b=4, d=0, m=2", 4, 2, [(0,)], [1, -3, 1]),
        ("b=4, d=0, m=3", 4, 3, [(0,)], [1, -2, 0]),
        ("b=2, 11/11, m=5", 2, 5, [(1, 1)], [1, -1, 0, 0, -1]),
        ("b=2, 11/11, m=7", 2, 7, [(1, 1)], [1, 0, -1, -1, 0]),
    )
    for label, b, m, forb, poly in cases:
        graph, _ = carry_graph(b, m, Fraction(0), forb, forb)
        blocks, best = dimension_from_blocks(graph, b)
        require(blocks and all(pp == poly for pp, _ in blocks),
                "%s: every non-cyclic-simple SCC has the expected characteristic polynomial" % label)
        # root selection is rigorous: dimension_from_blocks used a Sturm count (exactly one real root in the Perron bracket)
        dl, dh = best
        res = analyse(graph, b)
        require(res["dim"][0] <= dh and dl <= res["dim"][1], "%s: root enclosure consistent with Collatz-Wielandt" % label)
        exact.append((label, poly, dec_lo(dl, 4), dec_hi(dh, 4)))
        print("  %-16s characteristic polynomial %-22s dimension in (%s, %s)" % (label, poly_text(poly), dec_lo(dl, 4), dec_hi(dh, 4)))
    key("exact_growth_rates", exact)
    # affine maps: x and x + r (tail graph over ALL phases in the forward orbit of r)
    print("Translation census (x and x + r both avoid digit d), base 3, d = 1:")
    trans_expected = {(1, 4): [1, 0, -2], (2, 5): [1, 0, 0, 0, -4], (1, 8): [1, 0, 0, 0, -2], (1, 10): [1, 0, 0, 0, -4],
                      (1, 3): [1, -2]}
    for rnum, rden in ((1, 2), (1, 4), (1, 3), (2, 5), (1, 8), (1, 10)):
        row = run(3, 1, Fraction(rnum, rden), [(1,)], [(1,)], "b=3 d=1 m=1 r=%d/%d" % (rnum, rden))
        if row["zero"]:
            require((rnum, rden) == (1, 2), "only r = 1/2 is zero entropy among the tested translations")
            require(sorted(canon_pair(*c) for c in row["cycles"]) == [("02", "20")], "r = 1/2: the cycle 0->1->0 with labels 0/2, 2/0")
            print("  r = %d/%d : ZERO (only eventually periodic x): tails (02)^inf or (20)^inf" % (rnum, rden))
        else:
            graph, _ = carry_graph(3, 1, Fraction(rnum, rden), [(1,)], [(1,)])
            blocks, best = dimension_from_blocks(graph, 3)
            polys = sorted(set(tuple(pp) for pp, _ in blocks))
            require(polys == [tuple(trans_expected[(rnum, rden)])], "r = %d/%d: dominant phase components have polynomial %s" %
                    (rnum, rden, trans_expected[(rnum, rden)]))
            print("  r = %d/%d : characteristic polynomial %s, dimension in (%s, %s)" %
                  (rnum, rden, poly_text(trans_expected[(rnum, rden)]), dec_lo(best[0], 4), dec_hi(best[1], 4)))
    # exact values (rho^k = c  =>  dimension = log_3(c)/k) and the correctly rounded decimal brackets
    require(ipow(2, 100) > ipow(3, 63) and ipow(2, 125) <= ipow(3, 79),
            "(1/2) log_3 2 lies in (0.315, 0.316]  [r = 1/4, 2/5, 1/10: polynomial x^2 - 2 or x^4 - 4]")
    require(ipow(2, 250) > ipow(3, 157) and ipow(2, 125) <= ipow(3, 79),
            "(1/4) log_3 2 lies in (0.157, 0.158]   [r = 1/8: polynomial x^4 - 2]")
    print("  exact: r in {1/4, 2/5, 1/10}: (1/2) log_3 2 in (0.315, 0.316];  r = 1/8: (1/4) log_3 2 in (0.157, 0.158];  "
          "r = 1/3: eventual phase 0, dimension log_3 2 (full)")
    # binary forbidden words
    print("Binary word-avoidance census (x avoids u, m x avoids v):")
    bin_rows = []
    for fx_, fy_, nm in (([(1, 1)], [(1, 1)], "11/11"), ([(0, 0)], [(0, 0)], "00/00"), ([(1, 1)], [(0, 0)], "11/00")):
        line = []
        for m in (3, 5, 7, 9):
            row = run(2, m, Fraction(0), fx_, fy_, "bin %s m=%d" % (nm, m))
            bin_rows.append((nm, m, row["zero"], dec_hi(row["dim"][1], 3)))
            line.append("m=%d:%s" % (m, "ZERO" if row["zero"] else dec_hi(row["dim"][1], 3)))
            if nm == "11/11" and m == 3:
                require(sorted(set(canon_pair(*c) for c in row["cycles"])) == [("0", "0"), ("01", "00")],
                        "11/11, m=3: cyclic pairs 0/0 and 01/00")
            if nm == "00/00" and m == 3:
                require(sorted(set(canon_pair(*c) for c in row["cycles"])) == [("01", "11"), ("1", "1")],
                        "00/00, m=3: cyclic pairs 1/1 and 01/11 (the all-1 output is a formal non-canonical tail)")
            if nm == "11/00" and m == 3:
                require(not row["zero"], "the mixed constraint 11/00 has positive entropy for m = 3")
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
                # close the path by the single edge (d_N, d_1): the result is an exact circulation (in = out at every vertex)
                closed = dict(pairs)
                closed[(s[-1], s[0])] = closed.get((s[-1], s[0]), 0) + 1
                for a in range(b):
                    require(sum(v for (x, y), v in closed.items() if x == a) == sum(v for (x, y), v in closed.items() if y == a),
                            "closing edge gives a circulation")
                # counts / N are within l1 distance exactly 1/N of the circulation; pair probabilities n/(N-1) within
                # total variation (half the l1 distance) at most 1/N of it
                require(sum(abs(Fraction(closed.get(k, 0) - pairs.get(k, 0), n)) for k in closed) == Fraction(1, n),
                        "counts/N: l1 distance exactly 1/N from the circulation")
                if n >= 2:
                    keys = set(closed) | set(pairs)
                    tv = sum(abs(Fraction(pairs.get(k, 0), n - 1) - Fraction(closed.get(k, 0), n)) for k in keys) * Fraction(1, 2)
                    require(tv <= Fraction(1, n), "pair probabilities n/(N-1): total variation at most 1/N from the circulation")
                cnt += 1
    print("flow conservation  out(a) - in(a) = [d_1=a] - [d_N=a]; closing edge gives a circulation within l1 1/N (counts/N) "
          "and total variation <= 1/N (pairs/(N-1)); verified on %d strings" % cnt)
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
    # divergence of the imbalance does not stop 00: the concatenation of 1^(j+2) 00, j = 1, 2, ..., has D_N -> infinity
    # (D_N >= J(J+1)/2 once N passes block J) and still contains 00 infinitely often (once per block)
    seq = []
    for j in range(1, 61):
        seq.extend([1] * (j + 2) + [0, 0])
    delta = 0
    deltas = []
    for t in seq:
        delta += 1 if t == 1 else -1
        deltas.append(delta)
    pos = 0
    for j in range(1, 61):
        pos += j + 4
        require(deltas[pos - 1] == j * (j + 1) // 2, "imbalance at the end of block j is j(j+1)/2")
        if j < 60:
            nxt = pos + j + 5
            require(min(deltas[pos - 1:nxt]) >= j * (j + 1) // 2, "imbalance never drops below j(j+1)/2 after block j")
    require(sum(1 for i in range(len(seq) - 1) if seq[i] == 0 and seq[i + 1] == 0) == 60, "one 00 per block")
    print("example: 1^(j+2) 00 concatenated for j = 1, 2, ...: D_N -> infinity although 00 occurs once per block")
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
                    value += dgt * ipow(b, i)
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
    unif = [Fraction(sum(ipow(a, j) for a in range(b)), b) for j in range(k + 1)]
    best = None
    best_vertex = None
    for supp in itertools.combinations(range(b), k + 1):
        mat = [[ipow(a, j) for a in supp] for j in range(k + 1)]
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
        mat = [[ipow(a, j) for j in range(k + 1)] for a in supp]
        rhs = [1 if a == d else 0 for a in supp]
        coef = solve_square(mat, rhs)
        if coef is None:
            continue
        feasible = True
        for a in range(b):
            pa = sum(coef[j] * ipow(a, j) for j in range(k + 1))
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
        pa = sum(dual_poly[j] * ipow(a, j) for j in range(k + 1))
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
                if v == 0:
                    # sharpness witness: a nonnegative rational probability vector with no digit d and the first k uniform moments
                    require(d not in vert and sum(vert.values()) == 1 and all(w > 0 for w in vert.values()),
                            "witness at k < k*: probability vector omitting the digit %d" % d)
                    for j in range(1, k + 1):
                        require(sum(w * ipow(a, j) for a, w in vert.items()) == Fraction(sum(ipow(a, j) for a in range(b)), b),
                                "witness matches uniform moment %d (b=%d d=%d k=%d)" % (j, b, d, k))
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
    # explicit worked certificates quoted in the note: exact equalities (the dual optimum is unique here)
    v, vert, poly = moment_lp(3, 1, 2)
    require(v == Fraction(1, 3) and poly == [Fraction(0), Fraction(2), Fraction(-1)], "base 3, d=1, k=2: p(a) = 2a - a^2, value 1/3")
    quoted = {(3, 0, 2): [Fraction(1), Fraction(-3, 2), Fraction(1, 2)], (3, 2, 2): [Fraction(0), Fraction(-1, 2), Fraction(1, 2)],
              (4, 0, 2): [Fraction(1), Fraction(-4, 3), Fraction(1, 3)],
              (4, 1, 3): [Fraction(0), Fraction(3), Fraction(-5, 2), Fraction(1, 2)],
              (10, 0, 4): [Fraction(1), Fraction(-133, 90), Fraction(149, 270), Fraction(-7, 90), Fraction(1, 270)]}
    for (bq, dq, kq), coeffs in quoted.items():
        vq, _, pq = moment_lp(bq, dq, kq)
        require(pq == coeffs, "dual polynomial quoted in the note for (b, d, k) = (%d, %d, %d)" % (bq, dq, kq))
    print("quoted dual polynomials of the note table reproduced exactly (all 17 are printed above)")
    # the prefix thresholds are exact, but not every subfamily of powers is necessary.  Base 10, digit 5, moments 2..9
    # WITHOUT the mean: p = L_5 - (9/10) L_3 (cardinal polynomials of degree 9 on {0..9}) has zero linear coefficient,
    # p <= [a = 5] at every digit and E_unif p = 1/100 > 0.
    cardinal = {}
    for a0 in (3, 5):
        coef = solve_square([[ipow(a, j) for j in range(10)] for a in range(10)], [1 if a == a0 else 0 for a in range(10)])
        cardinal[a0] = coef
    pcoef = [cardinal[5][j] - Fraction(9, 10) * cardinal[3][j] for j in range(10)]
    require(cardinal[5][1] == Fraction(126, 5) and cardinal[3][1] == Fraction(28), "linear coefficients of L_5 and L_3")
    require(pcoef[1] == 0, "L_5 - (9/10) L_3 has zero linear coefficient: moments 2..9 only")
    for a in range(10):
        require(sum(pcoef[j] * ipow(a, j) for j in range(10)) <= (1 if a == 5 else 0), "p <= [a = 5] on every digit")
    require(sum(pcoef[j] * Fraction(sum(ipow(a, j) for a in range(10)), 10) for j in range(10)) == Fraction(1, 100),
            "E_unif p = 1/100: moments 2..9 (without the mean) force a positive lower frequency of the digit 5")
    print("base 10, digit 5: moments 2..9 alone already force pi_5 >= 1/100 (prefix threshold k* = 9 is exact for PREFIXES only)")
    # explicit finite witnesses for the prefix thresholds k*-1 (primal vectors omitting the digit), reflection gives the rest
    witnesses = {
        (3, 0, 1): {1: Fraction(1)}, (3, 1, 1): {0: Fraction(1, 2), 2: Fraction(1, 2)},
        (4, 0, 1): {1: Fraction(1, 2), 2: Fraction(1, 2)}, (4, 1, 2): {0: Fraction(1, 3), 2: Fraction(1, 2), 3: Fraction(1, 6)},
        (10, 0, 3): {1: Fraction(2, 7), 2: Fraction(1, 9), 5: Fraction(5, 18), 8: Fraction(41, 126)},
        (10, 1, 5): {0: Fraction(131, 1050), 2: Fraction(39, 175), 3: Fraction(1, 10), 5: Fraction(9, 50), 7: Fraction(87, 350),
                     9: Fraction(13, 105)},
        (10, 2, 7): {0: Fraction(19, 200), 1: Fraction(27, 200), 3: Fraction(48, 200), 4: Fraction(6, 200), 5: Fraction(6, 200),
                     6: Fraction(48, 200), 8: Fraction(27, 200), 9: Fraction(19, 200)},
        (10, 3, 7): {0: Fraction(29, 280), 1: Fraction(21, 280), 2: Fraction(48, 280), 4: Fraction(42, 280), 5: Fraction(42, 280),
                     7: Fraction(48, 280), 8: Fraction(21, 280), 9: Fraction(29, 280)},
        (10, 4, 8): {0: Fraction(125, 1260), 1: Fraction(135, 1260), 2: Fraction(90, 1260), 3: Fraction(210, 1260),
                     5: Fraction(252, 1260), 6: Fraction(42, 1260), 7: Fraction(162, 1260), 8: Fraction(117, 1260),
                     9: Fraction(127, 1260)},
    }
    for (bw, dw, kw), wt in witnesses.items():
        for refl in (False, True):
            vec = {(bw - 1 - a if refl else a): w for a, w in wt.items()}
            dd = bw - 1 - dw if refl else dw
            require(dd not in vec and sum(vec.values()) == 1 and all(w > 0 for w in vec.values()),
                    "printed witness is a probability vector omitting the digit %d" % dd)
            for j in range(1, kw + 1):
                require(sum(w * ipow(a, j) for a, w in vec.items()) == Fraction(sum(ipow(a, j) for a in range(bw)), bw),
                        "printed witness (b=%d, d=%d, k=%d, reflected=%s) matches uniform moment %d" % (bw, dw, kw, refl, j))
    print("printed primal witnesses at k = k*-1 (and their reflections) reproduced exactly")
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
    require(pi_vec[1] == lower and eta1 == 0 and eta2 == Fraction(47, 150),
            "robust Farkas bound is ATTAINED by the perturbed measure: p touches the indicator at all three digits")
    print("robust form check: pi_1 = 1/50 = 1/3 - 2*eta_1 - eta_2 = %s exactly (eta_1 = 0, eta_2 = 47/150)" % lower)


# ---------------------------------------------------------------------------------------------
# S7. power radix: aligned versus overlapping occurrences
# ---------------------------------------------------------------------------------------------

def offset_identity_check(b, k, nblocks, lengths):
    """Exhaustive check on all b-strings of k*nblocks digits, for ALL words of each given length at once
    (dictionaries of word counts): for every offset j in 0..k-1 the occurrences at positions = j (mod k) are
    counted a second way, through the base-B digits (B = b^k): the window of ceil((j+L)/k) consecutive B-digits is
    decoded back to b-digits and the word is read off at offset j.  The two word-count tables must agree for every
    word, and the k offset classes must add up to the overlapping count.
    Returns (number of (string, word-length) pairs, number of strings)."""
    big = ipow(b, k)
    pairs = 0
    strings = 0
    for digs in itertools.product(range(b), repeat=k * nblocks):
        strings += 1
        bd = []
        for i in range(nblocks):
            v = 0
            for t in range(k):
                v = v * b + digs[i * k + t]
            bd.append(v)
        require(all(0 <= v < big for v in bd), "B-digits lie in 0..B-1")
        for length in lengths:
            span_of = {}
            total = {}
            parts = {}
            for p in range(0, k * nblocks - length + 1):
                wd = tuple(digs[p:p + length])
                total[wd] = total.get(wd, 0) + 1
            for j in range(k):
                direct = {}
                via_blocks = {}
                span = (j + length + k - 1) // k
                for p in range(j, k * nblocks - length + 1, k):
                    wd = tuple(digs[p:p + length])
                    direct[wd] = direct.get(wd, 0) + 1
                    i = p // k
                    rebuilt = []
                    for v in bd[i:i + span]:
                        chunk = []
                        for _ in range(k):
                            chunk.append(v % b)
                            v //= b
                        rebuilt.extend(reversed(chunk))
                    wb = tuple(rebuilt[j:j + length])
                    via_blocks[wb] = via_blocks.get(wb, 0) + 1
                span_of[j] = span
                require(direct == via_blocks, "offset-j word counts equal the counts of decoded B-windows (span %d)" % span)
                for wd, cnt in direct.items():
                    parts[wd] = parts.get(wd, 0) + cnt
            require(parts == total, "overlapping word counts = sum over the k offset classes")
            pairs += 1
    return pairs, strings


def section_S7():
    banner("S7. Power radix B = b^k: aligned and overlapping occurrences")
    cnt = 0
    nstr = 0
    for b, k, nblocks in ((2, 2, 7), (2, 3, 5), (3, 2, 4)):
        c1, n1 = offset_identity_check(b, k, nblocks, (1, 2, 3))
        cnt += c1
        nstr += n1
    print("offset decomposition  C_w = sum_j C_w^(offset j)  and decoding of B-windows verified on %d (string, word-length) pairs "
          "= %d strings x 3 word lengths" % (cnt, nstr))
    # long words: the B-window has ceil((j+L)/k) B-digits, which exceeds two once L > k + 1 (e.g. k=2, j=1, L=4: three)
    require((1 + 4 + 2 - 1) // 2 == 3 and (0 + 2 + 2 - 1) // 2 == 1 and (1 + 2 + 2 - 1) // 2 == 2, "window spans: k=2, (j,L) = (1,4), (0,2), (1,2)")
    long_cnt = 0
    for b, k, nblocks, lengths in ((2, 2, 6, (4, 5, 6)), (2, 3, 5, (4, 5, 6, 7)), (3, 2, 4, (4, 5)), (2, 4, 4, (5, 6, 9))):
        c1, n1 = offset_identity_check(b, k, nblocks, lengths)
        long_cnt += c1
    print("long words (L > k + 1, windows of 3 or more B-digits) verified on %d (string, word-length) pairs" % long_cnt)
    # digit d of base b is avoided  <=>  the B-digit lies in the complement of S^d, a set of size (b-1)^k
    for b, k in ((2, 3), (3, 2), (10, 2)):
        big = ipow(b, k)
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
            require(good == ipow(b - 1, k), "B-digits containing no b-digit d number (b-1)^k")
    print("B-digits free of the b-digit d: exactly (b-1)^k   (b,k) in {(2,3),(3,2),(10,2)}")
    # dimension: avoiding one B-digit is weaker than avoiding one b-digit
    for b, k in ((2, 2), (3, 2), (10, 2), (10, 3)):
        big = ipow(b, k)
        # dim_B-digit = log(B-1)/log B  vs  dim_b-digit = log(b-1)/log b ; compare  (B-1)^(b) vs (b-1)^(b k)... use exact cross-multiplication
        # log(B-1)/ (k log b) > log(b-1)/log b  <=>  B-1 > (b-1)^k
        require(big - 1 > ipow(b - 1, k), "avoiding a single B-digit has larger dimension than avoiding a b-digit")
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


def lambda_m(a, digit, m, n_prefix):
    """Lambda_m(N): number of positions <= N lying in maximal runs of `digit` of length >= m in the (longer) string a."""
    total = 0
    for (i, j) in maximal_runs(a, digit):
        if j - i >= m:
            total += max(0, min(j, n_prefix) - i)
    return total


def sparse_bounds_hold(a, r, b, m, n_prefix):
    """Both bounds of Theorem 4.5 for the prefix N = n_prefix of the (finite stand-in for the infinite) A = a, R = r.
    The addition is carried out on the whole string, so carries from beyond N enter the prefix; runs are those of the
    whole string, so a run may be clipped by N.  Returns (first bound ok, second bound ok, second bound without +m-1 ok)."""
    x, c = add_digits(a, r, b)
    delta = sum(1 for k in range(n_prefix) if x[k] != a[k])
    support = sum(1 for k in range(n_prefix) if r[k] != 0)
    lam = lambda_m(a, b - 1, m, n_prefix)
    occm = occ(a[:n_prefix], (b - 1,) * m)
    return delta <= (m + 1) * support + lam + m, lam <= m * occm + (m - 1), lam <= m * occm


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
            require(aval + rval == c[0] * ipow(b, n) + xval, "digitwise carry addition equals integer addition")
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
    # (2) Theorem 4.5, prefix version:  |Delta_N| <= (m+1)|P_N| + Lambda_m(N) + m   and   Lambda_m(N) <= m occ_N((b-1)^m) + (m-1),
    # where Lambda_m(N) counts positions <= N in maximal runs (of the infinite A) of length >= m, so a run clipped by N counts.
    # The finite string stands for A followed by zeros: carries from beyond the prefix and clipped runs are both exercised.
    # (2a) exhaustive on all (a, r) pairs: b = 2, n <= 7 and b = 3, n <= 4, every prefix N and every m <= 4
    exh = 0
    for b, nmax in ((2, 7), (3, 4)):
        for n in range(1, nmax + 1):
            for a in itertools.product(range(b), repeat=n):
                for r in itertools.product(range(b), repeat=n):
                    for n_prefix in range(1, n + 1):
                        for m in range(1, 5):
                            ok1, ok2, _ = sparse_bounds_hold(list(a), list(r), b, m, n_prefix)
                            require(ok1, "|Delta_N| <= (m+1)|P_N| + Lambda_m(N) + m")
                            require(ok2, "Lambda_m(N) <= m occ_N((b-1)^m) + (m-1)")
                            exh += 1
    print("Theorem 4.5 prefix bounds verified exhaustively on %d (a, r, N, m) instances (b=2: n<=7; b=3: n<=4)" % exh)
    # (2b) the clipped run defeats the bound without the additive m-1: A = 0 (b-1)^m 0 ..., N = 2
    for b in (2, 3, 10):
        for m in (2, 3):
            a = [0] + [b - 1] * m + [0, 0]
            ok1, ok2, ok2_old = sparse_bounds_hold(a, [0] * len(a), b, m, 2)
            require(lambda_m(a, b - 1, m, 2) == 1 and occ(a[:2], (b - 1,) * m) == 0, "clipped run contributes 1 to Lambda_m(2), no complete word")
            require(ok1 and ok2 and not ok2_old, "second bound needs + (m-1): the old form 'Lambda_m <= m occ' fails here")
    print("clipped-run counterexample: A = 0 (b-1)^m 0..., N = 2: Lambda_m(2) = 1 > m * 0, repaired bound holds with + (m-1)")
    # (2c) adversarial random instances with planted runs and units at run ends, every prefix N
    worst = []
    for b in (2, 3, 10):
        for trial in range(120):
            n = 60
            a = [rng.below(b) for _ in range(n)]
            for _ in range(4):
                s0 = rng.below(n - 8)
                ln = 3 + rng.below(6)
                for t in range(s0, min(n, s0 + ln)):
                    a[t] = b - 1
            r = [0] * n
            for (i, j) in maximal_runs(a, b - 1):
                if rng.below(2) == 0 and j < n:
                    r[j - 1] = 1  # unit added at the right end of a run of b-1 digits
            for _ in range(3):
                r[rng.below(n)] = 1 + rng.below(b - 1)
            for n_prefix in range(1, n + 1):
                for m in range(1, 7):
                    ok1, ok2, _ = sparse_bounds_hold(a, r, b, m, n_prefix)
                    require(ok1 and ok2, "Theorem 4.5 prefix bounds on an adversarial instance")
            worst.append(n)
    print("Theorem 4.5 prefix bounds verified on %d adversarial instances x every prefix N x m <= 6" % len(worst))
    # (2d) the same run estimate for ZERO runs of a binary string (used in the tail estimate of Theorem 4.6(b))
    for trial in range(200):
        a = [rng.below(2) for _ in range(60)]
        for n_prefix in range(1, 61):
            for m in range(1, 6):
                lam0 = lambda_m(a, 0, m, n_prefix)
                require(lam0 <= m * occ(a[:n_prefix], (0,) * m) + (m - 1), "Lambda_m^(0)(N) <= m occ_N(0^m) + (m-1) for zero runs")
    print("zero-run estimate Lambda_m^(0)(N) <= m occ_N(0^m) + (m-1) verified on 200 random binary strings x every prefix")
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
    # d = b-1: the replacement b-1 -> b-2 is a SUBTRACTION without borrows (a signed perturbation, modulo 1); adding the same
    # unit pattern instead would carry.  Changed-position density is again exactly f_A(b-1).
    a9 = [rng.below(10) for _ in range(n)]
    rp = [1 if t == 9 else 0 for t in a9]
    xs = [t - 1 if t == 9 else t for t in a9]

    def ival(ds):
        return sum((dg * ipow(10, len(ds) - 1 - i) for i, dg in enumerate(ds)), 0)

    require(ival(a9) - ival(rp) == ival(xs) and 9 not in xs, "d = b-1: A - R' with no borrows removes the digit 9")
    require(sum(1 for k in range(n) if xs[k] != a9[k]) == occ(a9, (9,)), "changed positions = occurrences of 9")
    xp, cp = add_digits(a9, rp, 10)
    require(any(cc for cc in cp[1:]) or occ(a9, (9,)) == 0, "adding the same pattern instead of subtracting it carries")
    print("digit b-1 = 9: subtracting the support indicator removes it with no borrow, |Delta| = #9 (signed perturbation mod 1)")
    # support density is NOT the right measure: decimal A, aligned pairs, digit 3 (note, Counterexample 4.7').
    # On every aligned pair 33 put the remainder pair 07 (33 + 07 = 40); on every other 3 put a 1 at that position.
    m_pairs = 2000
    ap = [rng.below(10) for _ in range(2 * m_pairs)]
    rr = [0] * (2 * m_pairs)
    for q in range(m_pairs):
        u, v = ap[2 * q], ap[2 * q + 1]
        if (u, v) == (3, 3):
            rr[2 * q], rr[2 * q + 1] = 0, 7
        elif u == 3:
            rr[2 * q] = 1
        elif v == 3:
            rr[2 * q + 1] = 1
    xx, cc2 = add_digits(ap, rr, 10)
    for q in range(m_pairs):
        pair_val = 10 * ap[2 * q] + ap[2 * q + 1]
        rem_val = 10 * rr[2 * q] + rr[2 * q + 1]
        require(pair_val + rem_val < 100 and 10 * xx[2 * q] + xx[2 * q + 1] == pair_val + rem_val,
                "pair sums stay below 100: no carry across pairs")
    n3 = occ(ap, (3,))
    n33 = sum(1 for q in range(m_pairs) if (ap[2 * q], ap[2 * q + 1]) == (3, 3))
    supp3 = sum(1 for t in rr if t)
    chg3 = sum(1 for k in range(2 * m_pairs) if xx[k] != ap[k])
    require(3 not in xx and chg3 == n3 and supp3 == n3 - n33 and n33 > 0 and supp3 < n3,
            "all threes disappear; changed positions = #3 but |supp R| = #3 - #(aligned 33) < #3")
    print("support is not the right measure: %d threes, %d aligned 33 pairs; x has no 3, |Delta| = %d, |supp R| = %d (< %d)" %
          (n3, n33, chg3, supp3, chg3))
    # the remainder of Counterexample 4.7 is as small as we like once the first digits of A avoid d
    a_head = [4, 4, 4] + [rng.below(10) for _ in range(40)]
    r_head = [1 if t == 3 else 0 for t in a_head]
    require(ival(r_head) < ipow(10, 40), "R < b^-3 as a real number when the first 3 digits of A avoid d")
    print("remainder magnitude: with a d-free prefix of J digits, R < b^-J (a fixed prefix does not affect normality)")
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
            # the optimum is attained by flipping every second zero of each run, which creates no new 00
            flipped = list(s)
            for (i, j) in runs:
                for pos in range(i + 1, j, 2):
                    flipped[pos] = 1
            require(all(not (flipped[i] == 0 and flipped[i + 1] == 0) for i in range(n - 1)) and
                    sum(1 for i in range(n) if flipped[i] != s[i]) == best, "flipping every second zero attains the optimum")
    print("kill cost: min Hamming distance to 00-free words = sum over zero-runs of floor(length/2)  (all strings, n <= 12)")
    x4 = Fraction(1, 4)
    for jj in range(1, 41):
        partial = sum(Fraction(3 * j, ipow(2, 2 * j + 3)) for j in range(1, jj + 1))
        closed = Fraction(1, 6) - Fraction(2, 3) * ipow(x4, jj + 1) * ((jj + 1) - jj * x4)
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
    require(min(mid) == Fraction(2, 5) and mid.index(min(mid)) + 21 == 25,
            "after position 20 the prefix frequency of the digit 9 has minimum exactly 2/5, attained at position 25")
    for i in range(1, nblocks + 1):
        require(prefix_counts[i - 1] == (ipow(i + 1, 2), i * (i + 1) // 2), "prefix through block i has length (i+1)^2 and i(i+1)/2 nines")
        require(Fraction(i * (i + 1) // 2, ipow(i + 1, 2)) == Fraction(i, 2 * (i + 1)), "block-end frequency i/(2(i+1))")
        if i >= 4:
            require(Fraction(i, 2 * (i + 1)) >= Fraction(2, 5), "block-end frequencies are at least 2/5 from block 4 on")
    print("sparse R: %d nonzero digits among %d positions, f_A(9) >= %s at every prefix of length >= 21 (min attained at 25), "
          "but x has NO digit 9" % (nz, len(a), min(mid)))
    key("sparse_carry_example", (nz, len(a), str(min(mid))))


# ---------------------------------------------------------------------------------------------
# S9. classical constants: exact digits and finite measurements
# ---------------------------------------------------------------------------------------------

def to_digits(n, base, count):
    chunk_exp = 12
    chunk = ipow(base, chunk_exp)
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


def fixed_point(name, base, m_digits, mult=1):
    """(integer part, fractional digits) of mult * (classical constant); rigorous error control, guard digits."""
    guard = 30
    scale = ipow(base, m_digits + guard)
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
    val = mult * val
    err = mult * err + mult  # the true value lies in [val - err, val + err + 1] before scaling; scaling by mult is conservative
    lo = (val - err) // ipow(base, guard)
    hi = (val + err + 1) // ipow(base, guard)
    require(lo == hi, "guard digits determine floor(x * base^M) unambiguously for %s in base %d" % (name, base))
    ipart = lo // ipow(base, m_digits)
    frac = lo % ipow(base, m_digits)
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
        # also the ternary digits of {2 alpha}, computed independently with the same guard-digit control
        _, d2 = fixed_point(name, 3, 120, mult=2)
        require(any(t == 1 for t in d2[:60]), "2 * %s has the ternary digit 1 within 60 digits" % name)
        _, d1 = fixed_point(name, 3, 120)
        require(d1[:60] == s[:60], "%s: the 120-digit ternary expansion agrees with the 3000-digit one" % name)
    print("(finite) every constant, and its double, shows the ternary digit 1 in its first 60 ternary digits; "
          "asymptotics are not inferred (at least one of alpha, 2 alpha has it infinitely often is Corollary 2.4', a theorem)")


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
