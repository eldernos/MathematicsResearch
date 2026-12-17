"""Phase 65 Q1 (Opus). Exact finite checks for the reflected roots 2 - sqrt(2) and 2 - phi.

Stdlib int and Fraction arithmetic only. No input or output files and no network.
The embedded audit rejects float and complex literals and constructors, true
division, negative literal powers, assert statements and imports outside a fixed
list. Run from the repository root:

    python -I -B scripts/phase65_w1_q1_reflected_quad_opus.py
    python -I -B -O scripts/phase65_w1_q1_reflected_quad_opus.py

Every printed number is a finite measurement on the stated finite object.
"""
import ast
from fractions import Fraction
from math import isqrt
from pathlib import Path
from sys import stdout


IMPORTS = {("ast", None), ("fractions", "Fraction"), ("math", "isqrt"),
           ("pathlib", "Path"), ("sys", "stdout")}
BANNED = {"float", "complex", "eval", "exec", "compile", "__import__"}


def check(ok):
    if not ok:
        raise ArithmeticError("Q1 check failed")


def emit(*args):
    stdout.buffer.write((" ".join(map(str, args)) + "\n").encode("ascii"))


def audit(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Assert):
            raise ValueError("assert")
        if isinstance(node, ast.Div):
            raise ValueError("true division")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in BANNED:
            raise ValueError("inexact literal")
        if isinstance(node, ast.Name) and node.id in BANNED:
            raise ValueError("banned name")
        if isinstance(node, ast.Attribute) and node.attr in BANNED:
            raise ValueError("banned attribute")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise ValueError("negative power")
        if isinstance(node, ast.Import):
            if any((alias.name, None) not in IMPORTS for alias in node.names):
                raise ValueError("import")
        if isinstance(node, ast.ImportFrom):
            if any((node.module, alias.name) not in IMPORTS for alias in node.names):
                raise ValueError("import")


def audit_self():
    raw = Path(__file__).read_bytes()
    check(b"\r" not in raw and raw.endswith(b"\n") and max(raw) < 128)
    audit(raw)
    specimens = ("2.5", "3j", "float(1)", "complex(1, 2)", "x.float(1)", "1 / 2",
                 "x /= 2", "2 ** -1", "assert x", "import math", "from math import sqrt",
                 "eval('1')", "__import__('os')")
    for text in specimens:
        try:
            audit(text)
        except ValueError:
            continue
        raise ArithmeticError("audit accepted " + text)
    return len(specimens)


def prefix(values):
    result = [0]
    for x in values[1:]:
        result.append(result[-1] + x)
    return result


def potential(t):
    return 2 * (max(t, 2).bit_length() - 2)


def columns(bits):
    # Base 2^24 exceeds every column, so the packed square separates them.
    check(len(bits) < 1 << 24)
    packed = bytearray(3 * len(bits))
    packed[::3] = bytes(bits)
    square = (int.from_bytes(packed, "little") ** 2).to_bytes(2 * len(packed), "little")
    return [int.from_bytes(square[3*i:3*i+3], "little") for i in range(len(bits))]


def pi_bounds():
    # Machin's formula with alternating partial sums bracketing each arctangent.
    def atan_bounds(x):
        low = sum(Fraction((-1) ** i, (2*i+1) * x ** (2*i+1)) for i in range(12))
        return low, low + Fraction(1, 25 * x ** 25)

    a, b = atan_bounds(5)
    c, d = atan_bounds(239)
    return 16*a - 4*d, 16*b - 4*c


def constants():
    lo, hi = pi_bounds()
    check(Fraction(25, 8) < lo < hi < Fraction(22, 7))
    # c = sqrt(8/pi) < 8/5 because pi > 25/8, so L S(N) <= (1/320 + o(1)) N^(3/4).
    check(8 * 25 < 64 * lo)
    demand = Fraction(2, 3) * Fraction(1, 27)
    check(demand == Fraction(2, 81) and Fraction(1, 41) < demand)
    local = Fraction(3, 2) * Fraction(1, 41)
    check(local == Fraction(3, 82) and local < Fraction(3, 81) == Fraction(1, 27))
    hole = Fraction(1, 32) + Fraction(1, 320)
    check(hole == Fraction(11, 320) and hole < Fraction(1, 27))
    need = (Fraction(1, 27) - Fraction(1, 320)) * Fraction(1, 32)
    check(need == Fraction(293, 276480) and Fraction(1, 1024) < need)
    check(32 * need == Fraction(293, 8640) < Fraction(1, 27))
    check(1 - Fraction(27, 320) == Fraction(293, 320))
    # Upper comparability of the localized demand: 2 + 4 * 3^(3/4) < 12.
    check(Fraction(5, 2) ** 4 > 27)
    # log 2 < 7/10 from sum 1/(k 2^k) with tail below 1/((K+1) 2^K).
    log2_hi = sum(Fraction(1, k << k) for k in range(1, 40)) + Fraction(1, 40 << 39)
    check(Fraction(69, 100) < log2_hi < Fraction(7, 10))
    check(Fraction(87, 50) * Fraction(1, 10) == Fraction(87, 500))
    # Sharpness family for the 2/3 pass packing (Phase 64 Section 4).
    for m in range(2, 24):
        width = 1 << m
        end = weight = 0
        for power in range(m-1, 0, -1):
            end += 1 << power
            weight += 1 << (power-1)
            check(end + (1 << (power-1)) <= width)
        check(2*(width + weight) == 3*width - 2)
    emit("constants 2/81 3/82 11/320 293/276480 293/8640 293/320 87/500 ok")
    return lo


def union_test(E, S, P, T, rows):
    # Union first, then split at occupied columns, then charge.
    blocks = []
    for R, k in sorted(rows):
        if blocks and R <= blocks[-1][1]:
            blocks[-1][1] = max(blocks[-1][1], R+k)
        else:
            blocks.append([R, R+k])
    length = sum(b-a for a, b in blocks)
    check(2*length >= sum(k for R, k in rows))
    mass = paid = pieces = 0
    for a, b in blocks:
        while a < b:
            B = E[S[a]]
            stop = min(b, B-1)
            h = stop - a
            if h:
                pieces += 1
                cutoff = max(0, B-a-4)
                l = min(h, max(0, (E[S[cutoff]-1] if S[cutoff] else 0) - 1))
                check(2*l >= h-8)
                check(all(T[a+j] > 0 for j in range(l)))
                paid += l
                mass += P[a+l] - P[a] - 2*S[l]
            a = B
    check(2*paid >= length - 9*len(E))
    if all(2*k <= R - E[S[R]-2] for R, k in rows):
        check(3*length >= 2*sum(k for R, k in rows))
    return length, pieces, paid, mass


def windows(bits, r, T, n, lengths, weight, e, passes):
    S, P = prefix(bits), prefix(r)
    deep = [int(T[t] == 0 and not any(bits[t+1:t+3])) for t in range(n+1)]
    G = sum(deep)
    check(G == weight)
    below = [0]
    for v in deep:
        below.append(below[-1] + v)
    rows = []
    for length in lengths:
        holes = restricted = moment = zero_carry = 0
        for t in range(n-length+1):
            z = P[t+length] - P[t]
            short = max(0, 2*length - z)
            moment += short**4
            zero_carry += (below[t+length] - below[t])**4
            if z == 0:
                holes += 1
                restricted += int(T[t] == 0 and S[t+length] == S[t])
                if length >= e and 2**(length-e) >= max(S[n], 4):
                    check(T[t] == 0 and S[t+length-e] == S[t])
            if short:
                low = sum(v < 2 for v in T[t:t+length])
                diag = S[(t+length)//2] - S[t//2]
                check(short <= 2*low + diag + potential(T[t+length]) - potential(T[t]))
        # Clipped hole comparison (2) and the trivial fourth-moment floor.
        check(G <= restricted + length*S[n] and restricted <= holes)
        check(holes * (2*length)**4 <= moment)
        if length >= e and 2**(length-e) >= max(S[n], 4):
            check(holes <= G)
        # Zero-carry term of the fourth moment: L^4 B_L <= sum D_t^4 <= L^4 G, B_L = sum (k-L)_+.
        inside = sum(max(0, min(n, R-3) - q + 1 - length) for p, R, q in passes)
        check(length**4 * inside <= zero_carry <= length**4 * G)
        rows.append((length, holes, restricted, moment))
    return rows


def controls():
    # Phase 62 fixtures: BA-289 planted prefixes and BA-285 off-root prefixes. An exit is
    # absorbing: T <= -H stays (2T - r + H a <= -H), and T >= max(1, S) stays since r <= S.
    fixtures = (("BA-289", 4, 2, 10, (1, 4, 6, 8, 9), -4), ("BA-289", 3, 1, 8, (2, 3, 7, 8), 5),
                ("BA-285", 4, 2, 3, (1, 3), 2), ("BA-285", 3, 1, 1, (1,), 1))
    lines = []
    for name, H, C, m, points, expected in fixtures:
        delta = H*H - 4*C
        root = ((H << m) - isqrt(delta << (2*m)) - 1) // 2
        check(sum(1 << (m-p) for p in points) != root)
        for suffix in range(1 << 8):
            word = [0]*(m+9)
            for p in points:
                word[p] = 1
            for j in range(8):
                word[m+1+j] = (suffix >> (7-j)) & 1
            T, S = -C, 0
            for i in range(1, m+9):
                r = sum(word[j]*word[i-j] for j in range(1, i))
                T = 2*T - r + H*word[i]
                S += word[i]
                if i < m:
                    check(-H < T < S)
                elif i == m:
                    check(T == expected)
                if i >= m:
                    check(T <= -H or T >= max(1, S))
        lines.append((name, H, m, expected))
    emit("controls exit at (name,H,cut,T); all 256 suffixes stay outside", lines)


def surrogate(H, C, bits, h):
    """Formal post-pass band: T_(R-3) = 0, old columns 2 - 2 a_j after a bounded correction."""
    delta = H*H - 4*C
    results = []
    starts = [H-2] if H % 2 == 0 else [H-3, H-1]
    for first in starts:
        # Columns R-2, R-1 vanish, column R has `first` ordered pairs (even: no diagonal).
        check(first >= 0 and first % 2 == 0)
        # T_(R-3) = T_(R-2) = T_(R-1) = 0 and a_R = 1 give T_R = H - first.
        T = H - first
        check(-H < T)
        U = Fraction(first)
        zh = Fraction(0)
        old_total = 0
        for j in range(1, h+1):
            full = 2 if j > 1 else 2*T - 2
            old = full - 2*bits[j]
            check(old >= 0)
            if j > 1:
                check(old == 2 - 2*bits[j])
            old_total += old
            T = 2*T - full
            check(T == 2)
            U += Fraction(old, 1 << j)
            zh += Fraction(bits[j], 1 << j)
            # Exact finite form of the pass identity (6).
            check(U == H - 2*zh - Fraction(T, 1 << j))
        # U_h < sqrt(Delta) <= U_h + 2^(1-h): the surrogate tends to sqrt(Delta).
        check(U > 0 and U*U < delta <= (U + Fraction(2, 1 << h))**2)
        check(2 < U + Fraction(2, 1 << h) and U < 3)
        results.append((first, old_total, 2*h - 2*sum(bits[1:h+1])))
    # One-bit corrections in the two-world: r_R = H + 2 needs a diagonal iff H is odd.
    need = H + 2
    if need % 2:
        for full in (need-1, need+1):
            TR = 4 - full + H
            nxt = 2*TR - 2
            check(TR in (1, 3) and nxt in (0, 4) and 2*TR - nxt == 2)
    return results


def literal(H, C, n):
    m = n + 128
    b = 1 << m
    delta = H*H - 4*C
    a = (H*b - isqrt(delta*b*b) - 1) // 2
    bits = [0] + list(map(int, format(a, "0%db" % m)))
    E = [i for i in range(m+1) if bits[i]]
    e = E[0]
    check(e == 5-H and E[-3] > n+2)
    r = columns(bits)
    S, P = prefix(bits), prefix(r)
    T = [-C]
    A = J = 0
    for i in range(1, m+1):
        v = bits[i]
        J = 4*J + (4*A + 1)*v - (r[i] << i)
        A = 2*A + v
        D = A*A - (H*A << i) + (C << (2*i))
        check(0 < D < (H << i) - 2*A - 1)
        T.append(2*T[-1] - r[i] + H*v)
        check(-H < T[i] < S[i] and J - D == T[i] << i)
        check(2 - r[i] <= potential(T[i]) - potential(T[i-1]) + 2*int(T[i-1] < 2) + r[i] % 2)
        # Column parity: r_i is odd exactly at an occupied diagonal.
        check(r[i] % 2 == (bits[i >> 1] if i % 2 == 0 else 0))
        # Generating-function identity f^2 - H f + C = (2x - 1) T(x), coefficient i.
        check(r[i] - H*v == 2*T[i-1] - T[i])
        if i <= 128:
            check(r[i] == sum(bits[j]*bits[i-j] for j in range(i+1)))
    # Exact carry-sum identity at every cut.
    run = 0
    for N in range(m+1):
        check(run == P[N] - H*S[N] + C + T[N])
        run += T[N]
    top = m - 2
    trouble = [bits[i] + bits[i+1] + bits[i+2] + (bits[i >> 1] if i % 2 == 0 else 0)
               for i in range(top+1)]
    deep = [int(T[i] == 0 and bits[i+1] == 0 and bits[i+2] == 0) for i in range(top+1)]
    acc = 0
    for i in range(top+1):
        if trouble[i] == 0:
            check((T[i] == 0 and deep[i] == 1) or T[i] >= 2)
        acc += trouble[i]
        check(acc <= 4*S[i] + 3)
    # Comparisons of deep weight, empty columns, non-two columns and carry excess.
    g = runs = z0 = x2 = tr = pos = neg = exc = 0
    for N in range(n+1):
        g += deep[N]
        runs += int(deep[N] and (N == 0 or not deep[N-1]))
        tr += int(trouble[N] > 0)
        pos += max(0, T[N] - 2)
        neg += max(0, 2 - T[N])
        if N == 0:
            continue
        z0 += int(r[N] == 0)
        x2 += int(r[N] != 2)
        exc += max(0, r[N] - 2)
        M = N + 1
        dev = P[M] - 2*M
        check(neg <= 2*g + (H+1)*tr)
        check(pos == dev - H*S[M] + C + T[M] + neg)
        check(pos <= dev + C + 2*g + (H+1)*tr - (H-1)*S[M])
        check(runs <= S[N] and z0 >= g - runs)
        check(2*z0 <= 2*g + 4*tr + pos)
        check(2*z0 <= 4*g + dev + C + (H+5)*tr - (H-1)*S[M])
        check(x2 <= g + 2*tr + 2*pos)
        check(x2 <= 5*g + 2*dev + 2*C + (2*H+4)*tr - 2*(H-1)*S[M])
        check(exc <= 2*(P[N] - 2*N) + 4*g + 98*S[N] + 84)
        check(dev >= -2*g - (H+1)*tr + (H-1)*S[M] - C + 1)
        check(tr <= 4*S[N] + 3)
    emit("H", H, "n", n, "S", S[n], "G", g, "runs", runs, "Z0", z0, "X2", x2,
         "tr", tr, "P-2n", P[n] - 2*n)
    emit("carries max", max(T[:n+1]), "not in {0,2}", sum(1 for v in T[:n+1] if v not in (0, 2)),
         "zero carries", [i for i in range(n+1) if T[i] == 0])
    # Passes with the actual successor, clipped at each cut, long test after clipping.
    passes = []
    for p, R in zip(E, E[1:]):
        if p > n:
            break
        if R - p < 3:
            continue
        t = R - 3
        q = max([p] + [s for s in range(p+1, t+1) if r[s]])
        check([s for s in range(p, t+1) if T[s] == 0] ==
              (list(range(q, t+1)) if T[t] == 0 else []))
        if T[t] == 0:
            check(2*(R-q-2) <= R-p)
            passes.append((p, R, q))
    check(passes == ([(1, 4, 1)] if H == 4 else [(3, 8, 5)]))
    g = 0
    for N in range(n+1):
        g += deep[N]
        weights = [max(0, min(N, R-3) - q + 1) for p, R, q in passes]
        check(g == sum(weights))
        if N >= 1:
            check(sum(k for k in weights if (100*k)**10 > N) == sum(weights))
    # Post-gap bands: old-pair profiles, smaller summands, surrogate distance.
    rows = demand = old = second = dist = surr = brute = 0
    for k in range(1, len(E)-1):
        p, R, B = E[k-1], E[k], E[k+1]
        if R > n:
            break
        cut = max(0, B - R - 4)
        h = max(0, (E[S[cut]-1] if S[cut] else 0) - 1)
        if h == 0:
            continue
        check(h < R and R + h < B)
        check(all(T[R+j] > 0 for j in range(h+1)))
        check(P[R+h] - P[R] >= 2*h - potential(T[R+h]) -
              (S[(R+h)//2] - S[R//2]) - 2*sum(T[R+j] == 1 for j in range(h)))
        d = R - p
        rows += 1
        demand += h
        for j in range(1, h+1):
            c = r[R+j] - 2*bits[j]
            check(c >= 0)
            # Every old pair is (j + delta, R - delta) with delta >= d: both summands >= d + j.
            pairs = [(u, R+j-u) for u in E[:S[p]] if bits[R+j-u] and R+j-u <= p]
            check(c == len(pairs) == sum(bits[j+dd]*bits[R-dd] for dd in range(d, R-j)))
            check(all(min(u, v) >= d + j for u, v in pairs))
            brute += 1
            old += c
            second += c*c
            dist += (c - 2 + 2*bits[j])**2
            surr += 2 - 2*bits[j]
    emit("bands rows", rows, "length", demand, "old", old, "second", second,
         "surrogate", surr, "distance", dist, "brute-force columns", brute)
    emit("pass union", union_test(E, S, P, T, [(R, R-q-2) for p, R, q in passes]))
    emit("stress union", union_test(E, S, P, T, [(R, R-p) for p, R in zip(E, E[1:]) if R <= n]))
    for N in list(range(1, 65)) + [n]:
        weights = [max(0, min(N, R-3) - q + 1) for p, R, q in passes]
        out = windows(bits, r, T, N, sorted({0, 1, min(2, N), min(4, N), min(16, N),
                                             isqrt(isqrt(N))//512}), sum(weights), e, passes)
        if N == n:
            emit("windows (L,H,H*,M4)", out)
    emit("surrogate (r_R, old, 2h-2S(h))", surrogate(H, C, bits, 64))
    return bits


def inverse(q):
    check(q != 0)
    return Fraction(q.denominator, q.numerator)


def parseval(bits, k):
    """Column form of the 0/1 Parseval bound at rho = 1 - 2^-k, with log 2 < 7/10.

    For a_0 = 0 and y = rho^2: sum_{s>=1} (r_s - 2)^2 y^s >= (F(y) - 1 - log(2/(1-rho)))^2
    whenever the bracket is positive (Phase 62 Wave I method; the finite word is
    extended by zeros, so e_s = -2 beyond twice its last one).
    """
    top = max(i for i, v in enumerate(bits) if v)
    word = list(bits[:top+1])
    check(word[0] == 0)
    r = columns(word + [0]*(top+1))
    y = Fraction(((1 << k) - 1)**2, 1 << (2*k))
    F = Fraction(0)
    for v in reversed(word):
        F = F*y + v
    energy = Fraction(0)
    for s in range(2*top, 0, -1):
        energy = (energy + (r[s]-2)**2) * y
    energy += 4 * y**(2*top+1) * inverse(1 - y)
    bound = F - 1 - Fraction(7*(k+1), 10)
    if bound > 0:
        check(energy >= bound*bound)
    return bound, energy


def thin_basis(n):
    # A = sums of distinct powers of 4 and E = (A union 2A) minus {0}. Every s outside E
    # is a + 2a' with a, a' in A both nonzero, so r_s >= 2 there; empty columns lie in E.
    bits = [0]*(n+1)
    for x in range(1, n+1):
        if x & 0xAAAAAAAA == 0 or x & 0x55555555 == 0:
            bits[x] = 1
    r = columns(bits + [0]*(n+1))
    check(all(r[s] >= 2 for s in range(1, n+1) if not bits[s]))
    empty = sum(1 for s in range(1, n+1) if r[s] == 0)
    check(0 < empty <= sum(bits))
    emit("thin-basis n S Z0 P-2n", n, sum(bits), empty, sum(r[1:n+1]) - 2*n)
    return bits


def cluster(lo):
    # Phase 64 clustered support (BA-296), rebuilt with exact Machin floors.
    hi = pi_bounds()[1]

    def count(j):
        x = isqrt((8*j**4*lo.denominator)//lo.numerator)
        check(x == isqrt((8*j**4*hi.denominator)//hi.numerator))
        return x

    n = 32**4
    bits = bytearray(n+1)
    for j in range(1, 33):
        size = count(j) - count(j-1)
        check(0 < size <= j**4 - (j-1)**4)
        bits[j**4-size+1:j**4+1] = bytes([1])*size
    E = [i for i, v in enumerate(bits) if v]
    r = [0]*(n+1)
    for i in E:
        for j in E:
            if i+j > n:
                break
            r[i+j] += 1
    P = prefix(r)
    S = prefix(list(bits))
    holes = {}
    for length in (1, 32):
        count_h = moment = 0
        for t in range(n-length+1):
            z = P[t+length] - P[t]
            count_h += int(z == 0)
            moment += max(0, 2*length-z)**4
        check(count_h > n//2)
        holes[length] = count_h
        emit("cluster N S L H M4", n, len(E), length, count_h, moment)
    z0 = sum(1 for s in range(1, n+1) if r[s] == 0)
    emit("cluster Z0 P-2N", z0, P[n] - 2*n)
    # Without the walls the recurrence leaves them and the converse H_N <= G fails.
    for H, C in ((4, 2), (3, 1)):
        T = [-C]
        exit_cut = 0
        for i in range(1, 4097):
            T.append(2*T[-1] - r[i] + H*bits[i])
            if not exit_cut and not -H < T[i] < S[i]:
                exit_cut = i
        run = 0
        for N in range(4097):
            check(run == P[N] - H*S[N] + C + T[N])
            run += T[N]
        G = sum(int(T[t] == 0 and not bits[t+1] and not bits[t+2]) for t in range(4096))
        H32 = sum(int(P[t+32] == P[t]) for t in range(4096-32+1))
        check(exit_cut in (1, 4) and H32 > G)
        emit("cluster wall exit", H, exit_cut, "G(4096)", G, "holes32(4096)", H32)
    return bits


if __name__ == "__main__":
    emit("audit specimens rejected", audit_self())
    lo = constants()
    roots = {}
    for H, C in ((4, 2), (3, 1)):
        roots[H] = literal(H, C, 16384)
    for H in (4, 3):
        for k in (5, 6, 7):
            bound, energy = parseval(roots[H][:193], k)
            check(bound > 0)
            emit("parseval literal-prefix H", H, "k", k, "ratio_floor", energy // (bound*bound))
    basis = thin_basis(4096)
    for k in (6, 7, 8):
        bound, energy = parseval(basis, k)
        check(bound > 0)
        emit("parseval thin-basis k", k, "ratio_floor", energy // (bound*bound))
    controls()
    cluster(lo)
    emit("Q1 done")
