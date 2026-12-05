"""Phase 48 Wave 1 Lane B1 -- exact verifier for GF-432 Lambert-frequency exclusions.

Zero floats, zero assert statements; exact int / fractions.Fraction only.
Output is ASCII and identical under `python` and `python -O`.

Setting (GF-432 / GF-449): a_1 = 2, a_{k+1} = m_k a_k (m_k >= 2),
x(m) = sum_k 1/(2^{a_k} - 1), f(m) = 1/2 + sum_k (1 - t_k)/a_{k+1},
U_{4r} = a_{4r} sum_{k >= 4r} (1 - t_k)/a_{k+1},
U_{4r} = 1/m0 + (1 - (c_r - U_{4r+4})/m3)/(m0 m1 m2),  c_r = t_{4r+3} - 1.

Sections:
  V1  closed-form ruler law t_k = v2(3k - 1 + 3Y), Y = sum_{n>=2} 2^{a_n}/(1 - 2^{a_n}),
      cross-checked against the w_k recursion mod 2^N; residue patterns of t_k.
  V2  line-by-line audit of 13/24 notin S (all composite p0, all m3, m4, m5 m6, m7, m8),
      exact identities 167/14400, 763/900, 10663/14400.
  V3  exact positivity depth: 120 chain classes mod 2^64, T*(k) = max_chain t_k,
      U_{4r} > 0 for every chain and 1 <= r <= 425, explicit chain with U_1704 < 0.
  V4  complete depth-1 classification: the U_4 enclosure alone excludes exactly
      {9/16, 7/12, 19/32} (brute-force confirmation up to denominator 400).
  V5  exact branch-and-bound (Included / Excluded / Undecided kept separate):
      full partition of denominators <= 200 and certified larger exclusions.
  V6  10/17 in S (explicit chain, exact telescoping), 3/5 positive control,
      re-verification of 9/16, 7/12, 19/32.
  V7  universal fixed points j/s and the two-option window reduction for m3 = 8.
"""

from fractions import Fraction
import sys

F = Fraction
FIVE8 = F(5, 8)


def require(cond, msg):
    if not cond:
        raise RuntimeError("CHECK FAILED: " + msg)


def v2(n):
    require(isinstance(n, int) and n > 0, "v2 needs a positive int, got %r" % (n,))
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


def isqrt(n):
    if n < 2:
        return n
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


def is_composite(n):
    if n < 4:
        return False
    d = 2
    r = isqrt(n)
    while d <= r:
        if n % d == 0:
            return True
        d += 1
    return False


def ordered_factorizations(p):
    """All ordered (d1, d2) with d1, d2 >= 2 and d1 d2 = p."""
    return [(d, p // d) for d in range(2, p // 2 + 1) if p % d == 0 and p // d >= 2]


def floor_frac(x):
    x = F(x)
    return x.numerator // x.denominator


# ---------------------------------------------------------------------------
# 2-adic machinery: Y mod 2^NB and trailing-run lengths
# ---------------------------------------------------------------------------

NB = 64
MOD = 1 << NB


def add_Y(Y, a, nb=NB):
    """Add 2^a/(1 - 2^a) = sum_{i>=1} 2^{ia} modulo 2^nb (a >= nb contributes 0)."""
    if a >= nb:
        return Y
    i = 1
    while i * a < nb:
        Y += 1 << (i * a)
        i += 1
    return Y


def cap(a):
    return a if a < NB else NB


def t_from_Y(k, Y, nb=NB):
    z = (3 * k - 1 + 3 * Y) % (1 << nb)
    require(z != 0, "t_%d not determined modulo 2^%d" % (k, nb))
    return v2(z)


def a_list(ms, K):
    a = [2]
    for j in range(K - 1):
        a.append(a[-1] * ms[j])
    return a


def Y_of_chain(ms, nb=NB):
    """Y mod 2^nb from an explicit multiplier list (terms n >= 2 with a_n < nb)."""
    Y = 0
    a = 2
    for m in ms:
        a = a * m
        if a >= nb:
            break
        Y = add_Y(Y, a, nb)
    return Y


def t_direct_mod(ms, K, nb):
    """t_k = v2(w_k + 1) from w_1 = 1, w_{k+1} = w_k sum_{i<m_k} 2^{i a_k} + 1 (mod 2^nb)."""
    M = 1 << nb
    a = 2
    w = 1
    out = []
    for k in range(1, K + 1):
        z = (w + 1) % M
        require(z != 0, "direct t_k overflow")
        out.append(v2(z))
        m = ms[k - 1]
        if a < nb:
            R = 0
            i = 0
            while i < m and i * a < nb:
                R += 1 << (i * a)
                i += 1
            R %= M
        else:
            R = 1
        w = (w * R + 1) % M
        a = a * m if a < nb else nb
    return out


def section_v1():
    print("[V1] closed-form 2-adic ruler law")
    chains = []
    base_choices = [2, 3, 5, 2, 7, 2, 4, 2, 31, 2, 3, 2, 10, 2, 6, 2]
    for s in range(24):
        ms = []
        for j in range(48):
            ms.append(base_choices[(7 * s + 3 * j + (j * j) % 5) % len(base_choices)])
        chains.append(ms)
    chains.append([2] * 48)
    chains.append([5] + [2] * 47)
    chains.append([2, 2, 5, 2, 3, 3, 2] + [2] * 41)
    nb = 160
    count = 0
    for ms in chains:
        K = 48
        direct = t_direct_mod(ms, K, nb)
        Y = Y_of_chain(ms, nb)
        closed = [t_from_Y(k, Y, nb) for k in range(1, K + 1)]
        require(direct == closed, "closed form disagrees with recursion for chain %r" % (ms[:6],))
        for k in range(1, K + 1):
            tk = closed[k - 1]
            require(tk <= k, "t_k <= k violated")
            if k % 2 == 0:
                require(tk == 0, "even k must give t_k = 0")
            if k % 4 == 1:
                require(tk == 1, "k = 1 mod 4 must give t_k = 1")
            if k % 8 == 7:
                require(tk == 2, "k = 7 mod 8 must give t_k = 2")
            if k % 16 == 3:
                require(tk == 3, "k = 3 mod 16 must give t_k = 3")
            if k % 16 == 11:
                require(tk >= 4, "k = 11 mod 16 must give t_k >= 4")
        require(closed[10] == (4 if ms[0] == 2 else 5), "t_11 in {4,5} by m_1")
        Omega = (-4 * pow(3, -1, 1 << nb) + Y) % (1 << nb)
        require(Omega % 16 == 4, "Omega = 4 mod 16")
        count += 1
    print("  closed form t_k = v2(3k-1+3Y) equals the w_k recursion: %d chains, k <= 48, mod 2^%d" % (count, nb))
    print("  residue laws (even:0, 1 mod 4:1, 7 mod 8:2, 3 mod 16:3, 11 mod 16:>=4), t_k <= k, Omega = 4 mod 16: PASS")


# ---------------------------------------------------------------------------
# V2: audit of 13/24
# ---------------------------------------------------------------------------

def in_E1(u):
    """U_4 enclosure of D2.4: u lies in some open interval (1/m4, 5/(4 m4)), m4 >= 2."""
    u = F(u)
    if u <= 0 or u >= FIVE8:
        return False
    # smallest m >= 2 with 1/m < u; larger m only shrink 5/(4m)
    m = max(2, floor_frac(1 / u) + 1)
    return u < F(5, 4 * m)


def section_v2():
    print("[V2] audit of 13/24 notin S")
    g = F(13, 24) - F(1, 2)
    require(g == F(1, 24), "g = 1/24")
    survivors = []
    table = []
    p0 = 4
    while 2 * p0 * g < 1:
        if is_composite(p0):
            d = 1 - 2 * p0 * g
            m3 = 2
            while 2 - m3 * d > 0:
                U4 = 2 - m3 * d
                if U4 < FIVE8:
                    table.append((p0, m3, U4, in_E1(U4)))
                    if in_E1(U4):
                        survivors.append((p0, m3, U4))
                m3 += 1
        p0 += 1
    require(p0 == 12, "admissible composites stop below 12 (2 p0 g >= 1 for p0 >= 12)")
    for (p0_, m3_, U4_, ok) in table:
        print("  p0=%d m3=%d U4=%s in_enclosure=%s" % (p0_, m3_, U4_, ok))
    require(survivors == [(10, 11, F(1, 6))], "unique survivor (10, 11, 1/6)")
    # m4 forced
    m4s = [m for m in range(2, 100) if F(1, m) < F(1, 6) < F(5, 4 * m)]
    require(m4s == [7], "m4 = 7 forced")
    # block 1: (1 - (1 - U8)/m7)/(m5 m6) = 7 (1/6 - 1/7) = 1/6
    require(7 * (F(1, 6) - F(1, 7)) == F(1, 6), "7(U4 - 1/7) = 1/6")
    sols = []
    for p in range(4, 40):
        if not is_composite(p):
            continue
        for m7 in range(2, 60):
            U8 = 1 - m7 * (1 - F(p, 6))
            if 0 < U8 < FIVE8:
                sols.append((p, m7, U8))
    require(sols == [(4, 2, F(1, 3))], "block-1 unique solution m5 m6 = 4, m7 = 2, U8 = 1/3")
    print("  m4 = 7 forced; block 1 forces m5 = m6 = 2, m7 = 2, U8 = 1/3 (searched p < 40, m7 < 60; bounds force p < 6, m7 <= 2)")
    # identities
    # sum_{j>=0} (22+4j) 2^{-(11+4j)} in closed form
    x = F(1, 16)
    closed = F(1, 2 ** 11) * (22 * (1 / (1 - x)) + 4 * (x / (1 - x) ** 2))
    partial = sum(F(22 + 4 * j, 2 ** (11 + 4 * j)) for j in range(0, 60))
    require(closed - partial < F(1, 10 ** 60) and closed > partial, "closed form of the j-sum")
    require(closed == F(167, 14400), "sum_j (22+4j)/2^(11+4j) = 167/14400")
    require(1 - F(1, 8) - F(2, 128) - closed == F(763, 900), "1 - 1/8 - 2/128 - 167/14400 = 763/900")
    closed8 = F(1, 2 ** 15) * (22 * (1 / (1 - x)) + 4 * (x / (1 - x) ** 2))
    require(1 - F(1, 4) - F(1, 128) - F(2, 2048) - closed8 == F(10663, 14400), "D2.4 constant 10663/14400")
    print("  identities: sum_j (22+4j)/2^(11+4j) = 167/14400; 1 - 1/8 - 2/128 - 167/14400 = 763/900; 10663/14400 (D2.4): PASS")
    m8s = [m for m in range(2, 100) if F(10663, 14400 * m) < F(1, 3) < F(5, 4 * m)]
    require(m8s == [3], "m8 = 3 forced")
    require(F(10663, 28800) > F(1, 3) and F(5, 16) < F(1, 3), "m8 = 2 and m8 = 4 fail")
    # block 2 collapse: 1/3 = 1/3 + (...)/(3 m9 m10)  =>  U12 = c2 - m11 integer
    for m1 in (2, 5):
        ms = [m1, 10 // m1, 11, 7, 2, 2, 2, 3] + [2] * 40
        Y = Y_of_chain(ms)
        c2 = t_from_Y(11, Y) - 1
        require(c2 == (3 if m1 == 2 else 4), "c2 value")
        for m11 in range(2, 40):
            U12 = c2 - m11
            require(not (0 < U12 < FIVE8), "integer U12 cannot lie in (0, 5/8)")
    print("  m8 = 3 forced (m8 = 2: 10663/28800 > 1/3; m8 = 4: 5/16 < 1/3); block 2 gives U12 = c2 - m11 in Z, c2 in {3,4}")
    # sharper bound for U12 with c3 = 1, c4 = 2, c5 = 1: X_3 <= 1 + 2/16 + 1/256 + tail
    print("  conclusion: 13/24 notin S requires only U12 in (0, 5/8), proved for all chains in V3 (r = 3 <= 425)")


# ---------------------------------------------------------------------------
# V3: exact positivity depth
# ---------------------------------------------------------------------------

def chain_classes(nb):
    """Map Y mod 2^nb -> a representative divisor chain (a_1, a_2, ..., 'big')."""
    out = {}

    def rec(a, Y, chain):
        m = 2
        while True:
            an = m * a
            if an >= nb:
                if Y not in out:
                    out[Y] = chain + ("big",)
                break
            rec(an, add_Y(Y, an, nb), chain + (an,))
            m += 1

    rec(2, 0, (2,))
    return out


def tail_bound(r0):
    """Upper bound for sum_{j >= 0} c_{r0+j} 16^{-j} using c_r <= 4r + 2 (t_k <= k)."""
    x = F(1, 16)
    s0 = 1 / (1 - x)
    s1 = x / (1 - x) ** 2
    return (4 * r0 + 2) * s0 + 4 * s1


def section_v3():
    print("[V3] exact positivity depth for U_{4r}")
    C = chain_classes(NB)
    require(len(C) == 120, "expected 120 classes modulo 2^64")
    C12 = chain_classes(12)
    require(sorted(C12.keys()) == [0, 64, 256, 272, 528, 1024], "six classes modulo 2^12")
    K = 1800
    Tstar = [0] * (K + 1)
    for Y in C:
        for k in range(1, K + 1):
            tk = t_from_Y(k, Y)
            if tk > Tstar[k]:
                Tstar[k] = tk
    require(all(Tstar[k] <= k for k in range(1, K + 1)), "T*(k) <= k")
    # first k with some chain having t_k >= 12, per class modulo 2^12
    firsts = []
    for Y in sorted(C12.keys()):
        k = 1
        while (3 * k - 1 + 3 * Y) % 4096 != 0:
            k += 1
        firsts.append((C12[Y][:3], k, (k - 3) // 4))
    firsts.sort(key=lambda z: z[1])
    print("  first k with t_k >= 12 per class mod 2^12 (chain prefix, k, r=(k-3)/4):")
    for (pre, k, r) in firsts:
        print("    a-prefix %s : k = %d, r = %d" % (str(pre), k, r))
    require(firsts[0][1] == 1707 and firsts[0][2] == 426, "first failure depth r = 426")
    require([z[1] for z in firsts] == [1707, 2203, 2459, 2475, 2667, 2731], "class list")
    cmax_range = max(Tstar[4 * r + 3] - 1 for r in range(2, 426, 4))
    require(cmax_range == 10, "max c_r over chains for r <= 425 equals 10")
    r10 = [r for r in range(2, 426, 4) if Tstar[4 * r + 3] - 1 == 10]
    print("  max over chains of c_r for r <= 425 (r = 2 mod 4) = 10, attained at r = %s" % (r10,))
    require(Tstar[1707] == 13, "T*(1707) = 13")

    def cmax(r):
        if r % 2 == 1:
            return 1
        if r % 4 == 0:
            return 2
        k = 4 * r + 3
        if k <= K:
            return Tstar[k] - 1
        return 4 * r + 2

    J = 40
    x16 = F(1, 16)

    def Xbar(r):
        s = F(0)
        for j in range(J + 1):
            s += cmax(r + j) * x16 ** j
        return s + tail_bound(r + J + 1) * x16 ** (J + 1)

    worst_odd = F(0)
    for r in range(1, 427):
        if r % 4 != 2:
            X = Xbar(r)
            require(X < 10, "X_r < 10 for r = %d" % r)
            if X > worst_odd:
                worst_odd = X
        else:
            if r <= 425:
                require(cmax(r) <= 10, "c_r <= 10 for r = %d" % r)
                require(Xbar(r + 1) < 10, "X_{r+1} < 10 for r = %d" % r)
    require(worst_odd < 4, "X_r bound below 4")
    print("  for all chains: X_r < 4 < 10 for every r <= 426 with r != 2 mod 4")
    print("  for r = 2 mod 4, r <= 425: c_r <= 10 and X_{r+1} < 10  =>  U_{4r} > 0")
    # witness chain: m_1 = 5, all other multipliers 2
    ms = [5] + [2] * 1800
    Y = Y_of_chain(ms)
    c426 = t_from_Y(1707, Y) - 1
    require(c426 == 12, "witness c_426 = 12")
    bound = 1 + F(1, 4) * (1 - (12 - FIVE8) / 2)
    require(bound == F(-11, 64), "m U_1704 < -11/64")
    print("  witness chain m = (5, 2, 2, 2, ...): c_426 = 12, m_1704 U_1704 < -11/64 < 0")
    ms2 = [2] * 2300
    Y2 = Y_of_chain(ms2)
    first2 = [k for k in range(3, 2300, 4) if t_from_Y(k, Y2) >= 12]
    require(first2[0] == 2203 and t_from_Y(2203, Y2) == 12, "all-2 chain first t >= 12 at k = 2203")
    print("  all-2 chain: first k with t_k >= 12 is 2203 (r = 550), t_2203 = 12, matching the GF-449 negative control")
    print("  THEOREM: U_{4r} > 0 for every chain and every 1 <= r <= 425; r = 426 is the least depth with a negative U_{4r}")
    return Tstar


# ---------------------------------------------------------------------------
# V4: depth-1 classification
# ---------------------------------------------------------------------------

def depth1_excluded(f):
    g = f - F(1, 2)
    p0 = 4
    while 2 * p0 * g < 1:
        if is_composite(p0):
            d = 1 - 2 * p0 * g
            m3 = 2
            while 2 - m3 * d > 0:
                U4 = 2 - m3 * d
                if U4 < FIVE8 and in_E1(U4):
                    return False
                m3 += 1
        p0 += 1
    return True


def section_v4():
    print("[V4] complete classification of depth-1 (U_4-enclosure) exclusions")
    found = []
    Q = 400
    for q in range(2, Q + 1):
        for n in range(q // 2 + 1, q):
            f = F(n, q)
            if f.denominator != q or not (F(1, 2) < f < FIVE8):
                continue
            if depth1_excluded(f):
                found.append(f)
    require(found == [F(7, 12), F(9, 16), F(19, 32)], "depth-1 exclusions up to denominator 400")
    # proof ingredients: for d in (1/4, 1/3) no grid avoids the enclosure; d in {1/4, 1/3} does
    for (d, ok) in ((F(1, 4), True), (F(1, 3), True)):
        pts = [2 - m * d for m in range(2, 20) if 0 < 2 - m * d < FIVE8]
        require(all(not in_E1(u) for u in pts) == ok, "grid test")
    for m in range(1, 9):
        lo = F(5, 3) / m
        hi = F(27, 16) / m
        # need d in (1/4, 1/3), x = 2 - m d in [5/16, 1/3], x <= d, x + d >= 5/8
        cand = (max(lo, F(1, 4)), min(hi, F(1, 3)))
        if cand[0] < cand[1]:
            require(m == 6, "only m = 6 meets (1/4,1/3)")
            require(F(2, 7) > hi, "x <= d fails for m = 6")
    print("  brute force (all denominators <= 400): exactly {7/12, 9/16, 19/32}")
    print("  THEOREM: the U_4 enclosure excludes exactly these three rationals (barrier for depth-1 methods)")


# ---------------------------------------------------------------------------
# V5: exact branch-and-bound
# ---------------------------------------------------------------------------

def c_of(r, Y):
    if r % 2 == 1:
        return 1
    if r % 4 == 0:
        return 2
    return t_from_Y(4 * r + 3, Y) - 1


def is_fixed_point_target(U):
    return U.numerator == 1 and is_composite(U.denominator - 1)


def block_children(U, r, Y, a):
    """All (tuple, U', Y', a') with U' = U_{4r+4} in (0, 5/8) and F_tuple;c_r(U') = U."""
    c = c_of(r, Y)
    out = []
    m0 = 2
    while m0 * U < F(5, 4):
        y = m0 * U - 1
        if y != 0:
            plim = (1 / y) if y > 0 else ((F(c, 2) - 1) / (-y))
            p = 4
            while p < plim:
                if is_composite(p):
                    one = 1 - p * y
                    if one > 0:
                        lo = (c - FIVE8) / one
                        hi = F(c) / one
                        m3 = max(2, floor_frac(lo) + 1)
                        while m3 < hi:
                            Up = c - m3 * one
                            if 0 < Up < FIVE8:
                                A1 = cap(a * m0) if a < NB else NB
                                if A1 < NB:
                                    facs = ordered_factorizations(p)
                                else:
                                    facs = [ordered_factorizations(p)[0]]
                                for (d1, d2) in facs:
                                    A2 = cap(A1 * d1) if A1 < NB else NB
                                    A3 = cap(A2 * d2) if A2 < NB else NB
                                    A4 = cap(A3 * m3) if A3 < NB else NB
                                    Yn = add_Y(add_Y(add_Y(add_Y(Y, A1), A2), A3), A4)
                                    out.append(((m0, d1, d2, m3), Up, Yn, A4))
                            m3 += 1
                p += 1
        m0 += 1
    return out


def initial_children(f):
    g = f - F(1, 2)
    out = []
    p0 = 4
    while 2 * p0 * g < 1:
        if is_composite(p0):
            d = 1 - 2 * p0 * g
            m3 = 2
            while 2 - m3 * d > 0:
                U4 = 2 - m3 * d
                if U4 < FIVE8:
                    for (m1, m2) in ordered_factorizations(p0):
                        A2 = cap(2 * m1)
                        A3 = cap(A2 * m2) if A2 < NB else NB
                        A4 = cap(A3 * m3) if A3 < NB else NB
                        Y = add_Y(add_Y(add_Y(0, A2), A3), A4)
                        out.append(((m1, m2, m3), U4, Y, A4))
                m3 += 1
        p0 += 1
    return out


class Classifier:
    def __init__(self, D):
        self.D = D
        self.memo = {}

    def status(self, U, r, Y, a):
        if is_fixed_point_target(U):
            return "I"
        if r > self.D:
            return "U"
        key = (U, r, Y, a)
        if key in self.memo:
            return self.memo[key]
        res = "E"
        for (tup, Up, Yn, an) in block_children(U, r, Y, a):
            s = self.status(Up, r + 1, Yn, an)
            if s == "I":
                res = "I"
                break
            if s == "U":
                res = "U"
        self.memo[key] = res
        return res

    def classify(self, f):
        self.memo = {}
        res = "E"
        for (tup, U4, Y, a) in initial_children(f):
            s = self.status(U4, 1, Y, a)
            if s == "I":
                return "I"
            if s == "U":
                res = "U"
        return res

    def witness(self, f):
        def rec(U, r, Y, a, path):
            if is_fixed_point_target(U):
                return path
            if r > self.D:
                return None
            for (tup, Up, Yn, an) in block_children(U, r, Y, a):
                got = rec(Up, r + 1, Yn, an, path + [(tup, Up)])
                if got is not None:
                    return got
            return None
        for (tup, U4, Y, a) in initial_children(f):
            got = rec(U4, 1, Y, a, [(tup, U4)])
            if got is not None:
                return got
        return None


EXPECTED_LE200 = ["7/12", "9/16", "13/24", "19/32", "25/48", "29/48", "39/64", "55/96", "59/96",
                  "73/128", "75/128", "77/128", "103/192", "107/192", "109/192", "113/192",
                  "115/192", "119/192"]

LARGE_EXCLUDED = ["155/256", "169/288", "199/336", "227/384", "229/384", "233/384", "303/512",
                  "337/576", "451/768", "457/768", "531/896", "917/1536", "1349/2304", "1375/2304",
                  "1385/2304", "1801/3072", "2701/4608", "2707/4608", "3667/6144", "7285/12288"]


def section_v5():
    print("[V5] exact branch-and-bound (enclosure U_{4r} in (0,5/8) valid for r <= 425; depth D = 6)")
    CL = Classifier(6)
    excl = []
    und = []
    inc = 0
    for q in range(2, 201):
        for n in range(q // 2 + 1, q):
            f = F(n, q)
            if f.denominator != q or not (F(1, 2) < f < FIVE8):
                continue
            s = CL.classify(f)
            if s == "E":
                excl.append(str(f))
            elif s == "U":
                und.append(str(f))
            else:
                inc += 1
    print("  denominators <= 200: Included %d, Excluded %d, Undecided %d" % (inc, len(excl), len(und)))
    print("  Excluded: " + ", ".join(excl))
    require(excl == EXPECTED_LE200, "excluded list for denominators <= 200")
    require(und == [], "no undecided rationals with denominator <= 200")
    for s in LARGE_EXCLUDED:
        require(CL.classify(F(s)) == "E", "certified exclusion of " + s)
    print("  certified larger exclusions (%d): %s" % (len(LARGE_EXCLUDED), ", ".join(LARGE_EXCLUDED)))
    for q in (1024, 2048):
        cnt = 0
        for n in range(q // 2 + 1, q):
            f = F(n, q)
            if f.denominator == q and F(1, 2) < f < FIVE8:
                require(CL.classify(f) == "I", "all of denominator %d included" % q)
                cnt += 1
        print("  denominator %d: all %d reduced fractions in (1/2,5/8) Included" % (q, cnt))
    return CL


# ---------------------------------------------------------------------------
# V6: 10/17 and controls
# ---------------------------------------------------------------------------

def F_block(m0, m1, m2, m3, c, u):
    return F(1, m0) + (1 - (c - u) / m3) / (m0 * m1 * m2)


def verify_fixed_point_chain(name, prefix, pre_U, p_split, fval, R):
    """prefix = (m_1..m_{4r0-1}); from block r0 on use (p+2, d1, d2, (p+1) c_r - 1)."""
    d1, d2 = p_split
    p = d1 * d2
    ms = list(prefix)
    r0 = (len(ms) + 1) // 4
    require(4 * r0 - 1 == len(ms), "prefix length 4 r0 - 1")
    cs = {}
    for r in range(r0, r0 + R + 1):
        Y = Y_of_chain(ms)
        c = c_of(r, Y)
        cs[r] = c
        ms += [p + 2, d1, d2, (p + 1) * c - 1]
    Y = Y_of_chain(ms)
    K = 4 * (r0 + R) + 3
    ts = [t_from_Y(k, Y) for k in range(1, K + 1)]
    for r in range(r0, r0 + R + 1):
        require(ts[4 * r + 2] - 1 == cs[r], "c_r consistency")
    a = a_list(ms, K + 1)
    Utarget = F(1, p + 1)
    for r in range(r0, r0 + R + 1):
        require(F_block(p + 2, d1, d2, (p + 1) * cs[r] - 1, cs[r], Utarget) == Utarget, "fixed point")
    # telescoping identity f = 1/2 + sum_{k<=4N+3} (1-t_k)/a_{k+1} + U/a_{4N+4}
    for N in range(r0, r0 + R + 1):
        s = F(1, 2)
        for k in range(1, 4 * N + 4):
            s += F(1 - ts[k - 1], a[k])
        s += Utarget / a[4 * N + 3]
        require(s == fval, "%s telescoping at N = %d" % (name, N))
    # direct recursion cross-check of the first 12 trailing runs
    direct = t_direct_mod(ms, 12, 128)
    require(direct == ts[:12], "direct recursion agrees on t_1..t_12")
    # U-values of the prefix
    for (r, Uv) in pre_U:
        s = F(0)
        for k in range(4 * r, 4 * (r0 + R) + 4):
            s += F(1 - ts[k - 1], a[k])
        s += Utarget / a[4 * (r0 + R) + 3]
        require(a[4 * r - 1] * s == Uv, "%s U_%d" % (name, 4 * r))
    return ms, cs


def section_v6(CL):
    print("[V6] 10/17, positive control 3/5, and re-verified exclusions")
    w = CL.witness(F(10, 17))
    require(w is not None, "witness for 10/17")
    print("  branch-and-bound witness for 10/17: %s" % ("; ".join("%s -> %s" % (t, u) for (t, u) in w),))
    ms, cs = verify_fixed_point_chain("10/17", (2, 2, 5, 2, 3, 3, 2), [(1, F(9, 17)), (2, F(1, 17))],
                                      (4, 4), F(10, 17), 6)
    require(F_block(2, 3, 3, 2, 1, F(1, 17)) == F(9, 17), "block 1 maps 1/17 to 9/17")
    require(F(1, 2) + (F(1, 8) - (2 - F(9, 17)) / 40) == F(10, 17), "initial prefix gives 10/17")
    print("  10/17 IN S: m = (2,2,5, 2,3,3,2, [18,4,4,17c_r-1]_{r>=2}); U_4 = 9/17, U_8 = 1/17; c_2..c_8 = %s" %
          (str([cs[r] for r in sorted(cs)]),))
    print("    exact telescoping f = 1/2 + sum_{k<=4N+3}(1-t_k)/a_{k+1} + (1/17)/a_{4N+4} = 10/17 for N = 2..8: PASS")
    ms3, cs3 = verify_fixed_point_chain("3/5", (2, 2, 9), [(1, F(1, 5))], (2, 2), F(3, 5), 6)
    print("  3/5 IN S (positive control, D2.3 with p0 = 4, m3 = 9, p = 4): PASS")
    for s in ("9/16", "7/12", "19/32", "13/24"):
        require(CL.classify(F(s)) == "E", "re-verify " + s)
    print("  9/16, 7/12, 19/32 (depth 1) and 13/24 (depth 2) Excluded by the branch-and-bound: PASS")


# ---------------------------------------------------------------------------
# V7: universal fixed points and the m3 = 8 window
# ---------------------------------------------------------------------------

def section_v7(CL):
    print("[V7] universal fixed points and two-option window reduction")
    cnt = 0
    for e in range(1, 5):
        for p in range(4, 40):
            if not is_composite(p):
                continue
            s = p * e + 1
            for j in range(1, s):
                if (e * (p + 1) + 1) % j != 0:
                    continue
                m0 = (e * (p + 1) + 1) // j
                if m0 < 2 or F(j, s) >= FIVE8:
                    continue
                d1, d2 = ordered_factorizations(p)[0]
                for c in range(1, 13):
                    m3 = s * c - j
                    if m3 < 2:
                        continue
                    require(F_block(m0, d1, d2, m3, c, F(j, s)) == F(j, s), "universal fixed point")
                    cnt += 1
    require(F_block(2, 2, 2, 5 * 7 - 3, 7, F(3, 5)) == F(3, 5), "3/5 is a universal fixed point")
    print("  F_{m0,d1,d2,s c - j; c}(j/s) = j/s with s = p e + 1, m0 j = e(p+1) + 1: %d exact instances" % cnt)
    # window: f(v) = 1/2 + (6 + v)/64, v in [4/21, 2/9]
    tested = 0
    samples = [F(4, 21), F(2, 9), F(5, 24), F(19, 96), F(7, 36), F(1, 5), F(41, 200), F(43, 210)]
    for q in range(21, 140):
        for n in range(1, q):
            v = F(n, q)
            if F(4, 21) <= v <= F(2, 9):
                samples.append(v)
    seen = set()
    for v in samples:
        if v in seen:
            continue
        seen.add(v)
        f = F(1, 2) + (6 + v) / 64
        opts = sorted(set((t[0] * t[1], t[2], U4) for (t, U4, Y, a) in initial_children(f)))
        expect = sorted([(4, 7, (2 + 7 * v) / 8), (4, 8, v)])
        require(opts == expect, "two-option window at v = %s" % v)
        require(F(5, 12) <= (2 + 7 * v) / 8 <= F(1, 2), "sibling lies in the closed gap [5/12, 1/2]")
        tested += 1
    print("  window lemma: for v in [4/21, 2/9], f(v) = 1/2 + (6+v)/64 has exactly the options")
    print("    (p0, m3, U4) = (4, 8, v) and (4, 7, (2+7v)/8) with (2+7v)/8 in [5/12, 1/2]: %d rationals checked" % tested)
    for (fs, v) in (("917/1536", F(5, 24)), ("3667/6144", F(19, 96)), ("1375/2304", F(7, 36))):
        require(F(1, 2) + (6 + v) / 64 == F(fs), "window image")
        require(CL.classify(F(fs)) == "E", "excluded " + fs)
    print("  917/1536, 3667/6144, 1375/2304 = f(5/24), f(19/96), f(7/36): exclusions reduce to dead U_4 values")


def main():
    section_v1()
    section_v2()
    section_v3()
    section_v4()
    CL = section_v5()
    section_v6(CL)
    section_v7(CL)
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
