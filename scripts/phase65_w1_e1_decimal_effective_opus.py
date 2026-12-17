#!/usr/bin/env python3
"""Phase 65 Wave I, Team E1 (Opus): an effective decimal window theorem for e.

Exact verifier for notes/phase65/w1-e1-decimal-effective-opus.md.

Target.  Let d_1, d_2, ... be the one-based fractional decimal digits of
e = exp(1).  For every integer n >= 2 there is a j with n < j < 2n and
d_j != d_{j+1}.  In Lean the digit d_j is `wordAt 10 1 (Real.exp 1) (j - 1)`.

All arithmetic is exact (int and fractions.Fraction).  The AST self-audit in
section A rejects float and complex literals, the float/complex constructors,
true division (ast.Div), negative literal exponents, assert statements and
dynamic execution.  Every check raises RuntimeError on failure, so `-O`
disables none of them.  Output is LF-terminated ASCII written as bytes, so it
is byte-identical on Windows and Linux.

Run (both must exit 0 with empty stderr and byte-identical stdout):
    python -I -B scripts/phase65_w1_e1_decimal_effective_opus.py
    python -I -B -O scripts/phase65_w1_e1_decimal_effective_opus.py

Sections
  A  AST self-audit, source hash and active failure path
  B  Pade table and the Appendix A1 constants (U = 81, J = 10000, N0 = 50005)
  C  constant-block lemma C(9*10^n) <= 81: exact rational edge cases
  D  smallest J and N0 for the Lean error and two sharper errors; explicit floor
  E  reconstruction R1 = Appendix E1 (binary-splitting factorial series)
  F  reconstruction R2 = Appendix E2 (outward-rounded nested tails)
  G  reconstructions R3 (forward truncated terms) and R4 (Pade convergents)
  H  witnesses, one-based and zero-based indexing, coverage, all windows
  I  corollary: at least 2 + floor(log2(N - 2)) changes among the first N digits
  J  Lean certificate sizing: shortest witness chains and per-witness enclosures
  K  identities behind the sharpened lattice error (linear forms in e)

Evidence scope.  Every computation below is a finite certificate or a finite
measurement.  The infinite tail n >= N0 is a written proof that composes
kernel-verified Lean lemmas; no line of this script is a Lean proof.
"""

import ast
import hashlib
import sys
from fractions import Fraction
from math import factorial

LINES = []


def emit(s):
    LINES.append(s)
    sys.stdout.buffer.write((s + "\n").encode("ascii"))


def require(cond, msg):
    if not cond:
        raise RuntimeError("check failed: " + msg)


def frac(a, b):
    return Fraction(a, b)


def inv(x):
    require(x != 0, "inverse of zero")
    return Fraction(x.denominator, x.numerator)


def sgn_pow(k):
    """(-1)^k as an exact int for k >= 0."""
    return 1 if k % 2 == 0 else -1


def ilog10(x):
    """floor(log10(x)) for an integer x >= 1, by exact comparisons."""
    require(x >= 1, "ilog10 domain")
    n = ((x.bit_length() - 1) * 30103) // 100000
    while 10 ** (n + 1) <= x:
        n += 1
    while n > 0 and 10 ** n > x:
        n -= 1
    return n


def min_n_nine(x):
    """Smallest n >= 0 with x <= 9 * 10^n."""
    n = ilog10(x)
    if x <= 9 * 10 ** n:
        m = n
    else:
        m = n + 1
    require(x <= 9 * 10 ** m and (m == 0 or x > 9 * 10 ** (m - 1)), "min_n_nine")
    return m


def floor_frac(x):
    return x.numerator // x.denominator


def dist_int(x):
    f = x - floor_frac(x)
    return min(f, 1 - f)


# ------------------------------------------------------------------ A. audit
FORBIDDEN_NAMES = {"float", "complex", "eval", "exec", "compile", "__import__",
                   "__truediv__", "__rtruediv__", "__itruediv__"}
ALLOWED_IMPORTS = {"ast", "hashlib", "sys"}
ALLOWED_FROM = {"fractions": {"Fraction"}, "math": {"factorial"}}


def audit_source(src):
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(node.op, ast.Div):
            return "true division"
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            return "float or complex literal"
        if isinstance(node, ast.Assert):
            return "assert"
        if isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES:
            return "forbidden name " + node.id
        if isinstance(node, ast.Attribute) and node.attr in FORBIDDEN_NAMES:
            return "forbidden attribute " + node.attr
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            r = node.right
            if isinstance(r, ast.UnaryOp) and isinstance(r.op, ast.USub):
                return "negative literal exponent"
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name not in ALLOWED_IMPORTS or a.asname is not None:
                    return "import " + a.name
        if isinstance(node, ast.ImportFrom):
            allowed = ALLOWED_FROM.get(node.module)
            if allowed is None:
                return "import from " + str(node.module)
            for a in node.names:
                if a.name not in allowed or a.asname is not None:
                    return "import " + a.name + " from " + str(node.module)
    return None


def section_a():
    with open(__file__, "rb") as fh:
        raw = fh.read()
    lf = raw.replace(b"\r\n", b"\n")
    src = lf.decode("utf-8")
    verdict = audit_source(src)
    require(verdict is None, "own source audit: " + str(verdict))
    nodes = sum(1 for _ in ast.walk(ast.parse(src)))
    fixtures = [
        "x = 1 / 2", "x = 1.5", "x = 2j", "x = 4\nx /= 2", "assert True",
        "float(1)", "complex(1, 2)", "eval('1')", "exec('1')", "import os",
        "import math", "from math import log", "x = 10 ** -1",
        "import fractions as fr", "y = (1).__truediv__(2)",
        "from fractions import Fraction as F",
    ]
    rejected = sum(1 for f in fixtures if audit_source(f) is not None)
    require(rejected == len(fixtures), "fixture rejection %d/%d" % (rejected, len(fixtures)))
    accepted = ["x = 7 // 2", "from fractions import Fraction", "y = Fraction(1, 3) * 3"]
    require(all(audit_source(f) is None for f in accepted), "accepted fixtures")
    tripped = False
    try:
        require(False, "deliberate")
    except RuntimeError:
        tripped = True
    require(tripped, "failure path")
    emit("A source sha256 (LF-normalised) %s" % hashlib.sha256(lf).hexdigest())
    emit("A AST audit passed on %d nodes; %d/%d forbidden fixtures rejected; %d allowed "
         "fixtures accepted; failure path active" % (nodes, rejected, len(fixtures), len(accepted)))


# ---------------------------------------------------- B. Pade table and A1
KMAX = 10012


def pade_table():
    D = [1, 1]
    NUM = [1, 3]
    for k in range(1, KMAX):
        D.append((4 * k + 2) * D[k] + D[k - 1])
        NUM.append((4 * k + 2) * NUM[k] + NUM[k - 1])
    return D, NUM


def section_b(D, NUM):
    require(D[:6] == [1, 1, 7, 71, 1001, 18089], "D_0..D_5")
    require(NUM[:6] == [1, 3, 19, 193, 2721, 49171], "N_0..N_5")
    for k in range(0, 2001):
        require(NUM[k + 1] * D[k] - NUM[k] * D[k + 1] == 2 * sgn_pow(k), "determinant %d" % k)
    for k in (8839, 8840, 8841, 9999, 10000, 10001):
        require(NUM[k + 1] * D[k] - NUM[k] * D[k + 1] == 2 * sgn_pow(k), "determinant %d" % k)
    for k in range(0, KMAX):
        require(D[k] % 2 == 1 and NUM[k] % 2 == 1, "odd columns %d" % k)
        require(D[k + 1].bit_length() >= k + 1, "pade_lower_bound 2^k <= D_{k+1} at %d" % k)
    for k in range(1, KMAX):
        require(0 < D[k - 1] <= D[k], "monotone %d" % k)
        require((4 * k + 2) * D[k] < D[k + 1] <= (4 * k + 3) * D[k], "ratio window %d" % k)
    emit("B Pade table k <= %d: recurrence heads, determinant 2(-1)^k (k <= 2000 and near J), "
         "odd columns, 2^k <= D_{k+1}, (4k+2)D_k < D_{k+1} <= (4k+3)D_k" % (KMAX - 1))

    J, N0, U = 10000, 50005, 81
    require(4 * J + 3 == 40003 and 40003 < 10 ** 5, "4J+3 < 10^5")
    require(5 * (J + 1) == N0, "5(J+1) = N0")
    crude = (4 * J + 3) ** (J + 1)
    require(D[J + 1] <= (4 * J + 3) ** J <= crude, "Q_{J+1} <= (4J+3)^J <= (4J+3)^{J+1}")
    require(crude < 10 ** (5 * (J + 1)), "(4J+3)^{J+1} < 10^{5(J+1)}")
    require(10 ** (5 * (J + 1)) < 9 * 10 ** N0, "10^{5(J+1)} < 9*10^N0")
    exact_n = min_n_nine(D[J + 1])
    crude_n = min_n_nine(crude)
    emit("B A1 tail constants: 4J+3 = 40003 < 10^5, 5(J+1) = 50005; D_{10001} has %d digits; "
         "smallest n with D_{10001} <= 9*10^n is %d (exact) and %d via (4J+3)^{J+1}"
         % (ilog10(D[J + 1]) + 1, exact_n, crude_n))

    # growth: 2^(i-1) <= D_i <= 4q = 36*10^n forces i <= bit_length(36*10^n)
    worst22 = 0
    for n in range(8, 4001):
        imax = (36 * 10 ** n).bit_length()
        require(imax <= 4 * n + 7 <= 22 * n, "index bound at n = %d" % n)
        require(9 * 10 ** n <= 2 ** (4 * n + 4), "9*10^n <= 2^(4n+4) at %d" % n)
        if imax > worst22:
            worst22 = imax
    fails = [m for m in range(1, 400) if not (4096 * (22 * m) ** 2 < 2 ** m)]
    first = max(fails) + 1
    require(first <= 64, "4096(22n)^2 < 2^n threshold")
    require(4096 * (22 * 64) ** 2 < 2 ** 64, "base case n = 64")
    # induction step: (n+1)^2 < 2n^2 for n >= 3, since 2n^2-(n+1)^2 = (n-1)^2 - 2
    for n in range(3, 10001):
        require((n + 1) ** 2 < 2 * n * n, "step inequality %d" % n)
        require(2 * n * n - (n + 1) ** 2 == (n - 1) ** 2 - 2, "step identity %d" % n)
    # coefficient checks: i <= 22n gives 129(4i+3) <= 11739 n^2 and 2^8 * 8 i^2 <= 991232 n^2,
    # both below 4096 * 484 n^2 = 1982464 n^2
    require(129 * 88 + 129 * 3 == 11739 and 11739 < 1982464, "129(4i+3) coefficient")
    require(256 * 8 * 484 == 991232 and 991232 < 1982464, "8 i^2 < 2^(n-8) coefficient")
    for n in range(64, 3001):
        i = 22 * n
        require(129 * (4 * i + 3) < 2 ** n and 8 * i * i < 2 ** (n - 8), "growth at n = %d" % n)
    require(J + 1 >= 260 and U <= 129 and 1 <= U, "coordinates index and noncoincidence range")
    require(2 * 64 * U * U < (257 - 2 * U) * (J + 1), "64*81^2/(J+1) < 257/2 - 81")
    emit("B growth: for 8 <= n <= 4000, Q_i <= 36*10^n forces i <= 4n+7 <= 22n; "
         "4096(22n)^2 < 2^n holds for all n >= %d (checked to 399; base 64 + step (n+1)^2 < 2n^2); "
         "129(4i+3) < 2^n and 8i^2 < 2^(n-8) checked for i = 22n, 64 <= n <= 3000" % first)
    emit("B lattice: 2*64*81^2 = %d < 95*(J+1) = %d; J+1 = 10001 >= 260; U = 81 <= 129"
         % (2 * 64 * U * U, 95 * (J + 1)))


# ------------------------------------------------- C. constant-block lemma
def section_c():
    # exact rational test numbers x = 2 + (prefix, block, tail) with the block
    # d^n at one-based positions n+1..2n and an arbitrary tail t' in [0, 1)
    prefix_digits = "7182818284"
    tails = [frac(0, 1), frac(1, 3), frac(2, 3), frac(1, 7), frac(5, 11),
             1 - frac(1, 10 ** 30), frac(1, 10 ** 30), frac(1, 2), frac(9, 10), frac(1, 10)]
    tested = 0
    worst = frac(0, 1)
    worst_open = frac(0, 1)
    attained = []
    nonnearest = 0
    for n in range(1, 9):
        q = 9 * 10 ** n
        for d in range(10):
            for tp in tails:
                head = int(prefix_digits[:n]) if n > 0 else 0
                block = int(str(d) * n) if d > 0 else 0
                x = 2 + (frac(head * 10 ** n + block, 1) + tp) * frac(1, 10 ** (2 * n))
                # the greedy digits at positions n+1..2n are all d
                y = x * 10 ** n
                for pos in range(n):
                    y = (y - floor_frac(y)) * 10
                    require(floor_frac(y) == d, "block digit")
                t = x * 10 ** n - floor_frac(x * 10 ** n)
                require(9 * t - d == (9 * tp - d) * frac(1, 10 ** n), "identity 9t-d = 10^-L(9t'-d)")
                C = q * dist_int(q * x)
                require(C <= 81, "C(9*10^n) <= 81")
                require(C <= 9 * abs(9 * tp - d), "C <= 9|9t'-d|")
                z = 9 * floor_frac(x * 10 ** n) + d
                require(q * abs(q * x - z) <= 81, "Lean integer z = 9 floor(10^n x) + d")
                if dist_int(q * x) != abs(q * x - z):
                    nonnearest += 1
                    require(n == 1, "z fails to be nearest only when L = 1")
                if C > worst:
                    worst = C
                if 0 < tp < 1 and C > worst_open:
                    worst_open = C
                if C == 81:
                    attained.append((n, d, str(tp)))
                tested += 1
    # C = 81 exactly only for the terminating tail t' = 0 after a block of nines;
    # for 0 < t' < 1 (in particular for every irrational x) the bound is strict
    require(worst == 81, "bound 81 attained")
    require(all(dd == 9 and tt == "0" for nn, dd, tt in attained), "attained only at d = 9, t' = 0")
    require(worst_open < 81 and 81 - worst_open == frac(81, 10 ** 30), "open tails stay below 81")
    # sharpness: d = 0 with tail -> 1 and d = 9 with tail -> 0 give C -> 81
    n = 5
    q = 9 * 10 ** n
    for K in (5, 10, 20):
        tp = 1 - frac(1, 10 ** K)
        x = 2 + (frac(71828 * 10 ** n, 1) + tp) * frac(1, 10 ** (2 * n))
        require(q * dist_int(q * x) == 81 * tp, "d = 0 extreme")
        tp = frac(1, 10 ** K)
        x = 2 + (frac(71828 * 10 ** n + 99999, 1) + tp) * frac(1, 10 ** (2 * n))
        require(q * dist_int(q * x) == 81 * (1 - tp), "d = 9 extreme")
    emit("C constant block: %d exact cases (n = 1..8, d = 0..9, 10 tails) satisfy "
         "C(9*10^n) <= 9|9t'-d| <= 81 with the Lean integer z = 9*floor(10^n x)+d; "
         "z is not nearest in %d cases, all with n = 1; C = 81 is attained in %d cases, all "
         "d = 9 with terminating tail t' = 0; for 0 < t' < 1 the maximum is 81 - %s"
         % (tested, nonnearest, len(attained), str(81 - worst_open)))


def small_e_enclosure(M):
    A = 1
    for k in range(1, M + 1):
        A = k * A + 1
    return A, factorial(M)


def section_c_actual():
    # nearest numerators of 9*10^n e for small n: the pair (P, q) is often unreduced
    A, B = small_e_enclosure(80)
    unreduced = []
    small_C = []
    for n in range(1, 61):
        q = 9 * 10 ** n
        lo = q * A
        hi = q * (A + 1)
        fl = lo // B
        require(hi // B == fl, "floor of q e determined")
        # fractional part relative to 1/2: decide nearest integer
        twice_lo = 2 * lo - (2 * fl + 1) * B
        twice_hi = 2 * hi - (2 * fl + 1) * B
        require((twice_lo > 0) == (twice_hi > 0) and twice_lo != 0, "nearest determined")
        P = fl + 1 if twice_lo > 0 else fl
        g = gcd_int(P, q)
        if g > 1:
            unreduced.append((n, g))
        # a constant window [n+1, 2n] would force C <= 81: measure which side C is on
        ends = [abs(q * A - P * B) * q, abs(q * (A + 1) - P * B) * q]
        require((q * A - P * B) * (q * (A + 1) - P * B) > 0, "sign of qe - P determined")
        if min(ends) > 81 * B:
            pass
        elif max(ends) <= 81 * B:
            small_C.append(n)
        else:
            require(False, "C(9*10^n) versus 81 undetermined at n = %d" % n)
    require(small_C == [1], "C(9*10^n) <= 81 only at n = 1 (window of length one)")
    emit("C actual e, 1 <= n <= 60 (finite measurement): C(9*10^n) <= 81 only at n = 1, where "
         "[n+1, 2n] has length one; nearest pair (P, 9*10^n) is unreduced for %d values of n "
         "(first (n, gcd): %s)" % (len(unreduced), str(unreduced[:4])))


def gcd_int(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


# ------------------------------------------- D. smallest J, N0, explicit floor
U81 = Fraction(81)
GAP = frac(95, 2)


def err_lean(J, U=U81):
    return 64 * U * U * frac(1, J + 1)


def err_internal(J, U=U81):
    return 32 * U * U * frac(1, 4 * J + 2) + 32 * U * U * frac(1, 4 * J + 6)


def g_sharp(J, r, U=U81):
    K1, K2 = 4 * J + 2, 4 * J + 6
    base = U * inv(r) + frac(2, K2) * r
    return base * base * frac(1, 2 * K1) + frac(2, K2) * r * r


def err_sharp(J, U=U81):
    return max(g_sharp(J, frac(1, 4), U), g_sharp(J, 4 * U, U))


def err_twocase(J, U=U81):
    K1, K2 = 4 * J + 2, 4 * J + 6
    low = (4 * U + frac(2, K2)) ** 2 * frac(1, 2 * K1) + frac(2, K2)
    high = (U + 8 * U * frac(1, K2)) ** 2 * frac(1, 2 * K1) + 32 * U * U * frac(1, K2)
    return max(low, high)


def smallest_J(err, strict):
    J = 259
    while True:
        e = err(J)
        if (e < GAP) if strict else (e <= GAP):
            return J
        J += 1


def section_d(D):
    rows = []
    tiers = [("lean 64U^2/(k+1)", err_lean, False),
             ("internal 32U^2/(4k+2)+32U^2/(4k+6)", err_internal, True),
             ("sharp max(g(1/4),g(4U))", err_sharp, False),
             ("two-case r<=1|r>=1", err_twocase, False)]
    result = {}
    for name, err, strict in tiers:
        J = smallest_J(err, strict)
        require(not ((err(J - 1) < GAP) if strict else (err(J - 1) <= GAP)), "minimality " + name)
        for k in (J, J + 1, J + 50, 2 * J, 10 * J):
            require(err(k) <= err(J), "monotone in k " + name)
        exact_n = min_n_nine(D[J + 1])
        crude_n = min_n_nine((4 * J + 3) ** (J + 1))
        result[name] = (J, exact_n, crude_n)
        rows.append("%s: J_min = %d, N0 = %d (exact D_{J+1}), %d via (4J+3)^{J+1}"
                    % (name, J, exact_n, crude_n))
    for r in rows:
        emit("D " + r)
    require(result["lean 64U^2/(k+1)"][0] == 8840, "lean J_min")
    require(result["internal 32U^2/(4k+2)+32U^2/(4k+6)"][0] == 2210, "internal J_min")
    require(result["sharp max(g(1/4),g(4U))"][0] == 1104, "sharp J_min")
    require(result["two-case r<=1|r>=1"][0] == 1121, "two-case J_min")
    # Lean's final weakening: 32/(4k+2) + 32/(4k+6) < 64/(k+1) for every k >= 1
    for k in range(1, 20001):
        require(frac(32, 4 * k + 2) + frac(32, 4 * k + 6) < frac(64, k + 1), "weakening %d" % k)
    # the sharp bound dominates g on [1/4, 4U] (convexity); rational grid sanity check
    J = 1104
    gmax = err_sharp(J)
    grid = 0
    for num in range(1, 1297):
        r = frac(num, 4)
        if r < frac(1, 4) or r > 4 * U81:
            continue
        require(g_sharp(J, r) <= gmax, "convexity grid")
        grid += 1
    emit("D Lean weakening 32/(4k+2)+32/(4k+6) < 64/(k+1) for 1 <= k <= 20000; "
         "g(r) <= max(g(1/4), g(324)) on %d grid points r = m/4 at J = 1104" % grid)
    # explicit floor: for J = 10000, every n with D_{10001} <= 9*10^n has C(9*10^n) > 418/5
    c = frac(418, 5)
    require(1 <= c <= 129, "U = 418/5 lies in [1, 129]")
    require(c + 64 * c * c * frac(1, 10001) <= frac(257, 2), "c + 64c^2/10001 <= 257/2")
    c2 = frac(419, 5)
    require(c2 + 64 * c2 * c2 * frac(1, 10001) > frac(257, 2), "418/5 is the best tenth")
    emit("D explicit floor: c = 418/5 satisfies c + 64c^2/10001 <= 257/2 (419/5 fails), so "
         "C(9*10^n) > 418/5 for every n >= 41682 (n >= 50005 via the crude bound)")
    return result


# ------------------------------------------------ E. R1 = Appendix E1
def section_e():
    J, N, M = 10000, 50005, 30000
    require(4 * J + 3 < 10 ** 5 and 5 * (J + 1) <= N, "E1 constants 1")
    require(2 * 64 * 81 ** 2 < (257 - 2 * 81) * (J + 1), "E1 constants 2")
    require(4096 * (22 * 64) ** 2 < 2 ** 64, "E1 constants 3")

    def interval(lo, hi):
        # compose t -> k*t + 1 for k = lo, ..., hi in increasing time order
        if lo == hi:
            return lo, 1
        mid = (lo + hi) // 2
        a, c = interval(lo, mid)
        b, d = interval(mid + 1, hi)
        return a * b, b * c + d

    B, C = interval(1, M)
    A = B + C
    require(B == factorial(M), "B = M!")
    places = 2 * N
    x = 10 ** places
    H = A * x // B
    require((A + 1) * x // B == H, "single enclosing decimal prefix")

    def digit(j):
        return H // 10 ** (places - j) % 10

    n = 2
    W = []
    while n < N:
        j = 2 * n - 1
        while j > n and digit(j) == digit(j + 1):
            j -= 1
        require(n < j < 2 * n, "E1 window")
        W.append((j, digit(j), digit(j + 1)))
        n = j
    emit("E R1 (Appendix E1, M = 30000, places = 100010): Tail starts at %d with %d witnesses"
         % (N, len(W)))
    emit("E R1 witnesses " + str(W))
    return A, B, H, places, W


# ------------------------------------------------ F. R2 = Appendix E2
def section_f(W):
    s = 10 ** 65056
    k = 20000
    lo, hi = s, s + (s + k - 1) // k
    while k:
        lo, hi = s + lo // k, s + (hi + k - 1) // k
        k -= 1
    n = 2
    for j, a, b in W:
        t = 10 ** (65056 - j - 1)
        require(lo // t == hi // t and lo // t % 100 == 10 * a + b, "E2 digits at %d" % j)
        require(n < j < 2 * n and a != b, "E2 chain at %d" % j)
        n = j
    require(n >= 50005, "E2 reaches the tail")
    emit("E R2 (Appendix E2, s = 10^65056, k = 20000): interval width %d units; "
         "Independent interval check passed through n = %d" % (hi - lo, n - 1))
    return lo, hi


# ------------------------------------------ G. R3 and R4 independent checks
P3 = 65100


def section_g(A1, B1, H1, places1, lo2, hi2, D, NUM):
    # R3: forward truncated terms t_i = floor(t_{i-1}/i), t_0 = 10^P3.
    # 0 <= 10^P3/i! - t_i < 2 and the tail after the first zero term is < 3,
    # so 10^P3 e lies in (S, S + 2M + 3).
    t = 10 ** P3
    S = t
    i = 1
    while t:
        t //= i
        S += t
        i += 1
    M3 = i - 1
    lo3, hi3 = S, S + 2 * M3 + 2          # bounds for floor(10^P3 e)
    # R4: Pade convergents, k even: N_k/D_k < e < N_{k+1}/D_{k+1}
    k4 = 8840
    F4lo = 10 ** P3 * NUM[k4] // D[k4]
    F4hi = 10 ** P3 * NUM[k4 + 1] // D[k4 + 1]
    require(F4lo == F4hi, "R4 floor determined")
    F = F4lo
    # cross-checks
    F1 = H1 // 10 ** (places1 - P3)
    require(F1 == F, "R1 and R4 agree on floor(10^65100 e)")
    require(lo3 <= F <= hi3, "R3 brackets the common floor")
    agree3 = 0
    while lo3 // 10 ** agree3 != hi3 // 10 ** agree3:
        agree3 += 1
    require(agree3 <= 8, "R3 determines all but at most 8 trailing digits")
    sF = F // 10 ** (P3 - 65056)
    require(lo2 <= sF <= hi2, "R2 interval contains floor(10^65056 e)")
    # R1 enclosure lies inside the R4 enclosure
    require(NUM[k4] * B1 < A1 * D[k4] and (A1 + 1) * D[k4 + 1] < NUM[k4 + 1] * B1, "R1 inside R4")
    # sign and size of D_k e - N_k for k <= 300, measured with the R1 enclosure
    for k in range(0, 301):
        lowv = D[k] * A1 - NUM[k] * B1          # B1 * (D_k e - N_k) > lowv
        highv = D[k] * (A1 + 1) - NUM[k] * B1   # B1 * (D_k e - N_k) < highv
        if k % 2 == 0:
            require(lowv > 0 and D[k + 1] * highv < 2 * B1, "Pade even %d" % k)
        else:
            require(highv < 0 and D[k + 1] * (-lowv) < 2 * B1, "Pade odd %d" % k)
    emit("G R3 (forward truncated terms, P = 65100, %d terms) brackets floor(10^65100 e) "
         "to %d trailing digits; R4 (N_8840/D_8840 < e < N_8841/D_8841) fixes it exactly; "
         "R1 = R4 on all 65100 digits; R2 interval contains floor(10^65056 e); "
         "R1 enclosure lies inside R4; sign (-1)^k and |D_k e - N_k| < 2/D_{k+1} measured for k <= 300"
         % (M3, agree3))
    return F


def to_digits(x, k, cache):
    """The k decimal digits of 0 <= x < 10^k, most significant first."""
    if k <= 40:
        out = []
        for _ in range(k):
            x, r = divmod(x, 10)
            out.append(r)
        out.reverse()
        return out
    h = k // 2
    p = cache.get(h)
    if p is None:
        p = 10 ** h
        cache[h] = p
    hi_part, lo_part = divmod(x, p)
    return to_digits(hi_part, k - h, cache) + to_digits(lo_part, h, cache)


W_STATED = [(3, 8, 2), (5, 8, 1), (9, 8, 4), (17, 3, 5), (33, 2, 4), (65, 2, 4), (128, 9, 6),
            (255, 4, 8), (509, 1, 5), (1017, 4, 3), (2033, 7, 8), (4065, 2, 3), (8129, 8, 2),
            (16257, 4, 3), (32513, 5, 9), (65025, 4, 9)]


# ------------------------------------------ H. witnesses, indexing, coverage
def section_h(F, W1):
    require(F // 10 ** P3 == 2, "integer part 2")
    dl = to_digits(F - 2 * 10 ** P3, P3, {})
    d = [None] + dl                       # d[j] = one-based digit
    require(d[1:11] == [7, 1, 8, 2, 8, 1, 8, 2, 8, 4], "first ten digits")
    require(W1 == W_STATED, "R1 regenerates the 16 stated triples")
    # stated triples against the exact digits, in both index conventions
    n = 2
    for j, a, b in W_STATED:
        require(d[j] == a and d[j + 1] == b and a != b, "witness digits at %d" % j)
        i = j - 1                         # Lean index: wordAt 10 1 e i = d_{i+1}
        require(d[i + 1] == a and d[i + 2] == b, "zero-based wordAt index")
        require(n <= i and i + 1 < 2 * n, "Lean window n <= i, i+1 < 2n at n = %d" % n)
        require(n < j < 2 * n, "one-based window")
        n = j
    # coverage of the triples: j covers ceil((j+1)/2) <= n <= j-1
    covered_to = 1
    for j, a, b in W_STATED:
        low = (j + 2) // 2
        require(low <= covered_to + 1, "contiguous coverage at %d" % j)
        covered_to = max(covered_to, j - 1)
    require(covered_to == 65024, "coverage reaches 65024")
    # n = 1: the window n < j < 2n is empty
    require(not any(1 < j < 2 for j in range(0, 10)), "empty window at n = 1")
    require(all(not ((j + 2) // 2 <= 1 <= j - 1) for j, a, b in W_STATED), "no triple covers n = 1")
    # brute force over every n in [2, 65024] via the first change at or after n+1
    L = P3 - 1
    nxt = [0] * (L + 2)
    nxt[L + 1] = L + 10
    nxt[L] = L + 10
    for j in range(L - 1, 0, -1):
        nxt[j] = j if d[j] != d[j + 1] else nxt[j + 1]
    worst_ratio_n = 0
    for n in range(2, 65025):
        j = nxt[n + 1]
        require(j + 1 <= P3 and n < j < 2 * n, "window at n = %d" % n)
        if j - n > worst_ratio_n:
            worst_ratio_n = j - n
    # the first changes after n agree with the greedy witnesses' validity and the
    # tail overlap [N0, 65024] is non-empty for each tail cut used in the note
    overlaps = []
    for N0 in (50005, 41682, 36374, 40213):
        require(N0 <= 65024, "overlap with tail")
        overlaps.append("%d..65024" % N0)
    longest = 1
    run = 1
    for j in range(2, L + 1):
        if d[j] == d[j - 1]:
            run += 1
            if run > longest:
                longest = run
        else:
            run = 1
    emit("H exact digits d_1..d_65100 = 7182818284...; the 16 stated triples match R1, the exact "
         "digits and Lean index wordAt 10 1 e (j-1) = d_j; they cover n = 2..65024 contiguously")
    emit("H brute force: for every 2 <= n <= 65024 the first change after n lies in (n, 2n), at most "
         "%d places after n; n = 1 has the empty window; tail overlaps checked: %s"
         % (worst_ratio_n, ", ".join(overlaps)))
    emit("H finite measurement: longest constant run among d_1..d_65099 has length %d" % longest)
    return d


# ------------------------------------------------ I. logarithmic corollary
def section_i(d):
    L = P3 - 1
    T = [0] * (L + 2)                     # T[N] = #{1 <= j <= N-1 : d_j != d_{j+1}}
    for N in range(2, L + 2):
        T[N] = T[N - 1] + (1 if d[N - 1] != d[N] else 0)
    require(d[1] != d[2] and d[2] != d[3], "changes at 1 and 2")
    equal_cases = []
    for N in range(3, L + 2):
        bound = 2 + ((N - 2).bit_length() - 1)
        require(T[N] >= bound, "corollary at N = %d" % N)
        if N <= 100 and T[N] == bound:
            equal_cases.append(N)
    small = [(N, T[N], 2 + ((N - 2).bit_length() - 1)) for N in (3, 4, 5, 6, 10, 18, 34, 66, 100)]
    # inductive chain: j_0 = 2, j_{m+1} = first change after j_m, j_{m+1} <= 2 j_m - 1,
    # hence j_m - 1 <= 2^m (j_0 - 1) = 2^m
    chain = [2]
    while True:
        jm = chain[-1]
        if jm + 2 > L:
            break
        nxtj = jm + 1
        while nxtj < L and d[nxtj] == d[nxtj + 1]:
            nxtj += 1
        if nxtj >= L:
            break
        require(nxtj <= 2 * jm - 1, "chain doubling at %d" % jm)
        chain.append(nxtj)
    for m, jm in enumerate(chain):
        # for m >= 20 the bound 2^m + 1 exceeds every position below 65100
        require(jm - 1 <= (1 << min(m, 20)), "j_m <= 2^m + 1 at m = %d" % m)
    emit("I corollary T(N) >= 2 + floor(log2(N-2)) checked for 3 <= N <= %d (equality for N in %s); "
         "(N, T(N), bound) samples %s" % (L + 1, str(equal_cases), str(small)))
    emit("I inductive chain from j_0 = 2 with j_{m+1} <= 2 j_m - 1 checked for %d steps; "
         "j_m <= 2^m + 1 throughout" % (len(chain) - 1))
    emit("I comparison: T(65100) = %d, while 2 + floor(log2(65098)) = %d (finite measurement)"
         % (T[L + 1], 2 + (65098).bit_length() - 1))


# ---------------------------------------------------- J. Lean sizing
def shortest_chain(d, N0):
    """Greedy chain from n = 2; the last triple is the smallest change j >= N0
    that still lies below 2 n_prev.  Returns the chain of positions."""
    chain = []
    n = 2
    while True:
        if 2 * n - 1 >= N0:
            j = N0
            while not (d[j] != d[j + 1]):
                j += 1
            require(n < j < 2 * n, "final witness window")
            chain.append(j)
            return chain
        j = 2 * n - 1
        while j > n and d[j] == d[j + 1]:
            j -= 1
        require(n < j < 2 * n, "chain window")
        chain.append(j)
        n = j


def bs_series(lo, hi):
    if lo == hi:
        return lo, 1
    mid = (lo + hi) // 2
    a, c = bs_series(lo, mid)
    b, e = bs_series(mid + 1, hi)
    return a * b, b * c + e


def section_j(d, tiers):
    cuts = [("brief J=10000 crude", 50005), ("J=10000 exact", 41682),
            ("lean J=8840 crude", tiers["lean 64U^2/(k+1)"][2]),
            ("lean J=8840 exact", tiers["lean 64U^2/(k+1)"][1]),
            ("internal J=2210 crude", tiers["internal 32U^2/(4k+2)+32U^2/(4k+6)"][2]),
            ("internal J=2210 exact", tiers["internal 32U^2/(4k+2)+32U^2/(4k+6)"][1]),
            ("sharp J=1104 crude", tiers["sharp max(g(1/4),g(4U))"][2]),
            ("sharp J=1104 exact", tiers["sharp max(g(1/4),g(4U))"][1]),
            ("two-case J=1121 crude", tiers["two-case r<=1|r>=1"][2])]
    lasts = []
    for name, N0 in cuts:
        ch = shortest_chain(d, N0)
        last = ch[-1]
        require(ch[:-1] == [j for j, a, b in W_STATED][:len(ch) - 1], "greedy prefix = stated triples")
        lasts.append(last)
        emit("J tail cut %s N0 = %d: %d triples (stated prefix + last triple (%d, %d, %d)), "
             "digits needed through d_%d" % (name, N0, len(ch), last, d[last], d[last + 1], last + 1))
    # per-witness factorial enclosures: smallest M with M! >= 10^(j+3), then
    # floor(A 10^(j+1)/M!) = floor((A+1) 10^(j+1)/M!) decides d_j and d_{j+1}
    need = sorted(set([j for j, a, b in W_STATED] + lasts))
    sizes = {}
    fact = 1
    M = 1
    for j in need:
        target = 10 ** (j + 3)
        while fact < target:
            M += 1
            fact *= M
        B, C = bs_series(1, M)
        require(B == fact, "binary splitting product")
        A = B + C
        x = 10 ** (j + 1)
        fl = A * x // B
        require((A + 1) * x // B == fl, "per-witness enclosure decides floor(10^(j+1) e)")
        require(fl % 100 == 10 * d[j] + d[j + 1], "per-witness digits")
        sizes[j] = (j, M, ilog10(B) + 1)
    emit("J per-witness enclosures (j, M, digits of M!) with M! >= 10^(j+3), stated triples: "
         + str([sizes[j] for j, a, b in W_STATED]))
    emit("J same for the alternative last triples: "
         + str([sizes[j] for j in sorted(set(lasts)) if j not in [w[0] for w in W_STATED]]))


# ------------------------------------------------ K. sharpened lattice algebra
def section_k(D, NUM):
    # Represent alpha + beta*e as (alpha, beta).  For integers q, p and k >= 1 put
    # s = (-1)^k, a = -s(N_k q - D_k p), b = s(N_{k+1} q - D_{k+1} p), den = D_{k+1},
    # r = q/den, v = D_k/den, Y = q(qe - p), err = den e - N_{k+1}.
    def lin(alpha, beta):
        return (Fraction(alpha), Fraction(beta))

    def add(u, w):
        return (u[0] + w[0], u[1] + w[1])

    def scale(c, u):
        return (c * u[0], c * u[1])

    count = 0
    for k in range(1, 26):
        s = sgn_pow(k)
        den, dk = D[k + 1], D[k]
        for q in (7, 8, 9, 90, 900, 9000, 123456, 9 * 10 ** 12):
            for p in (-3, 0, 1, 19, 2 * q + 1, 3 * q - 1, 27183 * q // 10000):
                a = -s * (NUM[k] * q - dk * p)
                b = s * (NUM[k + 1] * q - den * p)
                require(2 * q == a * den + b * dk, "coordinate identity 2q = a D_{k+1} + b D_k")
                r = frac(q, den)
                v = frac(dk, den)
                Y = lin(-q * p, q * q)
                errden = lin(-den * NUM[k + 1], den * den)      # den * err
                lhs1 = add(Y, scale(-1, add(lin(s * b * r, 0), scale(r * r, errden))))
                require(lhs1 == (0, 0), "(I1) Y = s b r + r^2 den err")
                require(2 * r == a + b * v, "(I2) 2r = a + b v")
                lhs3 = add(Y, scale(-1, add(lin(s * a * b * frac(1, 2) + s * b * b * v * frac(1, 2), 0),
                                            scale(r * r, errden))))
                require(lhs3 == (0, 0), "(I3) Y - s ab/2 = s b^2 v/2 + r^2 den err")
                count += 1
    emit("K identities (I1) Y = s b r + r^2 den err, (I2) 2r = a + b v, (I3) Y - s ab/2 = "
         "s b^2 v/2 + r^2 den err hold as linear forms in e for %d (k, q, p) triples" % count)


def main():
    section_a()
    D, NUM = pade_table()
    section_b(D, NUM)
    section_c()
    section_c_actual()
    tiers = section_d(D)
    A1, B1, H1, places1, W1 = section_e()
    lo2, hi2 = section_f(W_STATED)
    F = section_g(A1, B1, H1, places1, lo2, hi2, D, NUM)
    d = section_h(F, W1)
    section_i(d)
    section_j(d, tiers)
    section_k(D, NUM)
    digest = hashlib.sha256("\n".join(LINES).encode("ascii")).hexdigest()
    emit("Z all checks passed; sha256 of the preceding %d lines %s" % (len(LINES), digest))
    sys.stdout.buffer.flush()


if __name__ == "__main__":
    main()
