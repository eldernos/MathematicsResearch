#!/usr/bin/env python3
"""R4 Candidate F: exact arithmetic checks (integers and rationals only).

Usage: python3 -I -B r4_arith.py [T_ROWS] [P_MAX] [T_COINC] [X_DIGITS]
All checks use explicit comparisons (not assert), so `-O` cannot remove them.
Output is deterministic text on stdout; nonzero exit on any failed check.
"""
import sys
from fractions import Fraction
from math import comb, factorial, gcd, isqrt

FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
        print("FAIL:", msg)


def rows(T):
    Q, E = [1, 1], [1, 3]
    for k in range(1, T):
        Q.append((4 * k + 2) * Q[k] + Q[k - 1])
        E.append((4 * k + 2) * E[k] + E[k - 1])
    return Q, E


def part_a(Q, E, T):
    # factorial sums, parity, gcd, determinant
    for k in range(min(T, 80)):
        ek = sum(factorial(2 * k - j) // (factorial(j) * factorial(k - j)) for j in range(k + 1))
        qk = sum((-1) ** j * factorial(2 * k - j) // (factorial(j) * factorial(k - j)) for j in range(k + 1))
        check(ek == E[k] and qk == Q[k], f"factorial sums k={k}")
    for k in range(T):
        check(Q[k] % 2 == 1 and E[k] % 2 == 1, f"parity k={k}")
        check(gcd(Q[k], E[k]) == 1, f"gcd k={k}")
    for k in range(T - 1):
        check(E[k + 1] * Q[k] - E[k] * Q[k + 1] == 2 * (-1) ** k, f"det k={k}")
    print(f"A: rows t<{T}: factorial sums (t<80), odd E,Q, gcd(E,Q)=1, det=2(-1)^k: ok")


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if s[p]:
            s[p * p :: p] = bytearray(len(s[p * p :: p]))
    return [p for p in range(n + 1) if s[p]]


def pade_zero_classes(l):
    """Exact: state (k mod l, Q_{k-1}, Q_k) mod l is an invertible map on a finite
    set, so its orbit is purely periodic. Return (period in k, sorted zero residues)."""
    k0, a0, c0 = 1 % l, 1 % l, 1 % l  # k=1: (Q_0, Q_1)
    k, a, c = k0, a0, c0
    zeros = set()
    if 1 % l == 0:  # never for primes, kept for completeness
        zeros.add(0)
    step = 0
    while True:
        # record Q_k == 0 at absolute index step+1
        if c == 0:
            zeros.add(step + 1)
        k, a, c = (k + 1) % l, c, ((4 * k + 2) * c + a) % l
        step += 1
        if (k, a, c) == (k0, a0, c0):
            break
    return step, sorted(zeros)


def part_b(PMAX, Q):
    unit, nonunit = [], []
    for l in primes_upto(PMAX):
        per, z = pade_zero_classes(l)
        # cross-check against actual rows (Q_0 = 1 too)
        for t in range(1, min(len(Q), 3 * per + 5)):
            check((Q[t] % l == 0) == ((((t - 1) % per) + 1) in z), f"period l={l} t={t}")
        if z:
            nonunit.append((l, per, z[:4]))
        else:
            unit.append(l)
    print(f"B: primes <= {PMAX}: Pade-unit (divide no Q_t, exact period proof):")
    print("   ", unit)
    print("   non-unit (period in t, first zero indices t):")
    for l, per, z in nonunit:
        print(f"    l={l} period={per} first zeros t={z}")
    return set(unit)


def e_enclosure(bits):
    N = 10
    while factorial(N) < 2 ** (bits + 8):
        N += 1
    F, num, term = factorial(N), 0, 1
    for k in range(N, -1, -1):  # term = N!/k!
        num += term
        term *= k if k > 0 else 1
    S = Fraction(num, F)
    return S, S + Fraction(1, F * N)


def part_c(Q, E, T, elo, ehi):
    # c_t = Q_t |Q_t e - E_t| ; continued-fraction window 1/(2t+2) < c_t < 1/(2t+1/2)
    for t in range(1, T):
        lo, hi = Q[t] * (Q[t] * elo - E[t]), Q[t] * (Q[t] * ehi - E[t])
        sgn = 1 if lo > 0 else (-1 if hi < 0 else 0)
        check(sgn != 0, f"sign undetermined t={t}")
        check(sgn == (-1) ** t, f"sign pattern t={t}")
        clo, chi = (lo, hi) if sgn > 0 else (-hi, -lo)
        check(Fraction(1, 2 * t + 2) < clo and chi < Fraction(2, 4 * t + 1), f"c_t window t={t}")
        check(Fraction(1, 4 * t + 3) < clo, f"Phase66 floor t={t}")
    print(f"C: 1<=t<{T}: sign(Q_t e - E_t) = (-1)^t; 1/(2t+2) < c_t < 1/(2t+1/2); c_t > 1/(4t+3): ok")


def bpart(n, b):
    """iota_b(n) = least i with (b-supported part of n) | b^i; also n' coprime to b."""
    i, bp = 0, 1
    m = n
    g = gcd(m, b)
    while g > 1:
        while m % g == 0:
            m //= g
        g = gcd(m, b)
    bp = n // m
    while (b ** i) % bp:
        i += 1
    return i, m


EXH = 400


def first_power(b,q):
    """Least j with b^j > q, including q=1."""
    lo,hi=0,q.bit_length()+1
    while hi-lo>1:
        mid=(lo+hi)//2
        if b**mid>q:
            hi=mid
        else:
            lo=mid
    return hi


def part_d(Q, E, T, elo, ehi, bases, KMAX):
    """All radix-difference coincidences b^j - b^i = g Q_t, 2<=t<T, with g^2 c_t < b^KMAX.
    Size: Q_t <= q < b^j and q <= g Q_t, so j in [ceil(log_b Q_t), floor(log_b(G Q_t))+1].
    i ranges over ALL 0<=i<j (exhaustive via b^i mod Q_t), not only i = iota."""
    found, nxc = [], [0]
    for b in bases:
        for t in range(2, T):
            q = Q[t]
            cup = Fraction(2, 4 * t + 1)  # c_t < cup ; g^2 c_t < b^K  needs g^2 * c_t_lo < b^K
            clo = Fraction(1, 2 * t + 2)
            G = isqrt(int(Fraction(b ** KMAX) / clo)) + 1
            jmin = first_power(b,q)
            jmax = first_power(b,G*q)+1
            iota0, qp = bpart(q, b)
            rmin = first_power(b,qp)
            restricted = []
            for j in range(max(1, jmin - 1), jmax + 1):
                bj = b ** j
                for i in range(iota0, j - rmin + 1):
                    if (bj - b ** i) % q == 0:
                        restricted.append((i, j))
            if t < EXH:
                cur = 1 % q
                pows, where = [], {}
                for i in range(jmax + 1):
                    pows.append(cur)
                    where.setdefault(cur, []).append(i)
                    cur = (cur * b) % q
                cand = [(i, j) for j in range(max(1, jmin - 1), jmax + 1) for i in where.get(pows[j], []) if i < j]
                check(sorted(cand) == sorted(restricted), f"restricted window != exhaustive b={b} t={t}")
                nxc[0] += 1
            else:
                cand = restricted
            for (i, j) in cand:
                    if True:
                        qq = b ** j - b ** i
                        if qq % q == 0:
                            g = qq // q
                            lo2 = g * g * Fraction(Q[t]) * (Q[t] * elo - E[t])
                            hi2 = g * g * Fraction(Q[t]) * (Q[t] * ehi - E[t])
                            c2 = min(abs(lo2), abs(hi2))
                            check(lo2*hi2>0, "nonzero signed floor")
                            check(max(abs(lo2),abs(hi2))<b**KMAX or c2>=b**KMAX, "uncertain classification")
                            if c2 < b ** KMAX:
                                iota, _ = bpart(q, b)
                                p = g * E[t]
                                found.append((b, t, i, j, g, iota, p % b == 0, int(c2*10000)))
    print(f"D: radix coincidences b^j-b^i = g Q_t (2<=t<{T}, g^2 c_t < b^{KMAX}); all i for t<{EXH}, proven-admissible i for t>={EXH}:")
    print(f"   cross-check: proven-admissible window == exhaustive search on {nxc[0]} (b,t) cases")
    print("   b  t  i  j      g  iota  b|p   floor(10000*g^2c_t)")
    for r in found:
        print("   %d %2d %2d %2d %6d %4d  %-5s %d" % r)
    return found


def edigits(b, n, elo, ehi):
    """first n fractional base-b digits of e, certified by the enclosure"""
    scale=b**n
    v=int(elo*scale)
    if v!=int(ehi*scale):
        raise ArithmeticError("enclosure too coarse")
    out=[]
    for _ in range(n):
        v,digit=divmod(v,b)
        out.append(digit)
    return out[::-1]


def part_e(b, X, Q, E, elo, ehi, unit):
    """K=0: classify every exceptional length n<=X by its earliest second offset."""
    H = 64
    D = edigits(b, 2 * X + H + 8, elo, ehi)
    n_d = len(D)
    d = [None] + D  # d[1..]
    # M[j] = max_{0<=i<j} L(i,j), with argmax list; L via diagonal DP from the right
    Y = X + 12
    best = [0] * (Y + 2)
    for lag in range(1, Y + 1):
        # L(i, i+lag) for i from high to low; positions i+1.. vs i+lag+1..
        run = 0
        top = n_d - lag  # need i+lag+run < n_d
        Ls = {}
        for i in range(top - 1, -1, -1):
            if d[i + 1] == d[i + lag + 1]:
                run += 1
            else:
                run = 0
            j = i + lag
            if j <= Y:
                Ls[i] = run
        for i, L in Ls.items():
            j = i + lag
            if j + L >= n_d - 1:
                raise SystemExit("digit horizon too short")
            if L > best[j]:
                best[j] = L
    # earliest second offset j(n) for every n whose j(n) <= X
    jn = {}
    for jj in range(1, Y + 1):
        for n in range(1, best[jj] + 1):
            if n not in jn:
                jn[n] = jj
    KS = list(range(0, 13))
    EK = [sum(1 for n, jj in jn.items() if n <= X and jj <= n + K) for K in KS]
    ok_peel, neg_ctrl, coinc_rows, nc_max = 0, 0, [], [-10**9]
    first_n = {}
    for n, jj in sorted(jn.items()):
        first_n.setdefault(jj, n)
    for jj, n in sorted(first_n.items()):
        for i in range(jj):
            L = 0
            while d[i + 1 + L] == d[jj + 1 + L]:
                L += 1
            if L < n:
                if i >= 1 and L >= 1 and d[i] == d[jj]:
                    neg_ctrl += 1  # left-extendable matches exist at non-earliest pairs
                continue
            if i >= 1:
                check(d[i] != d[jj], f"peeling b={b} n={n} (i,j)=({i},{jj})")
                ok_peel += 1
            q = b ** jj - b ** i
            fj = (b ** jj * elo).numerator // (b ** jj * elo).denominator
            fj2 = (b ** jj * ehi).numerator // (b ** jj * ehi).denominator
            fi = (b ** i * elo).numerator // (b ** i * elo).denominator
            fi2 = (b ** i * ehi).numerator // (b ** i * ehi).denominator
            check(fj == fj2 and fi == fi2, "floor certification")
            p = fj - fi
            if 2 * max(abs(q * elo - p),abs(q * ehi - p)) >= 1:
                check(False, f"p not nearest b={b} (i,j)=({i},{jj})")
            g = gcd(p, q)
            pr, qr = p // g, q // g
            cut, free = bpart(qr,b)
            check(cut == i, "minimal base parts")
            step = 1
            while step < jj-i and pow(b,step,free)!=1%free:
                step+=1
            check(step==jj-i and pow(b,step,free)==1%free,"minimal period")
            t = next((t for t in range(len(Q)) if Q[t] == qr and E[t] == pr), None)
            ov = L - jj
            if t is not None:
                iota, _ = bpart(Q[t], b)
                check(i == iota, f"earliest coincident offset != iota b={b} t={t} i={i}")
                coinc_rows.append((n, i, jj, L, ov, t, g))
            elif jj >= 40:
                nc_max[0] = max(nc_max[0], ov)
    exc = [n for n, jj in jn.items() if n <= X and jj <= n]
    print(f"E: base {b}, X={X}: E_b(X,K) for K=0..12: {EK}")
    print(f"   earliest offsets tested={len(first_n)}; earliest witnesses with i>=1 all satisfy d_i != d_j: {ok_peel}; negative control (non-earliest i>=1 pairs with d_i=d_j, L>=1): {neg_ctrl}")
    print(f"   max overshoot of earliest NONcoincident witnesses with j>=40 (finite measurement): {nc_max[0]}")
    print(f"   earliest coincident witnesses (n,i,j,L,overshoot,t,g): {coinc_rows[:12]}")
    big = sorted({(jj, best[jj] - jj) for jj in range(1, X + 1) if best[jj] - jj >= 1})
    print(f"   offsets j<=X with max_i L(i,j) - j >= 1: {big}")
    return len(exc)


def main():
    a = [int(x) for x in sys.argv[1:]]
    T_ROWS = a[0] if len(a) > 0 else 400
    PMAX = a[1] if len(a) > 1 else 200
    T_CO = a[2] if len(a) > 2 else 300
    XD = a[3] if len(a) > 3 else 600
    Q, E = rows(max(T_ROWS, T_CO) + 2)
    part_a(Q, E, T_ROWS)
    unit = part_b(PMAX, Q)
    bits = 2 * Q[max(T_ROWS, T_CO)].bit_length() + 64 + 8 * XD
    elo, ehi = e_enclosure(bits)
    part_c(Q, E, T_ROWS, elo, ehi)
    part_d(Q, E, T_CO, elo, ehi, list(range(2, 17)), 2)
    for b in (2, 3, 4, 6, 10, 7):
        part_e(b, XD, Q, E, elo, ehi, unit)
    print("RESULT:", "FAIL %d" % len(FAIL) if FAIL else "all checks passed")
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
