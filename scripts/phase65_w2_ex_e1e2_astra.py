"""Phase 65 W2-Ex-E1E2. Standalone integer and rational certificates.

Run from the repository root with python -I -B, optionally adding -O.
No file inputs except this source. The analytic reductions are in the note.
"""

import ast
import hashlib
import math
import sys
from fractions import Fraction as F
from pathlib import Path


class Failure(Exception):
    """A failed certificate or a prohibited source construct."""


def check(ok, context):
    if not ok:
        raise Failure(context)


def reject(fn, *args):
    try:
        fn(*args)
    except Failure:
        return
    raise Failure(("negative fixture accepted", fn.__name__, args))


def audit(src):
    check(not src.startswith(b"\xef\xbb\xbf") and b"\r" not in src, "source encoding")
    banned = {"float", "complex"}
    for node in ast.walk(ast.parse(src)):
        check(not isinstance(node, (ast.Div, ast.Assert)), type(node).__name__)
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in banned, "inexact literal")
        if isinstance(node, ast.Name):
            check(node.id not in banned, "inexact name")
        if isinstance(node, ast.Attribute):
            check(node.attr not in banned, "inexact attribute")
        if isinstance(node, ast.ImportFrom):
            check(all(x.name not in banned for x in node.names), "inexact import")


def guard():
    audit(Path(__file__).read_bytes())
    bad = (b"x=1.0", b"z=2j", b"float(1)", b"complex(2)", b"builtins.float(0)",
           b"from builtins import complex as z", b"x=3/2", b"x/=2", b"assert True",
           b"#\r\n", b"\xef\xbb\xbf#")
    for src in bad:
        reject(audit, src)
    reject(check, False, "must fail with -O")
    print("AST and LF guard OK, negative source fixtures", len(bad))


N = 65536
BASES = (2, 4, 6, 10)
DIVISORS = (12, 6, 5, 4)
# Base, c, general B from E2, signed-test product threshold M.
CASES = ((2, 0, 9, 4), (2, 1, 9, 7), (2, 2, 9, 9), (2, 3, 17, 17),
         (4, 0, 17, 4), (4, 1, 17, 16), (6, 0, 17, 4), (6, 1, 17, 16),
         (10, 0, 17, 4), (10, 1, 17, 23))


def first(test):
    """Least positive passing integer for a monotone predicate."""
    lo, hi = 0, 1
    while not test(hi):
        lo, hi = hi, hi * 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if test(mid):
            hi = mid
        else:
            lo = mid
    check(test(hi) and (hi == 1 or not test(hi - 1)), ("boundary", hi))
    return hi


def profile(j, u, x):
    m, n = 4*j + 2, 4*j + 6
    g = F((F(u, x) + F(2*x, n))**2, 2*m) + F(2*x*x, n)
    expanded = F(u*u, 2*m*x*x) + F(2*u, m*n) + (F(2, m*n*n) + F(2, n))*x*x
    check(g == expanded, "profile identity")
    return g


def chord(j, u):
    return max(profile(j, u, F(1, 4)), profile(j, u, 4*u))


def chord_j(u, m):
    check(2*u < m, ("no positive gap", u, m))
    j = first(lambda t: 2*(chord(t, u) + u) <= m)
    check(j == 1 or 2*(chord(j-1, u) + u) > m, ("chord predecessor", j))
    return j


def signed_k(u, m):
    check(2*u < m, ("no signed gap", u, m))
    k = first(lambda t: (4*t - 2)*(m - 2*u) >= m*m)
    check(4*k - 2 >= 8*u and (4*k - 6)*(m - 2*u) < m*m, "signed endpoints")
    return k


def prepare():
    reject(chord_j, 10, 17)
    reject(signed_k, 10, 17)
    check(chord_j(81, 257) == 1104 and chord_j(F(418, 5), 257) == 1244, "E1 profile")
    check(signed_k(81, 257) == 175 and signed_k(F(418, 5), 257) == 185, "signed E1")
    needed = set(range(1, 513)) | {1105, 1245, 10001}
    data = []
    for b, c, B, M in CASES:
        u = b**c
        if 2*u < B:
            old = max(4, first(lambda j: (B-2*u)*(j+1) >= 32*B*B))
            fixed = max(4, first(lambda j: 2*chord(j, F(B, 2)) <= B-2*u))
            target = max(4, chord_j(u, B))
            needed.update((old+1, fixed+1, target+1))
        else:
            old = fixed = target = None
        j, k = chord_j(u, M), signed_k(u, M)
        needed.update((j+1, k))
        data.append((b, c, B, M, old, fixed, target, j, k))
    q, e = {}, [1, 3]
    prev = cur = 1
    limits = {b: 4*b**N for b in BASES}
    anchors = {}
    for k in range(1, 20001):
        if k in needed:
            q[k] = cur
        if k <= 511:
            e.append((4*k+2)*e[-1]+e[-2])
            check(e[k]*prev-e[k-1]*cur == 2*(-1)**(k-1), "determinant")
        nxt = (4*k+2)*cur+prev
        check((4*k+2)*cur < nxt <= (4*k+3)*cur and nxt % 2, "Pade growth")
        for b, d in zip(BASES, DIVISORS):
            if cur < limits[b] <= nxt:
                check(d*(k+3) < N and 4*k+2 >= b**d, ("linear anchor", b))
                anchors[b] = k
        if k >= max(needed) and len(anchors) == 4:
            break
        prev, cur = cur, nxt
    check(q.keys() == needed and list(anchors.values()) == [5091, 9516, 12007, 15079],
          "anchor coverage")
    print("K_b(N) strict upper scale", anchors, "N", N)
    return q, e, data


def thresholds(q, data):
    print("b c B M | oldJ fixedJ targetJ target_j0 | chordM_J chordM_j0 | signedK signed_j0")
    for b, c, B, M, old, fixed, target, j, k in data:
        def size(index, factor):
            return first(lambda n: factor*(b-1)*b**(n-1) >= q[index])
        t0 = None if target is None else size(target+1, 1)
        print(b, c, B, M, "|", old, fixed, target, t0, "|", j, size(j+1, 1),
              "|", k, size(k, 4))
    print("E1 U J exact_n power_n signedK signed_n")
    for u in (81, F(418, 5)):
        j, k = chord_j(u, 257), signed_k(u, 257)
        power = (4*j+3)**(j+1)
        check(q[j+1] <= power, "Pade power envelope")
        exact, envelope, alt = (first(lambda n: 9*10**n >= x)
                                for x in (q[j+1], power, (q[k]+3)//4))
        check((exact, envelope, alt) == ((3548, 4028, 421) if u == 81 else (4062, 4602, 449)),
              "decimal tail thresholds")
        print(u, j, exact, envelope, k, alt)
        print("  chord margins at J-1,J:", *(F(257, 2)-u-chord(t, u) for t in (j-1, j)))
    check(first(lambda n: 9*10**n >= q[10001]) == 41682, "old exact comparison")
    check(first(lambda n: 36*10**n >= q[260]) == 670, "unchanged coordinates")
    n = 64
    check(65536*n*n <= 2**n and 2048*(4*n+7)**2 < 65536*n*n
          and 129*(4*(4*n+7)+3) < 65536*n*n, "growth base")


def val(x, p):
    check(x != 0, "infinite valuation")
    v = 0
    while x % p == 0:
        v += 1
        x //= p
    return v


def verify_rows(q):
    for k in range(3, 513):
        x, y = q[k], q[k-1]
        check(math.gcd(x, 30) == 1, "unit")
        check(val(x+y, 2) == (1 if k%2 else 2+val(k, 2)), "plus")
        check(val(x-y, 2) == (3+val(k*k-1, 2) if k%2 else 1), "minus")
        for p in (3, 5):
            check(val(x+y, p) == val(k, p) and val(x-y, p) == val(k*k-1, p), "odd core")
        for z, t in ((x-7*y, k-2), (7*x-y, k+2)):
            check(val(z, 5) == val(t, 5), "five anchor")
            if k%2 == 0:
                check(val(z, 2) == 2+val(t, 2), "two anchor")
        if k in (7, 31, 127, 511):
            for mult, A in ((1, 16), (2, 32)):
                z = mult*(x-y)
                check(2**val(z, 2) == A*(k+1) and z%3 == 0 and x <= 4*z < (4*k+2)*x,
                      "strict linear boundary")
    print("valuation and strictness checks OK, k=3..512")


def states(m):
    x, y = 1, m-1
    for k in range(2*m):
        yield k%2, x, y
        x, y = ((4*k+2)*x+y)%m, x
    check(x == 1 and y == m-1, ("period", m))


def small_sieve():
    for M, mods in ((4, (8,)), (4, (4, 3)), (7, (8,)), (9, (16,)), (16, (16, 3)),
                    (17, (16, 3)), (23, (32, 3)), (9, (256,)), (17, (256, 3))):
        S = {m: list(states(m)) for m in mods}
        found = set()
        total = 0
        for a in range(1, M):
            for d in range(1, (M-1)//a + 1):
                for h in (-d, d):
                    for p in (0, 1):
                        total += 1
                        if all(any(r == p and (a*x+h*y)%m == 0 for r, x, y in S[m]) for m in mods):
                            found.add((a, h, p))
        expected = {(a, h, p) for a in range(1, math.isqrt(M-1)+1)
                    for h in (-a, a) for p in (0, 1)}
        if M >= 9:
            expected.update(((1, -7, 0), (7, -1, 0)))
        if M == 23:
            expected.update(((1, 17, 0), (17, 1, 0)))
        expected = {(a, h, p) for a, h, p in expected if a != abs(h) or p == int(h < 0)}
        check(found == expected, (M, mods, found))
        check(total == 4*sum((M-1)//a for a in range(1, M)), "sweep coverage")
        print("sieve", M, mods, "rows", total, "survive", len(found))


# The initial lifts end at 720720. Each further lift starts there independently.
STAGES = (6, 30, 120, 360, 2520, 5040, 55440, 720720)
FACTORS = (4, 3, 5, 7, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61)
D = math.lcm(*range(1, 65))


def lift(prev, d, rows, moduli):
    check(d%prev == 0, "nested periods")
    live = [(i, r) for v, w in rows for i in range(v, d, prev) for r in range(w, d, prev)]
    pop = len(rows)*(d//prev)**2
    check(len(live) == len(set(live)) == pop, "lift coverage")
    used = []
    goal = {(0, 1), (d//2, 1), (1, d-1), (d//2+1, d-1)}
    for m in moduli:
        if pow(10, d, m) != 1 or pow(10, prev, m) == 1:
            continue
        values = {(x+17*y)%m for p, x, y in states(m) if p == 0}
        remaining = [(i, r) for i, r in live if 2*pow(10, i, m)*(pow(10, r, m)-1)%m in values]
        if len(remaining) < len(live):
            used.append(m)
            live = remaining
        if d >= 2520 and set(live) == goal:
            break
    if d >= 2520:
        check(set(live) == {((i+r)%d, -r%d) for i, r in live}, "negation symmetry")
        check(set(live) == goal, ("unresolved classes", d, live[:8]))
    print("lift", prev, d, "in", pop, "out", len(live), "moduli", *used)
    return live


def decimal_sieve():
    # Trial division just narrows the list. Soundness needs only odd moduli and 10^d = 1.
    moduli = [p for p in range(7, 100001, 2) if all(p%t for t in range(3, math.isqrt(p)+1, 2))]
    prev, rows = 1, [(0, 0)]
    for d in STAGES:
        rows = lift(prev, d, rows, moduli)
        prev = d
    for f in FACTORS:
        lift(prev, prev*f, rows, moduli)
    check(math.lcm(*(prev*f for f in FACTORS)) == D == 1182266884102822267511361600,
          "combined period")
    print("17 forms: D", D, "half", D//2)


def enclosure(m):
    a = 1
    for t in range(1, m+1):
        a = t*a+1
    return a, math.factorial(m)


def distance(a, den, q):
    lo = q*a
    hi = lo+q
    p = (2*lo+den)//(2*den)
    x, y = lo-p*den, hi-p*den
    check(-den < 2*x and 2*y < den and x*y > 0, ("uncertain sign or rounding", q.bit_length()))
    return p, q*min(abs(x), abs(y)), q*max(abs(x), abs(y))


def reverse(q, e):
    a, den = enclosure(1500)
    check((a, den) == (sum(den//math.factorial(t) for t in range(1501)), den), "Taylor sum")
    for k in range(2, 260):
        x, y = q[k], q[k-1]
        s = (-1)**(k-1)
        for A in (a, a+1):
            w = -s*x*(x*A-e[k]*den)
            check(0 < (4*k+2)*w < 2*den, ("signed error", k))
        for b in ((x+3)//4, x, (q[k+1]-1)//4):
            p, low, high = distance(a, den, b)
            u, h = -s*(e[k-1]*b-y*p), s*(e[k]*b-x*p)
            check(2*b == u*x+h*y and 2*p == u*e[k]+h*e[k-1], "inversion")
            for A in (a, a+1):
                check(s*b*(b*A-p*den)*x == h*b*den+s*b*b*(x*A-e[k]*den), "error identity")
            if h:
                check(8*low > den, "nonzero lower bound")
            else:
                check((4*k+3)*low >= den, "coincidence lower bound")
    for target, end in ((81, 421), (F(418, 5), 449)):
        small = []
        for n in range(end):
            b = 9*10**n
            _, lo, hi = distance(a, den, b)
            if hi <= target*den:
                small.append(n)
            else:
                check(lo > target*den, ("uncertain C", n))
        check(small == [0, 1], ("decimal small", target))
        print("C(9*10^n) <=", target, "in 0..", end-1, "at", small)


def digits(a, den, b, count):
    scale = b**count
    packed = a*scale//den
    check(packed == (a+1)*scale//den, "uncertified digit extraction")
    x = packed - 2*scale
    check(0 <= x < scale, "integer part")
    width = 64
    radix = b**width
    out = bytearray(count)
    for end in range(count, 0, -width):
        x, chunk = divmod(x, radix)
        for t in range(end-1, max(-1, end-width-1), -1):
            chunk, out[t] = divmod(chunk, b)
        check(chunk == 0, "chunk overflow")
    check(x == 0, "digit overflow")
    return bytes(out)


def verify_triple(ds, i, j, length):
    check(ds[i:i+length] == ds[j:j+length] and ds[i+length] != ds[j+length], "wrong LCP")


def scan(ds, b, cap):
    # All pairs with j <= 27, then an exact 24-symbol necessary prefix via byte-string equality.
    buckets = {}
    hits = [[] for _ in range(cap+1)]
    population = compared = 0
    for j in range(N+1):
        prefix = ds[j:j+24]
        prior = buckets.setdefault(prefix, [])
        population += j
        candidates = range(j) if j <= 27 else prior
        check(j <= 27 or j-cap > 24, "short comparison")
        for i in candidates:
            compared += 1
            length = 0
            while j+length < len(ds) and ds[i+length] == ds[j+length]:
                length += 1
            check(j+length < len(ds), "truncated LCP")
            if length >= j-cap:
                verify_triple(ds, i, j, length)
                for c in range(cap+1):
                    if j > c and length >= j-c:
                        hits[c].append((i, j, length))
        prior.append(j)
    check(population == N*(N+1)//2 and sum(map(len, buckets.values())) == N+1, "pair coverage")
    print("base", b, "pairs", population, "direct LCPs", compared,
          "digit bytes sha256", hashlib.sha256(ds).hexdigest())
    for c, triples in enumerate(hits):
        print("  c", c, "j>c", triples)
    return hits


def local_checks(q):
    # Strict small-start estimates used to isolate a single rational candidate.
    check(2**(N//4) > 60*N and 2**(N//4) > 32*(N+2), "quarter cutoff")
    check(2**N > (60*(N+1))**4 and 2*N**4 > (N+1)**4, "propagation")
    check(2**N > (5*N)**32 and 2*N**32 > (N+1)**32, "nearby lags")
    check(all(2*3**(i-1) >= 5*2**(i-1) for i in (4, 5)), "mixed cut")
    check(16**10 >= 8192*5**10, "spacing base")
    for k in range(4, 513, 2):
        for h, a, residue in ((17, 1, 3), (1, 17, 2)):
            z = a*q[k]+h*q[k-1]
            check((z%5 == 0) == (k%5 == residue), "oriented 17 anchor")
        for t in range(2, k, 2):
            det = q[k]*q[t-1]-q[t]*q[k-1]
            check(val(det, 2) == 2+val(k-t, 2), "dyadic spacing")
            if (k-t)%5 == 0:
                check(val(det, 5) == val(k-t, 5), "five spacing")
    print("local isolation and spacing checks OK")


def literal():
    a, den = enclosure(34000)
    check(den > 10**(2*N+12), "precision budget")
    reject(digits, 5, 2, 10, 3)
    expected = {2: [[(0, 3, 4)], [(0, 2, 1), (0, 3, 4), (1, 4, 3), (5, 6, 5)],
                    [(0, 3, 4), (2, 3, 1), (1, 4, 3), (5, 6, 5)],
                    [(1, 4, 3), (2, 5, 2), (5, 6, 5), (5, 7, 4), (6, 7, 4)]],
                4: [[], []], 6: [[], []], 10: [[], [(1, 5, 4)]]}
    count = 2*N+8
    dyadic = None
    for b in BASES:
        ds = digits(a, den, b, count)
        if b == 2:
            dyadic = ds
            reject(verify_triple, ds, 0, 3, 3)
        if b == 4:
            check(all(x == 2*y+z for x, y, z in zip(ds, dyadic[::2], dyadic[1::2])),
                  "binary and quaternary disagree")
        if b == 10:
            check(ds[:10] == bytes((7, 1, 8, 2, 8, 1, 8, 2, 8, 4)), "decimal prefix")
        hits = scan(ds, b, len(expected[b])-1)
        check(hits == expected[b], ("exception mismatch", b, hits))
        # Independent small box using the integer word formula on shorter Taylor bounds.
        a0, den0 = enclosure(200)
        floors = [a0*b**n//den0 for n in range(130)]
        check(all(y == (a0+1)*b**n//den0 for n, y in enumerate(floors)), "small floor")
        for c, triples in enumerate(hits):
            box = []
            for j in range(c+1, 65):
                scale = b**(j-c)
                for i in range(j):
                    if floors[i+j-c]-scale*floors[i] == floors[2*j-c]-scale*floors[j]:
                        box.append((i, j))
            check(box == [(i, j) for i, j, _ in triples if j <= 64], ("small box", b, c))


def main():
    sys.stdout.reconfigure(encoding="ascii", newline="\n")
    guard()
    q, e, data = prepare()
    thresholds(q, data)
    verify_rows(q)
    small_sieve()
    decimal_sieve()
    reverse(q, e)
    local_checks(q)
    literal()
    print("PASS finite checks only")


if __name__ == "__main__":
    main()
