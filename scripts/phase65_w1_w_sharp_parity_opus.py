#!/usr/bin/env python3
"""Phase 65 Wave I, Team W (Opus): the sharp parity law above the threshold.

Hostile exact audit of Appendix D of the Phase 65 brief (candidate resolution of Phase 64
Question 4.4) for even bases b = 2m >= 4.  Companion note:
notes/phase65/w1-w-sharp-parity-opus.md.

Evidence label of every check below: Finite certificate (exact int/Fraction arithmetic).
The infinite statements (the lower bound for all invariant measures, the Banach fixed
point, invariance of the limit measure, the asymptotic inversion, the G-form bound) are
paper proofs in the note.  This program checks finite assertions only.

Sections
  0. AST self-audit: no float/complex literal or constructor, no ast.Div, no assert,
     no negative literal exponent, allowed imports only, LF-only source.
  1. Appendix E3 of the brief replayed exactly (division-free rewrite): 285 cases,
     2660 A-knots, 16471 vertex visits.
  2. Hostile extension.  For edge-case parameters (b = 4 first; t just below, at and
     just above b^-2, b^-3, b^-4, ...) three distinct point-selection methods sharing
     Construction.windows: (a) strip vertices, (b) the full line arrangement (all
     pairwise intersections in the state polygon), (c) explicit probes perturbing
     u-knots and r by +/- eps with admissible horizontal cuts.  Tightness report.
     The closed endpoint t = b^-2 (strips and arrangements).
  3. Exact piecewise-linear iterates T^n(id): gluing, monotonicity, endpoints, cone
     h <= M <= id, contraction 2/b, sampled operator tail identity against the
     previous iterate, cell masses, parity p, discrepancy <= d.
  4. Exact values of the fixed point M* on b-adic grids (finite recursion from M*(0)=0,
     M*(1)=1): full specified grid scan for cone/monotonicity/discrepancy enclosures,
     cross-checked against iterates at stride max(1, N // 4096); G-form parity identity
     on exact data.
  5. Lower-bound functions S, Phi, Psi: piecewise formulas, the periodic correction,
     monotonicity, the exact range of delta, exact inverses and the sandwich, kappa
     constants, and the finite-N truncation of the kernel-verified chain.
  6. The G-form sharpened lower bound Phi~ (exact maximization and closed-form check),
     compared with Phi and Psi.
  7. Three exact Markov certificates for b = 4 (delta ~ 1/5, 1/10, 1/20): invariant
     measures (order-5 and order-6 Markov, built from exactly balanced integer K-word
     flows) with unequal cell masses.  All three strictly beat the nominal upper bound
     t = Psi^-1(delta) on excess D - Pi/4 (and nominal discrepancy d = Pi/4 + t):
     eta <= eta_up < Psi^-1(delta), with Psi(eta_up) < delta checked exactly.
     Exact comparison against the actual Appendix D measure mu_t at matching exact
     t = Psi^-1(delta): A and C strictly beat mu_t; B strictly loses to mu_t.

Run:  python -I -B scripts/phase65_w1_w_sharp_parity_opus.py
      python -I -B -O scripts/phase65_w1_w_sharp_parity_opus.py
Both must exit 0 with empty stderr and byte-identical stdout (written as LF bytes).
No `assert` is used, so -O removes no check.
"""

import ast
import sys
from bisect import bisect_left, bisect_right
from fractions import Fraction as F
from itertools import product

ROWS = []
COUNTS = {}


def out(line):
    ROWS.append(line)


def flush_rows():
    sys.stdout.buffer.write(("\n".join(ROWS) + "\n").encode("ascii"))
    sys.stdout.buffer.flush()


def check(cond, label):
    """Record a check; abort with exit status 1 on failure (never stripped by -O)."""
    if not cond:
        ROWS.append("FAIL: " + label)
        flush_rows()
        raise SystemExit(1)
    key = label.split(":")[0]
    COUNTS[key] = COUNTS.get(key, 0) + 1


def div(a, c):
    """Exact rational quotient a/c (the program never uses the / operator)."""
    return F(a, c)


def rat(x):
    check(isinstance(x, (int, F)) and not isinstance(x, bool), "TYPE: exact rational")
    return x


def fmt(x, k=6, up=False):
    """Exact decimal rounding of a rational: downward by default, upward if up=True."""
    x = F(x)
    s = 10 ** k
    n = x.numerator * s
    if up:
        q = -((-n) // x.denominator)
    else:
        q = n // x.denominator
    sign = "-" if q < 0 else ""
    q = abs(q)
    return "%s%d.%0*d" % (sign, q // s, k, q % s)


def sfrac(x):
    x = F(x)
    s = "%d/%d" % (x.numerator, x.denominator)
    return s if len(s) <= 40 else "~" + fmt(x, 12)


# ---------------------------------------------------------------------------------------
# Section 0: AST self-audit
# ---------------------------------------------------------------------------------------

ALLOWED_IMPORTS = {"ast", "sys", "bisect", "fractions", "itertools"}
BANNED_NAMES = {"float", "complex", "round", "pow", "math", "cmath", "decimal", "random",
                "numpy", "eval", "exec"}
BANNED_ATTRS = {"real", "imag", "fromhex", "hex", "from_float", "from_decimal",
                "limit_denominator", "__float__", "__complex__", "__truediv__", "sqrt",
                "log", "exp", "isqrt"}


def ast_audit():
    with open(__file__, "rb") as fh:
        src = fh.read()
    check(b"\r" not in src, "S0: LF-only source (zero CR bytes)")
    tree = ast.parse(src)
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        check(not isinstance(node, (ast.Div, ast.Assert)), "S0: no ast.Div and no assert")
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in ("float", "complex"), "S0: no float/complex literal")
        if isinstance(node, ast.Name):
            check(node.id not in BANNED_NAMES, "S0: no float-bearing name")
        if isinstance(node, ast.Attribute):
            check(node.attr not in BANNED_ATTRS, "S0: no float-bearing attribute")
        if isinstance(node, ast.Import):
            check(all(a.name in ALLOWED_IMPORTS for a in node.names), "S0: allowed imports")
        if isinstance(node, ast.ImportFrom):
            check(node.module in ALLOWED_IMPORTS, "S0: allowed imports")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            rt = node.right
            neg = isinstance(rt, ast.UnaryOp) and isinstance(rt.op, ast.USub)
            check(not neg, "S0: no negative literal exponent")
    return nodes


# ---------------------------------------------------------------------------------------
# Section 1: Appendix E3 replay (same logic, same counting, division-free)
# ---------------------------------------------------------------------------------------

def e3_replay():
    count = [0, 0, 0]

    def e3check(cond):
        check(cond, "S1: E3 assertion")

    def trial(b, t):
        m = b // 2
        P = F(m - 1, b - 1)
        r = F(1, b)

        def f(u):
            v = div(u, b)
            a = F(0)
            while v > t:
                a += m * (v - t)
                v = div(v, b)
            return a
        z0 = f(r)
        p = 1 - b * z0 - b * t
        d = div(p, b) + t
        L = p - d
        T = F(0)
        x = r * r
        while x > t:
            T += t
            x = div(x, b)
        T += div(x * b, b - 1)
        e3check(p - P == b * m * T - b * t and P < p < 1 - r and r - d == z0)
        e3check(0 < z0 < L and L + 1 - p <= 1)
        knots = {F(0), r}
        x = b * t
        while x < r:
            knots.add(x)
            x *= b
        pairs = sorted(set((f(u), b * f(div(u, b))) for u in knots))
        e3check(pairs[0] == (0, 0) and pairs[-1][0] == z0)
        for (a, x), (c, y) in zip(pairs, pairs[1:]):
            e3check(c > a and 0 <= y - x <= c - a)
        gap = z0 - pairs[-1][1]
        e3check(0 <= gap <= p)
        pairs.extend([(gap + 1 - p, 1 - p), (F(1), 1 - p)])
        pairs = sorted(set(pairs))

        def A(z):
            for (a, x), (c, y) in zip(pairs, pairs[1:]):
                if a <= z <= c:
                    return x + div((z - a) * (y - x), c - a)
            check(False, "S1: A outside [0,1]")

        def O(z):
            return min(1 - p, max(0, z - L))

        def E(z):
            return div(b * z - A(z) - (m - 1) * O(z), m)
        cuts = {a for a, x in pairs} | {L, L + 1 - p}
        e3check(A(1) == O(1) == 1 - p and E(1) == 1 + p)
        mesh = sorted(knots | {min(F(1), u * b) for u in knots} | {F(1)})

        def lo(u):
            return max(f(u), u - d)
        for a, c in zip(mesh, mesh[1:]):
            pts = {a, c}
            x, y = lo(a), lo(c)
            for z in cuts:
                if a < z < c:
                    pts.add(z)
                if x < z < y:
                    pts.add(a + div((c - a) * (z - x), y - x))
            for u in pts:
                for z in {lo(u), u} | {v for v in cuts if lo(u) <= v <= u}:
                    # E3 checks the brief's weaker u - b*d <= A, O <= u bounds (S2 checks stronger W1-W6)
                    e3check(u - b * d <= A(z) <= u and u - b * d <= O(z) <= u)
                    e3check(u - b * t <= E(z) <= u + p)
                    e3check(A(z) >= b * f(div(u, b)))
                    e3check(A(z) + (m - 1) * O(z) + m * E(z) == b * z)
                    count[2] += 1
        count[0] += 1
        count[1] += len(pairs)

    for b, (s, k) in product(range(4, 42, 2), product([F(1), F(3, 2), F(1, 2)], [3, 4, 6, 10, 17])):
        t = div(s, F(b ** k))
        trial(b, t)
    return count


# ---------------------------------------------------------------------------------------
# Lower-bound functions (Section 5 uses them; the construction needs S)
# ---------------------------------------------------------------------------------------

def S_exact(b, t):
    """S(t) = sum_{n>=1} min(b^(-n-1), t) for rational t > 0, summed exactly."""
    check(t > 0, "S5: S argument positive")
    s = F(0)
    a = F(1, b * b)
    while a > t:
        s += t
        a = div(a, b)
    return s + div(a * b, b - 1)


def Phi_b(b, t):
    m = b // 2
    return b * (m - 1) * t + b * m * S_exact(b, t)


def Psi_b(b, t):
    m = b // 2
    return b * m * S_exact(b, t) - b * t


def S_slope_right(b, s):
    """Right derivative of S at s >= 0: #{n >= 1 : b^(-n-1) > s} (s > 0)."""
    k = 0
    a = F(1, b * b)
    while a > s:
        k += 1
        a = div(a, b)
    return k


# ---------------------------------------------------------------------------------------
# The Appendix D construction for one parameter pair (b, t)
# ---------------------------------------------------------------------------------------

class Construction:
    def __init__(self, b, t, closed_endpoint=False):
        check(b % 2 == 0 and b >= 4, "C: even base >= 4")
        rat(t)
        m = b // 2
        self.b, self.m, self.t = b, m, t
        self.P = F(m - 1, b - 1)
        self.r = F(1, b)
        self.c = F(m, b - 1)
        if closed_endpoint:
            check(t == F(1, b * b), "C: closed endpoint t = b^-2")
        else:
            check(0 < t < F(1, b * b), "C: 0 < t < b^-2")
        self.S = S_exact(b, t)
        self.p = self.P + b * m * self.S - b * t                  # P + Psi(t)
        self.d = div(self.p, b) + t
        self.L = self.p - self.d
        r, p, d, L = self.r, self.p, self.d, self.L
        self.z0 = self.f(r)
        check(self.z0 == r - d, "C: f(r) = r - d")
        check(self.z0 == div(self.c, b) - m * self.S, "C: f(r) = c/b - m S(t)")
        if closed_endpoint:
            check(self.P < p == 1 - r, "C: p = 1 - r at the closed endpoint")
        else:
            check(self.P < p < 1 - r, "C: P < p < 1 - r")
        check(self.P > r, "C: P > r")
        check(L + 1 - p == 1 - d, "C: L + 1 - p = 1 - d")
        if closed_endpoint:
            check(self.z0 == 0 < L, "C: z0 = 0 < L at the closed endpoint")
        else:
            check(0 < self.z0 < L, "C: 0 < z0 < L")
        check(L < 1 - d < 1, "C: L < 1 - d < 1")
        # knots of f on [0,1]: u = b^k t (k >= 1) up to 1
        fk = []
        x = b * t
        while x <= 1:
            fk.append(x)
            x = x * b
        self.fknots = fk
        # slopes of f are in [0, c): check on every piece of [0,1]
        um = sorted({F(0), r, F(1)} | set(fk))
        self.umesh = um
        for a, c2 in zip(um, um[1:]):
            dv = self.f(c2) - self.f(a)
            check(0 <= dv < self.c * (c2 - a), "C: f nondecreasing with slope < c")
        # recursion b f(u) = m (u - bt)_+ + b f(u/b) on the mesh and its b-multiples
        for u in um:
            check(b * self.f(u) == m * max(F(0), u - b * t) + b * self.f(div(u, b)),
                  "C: recursion of f")
        # h = f on [0,r], u - d on [r,1]
        for u in um:
            if u <= r:
                check(self.f(u) >= u - d, "C: f >= u - d on [0,r]")
            else:
                check(self.f(u) < u - d, "C: f < u - d on (r,1]")
        # the A graph on [0, z0]
        kr = sorted({F(0), r} | {x for x in fk if x < r})
        for u in kr:
            if u <= b * t:
                check(self.f(u) == 0 and self.f(div(u, b)) == 0, "C: flat segment collapses to (0,0)")
        pairs = sorted(set((self.f(u), b * self.f(div(u, b))) for u in kr))
        check(pairs[0] == (0, 0), "C: A(0) = 0")
        check(pairs[-1][0] == self.z0, "C: last graph knot at z0")
        for (a, x), (c2, y) in zip(pairs, pairs[1:]):
            check(c2 > a, "C: A single-valued (strictly increasing z on the graph)")
            check(0 <= y - x <= c2 - a, "C: A slope in [0,1] on [0,z0]")
        # graph slopes equal b - m/f' : (y - x) f' = b(c-a)f' - m(c-a)... check via u-pieces
        for ua, uc in zip(kr, kr[1:]):
            fa, fc = self.f(ua), self.f(uc)
            if fc > fa:
                fp = div(fc - fa, uc - ua)
                Aa, Ac = b * self.f(div(ua, b)), b * self.f(div(uc, b))
                check(Ac - Aa == (b - div(m, fp)) * (fc - fa), "C: dA/dz = b - m/f'")
                check(F(1, 2) <= fp < self.c, "C: f' in [1/2, c) on nonflat pieces of [0,r]")
        Az0 = pairs[-1][1]
        self.g = self.z0 - Az0
        check(0 <= self.g <= self.z0 < p, "C: 0 <= g <= z0 < p")
        check(Az0 <= self.z0 < 1 - p, "C: cap inactive at the join z0")
        zc = self.g + 1 - p
        check(self.z0 < zc < 1, "C: cap knot g + 1 - p inside (z0, 1)")
        pairs.append((zc, 1 - p))
        pairs.append((F(1), 1 - p))
        self.Az = [a for a, _ in pairs]
        self.Av = [v for _, v in pairs]
        self.Aknots = len(pairs)
        zcuts = sorted(set(self.Az) | {L, 1 - d, F(0), F(1)})
        self.zcuts = zcuts
        self.Ozk = [F(0), L, 1 - d, F(1)]
        # terminal values, zeros, slopes, monotonicity of E - id, sum identity at knots
        check(self.A(F(1)) == 1 - p and self.O(F(1)) == 1 - p and self.E(F(1)) == 1 + p,
              "C: terminal values 1-p, 1-p, 1+p")
        check(self.A(F(0)) == 0 and self.O(F(0)) == 0 and self.E(F(0)) == 0, "C: zero at 0")
        for a, c2 in zip(zcuts, zcuts[1:]):
            dz = c2 - a
            dA, dO, dE = self.A(c2) - self.A(a), self.O(c2) - self.O(a), self.E(c2) - self.E(a)
            check(0 <= dA <= dz and 0 <= dO <= dz, "C: A, O nondecreasing and 1-Lipschitz")
            check(dz <= dE <= 2 * dz, "C: E slopes in [1,2]")
            check(dA + (m - 1) * dO + m * dE == b * dz, "C: sum identity on pieces")
        # E(f(u)) = (u - bt)_+ and O(f(u)) = 0 on [0, r]
        for u in kr:
            check(self.E(self.f(u)) == max(F(0), u - b * t), "C: E(f(u)) = (u - bt)_+")
            check(self.O(self.f(u)) == 0, "C: O(f(u)) = 0 for u <= r")
        check(self.E(self.z0) == r - b * t, "C: E(z0) = r - bt")

    # -- functions ------------------------------------------------------------------
    def f(self, u):
        b, m, t = self.b, self.m, self.t
        v = div(u, b)
        a = F(0)
        while v > t:
            a += m * (v - t)
            v = div(v, b)
        return a

    def h(self, u):
        return self.f(u) if u <= self.r else u - self.d

    def A(self, z):
        Az, Av = self.Az, self.Av
        i = bisect_right(Az, z) - 1
        if i >= len(Az) - 1:
            i = len(Az) - 2
        if i < 0:
            i = 0
        a, c2 = Az[i], Az[i + 1]
        return Av[i] + div((z - a) * (Av[i + 1] - Av[i]), c2 - a)

    def O(self, z):
        return min(1 - self.p, max(F(0), z - self.L))

    def E(self, z):
        return div(self.b * z - self.A(z) - (self.m - 1) * self.O(z), self.m)

    def branch(self, j):
        if j == 0:
            return self.A, self.Az
        if j % 2 == 0:
            return self.O, self.Ozk
        return self.E, self.zcuts

    def offset(self, j):
        return j - self.p * (j % 2)

    # -- window verification --------------------------------------------------------
    def windows(self, u, z, slack):
        b, m, t, d, p = self.b, self.m, self.t, self.d, self.p
        check(self.h(u) <= z <= u, "W: point in the state set")
        A, O, E = self.A(z), self.O(z), self.E(z)
        bf = b * self.f(div(u, b))
        items = (("A<=z", z - A), ("A>=u-bd", A - (u - b * d)), ("O<=z", z - O),
                 ("O>=u-p", O - (u - p)), ("E>=u-bt", E - (u - b * t)), ("E<=u+p", u + p - E),
                 ("A>=bf(u/b)", A - bf))
        for name, s in items:
            check(s >= 0, "W: window " + name)
            if name not in slack or s < slack[name]:
                slack[name] = s
        check(A + (m - 1) * O + m * E == b * z, "W: sum identity")

    def verify_strips(self):
        slack = {}
        visits = 0
        for a, c2 in zip(self.umesh, self.umesh[1:]):
            pts = {a, c2}
            ha, hc = self.h(a), self.h(c2)
            for z in self.zcuts:
                if a < z < c2:
                    pts.add(z)
                if ha < z < hc:
                    pts.add(a + div((c2 - a) * (z - ha), hc - ha))
            for u in pts:
                hu = self.h(u)
                for z in {hu, u} | {v for v in self.zcuts if hu <= v <= u}:
                    self.windows(u, z, slack)
                    visits += 1
        return visits, slack

    def verify_arrangement(self):
        lines = set()
        for x in self.umesh:
            lines.add((F(1), F(0), x))
        for z in self.zcuts:
            lines.add((F(0), F(1), z))
        lines.add((F(1), F(-1), F(0)))
        lines.add((F(1), F(-1), self.d))
        fm = [x for x in self.umesh if x <= self.r]
        for a, c2 in zip(fm, fm[1:]):
            fa, fc = self.f(a), self.f(c2)
            lines.add((fc - fa, a - c2, (fc - fa) * a - (c2 - a) * fa))
        lines = sorted(lines)
        pts = set()
        for i in range(len(lines)):
            A1, B1, C1 = lines[i]
            for j in range(i + 1, len(lines)):
                A2, B2, C2 = lines[j]
                det = A1 * B2 - A2 * B1
                if det == 0:
                    continue
                u = div(C1 * B2 - C2 * B1, det)
                z = div(A1 * C2 - A2 * C1, det)
                if 0 <= u <= 1 and self.h(u) <= z <= u:
                    pts.add((u, z))
        slack = {}
        for u, z in pts:
            self.windows(u, z, slack)
        return len(pts), len(lines), slack

    def verify_hostile_points(self, eps):
        """Probe u-knots and r perturbed by +/- eps, with vertical-boundary/midpoint/zcut z values
        (does not systematically perturb z around each horizontal cut)."""
        slack = {}
        us = {F(0), eps, self.r - eps, self.r, self.r + eps, 1 - eps, F(1)}
        for x in self.fknots:
            us |= {x - eps, x, x + eps}
        n = 0
        for u in sorted(us):
            if not 0 <= u <= 1:
                continue
            hu = self.h(u)
            zs = {hu, u, div(hu + u, 2), hu + eps, u - eps}
            zs |= {v for v in self.zcuts if hu <= v <= u}
            for z in zs:
                if hu <= z <= u:
                    self.windows(u, z, slack)
                    n += 1
        return n, slack


def summarize_slack(slack):
    return " ".join("%s:%s" % (k, "0" if slack[k] == 0 else fmt(slack[k], 6))
                    for k in sorted(slack))


# ---------------------------------------------------------------------------------------
# Section 3: exact piecewise-linear iterates
# ---------------------------------------------------------------------------------------

def pl_eval(us, vs, x):
    i = bisect_right(us, x) - 1
    if i >= len(us) - 1:
        i = len(us) - 2
    if i < 0:
        i = 0
    return vs[i] + div((x - us[i]) * (vs[i + 1] - vs[i]), us[i + 1] - us[i])


def compose_knots(us, vs, zk):
    """Knots (u, M(u)) of u -> S(M(u)); M is PL on (us, vs), S has sorted z-knots zk."""
    ru, rz = [], []
    for i in range(len(us) - 1):
        u0, u1, v0, v1 = us[i], us[i + 1], vs[i], vs[i + 1]
        ru.append(u0)
        rz.append(v0)
        if v1 > v0:
            for z in zk[bisect_right(zk, v0):bisect_left(zk, v1)]:
                ru.append(u0 + div((z - v0) * (u1 - u0), v1 - v0))
                rz.append(z)
    ru.append(us[-1])
    rz.append(vs[-1])
    return ru, rz


def apply_T(C, us, vs):
    b = C.b
    nu, nv = [], []
    for j in range(b):
        S, zk = C.branch(j)
        ru, rz = compose_knots(us, vs, zk)
        off = C.offset(j)
        for u, z in zip(ru, rz):
            v = div(j + u, b)
            val = div(off + S(z), b)
            if nu and nu[-1] == v:
                check(nv[-1] == val, "S3: gluing at branch junction")
                continue
            nu.append(v)
            nv.append(val)
    return nu, nv


def iterate_checks(C, n_iter):
    b, m, p, d = C.b, C.m, C.p, C.d
    us, vs = [F(0), F(1)], [F(0), F(1)]
    prev_diff = None
    history = [(us, vs)]
    for n in range(1, n_iter + 1):
        nu, nv = apply_T(C, us, vs)
        check(nu[0] == 0 and nu[-1] == 1 and nv[0] == 0 and nv[-1] == 1, "S3: endpoints 0 and 1")
        for i in range(len(nu) - 1):
            check(nu[i] < nu[i + 1] and nv[i] <= nv[i + 1], "S3: strictly sorted knots, monotone")
        grid = sorted(set(nu) | set(C.umesh))
        for x in grid:
            y = pl_eval(nu, nv, x)
            check(C.h(x) <= y <= x, "S3: cone h <= T^n id <= id")
            check(-d <= y - x <= 0, "S3: G = M - id in [-d, 0]")
        # contraction
        un = sorted(set(nu) | set(us))
        diff = max(abs(pl_eval(nu, nv, x) - pl_eval(us, vs, x)) for x in un)
        if prev_diff is not None:
            check(diff * b <= 2 * prev_diff, "S3: contraction ||T^{n+1} - T^n|| <= (2/b)||T^n - T^{n-1}||")
        prev_diff = diff
        # cell masses and parity: digit k = b - 1 - j
        Pi = F(0)
        for j in range(b):
            S, _ = C.branch(j)
            mass = pl_eval(nu, nv, div(j + 1, b)) - pl_eval(nu, nv, div(j, b))
            check(mass == div(S(F(1)), b), "S3: cell mass S_j(1)/b")
            Pi += (-1) ** (b - 1 - j) * mass
        check(Pi == p, "S3: parity contrast of the iterate equals p")
        # sampled operator tail identity against previous iterate (only the fixed point M* is invariant):
        # sum_j [M'((j+u)/b) - M'(j/b)] = M(u) at old knots plus four rational probes
        test_u = sorted(set(us) | {div(1, 3), div(2, 7), C.r, C.r + div(1, 1000)})
        for u in test_u:
            tot = sum(pl_eval(nu, nv, div(j + u, b)) - pl_eval(nu, nv, div(j, b)) for j in range(b))
            check(tot == pl_eval(us, vs, u), "S3: tail identity")
        us, vs = nu, nv
        history.append((us, vs))
        out("    b=%d t=%s n=%d knots=%d ||T^n id - T^(n-1) id||=%s min(M-id)=%s" % (
            b, sfrac(C.t), n, len(nu), fmt(diff, 9, True),
            fmt(min(y - x for x, y in zip(nu, nv)), 9)))
    return history


# ---------------------------------------------------------------------------------------
# Section 4: exact fixed point on b-adic grids
# ---------------------------------------------------------------------------------------

def grid_fixed_point(C, K, tag="S4"):
    b = C.b
    vals = [F(0), F(1)]
    for k in range(1, K + 1):
        nprev = b ** (k - 1)
        new = [None] * (b * nprev + 1)
        for j in range(b):
            off = C.offset(j)
            S, _ = C.branch(j)
            for i in range(nprev + 1):
                v = j * nprev + i
                val = div(off + S(vals[i]), b)
                if new[v] is None:
                    new[v] = val
                else:
                    check(new[v] == val, tag + ": grid gluing")
        vals = new
    return vals


def grid_checks(C, K, history):
    b, m, p, d, t = C.b, C.m, C.p, C.d, C.t
    vals = grid_fixed_point(C, K)
    N = b ** K
    check(vals[0] == 0 and vals[N] == 1, "S4: M*(0)=0, M*(1)=1")
    gmin = None
    glo = None
    for i in range(N + 1):
        u = F(i, N)
        y = vals[i]
        check(C.h(u) <= y <= u, "S4: cone on the grid")
        if i < N:
            check(vals[i] <= vals[i + 1], "S4: monotone on the grid")
            lo = y - F(i + 1, N)
            glo = lo if glo is None or lo < glo else glo
        g = y - u
        gmin = g if gmin is None or g < gmin else gmin
    check(vals[N // b] == div(1 - p, b), "S4: M*(1/b) = (1-p)/b")
    check(vals[N // b] - C.z0 == t, "S4: chain slack at r equals t")
    # G-form parity identity: Pi = 2 sum_{i=1}^{b-1} (-1)^i g_i, g_i = M*(i/b) - i/b
    gi = [vals[i * (N // b)] - F(i, b) for i in range(b + 1)]
    check(gi[0] == 0 and gi[b] == 0, "S4: g_0 = g_b = 0")
    check(2 * sum((-1) ** i * gi[i] for i in range(1, b)) == p, "S4: G-form parity identity")
    for i in range(1, b):
        check(gi[i] == (-div(p, b) if i % 2 else F(0)), "S4: g_i = -p/b (odd i), 0 (even i)")
    # full grid was scanned above for discrepancy; iterate comparisons use stride max(1, N // 4096)
    for n, (us, vs) in enumerate(history):
        bound = F(2 ** n, b ** n) * d
        step = max(1, N // 4096)
        for i in range(0, N + 1, step):
            check(abs(pl_eval(us, vs, F(i, N)) - vals[i]) <= bound, "S4: iterate within (2/b)^n d of M*")
    # D(mu_t) = -inf G* (sup G* = 0) lies in [-gmin, -glo]
    return vals, gmin, glo


# ---------------------------------------------------------------------------------------
# Section 5 helpers: piecewise inverses and logarithm brackets
# ---------------------------------------------------------------------------------------

def piece_index(b, t):
    """K >= 1 with b^(-K-2) <= t <= b^(-K-1) (largest such K is not needed)."""
    K = 1
    while not (F(1, b ** (K + 2)) <= t <= F(1, b ** (K + 1))):
        K += 1
        check(K < 10 ** 4, "S5: piece index search")
    return K


def inverse(b, delta, which):
    """Exact t in (0, b^-2] with Phi(t) = delta (which='Phi') or Psi(t) = delta."""
    m = b // 2
    fun = Phi_b if which == "Phi" else Psi_b
    K = 1
    while True:
        lo_t, hi_t = F(1, b ** (K + 2)), F(1, b ** (K + 1))
        if fun(b, lo_t) <= delta <= fun(b, hi_t):
            break
        K += 1
        check(K < 10 ** 4, "S5: inverse piece search")
    icpt = div(b * m, (b - 1) * b ** (K + 1))
    slope = b * m * K - b if which == "Psi" else b * (m - 1) + b * m * K
    t = div(delta - icpt, slope)
    check(lo_t <= t <= hi_t and fun(b, t) == delta, "S5: exact inverse")
    return t


def log_floor(b, x, q):
    """Largest integer L with b^L <= x^q, for rational x >= 1 (so L/q <= log_b x < (L+1)/q)."""
    x = F(x)
    check(x >= 1, "S5: log argument >= 1")
    num, den = x.numerator ** q, x.denominator ** q
    lo, hi = 0, 1
    while b ** hi * den <= num:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if b ** mid * den <= num:
            lo = mid
        else:
            hi = mid
    return lo


# ---------------------------------------------------------------------------------------
# Section 6: the G-form sharpened lower bound Phi~
# ---------------------------------------------------------------------------------------

def S0(b, s):
    return F(0) if s == 0 else S_exact(b, s)


def S_slope_left(b, s):
    """Left derivative of S at s > 0: #{n >= 1 : b^(-n-1) >= s}."""
    k = 0
    a = F(1, b * b)
    while a >= s:
        k += 1
        a = div(a, b)
    return k


def phitilde(b, eta):
    """Phi~(eta) = b(m-1)eta + b max{S(x) + (m-1)(S(y) - y) : x + (m-1) y = m eta, x, y >= 0}.

    J(y) = S(m eta - (m-1)y) + (m-1)(S(y) - y) is concave and piecewise linear on
    [0, m eta/(m-1)], with breakpoints accumulating at both ends.  We find y_lo with
    J'(y_lo +) > 0 and y_hi with J'(y_hi +) < 0; by concavity J increases on [0, y_lo]
    and decreases on [y_hi, ymax], so the maximum is attained at y_lo, y_hi or at one of
    the finitely many breakpoints strictly between them.
    """
    m = b // 2
    budget = m * eta
    ymax = div(budget, m - 1)

    def xof(y):
        return budget - (m - 1) * y

    def J(y):
        return S0(b, xof(y)) + (m - 1) * (S0(b, y) - y)

    def Jd(y):
        # right derivative of J divided by (m-1), for 0 < y < ymax
        return S_slope_right(b, y) - 1 - S_slope_left(b, xof(y))
    k = 2
    while F(1, b ** k) * b ** 3 > budget:
        k += 1
    while not Jd(F(1, b ** k)) > 0:
        k += 1
        check(k < 10 ** 4, "S6: lower cut search")
    k_lo, y_lo = k, F(1, b ** k)
    k = 2
    while F(1, b ** k) * b ** 3 > budget:
        k += 1
    while not Jd(div(budget - F(1, b ** k), m - 1)) < 0:
        k += 1
        check(k < 10 ** 4, "S6: upper cut search")
    k_hi, y_hi = k, div(budget - F(1, b ** k), m - 1)
    check(0 < y_lo < y_hi < ymax, "S6: cuts ordered")
    cand = {y_lo, y_hi}
    for kk in range(2, k_lo + 1):
        y = F(1, b ** kk)
        if y_lo < y < y_hi:
            cand.add(y)
    for kk in range(2, k_hi + 1):
        y = div(budget - F(1, b ** kk), m - 1)
        if y_lo < y < y_hi:
            cand.add(y)
    best_y = max(sorted(cand), key=J)
    best = J(best_y)
    # concavity certificate at the maximizer: left slope >= 0 >= right slope
    jl = S_slope_left(b, best_y) - 1 - S_slope_right(b, xof(best_y))
    check(jl >= 0 >= Jd(best_y), "S6: maximizer certified by one-sided slopes")
    return b * (m - 1) * eta + b * best, best_y


# ---------------------------------------------------------------------------------------
# Section 7: exact Markov certificates (b = 4, word length K = 6 or 7)
# ---------------------------------------------------------------------------------------

CERT_D200 = """
0:2097152 2:6291456 8:1048576 9:1048576 10:5104468 11:13769901 14:4194304 32:9437184
38:1048576 42:5104468 46:13769901 57:4194304 64:3145728 67:5242880 72:3145728
75:22020096 96:1048576 97:1048576 98:1048576 99:15986185 101:15204352 128:9437184
136:155737519 139:11534336 153:1048576 161:14721421 166:18874368 171:6123678 173:6153043
174:7784638 175:801115 180:6182409 184:13769901 224:110268702 225:4194304 226:5242880
227:4194304 228:4194304 233:17045185 234:2097152 238:5885073 256:3145728 270:19142337
272:13899457 273:5628755 283:18829094 288:3145728 296:13590131 300:9437184 303:12582912
305:3619700 386:1048576 388:9971897 392:1048576 396:14285332 399:14392813 406:15204352
416:41676298 417:4729017 426:19922944 427:4362083 432:6291456 440:13586214 512:9437184
522:46476036 526:123900190 544:120085935 546:35651584 548:36700160 556:1048576
558:10485760 570:10217791 571:6697839 576:2097152 585:42081453 603:1048576 611:11132552
614:1048576 622:25567608 644:14721421 648:12541555 649:1048576 666:15728640 667:3145728
674:7340032 684:3007315 686:3116363 688:910163 690:5242880 694:6153043 697:1048576
699:6736062 702:801115 710:7587493 712:5242880 713:1048576 718:1849691 720:1048576
721:721433 722:4412400 736:16085149 739:3145728 740:1048576 744:4194304 745:1048576
747:2097152 748:801115 750:2344613 760:10485760 762:2097152 782:4589036 785:19528212
794:6370696 898:112118393 902:4194304 907:5242880 908:1048576 911:3145728 915:4194304
928:2877759 934:17045185 936:2097152 942:6291456 943:1048576 945:2097152 946:1048576
952:6291456 953:1048576 955:2097152 992:38797312 1000:8388608 1001:256319 1024:4194304
1032:2097152 1082:19142337 1091:13899457 1094:5628755 1100:721433 1132:6291456
1134:13586214 1154:3145728 1170:5381293 1176:11132552 1179:25567608 1186:13590131
1196:6153043 1201:7587493 1203:1849691 1208:4412400 1214:12582912 1219:4589036
1222:5322120 1434:15204352 1456:1048576 1544:16356150 1553:9971897 1570:1048576
1585:14285332 1598:44296511 1610:6153043 1625:15204352 1643:16252928 1664:7340033
1665:34336265 1670:4729017 1688:34078720 1706:19922944 1710:4362083 1712:6568283
1715:1048576 1726:8636069 1728:10485760 1761:39153822 2048:2097152 2050:14680065
2064:8388608 2066:25165824 2072:19131913 2073:15204352 2082:167271855 2088:14721421
2089:18874368 2090:1019210 2091:14738796 2104:123900190 2118:13200339 2122:13590131
2145:8923321 2152:40034619 2154:24285027 2178:34941700 2179:123900190 2185:36700160
2190:16915630 2194:36700160 2198:1048576 2216:7340032 2226:6291456 2234:7340032
2235:3145728 2244:19528212 2280:2877759 2283:7340032 2284:3145728 2286:3552111
2296:38797312 2298:8644927 2306:2097152 2331:1048576 2340:5381293 2342:36700160
2347:6153043 2352:4589036 2353:1702420 2406:15204352 2412:1048576 2434:15307574
2447:29903698 2458:1048576 2470:34078720 2476:7616859 2479:8636069 2480:3145728
2488:25567608 2560:7340033 2566:34336265 2570:2877759 2577:3228442 2578:13590131
2584:8923321 2592:38755955 2597:1048576 2602:7340032 2656:15307574 2659:18771146
2665:34078720 2668:3145728 2692:2097152 2696:25165824 2722:17825792 2728:17825792
2731:2097152 2732:2097152 2737:5104467 2744:5825900 2746:3749698 2754:6182409
2755:1296037 2758:5104467 2760:2097152 2761:1048576 2763:2097152 2764:1048576
2777:6153043 2786:16915630 2787:1048576 2788:1048576 2795:3749698 2798:6736062
2808:10485760 2816:4194304 2818:6291456 2827:6182409 2830:1296037 2835:2898267
2840:12691960 2848:8388608 2852:2097152 2862:2097152 2865:1048576 2872:1849691
2880:1048576 2884:721433 2891:4412400 2916:6153043 2945:33554432 2950:39153822
2952:16915630 2956:4194304 2961:1048576 2963:2097152 2977:4194304 2982:1048576
2990:5846850 2993:801115 3000:11177827 3041:20971520 3050:2097152 3075:4194304
3080:6291456 3117:6182409 3131:5885073 3140:19528212 3148:2898267 3171:12691960
3176:6370696 3202:8388608 3216:2097152 3256:1048576 3257:1048576 3270:1048576
3296:1849691 3328:1048576 3347:721433 3374:4412400 3474:6153043 3588:33554432
3592:150915705 3610:64319646 3619:16915630 3628:5242880 3633:5242880 3646:3145728
3654:1048576 3660:6291456 3714:2877759 3718:4194304 3720:1048576 3722:7340032
3738:18350080 3745:2097152 3758:2097152 3768:12138306 3774:1048576 3780:2898267
3784:1048576 3808:17469283 3812:1048576 3822:2097152 3970:38797312 3974:20971520
4002:8388608 4006:256319 4011:2097152
"""

CERT_D100 = """
0:2097152 2:43578197 10:29946709 11:13631488 38:8446693 41:20790422 42:9156287
46:13631488 66:10848579 67:2126031 75:19226513 78:37748736 98:94790517 99:65472759
101:16777216 139:17825793 144:10848579 153:8446693 161:10475086 165:20790422 171:9156287
173:6233371 174:307582 180:11839070 184:13631488 188:2097152 234:21392097 265:10848579
270:2126031 273:16777216 274:1353310 275:4938146 283:16777216 296:26882870 299:14276186
300:10094062 303:10485761 305:9437184 306:7340032 314:22020096 315:15728640 319:12582912
360:14680064 392:94790517 396:24186596 399:51380225 404:16777216 416:15728640
426:4194304 440:16777216 522:6291456 556:6291456 558:11534337 570:103319099 576:10848579
585:17952898 612:8446693 640:36238165 644:10475086 662:20790422 686:9156287 688:9033306
690:5242880 694:6233371 699:307582 707:9506532 710:10094062 712:6291456 721:10790494
722:1048576 736:14680064 740:4194304 747:3944807 750:4443802 751:3145728 753:2097152
762:861814 763:9623947 785:23068672 794:9437184 812:9506532 928:98076219 938:43412193
943:5242880 952:9437184 955:3145728 956:1048576 958:2097152 992:6599039 996:9426510
1000:28014644 1003:3145728 1006:3145728 1007:1048576 1018:11534336 1019:1048576
1024:5242880 1033:8446693 1060:10848579 1064:10475086 1069:11839070 1071:2097152
1082:2126031 1094:16777216 1099:1353310 1100:15728640 1114:14680064 1130:4194304
1134:16777216 1170:17952898 1184:27931446 1196:14276186 1201:10094062 1214:10485761
1222:9437184 1227:7340032 1258:22020096 1262:12582912 1263:3145728 1278:12582912
1280:2840994 1291:13936222 1440:35470486 1571:94790517 1585:23068672 1586:1117924
1598:51380225 1605:14680064 1616:16777216 1665:51199126 1706:4194304 1760:16777216
2048:36238165 2064:12974610 2066:19226513 2067:37748736 2072:160263276 2073:16777216
2082:17825793 2091:6540953 2122:41159056 2127:12582912 2190:103319099 2208:8306719
2226:6291456 2234:3944807 2235:7589530 2244:23068672 2251:1117924 2280:98076219
2283:5242880 2296:6599039 2297:9426510 2298:31160372 2299:4194304 2304:2401886
2306:8446693 2314:10475086 2326:14680064 2330:4194304 2340:17952898 2368:2840994
2370:13936222 2408:20790422 2449:8446693 2560:36238165 2566:177040492 2570:249497
2578:41159056 2579:12582912 2650:20790422 2692:43266882 2721:43266882 2728:43266882
2731:4920532 2732:4920532 2736:726228 2737:3145728 2739:1048576 2746:9437184
2755:9759534 2756:1048576 2758:2097152 2763:5242880 2764:1048576 2777:6233371
2786:16835301 2795:9437184 2798:307582 2800:2097152 2808:11226754 2809:1048576
2811:2097152 2830:19266066 2835:1048576 2840:10094062 2842:2097152 2848:6291456
2862:5242880 2866:1048576 2884:10790494 2890:1048576 2916:6233371 2945:69949859
2952:8528582 2954:8306719 2961:4194304 2990:2155237 2991:11226754 3000:7897112
3003:25906818 3004:1048576 3006:2097152 3008:2097152 3014:4194304 3040:11226754
3044:1048576 3050:861814 3054:16963979 3072:2097152 3130:19266066 3140:23068672
3148:1048576 3171:10094062 3176:15728640 3202:6291456 3248:9506532 3256:1048576
3257:4194304 3275:1048576 3347:10790494 3368:1048576 3473:6233371 3588:69949859
3592:17825793 3619:8528582 3624:8306719 3650:10475086 3654:4194304 3713:125841366
3714:249497 3754:43993110 3758:280897 3768:16835301 3772:2097152 3774:14372482
3808:38492579 3822:29052546 3825:2097152 3835:5242880 3840:2097152 3866:4194304
3970:17825793 3984:10475086 4000:28014644 4010:580917 4011:280897 4014:14680064
4024:21158283 4030:1048576 4075:11534336 4078:1048576
"""
CERT_D050 = """
0:366192617 2:19437246 11:19437246 34:2255592 43:4718592 45:10542055 46:8633047 47:262144
108:571939 131:480352 137:2255592 142:5859179 173:4718592 181:14181459 187:8633047 190:262144
245:1586500 250:5820937 398:7058501 432:2406947 518:524289 527:2621440 544:1835008 548:2255592
558:3023163 571:5859179 585:218208 589:4456448 612:1835008 659:1048576 674:10753233 675:6810416
680:5242880 687:426576 693:6029312 697:449374 703:3145728 724:14181459 742:262144 747:2672208
750:16923928 751:1048576 760:2621440 778:3070814 847:262144 851:1048576 982:5783131 993:2621440
1001:5820937 1257:2621440 1258:3145728 1272:6815744 1312:19365340 1321:2621440 1323:524288
1456:524288 1547:4456448 1594:24535665 1610:262144 1702:1572864 1706:1048576 1728:571939
1730:1835008 2048:12155909 2050:2255592 2056:262144 2063:7407437 2072:1216419 2095:2359296
2110:2621440 2130:20413916 2176:1667166 2177:167842 2184:100635087 2195:3641930 2222:262144
2235:3023163 2260:27820581 2261:26181084 2262:3407872 2275:7292465 2276:3012884 2278:13709096
2284:8528187 2302:8313694 2339:57409537 2342:218208 2344:1048576 2348:10822818 2350:4381534
2352:6741196 2354:893593 2357:8098378 2361:2359296 2366:786432 2432:2065329 2446:219052
2447:2958499 2450:38986920 2454:1048576 2464:2621440 2478:1433709 2600:32382867 2618:1048576
2624:7077888 2633:2097152 2636:1048576 2696:4293771 2697:6459462 2701:6286128 2703:524288
2723:5242880 2724:262144 2726:498605 2750:6317139 2773:6029312 2790:449374 2798:2883584
2814:3145728 2822:6366370 2840:4456448 2848:1048576 2899:14680064 2968:262144 2989:2672208
3003:24328625 3006:786432 3007:262144 3042:171267 3043:8790070 3051:1262279 3052:1572864
3054:524288 3055:262144 3066:2883584 3067:262144 3080:480352 3083:3639404 3099:1048576
3110:786432 3115:3332958 3118:262144 3120:1760094 3154:2097152 3219:2097152 3226:2621440
3242:760749 3391:262144 3400:9700032 3401:14188389 3406:4980736 3414:6803620 3417:15193794
3418:2605478 3419:7864320 3424:7555217 3427:805305 3433:3407872 3458:1017598 3626:5890563
3640:1279742 3643:12192593 3646:6302438 3660:5372180 3674:1945728 3680:11198376 3685:2510720
3721:31478882 3731:2621440 3734:786432 3736:524288 3749:3145728 3762:2481862 3778:3023163
3779:2621440 3784:1310720 3785:262144 3790:1310720 3818:7340032 3834:4194304 3835:262144
3838:615165 3929:3670017 3930:2113114 3970:1310720 3971:1835008 3973:524288 3974:2097152
3977:4718592 3982:6815744 4004:5820937 4014:13020716 4015:4644468 4016:262144 4018:524288
4020:524288 4025:1310720 4030:1310720 4056:3482787 4070:7002974 4072:524288 4074:524288
4078:1048576 4079:262144 4096:2359296 4106:4718592 4608:14411501 4611:4953839 4644:1386338
4661:57409537 4671:8313694 4680:57409537 4684:7634789 4687:786432 4704:2065329 4707:3177551
4708:262144 4715:1433709 4750:1048576 4752:7077888 4754:2097152 4795:2621440 4801:6366370
4806:4456448 4808:1048576 4846:4381534 4858:1262279 4859:2359296 4862:3145728 4866:4119756
4870:1048576 4873:786432 4874:262144 4875:262144 4876:262144 4884:2097152 4900:2097152
4902:2621440 4906:760749 4952:8360522 5002:5890563 5006:11202566 5011:2359296 5028:2621440
5033:3145728 5091:6815744 5099:9699328 5100:786432 5101:524288 5103:524288 5110:524288
5114:1048576 5248:19365340 5257:1386338 5263:8313694 5267:8421221 5272:5242880 5273:262144
5274:262144 5284:2621440 5294:2621440 5298:1048576 5334:262144 5347:8126464 5370:9699328
5371:1048576 5373:524288 5374:262144 5476:6803620 5507:2361623 5515:6339897 5522:21997414
5550:1556902 5551:1048576 5553:6815744 5557:1048576 5643:7555217 5647:2361623 5679:6339897
5690:805305 5705:15705958 5706:6291456 5714:2097152 5715:262144 5728:3407873 5729:262144
5769:10485760 5782:3407872 5819:3670016 5822:1048576 5826:524288 5828:6815744 5844:1048576
6144:4397753 6176:2665377 6178:1835008 6185:1048576 6186:22184529 6190:12011665 6205:2361623
6222:5767168 6325:498605 6334:6339897 6339:1497950 6376:22859108 6379:2481862 6382:219052
6397:2958499 6436:56265742 6441:6553600 6474:2097152 6477:262144 6504:3559296 6528:2332424
6530:1075449 6532:262144 6665:4504523 6692:10485760 6746:3407872 6809:1572864 6827:1048576
6886:1433709 6894:3670016 6907:1048576 6913:571939 6921:1048576 6922:1310720 6931:6815744
6994:1048576 8192:17077950 8200:2255592 8227:5859179 8253:1586500 8254:5820937 8291:1216419
8321:524289 8323:2141088 8328:1835008 8338:218208 8339:4456448 8356:1048576 8360:17563649
8362:4620880 8365:1310720 8378:2672208 8379:9339457 8382:2359296 8437:4196631 8440:2621440
8506:5767168 8520:17268188 8522:3145728 8556:524288 8590:17477164 8594:262144 8617:1572864
8706:262144 8707:1405022 8710:692130 8715:2359296 8724:20413916 8738:100635087 8747:262144
8761:16721980 8779:15204352 8781:3641930 8804:36889768 8805:1048576 8842:32382867 8879:5890563
8891:262144 8916:498605 8942:3023163 8952:6339897 8972:1497950 9042:23888421 9043:3932160
9045:6803620 9046:25663592 9050:3407872 9056:1017598 9102:2269769 9103:6302438 9107:3012884
9110:1945728 9112:11198376 9113:2510720 9122:29381730 9125:786432 9126:524288 9132:2481862
9136:5644603 9138:1572864 9139:1310720 9146:7340032 9150:4456448 9151:615165 9184:3145728
9186:4718592 9195:7965856 9198:1310720 9199:786432 9206:2958499 9209:7002974 9211:1310720
9216:2359296 9218:4718592 9357:57409537 9362:57409537 9370:1171565 9379:1048576 9380:6553600
9392:6366370 9393:4456448 9403:4381534 9406:3621575 9407:3145728 9408:4119756 9409:1048576
9410:1310720 9411:262144 9413:2097152 9417:4718592 9418:760749 9430:8098378 9442:5890563
9443:3076102 9444:2359296 9467:786432 9515:2097152 9525:262144 9620:2359296 9634:10485760
9728:4397753 9738:23233105 9747:5767168 9773:498605 9776:1497950 9787:219052 9791:2958499
9801:40559784 9818:3559296 9858:4504523 9913:1433709 10240:524288 10248:5597035 10276:4674656
10339:17215020 10370:2359296 10373:20413916 10382:16459836 10386:10485760 10393:37938344
10402:32382867 10453:6286128 10469:1914750 10472:1048576 10490:3852418 10496:7077888
10532:1143795 10534:953357 10543:6767303 10546:1310720 10552:8966665 10597:2359296 10600:4980736
10626:524288 10635:498605 10642:1572864 10785:20413916 10787:16459836 10790:6459462
10805:6286128 10809:1914750 10814:3852418 10827:6767303 10828:262144 10830:524288 10841:2359296
10842:786432 10850:498605 10852:1572864 10894:1914750 10895:3328130 10898:6767303 10899:786432
10904:498605 10922:5604831 10926:1048576 10930:1048576 10931:262144 10939:1048576 10952:1048576
10958:262144 10990:1048576 11002:6889868 11043:8650753 11066:262144 11094:8701520 11162:1883083
11169:17215020 11170:2359296 11194:19574316 11198:1048576 11242:7676300 11243:4120180
11246:786432 11247:262144 11258:2883584 11259:262144 11270:571939 11288:5842082 11291:786432
11298:3023163 11302:1048576 11306:1048576 11307:262144 11312:1310720 11316:262144 11317:1048576
11343:6815744 11360:4456448 11370:1048576 11392:1048576 11406:9961473 11410:1048576 11411:262144
11496:2097152 11583:524288 11595:1048576 11598:3145728 11599:11534336 11608:8701520
11872:10434992 11880:1883083 11910:17215020 11912:2359296 11945:7291591 11947:1310720
11951:572729 11957:2672208 11962:19574316 12006:8862128 12011:19574316 12014:7813552
12015:16515073 12026:18087937 12027:262144 12030:262144 12168:171267 12173:1017598 12175:7772472
12200:32055693 12204:5120315 12207:262144 12209:1048576 12211:524288 12218:1835008 12222:524288
12258:877309 12264:5767168 12268:524288 12315:571939 12320:480352 12333:3639404 12387:5842082
12396:1835008 12427:3023163 12441:1835008 12458:622000 12459:426576 12462:449374 12463:3145728
12473:262144 12482:3070814 12499:262144 12500:1048576 12606:6815744 12616:2097152 12674:4456448
12714:1048576 12803:1048576 12856:7292465 12859:2669008 12874:1048576 12878:2359296
12904:2621440 12969:760749 13218:2097152 13566:786432 13602:1386338 13603:8313694 13604:8421221
13606:5767168 13612:1048576 13624:8126464 13630:10747904 13631:786432 13657:6803620
13664:2361623 13666:6339897 13668:15193794 13675:2605478 13676:6815744 13677:1048576
13698:7555217 13710:805305 13720:3670017 13733:3407872 13742:2113114 13832:4500385 14379:1310720
14397:1835008 14427:524288 14435:262144 14436:262144 14442:1572864 14465:524288 14474:262144
14478:262144 14482:4718592 14507:5890563 14552:1017598 14563:1279742 14565:30978 14568:5474046
14569:1310720 14574:7120980 14575:5071613 14584:7864320 14586:4113438 14587:2097152
14641:2097152 14642:3275028 14696:1945728 14722:21633368 14724:5505024 14732:1497950
14742:2510720 14752:1883083 14848:524288 14850:5597035 14857:170133 14872:17215020 14880:2359296
14886:31478882 14926:8442377 14938:786432 14944:524288 14984:32579981 14998:3145728
15012:7291591 15020:1310720 15038:572729 15048:7602177 15061:2672208 15080:19574316
15086:11972140 15087:1048576 15098:4906612 15110:262144 15112:3023163 15116:1310720
15117:1310720 15130:1048576 15139:1310720 15140:1310720 15162:1835008 15183:524288
15256:10172848 15274:8602311 15275:572729 15278:19574316 15289:8862128 15294:16515073
15338:24379393 15342:524288 15352:877309 15718:3670017 15723:2113114 15746:3482787 15882:1310720
15887:1835008 15894:524288 15896:262144 15897:262144 15898:1572864 15904:524288 15906:262144
15907:262144 15908:4718592 15926:1017598 15929:30978 15930:6784766 15934:7772472 15969:5505024
15971:1497950 16000:6121323 16002:170133 16019:5820937 16034:32579981 16050:5120315
16059:13020716 16062:4906612 16065:262144 16070:1048576 16073:1048576 16078:524288 16083:524288
16102:1310720 16106:1835008 16110:1048576 16122:2097152 16224:3482787 16264:877309 16280:7002974
16288:6291456 16296:524288 16306:524288 16315:1048576 16318:262144
"""



def parse_cert(block):
    items = []
    for tok in block.split():
        a, c = tok.split(":")
        items.append((int(a), int(c)))
    return items


def markov_certificate(items, K, extra, label):
    b = 4
    m = 2
    P = F(m - 1, b - 1)
    nv = b ** (K - 1)
    c = {}
    for x, v in items:
        check(0 <= x < b ** K and v > 0 and x not in c, "S7: positive counts on distinct words")
        c[x] = v
    inn, outd = {}, {}
    for x, v in c.items():
        outd[x // b] = outd.get(x // b, 0) + v
        inn[x % nv] = inn.get(x % nv, 0) + v
    for y in set(inn) | set(outd):
        check(inn.get(y, 0) == outd.get(y, 0), "S7: exact shift-invariance (Kirchhoff balance)")
    C = sum(c.values())
    cell = [0] * b
    for x, v in c.items():
        cell[x // nv] += v
    Pi = F(sum((-1) ** k * cell[k] for k in range(b)), C)
    top = nv - 1
    check(outd.get(top, 0) == 0 or c.get(top * b + b - 1, 0) < outd[top],
          "S7: no mass on sequences ending in (b-1)^infinity")
    cur = {x: (v, C) for x, v in c.items()}
    cur_depth8 = None
    for e in range(extra):
        nxt = {}
        for x, (num, den) in cur.items():
            y = x % nv
            o = outd.get(y, 0)
            if o == 0:
                continue
            for a in range(b):
                v = c.get(y * b + a, 0)
                if v:
                    nxt[x * b + a] = (num * v, den * o)
        cur = nxt
        if K + e + 1 == 8:
            cur_depth8 = cur
    depth = K + extra
    N = b ** depth
    bits = 256
    SC = 1 << bits
    unit = SC // N
    check(unit * N == SC, "S7: grid divides the scale")
    lo = [0] * N
    hi = [0] * N
    for x, (num, den) in cur.items():
        q, r = divmod(num * SC, den)
        lo[x] = q
        hi[x] = q + (1 if r else 0)
    sup_g = None
    inf_g = None
    plo, phi = 0, 0
    for i in range(N):
        x = N - 1 - i
        nlo, nhi = plo + lo[x], phi + hi[x]
        up = nhi - i * unit
        dn = plo - (i + 1) * unit
        sup_g = up if sup_g is None or up > sup_g else sup_g
        inf_g = dn if inf_g is None or dn < inf_g else inf_g
        plo, phi = nlo, nhi
    check(plo <= SC <= phi, "S7: total mass enclosure")
    D_up = F(sup_g - inf_g, SC)
    delta = Pi - P
    eta_up = D_up - div(Pi, b)
    check(0 < delta < F(5, 12), "S7: delta in the Appendix D range (0, 5/12)")
    check(0 < eta_up < F(1, 16), "S7: 0 < eta_up < b^-2")
    t_psi = inverse(b, delta, "Psi")
    t_phi = inverse(b, delta, "Phi")
    d_nom = div(Pi, b) + t_psi
    check(Psi_b(b, eta_up) < delta, "S7: Psi(eta_up) < delta, i.e. eta_up < Psi^-1(delta)")
    check(eta_up < t_psi, "S7: beats_nominal_Psi_inv_bound")
    check(D_up < d_nom, "S7: beats_nominal_discrepancy_d")
    check(Phi_b(b, eta_up) >= delta, "S7: consistent with the Phase 64 lower bound")
    pt, _ = phitilde(b, eta_up)
    check(pt >= delta, "S7: consistent with the G-form lower bound Phi~")
    masses = [F(cell[k], C) for k in range(b)]
    out("    %s: support %d words, C=%d, Pi = P + delta with delta=%s (~%s)" % (
        label, len(c), C, sfrac(delta), fmt(delta, 9)))
    out("      cell masses (digits 0..3): %s ; (1-+p)/4 ~ %s, %s" % (
        " ".join(fmt(x, 6) for x in masses), fmt(div(1 - Pi, 4), 6), fmt(div(1 + Pi, 4), 6)))
    out("      depth %d enclosure: D(mu) <= %s, eta <= %s < Psi^-1(delta) ~ %s ; Phi^-1(delta) ~ %s" % (
        depth, fmt(D_up, 9, True), fmt(eta_up, 9, True), fmt(t_psi, 9), fmt(t_phi, 9)))
    out("      ratio eta_up / Psi^-1(delta) <= %s (nominal bound comparison)" % fmt(div(eta_up, t_psi), 6, True))
    return delta, D_up, eta_up, t_psi, cur_depth8


def compare_actual_mu_t(rA, rB, rC):
    """Exact comparison of certificates A, B, C against the actual Appendix D measure mu_t
    at the matching exact t = Psi^-1(delta)."""
    b = 4
    # A wins against actual mu_t: exact witness u = 49/64
    _, D_up_A, _, t_A, _ = rA
    check(t_A == F(2720145959, 206158432032), "S7: A exact t = Psi^-1(delta)")
    con_A = Construction(b, t_A)
    vals_A = grid_fixed_point(con_A, 3, tag="S7")
    gap_A = F(49, 64) - vals_A[49]
    check(gap_A == F(238943348753, 1649267456256), "S7: A witness u=49/64 exact deficit")
    check(gap_A > D_up_A, "S7: A_beats_actual_mu_t")
    check(D_up_A <= F(144846768, 10 ** 9) < gap_A, "S7: A beats mu_t via 0.144846768 separator")
    out("    actual mu_t comparison (matching exact t = Psi^-1(delta)):")
    out("      A wins vs mu_t: t=%s, u=49/64 gives u-M_A(u)=%s (~%s) > D_A^up <= %s" % (
        sfrac(t_A), sfrac(gap_A), fmt(gap_A, 9), fmt(D_up_A, 9, True)))

    # C wins against actual mu_t: exact witness u = 193/256
    _, D_up_C, _, t_C, _ = rC
    check(t_C == F(5440291817, 2748779113600), "S7: C exact t = Psi^-1(delta)")
    con_C = Construction(b, t_C)
    vals_C = grid_fixed_point(con_C, 4, tag="S7")
    gap_C = F(193, 256) - vals_C[193]
    check(gap_C == F(10749157947263, 109951164544000), "S7: C witness u=193/256 exact deficit")
    check(gap_C > D_up_C, "S7: C_beats_actual_mu_t")
    check(D_up_C <= F(97649994, 10 ** 9) < gap_C, "S7: C beats mu_t via 0.097649994 separator")
    out("      C wins vs mu_t: t=%s, u=193/256 gives u-M_C(u)=%s (~%s) > D_C^up <= %s" % (
        sfrac(t_C), sfrac(gap_C), fmt(gap_C, 9), fmt(D_up_C, 9, True)))

    # B loses to actual mu_t: exact mesh N = 65536 = 4^8 comparison
    _, _, _, t_B, cur8_B = rB
    check(t_B == F(501079525, 103079215968), "S7: B exact t = Psi^-1(delta)")
    con_B = Construction(b, t_B)
    check(con_B.Az[:3] == [F(0), 6 * t_B, con_B.z0]
          and con_B.Av[:3] == [F(0), F(0), div(4 * (con_B.z0 - 6 * t_B), 5)],
          "S7: B low graph A(z) = 4(z - 6t)_+/5 on [0, z0]")
    N = 4 ** 8
    vals_B = grid_fixed_point(con_B, 8, tag="S7")
    check(all(vals_B[i] <= vals_B[i + 1] for i in range(N)), "S7: B mu_t grid monotone")
    check(all(vals_B[i] <= F(i, N) for i in range(N + 1)), "S7: B mu_t grid <= id")
    max_gap_B = F(0)
    for i in range(N + 1):
        g = F(i, N) - vals_B[i]
        if g > max_gap_B:
            max_gap_B = g
    check(max_gap_B == F(23822537409739, 211106234302464), "S7: B mu_t depth-8 max grid deficit")
    check(F(50193, N) - vals_B[50193] == max_gap_B, "S7: B mu_t max attained at i=50193")
    D_mu_B_up = max_gap_B + F(1, N)
    check(D_mu_B_up == F(11912879317619, 105553117151232), "S7: B mu_t discrepancy upper bound")
    mass_B = sum((F(num, den) for x, (num, den) in cur8_B.items() if 41 <= x < 12705), F(0))
    check(mass_B == F(1314788485, 4294967332), "S7: B exact mass on [41/65536, 12705/65536)")
    D_B_lo = mass_B - F(12705 - 41, N)
    check(D_B_lo == F(992953495641, 8796093095936), "S7: B discrepancy lower bound")
    margin_B = D_B_lo - D_mu_B_up
    check(margin_B == F(2562630073, 105553117151232), "S7: B minus mu_t exact margin")
    check(margin_B > 0, "S7: B_loses_to_actual_mu_t")
    out("      B loses to mu_t (mesh N=65536): t=%s, D_B >= %s (~%s) > %s (~%s) >= D(mu_t)" % (
        sfrac(t_B), sfrac(D_B_lo), fmt(D_B_lo, 9), sfrac(D_mu_B_up), fmt(D_mu_B_up, 9, True)))
    out("      B minus mu_t margin >= %s (~%s) > 0" % (sfrac(margin_B), fmt(margin_B, 9)))


# ---------------------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------------------

def main():
    out("Phase 65 W1-W sharp parity law above threshold (Opus) -- exact zero-float checks")
    nodes = ast_audit()
    out("[0] AST self-audit OK (%d nodes): no float/complex literal or constructor, no ast.Div, "
        "no assert, LF-only source" % nodes)

    # Section 1
    cnt = e3_replay()
    check(cnt == [285, 2660, 16471], "S1: E3 counts match the brief")
    out("[1] Appendix E3 replay: cases, A knots, vertex visits: %d %d %d (brief: 285 2660 16471)" % tuple(cnt))

    # Section 2
    out("[2] hostile extension: strip vertices / full line arrangement / u-knot probes (shared Construction.windows)")
    eps_list = [F(1, 4 ** 3), F(1, 4 ** 5), F(1, 4 ** 8), F(1, 4 ** 12), F(1, 2 ** 60), F(1, 10 ** 6)]
    cases = [(4, F(1, 16) - e) for e in eps_list]
    cases += [(4, x) for x in (F(1, 17), F(1, 20), F(1, 63), F(1, 64), F(1, 65),
                               F(1, 64) + F(1, 4 ** 10), F(1, 64) - F(1, 4 ** 10),
                               F(1, 64) + F(1, 10 ** 12), F(1, 64) - F(1, 10 ** 12),
                               F(1, 255), F(1, 256), F(1, 257), F(1, 256) + F(1, 4 ** 12),
                               F(1, 256) - F(1, 4 ** 12), F(1, 4 ** 5), F(1, 4 ** 6) + F(1, 4 ** 14),
                               F(1, 4 ** 6) - F(1, 4 ** 14), F(1, 4 ** 8), F(1, 4 ** 12),
                               F(1, 4 ** 20), F(3, 1000), F(7, 100000), F(1, 10 ** 9))]
    # b = 6: nine pairs in total (eight at/around 6^-2, 6^-3, 6^-4, plus 6^-10)
    for x in (F(1, 36) - F(1, 6 ** 6), F(1, 37), F(1, 216), F(1, 216) + F(1, 6 ** 9),
              F(1, 216) - F(1, 6 ** 9), F(1, 1296), F(1, 1296) + F(1, 6 ** 11),
              F(1, 1296) - F(1, 6 ** 11), F(1, 6 ** 10)):
        cases.append((6, x))
    for bb in (8, 10, 12, 16, 64):
        for x in (F(1, bb ** 2) - F(1, bb ** 6), F(1, bb ** 3), F(1, bb ** 3) + F(1, bb ** 9),
                  F(1, bb ** 3) - F(1, bb ** 9), F(1, bb ** 5)):
            cases.append((bb, x))
    tot_strip = tot_arr = tot_host = 0
    tight_all = {}
    for b, t in cases:
        C = Construction(b, t)
        ns, sl1 = C.verify_strips()
        na, nl, sl2 = C.verify_arrangement()
        nh, sl3 = C.verify_hostile_points(F(1, 10 ** 30))
        check(sl1["E>=u-bt"] == 0 and sl2["E>=u-bt"] == 0, "S2: E lower window attained")
        check(sl1["A>=bf(u/b)"] == 0 and sl2["A>=bf(u/b)"] == 0, "S2: A cone window attained")
        check(sl1["E<=u+p"] == 0 and sl2["E<=u+p"] == 0, "S2: E upper window attained")
        check(sl2["A>=u-bd"] > 0 and sl2["O>=u-p"] >= 0, "S2: A and O lower windows")
        for k in sl2:
            check(sl1[k] == sl2[k], "S2: strip and arrangement minima agree")
        tot_strip += ns
        tot_arr += na
        tot_host += nh
        for k, v in sl2.items():
            tight_all[k] = tight_all.get(k, 0) + (1 if v == 0 else 0)
        if b == 4:
            out("    b=4 t=%s: A-knots=%d strip=%d arrangement=%d (%d lines) near-knot=%d | min slacks %s" % (
                sfrac(t), C.Aknots, ns, na, nl, nh, summarize_slack(sl2)))
    out("    all %d hostile cases (b in 4,6,8,10,12,16,64): strip visits %d, arrangement points %d, "
        "near-knot points %d" % (len(cases), tot_strip, tot_arr, tot_host))
    out("    windows attained with zero slack in how many cases: %s" % " ".join(
        "%s:%d" % (k, tight_all[k]) for k in sorted(tight_all)))
    # the closed endpoint t = b^-2 (z0 = 0), outside the brief's open range
    for b in (4, 6, 10):
        C = Construction(b, F(1, b * b), closed_endpoint=True)
        ns, sl1 = C.verify_strips()
        na, nl, sl2 = C.verify_arrangement()
        check(C.p == 1 - C.r and C.d == C.r, "S2: closed endpoint gives p = 1 - 1/b, d = 1/b")
        out("    closed endpoint b=%d t=b^-2: p=%s d=%s, windows hold (strip %d, arrangement %d)" % (
            b, sfrac(C.p), sfrac(C.d), ns, na))

    # Section 3
    out("[3] exact iterates T^n(id) (piecewise linear, rational knots)")
    hist = {}
    for b, t, n_it in ((4, F(1, 64), 4), (4, F(1, 17), 4), (4, F(1, 256), 4), (6, F(1, 216), 3),
                       (8, F(1, 512), 2)):
        C = Construction(b, t)
        hist[(b, t)] = (C, iterate_checks(C, n_it))

    # Section 4
    out("[4] exact fixed point M* on b-adic grids (finite recursion from M*(0)=0, M*(1)=1)")
    for (b, t), K in (((4, F(1, 64)), 7), ((4, F(1, 17)), 7), ((4, F(1, 256)), 7),
                      ((6, F(1, 216)), 5), ((8, F(1, 512)), 4)):
        C, history = hist[(b, t)]
        vals, gmin, glo = grid_checks(C, K, history)
        Dlo, Dhi = -gmin, -glo
        check(Dlo <= C.d, "S4: D(mu_t) <= d")
        line = "    b=%d t=%s grid b^%d: d=%s (~%s), D(mu_t) in [%s, %s], (d - D)/t in [%s, %s]" % (
            b, sfrac(t), K, sfrac(C.d), fmt(C.d, 9), fmt(Dlo, 9), fmt(min(Dhi, C.d), 9, True),
            fmt(div(C.d - min(Dhi, C.d), t), 4), fmt(div(C.d - Dlo, t), 4, True))
        out(line)
        if (b, t) in ((4, F(1, 17)), (4, F(1, 64)), (6, F(1, 216))):
            check(Dhi < C.d, "S4: the measure mu_t has D strictly below d (grid enclosure)")

    # Section 5
    out("[5] lower-bound functions S, Phi, Psi")
    for b in (4, 6, 8, 10, 16):
        m = b // 2
        P = F(m - 1, b - 1)
        r = F(1, b)
        for K in range(1, 31):
            lo_t, hi_t = F(1, b ** (K + 2)), F(1, b ** (K + 1))
            for t in (lo_t, hi_t, div(lo_t + hi_t, 2), div(lo_t + 3 * hi_t, 4), lo_t + F(1, b ** (K + 9))):
                Sv = S_exact(b, t)
                check(Sv == K * t + div(1, (b - 1) * b ** (K + 1)), "S5: S piecewise formula")
                # periodic form: S(t) = t (K + b^theta/(b-1)), b^theta = b^(-K-1)/t
                bth = div(F(1, b ** (K + 1)), t)
                check(1 <= bth <= b and Sv == t * (K + div(bth, b - 1)), "S5: S = t(lambda + omega(theta))")
                check(Phi_b(b, t) - Psi_b(b, t) == b * m * t, "S5: Phi - Psi = b m t")
            check(b * m * K - b >= b * (m - 1) > 0, "S5: Psi slopes >= b(m-1) > 0")
        top = Psi_b(b, F(1, b * b))
        check(top == 1 - r - P == F(2 * m * m - 2 * m + 1, 2 * m * (2 * m - 1)), "S5: Psi(b^-2) = 1 - 1/b - P")
        check(Psi_b(b, F(1, b * b) + F(1, b ** 5)) < top, "S5: Psi decreasing beyond b^-2")
        # kappa constants at t = b^-K (theta = 0): S/t - K = -(b-2)/(b-1)
        for K in range(2, 40):
            t = F(1, b ** K)
            check(div(S_exact(b, t), t) - K == -F(b - 2, b - 1), "S5: omega(0) = -(b-2)/(b-1)")
            check(div(Phi_b(b, t), b * m * t) - K == -F(b - 2, b - 1) + F(m - 1, m), "S5: kappa_Phi at b^-K")
            check(div(Psi_b(b, t), b * m * t) - K == -F(b - 2, b - 1) - F(1, m), "S5: kappa_Psi at b^-K")
        # finite-N truncation of the kernel-verified chain equals Phi once b^(-N-2) <= eta
        for eta in (F(1, 100), F(1, 10 ** 5), F(3, 4 ** 9), F(1, b ** 7)):
            for N in range(1, 25):
                trunc = b * (m - 1) * eta + b * m * (sum(min(F(1, b ** (n + 1)), eta) for n in range(1, N + 1))
                                                     + div(1, b ** (N + 1) * (b - 1)))
                if F(1, b ** (N + 2)) <= eta:
                    check(trunc == Phi_b(b, eta), "S5: finite-N chain equals Phi(eta)")
                else:
                    check(trunc > Phi_b(b, eta), "S5: finite-N chain exceeds Phi(eta) before saturation")
        out("    b=%d: S piecewise/periodic formulas (K=1..30), Psi range (0, %s] = 1-1/b-P, "
            "kappa_Phi(b^-K) = %s, kappa_Psi(b^-K) = %s" % (
                b, sfrac(top), sfrac(-F(b - 2, b - 1) + F(m - 1, m)), sfrac(-F(b - 2, b - 1) - F(1, m))))
    out("    exact inverses (t_Phi = Phi^-1(delta) <= eta(delta) <= t_Psi = Psi^-1(delta)):")
    for b in (4, 6, 10):
        m = b // 2
        for e in (1, 2, 3, 6, 9, 12, 30):
            delta = F(1, 10 ** e)
            tf = inverse(b, delta, "Phi")
            tp = inverse(b, delta, "Psi")
            check(tf < tp, "S5: sandwich Phi^-1 < Psi^-1")
            yf, yp = div(delta, b * m * tf), div(delta, b * m * tp)
            q = 1000
            lf = log_floor(b, div(1, tf), q)
            lp = log_floor(b, div(1, tp), q)
            # kappa = Y - log_b(1/t) in (Y - (L+1)/q, Y - L/q]
            kf_lo, kf_hi = yf - F(lf + 1, q), yf - F(lf, q)
            kp_lo, kp_hi = yp - F(lp + 1, q), yp - F(lp, q)
            om_hi = -F(b - 2, b - 1)
            om_lo_crude = -2 * F(b - 2, b - 1)
            tol = F(1, q)
            check(kp_hi <= om_hi - F(1, m) + tol, "S5: kappa_Psi <= omega_max - 1/m")
            check(kf_hi <= om_hi + F(m - 1, m) + tol, "S5: kappa_Phi <= omega_max + (m-1)/m")
            check(kp_lo >= om_lo_crude - F(1, m) - tol, "S5: kappa_Psi >= -2(b-2)/(b-1) - 1/m")
            check(kf_lo >= om_lo_crude + F(m - 1, m) - tol, "S5: kappa_Phi >= -2(b-2)/(b-1) + (m-1)/m")
            if b == 4:
                out("      b=4 delta=1e-%d: t_Phi~%s t_Psi~%s t_Psi/t_Phi~%s kappa_Phi in [%s,%s] kappa_Psi in [%s,%s]" % (
                    e, fmt(tf, 12 + e), fmt(tp, 12 + e), fmt(div(tp, tf), 4),
                    fmt(kf_lo, 3), fmt(kf_hi, 3, True), fmt(kp_lo, 3), fmt(kp_hi, 3, True)))

    # Section 6
    out("[6] G-form sharpened lower bound Phi~ (Paper proof in the note; exact evaluation here)")
    s6_closed_count = 0
    for b in (4, 6, 10):
        m = b // 2
        for K in (4, 6, 8, 12):
            for sig in (F(1), F(3, 4), F(1, 2), F(3, 10)):
                eta = sig * F(1, b ** K)
                pt, ybest = phitilde(b, eta)
                ph, ps = Phi_b(b, eta), Psi_b(b, eta)
                eq = b * m * S_exact(b, eta)
                w = div(b * m * eta, b + m - 1)
                pt_closed = b * (m - 1) * eta + (b + m - 1) * S_exact(b, w)
                check(pt == pt_closed, "S6: closed form b(m-1)eta + (b+m-1)S(bm eta/(b+m-1))")
                s6_closed_count += 1
                check(ps < eq <= pt < ph, "S6: Psi < bmS <= Phi~ < Phi")
                if sig == 1:
                    kap = div(pt, b * m * eta) - K
                    check(pt == eq, "S6: at eta = b^-K the equal split is optimal (Phi~ = bmS)")
                    out("    b=%d eta=b^-%d: kappa_Phi~=%s kappa_Phi=%s kappa_Psi=%s; (Phi-Phi~)/(Phi-Psi)~%s" % (
                        b, K, sfrac(kap), sfrac(-F(b - 2, b - 1) + F(m - 1, m)),
                        sfrac(-F(b - 2, b - 1) - F(1, m)), fmt(div(ph - pt, ph - ps), 4)))
                elif b == 4 and K == 8:
                    out("    b=4 eta=%s*4^-8: (Phi-Phi~)/(Phi-Psi)~%s, optimal s1/eta~%s, s3/eta~%s" % (
                        sfrac(sig), fmt(div(ph - pt, ph - ps), 4), fmt(div(m * eta - (m - 1) * ybest, eta), 4),
                        fmt(div(ybest, eta), 4)))
    check(s6_closed_count == 48, "S6: 48 optimizer cases verified against closed form")
    out("    closed-form check: Phi~(eta) = b(m-1)eta + (b+m-1)S(bm eta/(b+m-1)) verified in %d/48 cases" % s6_closed_count)

    # Section 7
    out("[7] exact Markov certificates (b = 4, order-(K-1) Markov invariant measures on K-words)")
    r1 = markov_certificate(parse_cert(CERT_D200), 6, 3, "certificate A (delta ~ 1/5)")
    r2 = markov_certificate(parse_cert(CERT_D100), 6, 3, "certificate B (delta ~ 1/10)")
    r3 = markov_certificate(parse_cert(CERT_D050), 7, 2, "certificate C (delta ~ 1/20)")
    compare_actual_mu_t(r1, r2, r3)

    total = sum(COUNTS.values())
    out("[*] check families: %d ; exact checks passed: %d" % (len(COUNTS), total))
    for k in sorted(COUNTS):
        out("    %s %d" % (k, COUNTS[k]))
    out("ALL CHECKS PASSED")
    flush_rows()


if __name__ == "__main__":
    main()
