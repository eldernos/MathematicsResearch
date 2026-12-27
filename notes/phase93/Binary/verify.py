"""Exact finite checks for Phase 93 H2. Standard library only."""
import ast
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path

TL, TR, ZL, ZR = (F(j, 1 << 50) for j in (
    363204619577674, 363204619577687, 640229913544984, 640229913545000))
T, L0 = F(167809, 520192), F(1496319, 8258048)
U = F(33145574521817042, 10**17)
OFF = (0, -2, 0, -4, -2)
ACT = (4, 0, 2, 0, 0)


class Invalid(ValueError):
    pass


def need(ok, why):
    if not ok:
        raise Invalid(why)


def reject(reason, fn, *args):
    try:
        fn(*args)
    except Invalid as err:
        need(str(err) == reason, "wrong rejection")
        return
    raise Invalid("accepted corruption " + reason)


def audit(data):
    need(b"\r" not in data and data.endswith(b"\n"), "LF")
    for node in ast.walk(ast.parse(data)):
        need(not isinstance(node, (ast.Assert, ast.Div)), "syntax")
        if isinstance(node, ast.Constant):
            need(type(node.value).__name__ not in ("float", "complex"), "literal")
        if isinstance(node, ast.Name):
            need(node.id not in ("float", "complex"), "constructor")


def orbit(t):
    need(type(t) is F and 0 < t < 1, "rational")
    x, seen = t, {}
    while x not in seen:
        seen[x] = len(seen)
        x = 2*x % 1
    return list(seen), seen[x]


def order(t):
    a, q = t.as_integer_ratio()
    Q = 2*q // gcd(a+q, 2*q)
    v = (a+q)*Q // (2*q)
    return Q, v, pow(v, -1, Q)


def thresholds(t):
    return (3-7*t)*F(1, 5), (4108699+83543707*t)*F(1, 28760941)


def edges(t):
    h = 1+t
    return (F(0), 2*h-2, 4*h-4, h, 3*h-2, F(2))


def graph(t, offset=OFF, actions=ACT):
    h, (a, b), e = 1+t, thresholds(t), edges(t)
    need(all(l < r for l, r in zip(e, e[1:])), "order")
    need(e[1] < 2-h < e[2], "wrap")
    # Split row 1 only, at the wrap. Images land in rows 3,4,0,0,1,2.
    cuts = (*e[:2], 2-h, *e[2:])
    for j, (i, dest) in enumerate(zip((0, 1, 1, 2, 3, 4), (3, 4, 0, 0, 1, 2))):
        l, r, k = cuts[j], cuts[j+1], actions[i]
        low, high = {0: (a+h-4, a), 4: (a, b), 2: (b, a+h)}[k]
        need(low <= a+l+offset[i] < a+r+offset[i] <= high, "branch")
        shift = h - (2 if j >= 2 else 0)
        need(e[dest] <= l+shift < r+shift <= e[dest+1], "image")
        need(offset[i]+h-k == shift+offset[dest], "lift")
    margin = F(1, 1 << 36)
    need(a < L0-margin < L0+margin < a+e[1], "entrance")


def reference(jump=5):
    Q, v, n = order(T)
    a, b = thresholds(T)
    need(Q == 1040384 and (v*n) % Q == 1, "reference order")
    j = (L0-a)*F(Q, 2)
    need(0 < j % 1 < 1, "reference grid")
    cell = j // 1
    first, last = [], 0
    scale = 66064384
    x, h = int(L0*scale), int((1+T)*scale)
    need(x == L0*scale and h == (1+T)*scale, "scale")
    lo, hi = a*scale, b*scale
    cuts = [int(y*F(Q, 2)) for y in edges(T)]
    need(all(2*k == Q*y for k, y in zip(cuts, edges(T))), "alignment")
    for i in range(Q):
        need(x != lo and x != hi, "threshold")
        k = 0 if x < lo else 4 if x < hi else 2
        need(k == (4 if cell < cuts[1] else 2 if cuts[2] <= cell < cuts[3] else 0),
             "phase word")
        if i < 800:
            first.append(int(k != 0))
        last = (2*last+int(k != 0)) % (1 << 57)
        x += h-k*scale
        cell = (cell+v) % Q
    need(x == L0*scale and cell == j // 1, "return")
    need((-7*last-4) % (1 << 57) == 0, "backward")
    need(int("10001", 2)-int("01100", 2) == jump, "jump")
    return first


def mod2(x, H):
    need(x.denominator % 2 == 1, "odd denominator")
    return x.numerator*pow(x.denominator, -1, 1 << H) % (1 << H)


def sweep(t):
    u, p = orbit(t)
    P, q = len(u)-p, t.denominator
    d = q >> p
    need(d > 1 and d % 2 and (d << p) == q, "odd part")
    B = (1 << P)-1
    need(B % d == 0, "cycle")
    weights = [F(1, 1 << i) if i < p else F(1 << (P+p-i), B << p)
               for i in range(len(u))]
    need(sum(weights) == 2, "mass")
    for i, x in enumerate(u):
        need(x.denominator == d << max(0, p-i), "denominator")
        need(x.numerator == (t.numerator << max(0, i-p)) % x.denominator, "residue")
    return u, p, P, d, B, weights


def carry(t, indices, H, target=F(4, 7)):
    u, p, P, d, B, weights = sweep(t)
    need(indices and len(set(indices)) == len(indices)
         and all(type(i) is int and 0 <= i < len(u) for i in indices), "indices")
    pre = sorted((p-i, i) for i in indices if i < p)
    cyc = [i for i in indices if i >= p]
    n = len(pre)
    raw = B*sum(u[i].numerator-(d << k)*target for k, i in pre)
    raw += sum((1 << (P+p-i))*(u[i].numerator-d*target) for i in cyc)
    direct = B*t.denominator*sum(weights[i]*(u[i]-target) for i in indices)
    need(raw == direct and mod2(raw, 1) == n % 2, "expanded carry")
    if pre and not cyc:
        k, i = pre[0]
        need((mod2(raw, min(H, k)) == 0) == (n % (1 << min(H, k)) == 0),
             "count")
        if H > k and n % (1 << k) == 0:
            m = min(H, pre[1][0])-k
            rhs = F((n >> k)*t.numerator, d)-target
            need((mod2(raw, k+m) == 0) ==
                 (mod2(rhs-((t*(1 << i)) // 1), m) == 0), "last prefix")
    return mod2(raw, H)


def family(pre, cyc, P, H):
    if pre % 2:
        return 0
    if pre:
        return 5 if cyc else 1
    if len(cyc) > 1:
        return 4
    need(len(cyc) == 1, "empty")
    return 2 if P-cyc[0] >= H else 3


def pairs(t):
    u, p, P, d, B, weights = sweep(t)
    a, q = t.as_integer_ratio()
    Q = order(t)[0]
    perm = sorted(range(len(u)), key=u.__getitem__)
    lines = []
    for j in range(len(u)+1):
        left = set(perm[:j])
        L = sum(w*(x-int(i not in left)) for i, (w, x) in enumerate(zip(weights, u)))
        intercept = -sum(weights[i]*u[i] for i in left)
        need((B*q*L-P*a) % d == 0, "tilt")
        lines.append((L, intercept))
    counts = [0]*6
    for r, (L, b) in enumerate(lines):
        for s in range(r+1, len(lines)):
            R, c = lines[s]
            I = perm[r:s]
            cyc = [i-p for i in I if i >= p]
            A = sum(1 << (p-i) for i in I if i < p)
            C = sum(1 << (P-i) for i in cyc)
            need(R-L == F(A*B+C, B << p), "length")
            center = (b-c)*F(1, R-L)
            need(u[I[0]] <= center <= u[I[-1]] and
                 (R-L)*center == sum(weights[i]*u[i] for i in I), "barycenter")
            need((B*q*(b-c)-len(cyc)*a) % d == 0, "cyclic count")
            need((F(Q, 2)*(R-L) % 1 == 0) == (C % (B//d) == 0), "grid test")
            if not cyc:
                k = p-max(I)
                need(Q == 2*q and F(Q, 2)*(R-L) == d*A
                     and gcd(d*A, Q) == d << k, "preperiod gcd")
            H = 6
            need(carry(t, I, H) == mod2(B*q*(b-c-(R-L)*F(4, 7)), H), "carry")
            counts[family(len(I)-len(cyc), cyc, P, H)] += 1
    return counts

def isolated(Q, P, n, D, K, b, c):
    terms = {}
    for i, coeff in ((0, b-K), (1, -b), (D, K-c), (D+1, c)):
        j = i*n % Q
        terms[j] = terms.get(j, 0)+5*coeff
    support = [j for j in terms if terms[j]]
    return any(all(min((i-j) % Q, (j-i) % Q) >= P+6 for j in support if j != i)
               for i in support)


def grid_check(t, sign=1):
    # Small exact rotation models. These cuts are not alleged minimizers.
    graph(t)
    Q, v, n = order(t)
    P = sweep(t)[2]
    E, K = (1 << Q)-1, 10*((1 << P)-1)
    X = pow(2, sign*n, E)
    e = edges(t)
    a, b = thresholds(t)
    words = []
    for j in range(Q):
        word = 0
        y0 = F(2*j+1, Q)
        start = a+y0+OFF[next(r for r in range(5) if y0 < e[r+1])]
        x = start
        for i in range(Q):
            y = F(2*((j+i*v) % Q)+1, Q)
            k = 0 if x < a else 4 if x < b else 2
            need(x not in (a, b) and (k != 0) == (y < e[1] or e[2] <= y < e[3]),
                 "model word")
            word = 2*word+int(k != 0)
            x += 1+t-k
        need(x == start, "model closure")
        words.append(word)
    need(words[0]-words[-1] == 5 << (Q-5), "seam")
    for j, word in enumerate(words):
        need((words[(j+1) % Q]-X*word) % E == 0, "rotation")
        need((32*(X-1)*word-5*pow(X, j+1, E)) % E == 0, "jump transport")
    total = 0
    for j in range(Q):
        integral = 0
        for D in range(1, Q):
            integral += words[(j+D-1) % Q]
            for b, c in ((0, 0), (1, 1), (K-1, K-1), (K//2, 3), (3, K-1)):
                # Direct cell sum times K E, compared with the four powers.
                A = K*integral-b*words[j]+c*words[(j+D) % Q]
                rhs = pow(X, D, E)*(K-c+c*X)-(K-b+b*X)
                need((32*(X-1)**2*A-5*pow(X, j+1, E)*rhs) % E == 0, "four powers")
                need((A % E == 0) == (5*rhs % E == 0), "equivalence")
                if j == 0 and isolated(Q, P, n, D, K, b, c):
                    need(A % E, "isolated exponent")
                if b == c:
                    g = gcd(D, Q)
                    need(gcd(pow(X, D, E)-1, E) == (1 << g)-1, "gcd")
                    V = E // ((1 << g)-1)
                    m = min(n, Q-n)
                    small = K-b+(b << m) if n == m else b+((K-b) << m)
                    need((5*rhs % E == 0) == (5*small % V == 0), "orientation")
                    if P+6+g <= (Q+1)//2:
                        need(0 < 5*small < V and A % E, "integral exclusion")
                total += 1
    return total


def periodic(pre, rep):
    return (int(pre or "0", 2)+F(int(rep, 2), (1 << len(rep))-1))*F(1, 1 << len(pre))


def Hsum(t, z, depth):
    x, y, total = t, z, F(0)
    for i in range(depth):
        cost = min(y, 1-y)-min(t, max(0, 2*y-1))+t*y
        total += (cost-min(x, z)+x*z)*F(1, 1 << i)
        x, y = 2*x % 1, 2*y % 1
    return total*F(1, 1+t)


def cusp(t, drifts):
    need(min(drifts) < 0 < max(drifts), "opposite drifts")
    return (-min(drifts)*F(1, 1+t), max(drifts)*F(1, 1+t))


def envelope(bits):
    rep = "010101010"+"0101010"*6
    t4 = periodic("01010"*2, rep)
    t5 = periodic("01010"*2+rep*13, rep+"0101010")
    z4 = periodic("", "100"*2+"01"+"100"*18)
    need(TL < T < t5 < t4 < TR and t4-T < F(1, 1 << 68), "nearby cuts")
    need(ZL < z4 < ZR and int(z4*(1 << 800)) == int("".join(map(str, bits)), 2),
         "endpoint cover")
    need(Hsum(T, z4, 100)+F(304, 1 << 100)+F(74, 1 << 68)+F(4, 1 << 70) < U,
         "sublevel")
    need(Hsum(t5, z4, 800)+F(2404, 1 << 800)+F(1, 1 << 750)
         < Hsum(t4, z4, 800)-F(2, 1 << 800), "envelope gain")
    for t, size, period, below in ((T, 12, 7, 4), (t4, 5, 51, 29), (t5, 624, 58, 33)):
        u, p = orbit(t)
        need((p, len(u)-p) == (size, period) and all(x < ZL or x > ZR for x in u)
             and sum(x < ZL for x in u[p:]) == below, "hull counts")
    need(F(29, 51) < ZL < ZR < F(33, 58) < F(4, 7), "drift signs")
    t = F(1, 3)
    twins = [F(2, 7), F(4, 7)]
    need(all(Hsum(t, z, 6)*F(64, 63) == t for z in twins), "twin values")
    ds = [z-F(sum(x < z for x in orbit(t)[0]), 2) for z in twins]
    need(ds == [F(2, 7), F(1, 14)], "twin drifts")
    reject("opposite drifts", cusp, t, ds)
    need(cusp(t, [-F(1, 7), F(2, 7)]) == (F(3, 28), F(3, 14)), "cusp rates")


def witness(t, I, H):
    need(carry(t, I, H) == 0, "carry failure")


def main():
    need(len(sys.argv) == 1, "unexpected arguments")
    audit(Path(__file__).read_bytes())
    for t in (TL, TR):
        graph(t)
    bits = reference()
    print("Graph: 5 intervals, 6 images | T: 1040384 actions, jump 5, backward 57")
    counts = [0]*6
    for t in (F(1, 3), F(5, 12), F(7, 40), F(13, 35), T, F(103, 12288)):
        counts = [x+y for x, y in zip(counts, pairs(t))]
    need(min(counts) > 0, "family coverage")
    print("Sweep pairs by shape (odd, R1-R5):", *counts)
    t = F(103, 12288)
    u, p = orbit(t)
    need(p == 12 and [i for i, x in enumerate(u) if F(1, 6) <= x <= F(103, 384)]
         == [5, 11], "preperiod example")
    witness(t, [5, 11], 6)
    reject("carry failure", witness, t, [5, 11], 7)
    reject("carry failure", witness, t, [5], 6)
    reject("indices", carry, t, [5, 5], 6)
    reject("indices", carry, t, [-1, 11], 6)
    reject("odd part", sweep, F(1, 2))
    reject("rational", orbit, True)
    print("Two preperiodic visits: 6-bit pass, 7-bit rejection")
    models = (F(10, 31), F(11, 34), F(13, 41), F(21, 65))
    need(isolated(62, 5, 59, 10, 310, 0, 0)
         and not isolated(62, 5, 59, 1, 310, 0, 0), "spacing controls")
    print("Four-power and integral-grid checks:", sum(map(grid_check, models)))
    envelope(bits)
    print("Envelope: Psi(t5)+2^-750 < Psi(t4) | drifts T,t4,t5: -,+,-")
    print("Twins: same sign | synthetic cusp: left 3/28 right 3/14")
    reject("branch", graph, T, OFF, (4, 0, 4, 0, 0))
    reject("lift", graph, T, (0, -2, 0, -2, -2))
    reject("rotation", grid_check, models[0], -1)
    reject("endpoint cover", envelope, [1-bits[0]]+bits[1:])
    reject("LF", audit, b"x=1\r\n")
    reject("syntax", audit, b"assert 0\n")
    reject("syntax", audit, b"x=1/2\n")
    reject("literal", audit, b"x=1.0\n")
    reject("constructor", audit, b"x=float(1)\n")
    print("Corruptions and negative controls rejected: 16/16")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="ascii", newline="\n")
    main()
