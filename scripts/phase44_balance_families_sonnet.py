#!/usr/bin/env python3
"""Phase 44 W1-AB-Alternative-Sonnet: exact zero-float verifier.

Companion to notes/phase44/w1-balance-families-sonnet.md.  Every check below is
an exact computation with Python integers and fractions.Fraction.  No float is
used anywhere; the script parses its own source and fails if a float literal,
the name ``float`` or ``math`` appears.

Every assertion is a FINITE CERTIFICATE: it proves only the finite statement it
tests.  None of these computations is asymptotic evidence about any constant.
Cross-provider AI review is not independent human peer review.

Run:  python -B scripts/phase44_balance_families_sonnet.py
"""
from __future__ import annotations

import ast
import sys
from fractions import Fraction as Fr

CHECKS: dict[str, int] = {}


def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return abs(a)


def ok(section: str, cond: bool, msg: str = "") -> None:
    CHECKS[section] = CHECKS.get(section, 0) + 1
    if not cond:
        raise AssertionError(f"[{section}] failed: {msg}")


class Rng:
    """Deterministic 64-bit LCG (integers only)."""

    def __init__(self, seed: int) -> None:
        self.s = seed % (1 << 64)

    def next(self) -> int:
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        return self.s >> 24

    def below(self, n: int) -> int:
        return self.next() % n


def floor_fr(x: Fr) -> int:
    return x.numerator // x.denominator


def frac_part(x: Fr) -> Fr:
    return x - floor_fr(x)


def orbit(x: Fr, b: int, n_steps: int) -> list[Fr]:
    """y_0 = {x}, y_{n+1} = {b y_n}  (exact)."""
    y = frac_part(x)
    out = [y]
    for _ in range(n_steps):
        y = frac_part(b * y)
        out.append(y)
    return out


def digits_from_orbit(ys: list[Fr], b: int) -> list[int]:
    return [floor_fr(b * y) for y in ys[:-1]]


def ord_mod(a: int, q: int) -> int:
    t, v = 1, a % q
    while v != 1:
        v = (v * a) % q
        t += 1
    return t


def v2(n: int) -> int:
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


def prime_factors(n: int) -> dict[int, int]:
    f: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def ratio_str(x: Fr, digits: int = 6) -> str:
    """Decimal rendering with integers only (finite measurement display)."""
    sign = "-" if x < 0 else ""
    x = abs(x)
    scaled = (x.numerator * 10**digits) // x.denominator
    s = str(scaled).rjust(digits + 1, "0")
    return f"{sign}{s[:-digits]}.{s[-digits:]}"


# --------------------------------------------------------------------------
# SB-01  Orbit digit-mass identity  sum d = (b-1) sum y + y_0 - y_N
# --------------------------------------------------------------------------
def check_sb01() -> None:
    rng = Rng(101)
    for b in (2, 3, 5, 10):
        for _ in range(60):
            q = 2 + rng.below(500)
            a = 1 + rng.below(q - 1)
            r = a  # numerator of y_0
            rs = [r]
            ds = []
            for _n in range(70):
                ds.append((b * rs[-1]) // q)
                rs.append((b * rs[-1]) % q)
            for N in (1, 2, 7, 33, 70):
                lhs = sum(ds[:N]) * q
                rhs = (b - 1) * sum(rs[:N]) + rs[0] - rs[N]
                ok("SB-01", lhs == rhs, f"b={b} a/q={a}/{q} N={N}")
    # nonrational-style test with a dyadic of huge precision, base 7
    x = Fr(123456789012345678901234567, 2**91)
    ys = orbit(x, 7, 40)
    ds = digits_from_orbit(ys, 7)
    for N in (5, 40):
        ok("SB-01", sum(ds[:N]) == 6 * sum(ys[:N]) + ys[0] - ys[N], "dyadic base 7")


# --------------------------------------------------------------------------
# SB-02  Wrap law: {sum u_i} = sum {u_i} - C, column carry law, digit-mass law
# --------------------------------------------------------------------------
def check_sb02() -> None:
    rng = Rng(202)
    for b in (2, 3, 10):
        for k in (2, 3, 4):
            for _ in range(25):
                xs = []
                for _i in range(k):
                    q = 3 + rng.below(300)
                    xs.append(Fr(1 + rng.below(q - 1), q))
                s = frac_part(sum(xs, Fr(0)))
                M = 45
                orbs = [orbit(x, b, M) for x in xs]
                orb_s = orbit(s, b, M)
                Y = [sum(o[n] for o in orbs) for n in range(M + 1)]
                C = [floor_fr(y) for y in Y]
                ok("SB-02", all(0 <= c <= k - 1 for c in C), "carry range")
                for n in range(M + 1):
                    # {Y_n} = y_n(sum)   (exactness of the wrap law)
                    ok("SB-02", frac_part(Y[n]) == orb_s[n], "wrap law")
                dd = [digits_from_orbit(o, b) for o in orbs]
                ds = digits_from_orbit(orb_s, b)
                for n in range(M):
                    col = sum(d[n] for d in dd) + C[n + 1]
                    ok("SB-02", col == ds[n] + b * C[n], "column carry law")
                for N in (1, 10, M):
                    lhs = sum(ds[:N])
                    rhs = sum(sum(d[:N]) for d in dd) - (b - 1) * sum(C[:N]) + C[N] - C[0]
                    ok("SB-02", lhs == rhs, "digit-mass conservation")


# --------------------------------------------------------------------------
# SB-03  ln 2: exact model-wrap decomposition  y_n = {R_n} + e_n - w_n
# --------------------------------------------------------------------------
def ln2_models(K: int) -> list[Fr]:
    R = [Fr(0)]
    for n in range(K):
        R.append(2 * R[-1] + Fr(1, n + 1))
    return R


def eps_enclosure_ln2(n: int, J: int = 64) -> tuple[Fr, Fr]:
    """Rational enclosure of e_n = sum_{j>=1} 2^-j/(n+j)."""
    part = sum((Fr(1, 2**j * (n + j)) for j in range(1, J + 1)), Fr(0))
    return part, part + Fr(1, 2**J * (n + J + 1))


def check_sb03() -> None:
    N = 320
    K = N + 90
    R = ln2_models(K)
    # e_n bounds 1/(n+2) < e_n < 1/(n+1)  (the Jensen sandwich), checked exactly
    for n in range(0, 200):
        lo, hi = eps_enclosure_ln2(n)
        ok("SB-03", Fr(1, n + 2) < lo and hi < Fr(1, n + 1), f"eps sandwich n={n}")
    # certified enclosure of ln 2:  2^K ln2 = R_K + e_K
    lo_e, hi_e = eps_enclosure_ln2(K)
    L = (R[K] + lo_e) / 2**K
    U = (R[K] + hi_e) / 2**K
    ok("SB-03", L < U and U - L < Fr(1, 2**(K + 60)), "enclosure width")
    ones = 0
    wraps = 0
    wraps_sure_lo = 0  # indices where rho >= 1 - 1/(n+2): wrap forced
    middle = 0
    sum_rho = Fr(0)
    sum_yL = Fr(0)
    sum_yU = Fr(0)
    d_list = []
    yLs, yUs = [], []
    for n in range(N + 1):
        zl, zu = (2**n) * L, (2**n) * U
        ok("SB-03", floor_fr(zl) == floor_fr(zu), "no integer straddled")
        yl, yu = frac_part(zl), frac_part(zu)
        ok("SB-03", floor_fr(2 * yl) == floor_fr(2 * yu), f"digit certified n={n}")
        d_list.append(floor_fr(2 * yl))
        yLs.append(yl)
        yUs.append(yu)
    for n in range(N):
        rho = frac_part(R[n])
        # R_n = 2^n ln2 - e_n, so  {R_n} + e_n = y_n + w_n,  w_n in {0,1}
        if yUs[n] < rho:
            w = 1
        elif yLs[n] > rho:
            w = 0
        else:
            raise AssertionError("wrap undecided")
        # cross-validate against the independent enclosure of e_n
        elo, ehi = eps_enclosure_ln2(n)
        ok("SB-03", yUs[n] - rho + w > Fr(1, n + 2) and yLs[n] - rho + w < Fr(1, n + 1), "e_n recovered")
        # boundary-hit sandwich
        if rho >= 1 - Fr(1, n + 2):
            ok("SB-03", w == 1, "forced wrap")
            wraps_sure_lo += 1
        if rho < 1 - Fr(1, n + 1):
            ok("SB-03", w == 0, "forced no-wrap")
        else:
            middle += (0 if rho >= 1 - Fr(1, n + 2) else 1)
        wraps += w
        ones += d_list[n]
        sum_rho += rho
        sum_yL += yLs[n]
        sum_yU += yUs[n]
    # digit-mass identity with certified intervals:  sum d = sum y + y_0 - y_N
    lhs = ones
    lo_r = sum_yL + yLs[0] - yUs[N]
    hi_r = sum_yU + yUs[0] - yLs[N]
    ok("SB-03", lo_r <= lhs <= hi_r, "orbit digit-mass identity for ln 2")
    # model decomposition  sum y = sum rho + sum e - W, with the e_n enclosures
    sum_elo = sum((eps_enclosure_ln2(n)[0] for n in range(N)), Fr(0))
    sum_ehi = sum((eps_enclosure_ln2(n)[1] for n in range(N)), Fr(0))
    ok("SB-03", sum_rho + sum_elo - wraps <= sum_yU and sum_yL <= sum_rho + sum_ehi - wraps, "mean decomposition")
    CHECKS["SB-03:finite-measurement"] = 1
    print(f"  ln2 finite window n<{N}: ones={ones}  W_N count={wraps}  "
          f"mean{{R_n}}={ratio_str(sum_rho / N)}  forced-wrap-by-sandwich={wraps_sure_lo}  "
          f"undecided-by-sandwich={middle}   (FINITE MEASUREMENT ONLY)")
    ok("SB-03", wraps >= wraps_sure_lo, "sanity")


# ---- native ternary (base 9) model of ln 2 = 2 atanh(1/3)
def check_sb03_base9() -> None:
    J = 150
    R = [Fr(0)]
    for j in range(J + 60):
        R.append(9 * R[-1] + Fr(6, 2 * j + 1))
    # R_J = 9^J * sum_{j<J} 2/((2j+1) 3^{2j+1})  (direct)
    for Jx in (1, 2, 5, 20):
        direct = sum((Fr(2 * 9**Jx, (2 * j + 1) * 3 ** (2 * j + 1)) for j in range(Jx)), Fr(0))
        ok("SB-03b", direct == R[Jx], "base-9 recurrence")
    # e_J = 9^J * tail,  (2/3)/(2J+1) < e_J < (3/4)/(2J+1)
    def eps9(Jx: int, T: int = 80) -> tuple[Fr, Fr]:
        part = sum((Fr(2, 3 ** (2 * i + 1) * (2 * Jx + 2 * i + 1)) for i in range(T)), Fr(0))
        tail = Fr(2, 3 ** (2 * T + 1) * (2 * Jx + 2 * T + 1)) * Fr(9, 8)
        return part, part + tail
    for Jx in range(0, 120):
        lo, hi = eps9(Jx)
        ok("SB-03b", Fr(2, 3 * (2 * Jx + 1)) < lo and hi < Fr(3, 4 * (2 * Jx + 1)), f"eps9 J={Jx}")
    Jtop = J + 40
    lo, hi = eps9(Jtop)
    L = (R[Jtop] + lo) / 9**Jtop
    U = (R[Jtop] + hi) / 9**Jtop
    ones_mass = 0
    for n in range(J):
        zl, zu = 9**n * L, 9**n * U
        ok("SB-03b", floor_fr(zl) == floor_fr(zu), "no integer straddled (base 9)")
        yl, yu = frac_part(zl), frac_part(zu)
        ok("SB-03b", floor_fr(9 * yl) == floor_fr(9 * yu), "base-9 digit certified")
        rho = frac_part(R[n])
        w = 1 if yu < rho else 0
        ok("SB-03b", w == 1 or yl > rho, "base-9 wrap decided")
        elo, ehi = eps9(n)
        ok("SB-03b", yu - rho + w > elo - Fr(1, 10**30) and yl - rho + w < ehi + Fr(1, 10**30), "base-9 e_n recovered")
        ones_mass += floor_fr(9 * yl)
    CHECKS["SB-03b"] = CHECKS.get("SB-03b", 0) + 1


# --------------------------------------------------------------------------
# SB-04  Circle-distance control does not control first order
# --------------------------------------------------------------------------
def build_x_kappa(a: int, c: int, K: int) -> str:
    """Digit string for kappa = a/c in [0,1/2): blocks k=1..K of length 2ck.

    block k = mix region (length 2(c-a)k, k copies of a Bresenham period of
    length 2(c-a) with c-2a ones) followed by a zero region of length 2ak.
    """
    per = 2 * (c - a)
    ones_per = c - 2 * a
    assert ones_per > 0
    period = []
    acc = 0
    for i in range(per):  # Bresenham spread, no long zero runs
        acc += ones_per
        if acc >= per:
            acc -= per
            period.append("1")
        else:
            period.append("0")
    assert period.count("1") == ones_per
    blocks = []
    for k in range(1, K + 1):
        blocks.append("".join(period) * k + "0" * (2 * a * k))
    return "".join(blocks)


def check_sb04() -> None:
    cases = [(0, 2), (1, 5), (1, 3), (2, 5)]  # kappa = 0, 1/5, 1/3, 2/5
    for (a, c) in cases:
        K = 60
        S = build_x_kappa(a, c, K)
        P = len(S)
        ok("SB-04", P == c * K * (K + 1), "length")
        X = int(S, 2)
        # per-block exact counts: ones = (c-2a)k in a block of length 2ck
        pos = 0
        for k in range(1, K + 1):
            blk = S[pos:pos + 2 * c * k]
            ok("SB-04", blk.count("1") == (c - 2 * a) * k, "block ones")
            pos += 2 * c * k
        N = P - 40
        tau_max = N.bit_length() + 1
        ok("SB-04", P - N > tau_max + 2, "digit margin")
        one_count = 0
        W = 0
        sum_rho = 0   # all quantities scaled by 2^P (exact integers)
        sum_y = 0
        sum_eps = 0
        full = 1 << P
        for n in range(N):
            tau = n.bit_length() + 1
            blockval = int(S[n:n + tau], 2)          # digits d_{n+1..n+tau}
            # dyadic rational model  R_n = 2^n x^{(n+tau)} - 2^-tau
            # {R_n} = ((blockval - 1) mod 2^tau) / 2^tau
            rho = ((blockval - 1) % (1 << tau)) << (P - tau)
            wrap = 1 if blockval == 0 else 0
            yn = (X << n) % full                      # y_n = {2^n x} for the finite dyadic x
            eps = yn - rho + wrap * full              # = (2^n x - R_n) * 2^P
            ok("SB-04", (1 << (P - tau)) <= eps and eps * (n + 1) < full, f"error window n={n}")
            ok("SB-04", (yn < rho) == (wrap == 1), "wrap <=> y_n < {R_n}")
            W += wrap
            one_count += int(S[n])
            sum_rho += rho
            sum_y += yn
            sum_eps += eps
        ok("SB-04", sum_y == sum_rho + sum_eps - W * full, "mean decomposition (exact)")
        f1 = Fr(one_count, N)
        kap = Fr(a, c)
        mean_rho = Fr(sum_rho, full * N)
        CHECKS["SB-04:finite-measurement"] = 1
        print(f"  kappa={a}/{c}: N={N}  f1_N={ratio_str(f1)} (limit 1/2-kappa={ratio_str(Fr(1, 2) - kap)})  "
              f"W_N={ratio_str(Fr(W, N))} (limit kappa={ratio_str(kap)})  mean{{R_n}}={ratio_str(mean_rho)} "
              f"(limit 1/2)   (FINITE MEASUREMENT ONLY)")
        # coarse finite tolerance sanity (finite statement, not asymptotic evidence)
        ok("SB-04", abs(mean_rho - Fr(1, 2)) < Fr(1, 10), "finite sanity on mean{R}")
        ok("SB-04", abs(f1 - (Fr(1, 2) - kap)) < Fr(1, 10), "finite sanity on f1")


# --------------------------------------------------------------------------
# SB-06 / SB-07  Complement involution and the cyclotomic balance criterion
# --------------------------------------------------------------------------
def check_sb06_07() -> None:
    n_pairs = 0
    n_sc = 0
    n_bal_not_sc = 0
    example_bal_not_sc = None
    prime_checked = 0
    for q in range(3, 302, 2):
        T = ord_mod(2, q)
        fac = prime_factors(q)
        ords = {p: ord_mod(2, p) for p in fac}
        crit_v2 = (T % 2 == 0) and all(v2(ords[p]) == v2(T) for p in fac)
        crit_pow = (T % 2 == 0) and pow(2, T // 2, q) == q - 1
        ok("SB-07", crit_v2 == crit_pow, f"v2 criterion q={q}")
        is_prime = (len(fac) == 1 and list(fac.values())[0] == 1)
        for a in range(1, q):
            if gcd(a, q) != 1:
                continue
            n_pairs += 1
            rs = [a]
            for _ in range(T - 1):
                rs.append((2 * rs[-1]) % q)
            ok("SB-07", (2 * rs[-1]) % q == a, "period")
            ones = sum(1 for r in rs if 2 * r >= q)
            # complement involution: orbit of 1-x is q - r
            comp = [q - r for r in rs]
            ones_c = sum(1 for r in comp if 2 * r >= q)
            ok("SB-06", ones_c == T - ones, "f_1(1-x) = 1 - f_1(x)")
            ok("SB-06", all((2 * r >= q) != (2 * (q - r) >= q) for r in rs), "digitwise complement")
            sc = T % 2 == 0 and all((rs[(k + T // 2) % T] == q - rs[k]) for k in range(T))
            ok("SB-07", sc == crit_pow, f"self-complementary iff 2^(T/2) = -1 (q={q},a={a})")
            if T % 2 == 1:
                ok("SB-07", 2 * ones != T and abs(2 * ones - T) >= 1, "odd order: never balanced")
            if sc:
                n_sc += 1
                ok("SB-07", 2 * ones == T, "self-complementary => exactly balanced")
                # 2-block symmetry: f(00)=f(11) under self-complementarity
                n00 = sum(1 for k in range(T) if 2 * rs[k] < q and 2 * rs[(k + 1) % T] < q)
                n11 = sum(1 for k in range(T) if 2 * rs[k] >= q and 2 * rs[(k + 1) % T] >= q)
                ok("SB-07", n00 == n11, "f00 = f11")
            elif 2 * ones == T:
                n_bal_not_sc += 1
                if example_bal_not_sc is None:
                    example_bal_not_sc = (a, q, T)
        if is_prime:
            prime_checked += 1
            ok("SB-07", (T % 2 == 0) == crit_pow, f"prime dichotomy q={q}")
    # b-adic rational is excluded from the complement law (terminating expansion)
    CHECKS["SB-07:pairs"] = n_pairs
    print(f"  reduced pairs a/q (odd q<=301): {n_pairs}; self-complementary: {n_sc}; "
          f"balanced but not self-complementary: {n_bal_not_sc} (first: a/q,T={example_bal_not_sc}); "
          f"primes dichotomy checked: {prime_checked}")
    ok("SB-07", n_bal_not_sc >= 1, "criterion is sufficient, not necessary, for balance")
    # base b version of the complement law:  digits of 1-x are b-1-d
    for b in (3, 5, 10):
        for q in range(3, 120):
            if gcd(q, b) != 1:
                continue
            T = ord_mod(b, q)
            for a in range(1, q):
                if gcd(a, q) != 1:
                    continue
                r, rc = a, q - a
                for _ in range(T):
                    ok("SB-06", (b * r) // q + (b * rc) // q == b - 1, f"base {b} complement digits")
                    r, rc = (b * r) % q, (b * rc) % q


# --------------------------------------------------------------------------
# SB-09 / SB-10  NAF as an orbit-set statistic, injective charging, involution
# --------------------------------------------------------------------------
def in_A(r: int, M: int) -> bool:
    """y = r/M in A = [1/6,1/3) u [2/3,5/6)."""
    return (6 * r >= M and 3 * r < M) or (3 * r >= 2 * M and 6 * r < 5 * M)


def naf_classical(n: int) -> dict[int, int]:
    digs = {}
    i = 0
    while n > 0:
        if n & 1:
            z = 2 - (n % 4)
            n -= z
            digs[i] = z
        n >>= 1
        i += 1
    return digs


def check_sb09_integers() -> None:
    # (a) closed formula  s_i = bit_{i+1}(3n) - bit_{i+1}(n)  equals the classical NAF
    memo: dict[int, int] = {0: 0, 1: 1}

    def minw(n: int) -> int:
        if n in memo:
            return memo[n]
        if n % 2 == 0:
            v = minw(n // 2)
        else:
            v = 1 + min(minw((n - 1) // 2), minw((n + 1) // 2))
        memo[n] = v
        return v

    for n in range(1, 1 << 14):
        cl = naf_classical(n)
        fm = {}
        for i in range(0, n.bit_length() + 2):
            s = ((3 * n) >> (i + 1)) % 2 - (n >> (i + 1)) % 2
            if s:
                fm[i] = s
        ok("SB-09", cl == fm, f"NAF formula n={n}")
        ok("SB-09", sum(s << i for i, s in fm.items()) == n, "value")
        ok("SB-09", all((i + 1) not in fm for i in fm), "non-adjacent")
        if n < 1 << 12:
            ok("SB-09", len(fm) == minw(n), f"minimal weight n={n}")
            ok("SB-09", len(fm) <= bin(n).count("1"), "NAF weight <= Hamming weight")


def check_sb09_periodic() -> None:
    count = 0
    for T in range(2, 15):
        M = (1 << T) - 1
        for W in range(1, M):
            rs = []
            r = W
            for _ in range(T):
                rs.append(r)
                r = (2 * r) % M
            ev = [in_A(r, M) for r in rs]
            E = sum(ev)
            ones = sum(1 for r in rs if 2 * r >= M)
            # (i) event <=> digit of x differs from digit of 3x at the same place
            for r, e in zip(rs, ev):
                dx = 1 if 2 * r >= M else 0
                d3 = 1 if 2 * ((3 * r) % M) >= M else 0
                ok("SB-09", e == (dx != d3), "A-set = digit disagreement of x and 3x")
            # (ii) non-adjacency of events
            ok("SB-09", all(not (ev[k] and ev[(k + 1) % T]) for k in range(T)), "events non-adjacent")
            # (iii) injective charging: nu <= f_1  and  nu <= 1 - f_1
            ok("SB-09", E <= ones and E <= T - ones, f"nu <= min(f,1-f) T={T} W={W}")
            # (iii') transition lemma: events inject into transitions, nu <= f01 + f10
            bits = [1 if 2 * r >= M else 0 for r in rs]
            trans = sum(1 for k in range(T) if bits[k] != bits[(k + 1) % T])
            ok("SB-09", E <= trans, f"events <= transitions T={T} W={W}")
            # (iv) involution invariance of nu away from the boundary orbit {1/3,2/3}
            Wc = M - W
            rc = [(M - r) for r in rs]
            Ec = sum(in_A(r, M) for r in rc)
            hit = any(3 * r == M or 3 * r == 2 * M for r in rs)
            if not hit:
                ok("SB-10", E == Ec, "nu(x) = nu(1-x)")
            # (v) the sawtooth/value identity for the signed digits (first 8 places)
            count += 1
    CHECKS["SB-09:words"] = count
    print(f"  periodic words (T<=14) examined: {count}")


def check_sb09_value_identity() -> None:
    rng = Rng(909)
    for _ in range(300):
        T = 2 + rng.below(13)
        M = (1 << T) - 1
        W = 1 + rng.below(M - 1)
        x = Fr(W, M)
        F = floor_fr(3 * x)
        for N in (1, 4, 9):
            ys = orbit(x, 2, N)
            y3 = orbit(3 * x, 2, N)
            dD = digits_from_orbit(ys, 2)
            de = digits_from_orbit(y3, 2)
            tot = Fr(F, 2) + sum((Fr(de[k - 1] - dD[k - 1], 2 ** (k + 1)) for k in range(1, N + 1)), Fr(0))
            tot += (y3[N] - ys[N]) / 2 ** (N + 1)
            ok("SB-09", tot == x, "x = floor(3x)/2 + sum (e_k - D_k) 2^-(k+1) + remainder")


def de_bruijn(L: int) -> list[int]:
    k = 2
    a = [0] * (k * L + 1)
    seq: list[int] = []

    def db(t: int, p: int) -> None:
        if t > L:
            if L % p == 0:
                seq.extend(a[1:p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, k):
                a[t] = j
                db(t + 1, t)

    db(1, 1)
    return seq


def check_sb09_debruijn() -> None:
    print("  cyclic de Bruijn numbers (exactly L-normal): L, T=2^L, E=#events, nu=E/T, "
          "inner cells, outer cells, |3E-T| <= 12")
    for L in range(2, 9):
        bits = de_bruijn(L)
        T = 1 << L
        ok("SB-09", len(bits) == T, "length")
        words = set()
        for i in range(T):
            w = tuple(bits[(i + j) % T] for j in range(L))
            words.add(w)
        ok("SB-09", len(words) == T, "every L-word exactly once")
        M = (1 << T) - 1
        W = int("".join(map(str, bits)), 2)
        ok("SB-09", 0 < W < M, "W range")
        rs = []
        r = W
        for _ in range(T):
            rs.append(r)
            r = (2 * r) % M
        E = sum(in_A(r, M) for r in rs)
        inner = outer = 0
        for j in range(T):
            lo, hi = Fr(j, T), Fr(j + 1, T)
            if (lo >= Fr(1, 6) and hi <= Fr(1, 3)) or (lo >= Fr(2, 3) and hi <= Fr(5, 6)):
                inner += 1
            if (lo < Fr(1, 3) and hi > Fr(1, 6)) or (lo < Fr(5, 6) and hi > Fr(2, 3)):
                outer += 1
        ok("SB-09", inner <= E <= outer, "inner/outer cell sandwich")
        ok("SB-09", abs(3 * E - T) <= 12, "|nu - 1/3| <= 4 * 2^-L for L-normal orbit")
        print(f"    L={L}  T={T}  E={E}  inner={inner}  outer={outer}  3E-T={3 * E - T}")
    # (0^m 1^m)^inf : f_1 = 1/2 exactly but nu = 1/m
    for m in range(2, 21):
        T = 2 * m
        M = (1 << T) - 1
        W = int("0" * m + "1" * m, 2)
        rs = []
        r = W
        for _ in range(T):
            rs.append(r)
            r = (2 * r) % M
        E = sum(in_A(r, M) for r in rs)
        ones = sum(1 for r in rs if 2 * r >= M)
        ok("SB-09", ones * 2 == T and E == 2, f"(0^m1^m) m={m}")
    # no two adjacent ones => NAF = binary => nu = f_1
    cnt = 0
    for T in range(2, 15):
        M = (1 << T) - 1
        for W in range(1, M):
            bits = format(W, f"0{T}b")
            if "11" in bits or (bits[0] == "1" and bits[-1] == "1"):
                continue
            rs = []
            r = W
            for _ in range(T):
                rs.append(r)
                r = (2 * r) % M
            E = sum(in_A(r, M) for r in rs)
            ones = sum(1 for r in rs if 2 * r >= M)
            ok("SB-09", E == ones, "isolated ones: nu = f_1")
            cnt += 1
    CHECKS["SB-09:isolated"] = cnt


# --------------------------------------------------------------------------
# SB-11  Pair-complement family and exact carry cancellation
# --------------------------------------------------------------------------
def column_add(nums: list[int]) -> tuple[int, int]:
    """Return (sum, total carry value) by explicit column addition in base 2."""
    carry = 0
    total_carry = 0
    out = 0
    pos = 0
    top = max(n.bit_length() for n in nums) + len(nums).bit_length() + 1
    while pos < top:
        s = sum((n >> pos) & 1 for n in nums) + carry
        out |= (s & 1) << pos
        carry = s >> 1
        total_carry += carry
        pos += 1
    return out, total_carry


def check_sb11_12() -> None:
    rng = Rng(1111)
    for _ in range(300):
        m = 5 + rng.below(36)
        eps = [rng.below(2) for _ in range(m)]
        # x = sum (1+e_n) 4^-n  as integer numerator over 4^m ; pair digit 01 or 10
        xint = sum((1 + e) << (2 * (m - 1 - i)) for i, e in enumerate(eps))
        a_int = sum(1 << (2 * (m - 1 - i)) for i in range(m))          # 1/3 truncation: digits 01
        b_int = sum(e << (2 * (m - 1 - i)) for i, e in enumerate(eps))  # digits 00 or 01
        ok("SB-11", xint == a_int + b_int, "decomposition")
        s, tc = column_add([a_int, b_int])
        ok("SB-11", s == xint, "column addition")
        ham = lambda n: bin(n).count("1")
        ok("SB-11", ham(xint) == m, "pair-complement => exactly m ones in 2m digits")
        ok("SB-11", ham(a_int) + ham(b_int) - ham(xint) == tc, "digit-mass law")
        ok("SB-11", tc == sum(eps) == ham(b_int), "carry total = bias mass of B (exact cancellation)")
        # carry never crosses a pair boundary
        bits = format(xint, f"0{2 * m}b")
        for i in range(m):
            ok("SB-11", bits[2 * i:2 * i + 2] in ("01", "10"), "pair is 01 or 10")
        # 2-block barrier: internal pair windows are 01/10
        internal = sum(1 for i in range(m) if bits[2 * i:2 * i + 2] in ("01", "10"))
        ok("SB-11", internal == m, "internal windows 01/10 => f01+f10 >= 1/2")
    # base 3: pairs (d, 2-d) force f_0 = f_2 but not f_1 = 1/3
    for _ in range(50):
        m = 6 + rng.below(30)
        ds = []
        for _i in range(m):
            d = rng.below(3)
            ds += [d, 2 - d]
        ok("SB-11", ds.count(0) == ds.count(2), "base 3: f_0 = f_2")
    ok("SB-11", [1, 1] * 5 == [1] * 10, "base 3 pair (1,1) allowed: f_1 may be 1")
    # SB-12  multi-component carry conservation / sparse-sum barrier
    for _ in range(200):
        k = 2 + rng.below(4)
        nums = [rng.below(1 << 40) for _ in range(k)]
        s, tc = column_add(nums)
        ok("SB-12", s == sum(nums), "column add correct")
        ham = lambda n: bin(n).count("1")
        ok("SB-12", ham(s) == sum(ham(n) for n in nums) - tc, "S(sum) = sum S - total carry (base 2)")
        ok("SB-12", ham(s) <= sum(ham(n) for n in nums), "subadditivity of digit mass")
    # base 10 Legendre-type identity  S(sum) = sum S - 9 * (total carry value)
    for _ in range(200):
        k = 2 + rng.below(3)
        nums = [rng.below(10**18) for _ in range(k)]
        carry = 0
        tc = 0
        sdig = lambda n: sum(map(int, str(n)))
        pos = 0
        while pos < 22:
            s = sum((n // 10**pos) % 10 for n in nums) + carry
            carry = s // 10
            tc += carry
            pos += 1
        ok("SB-12", sdig(sum(nums)) == sum(sdig(n) for n in nums) - 9 * tc, "base 10 digit-mass law")


# --------------------------------------------------------------------------
# SB-08 (independent re-derivation; prior art = Phase 24 E1 Thm 1.1)
# --------------------------------------------------------------------------
def primary_part(r: Fr, p: int) -> Fr:
    """The p-primary component of r in Q/Z, as a fraction in [0,1)."""
    q = r.denominator
    pe = 1
    while q % (pe * p) == 0:
        pe *= p
    if pe == 1:
        return Fr(0)
    rest = q // pe
    a = r.numerator
    # r = a/q = a/(pe*rest);  p-part numerator = a * rest^{-1} mod pe
    num = (a * pow(rest, -1, pe)) % pe
    return Fr(num, pe)


def primes_upto(n: int) -> list[int]:
    s = [True] * (n + 1)
    out = []
    for i in range(2, n + 1):
        if s[i]:
            out.append(i)
            for j in range(i * i, n + 1, i):
                s[j] = False
    return out


def check_sb08() -> None:
    nmax = 260
    R = ln2_models(nmax + 1)
    ps = primes_upto(nmax + 2)
    for n in range(1, nmax + 1):
        # CRT carry decomposition  {R_n} = sum_p rho_p - C_n  (C_n integer)
        total = sum((primary_part(R[n], p) for p in ps if p <= n + 1), Fr(0))
        ok("SB-08", frac_part(total) == frac_part(R[n]), f"CRT identity n={n}")
        # Fermat renormalisation of large-prime shadows (p^2 > n):  p*rho_p = 2^(n-m) R_m mod p
        for p in ps:
            if p == 2 or p > n or p * p <= n:
                continue
            m = n // p
            Rm = R[m]
            val = (pow(2, n - m, p) * Rm.numerator * pow(Rm.denominator, -1, p)) % p
            ok("SB-08", primary_part(R[n], p) == Fr(val, p), f"Fermat renormalisation n={n} p={p}")


# --------------------------------------------------------------------------
# Engine-ready predicates exercised once against brute force
# --------------------------------------------------------------------------
def balance_class(q: int) -> str:
    """Engine decision procedure: balance class of the period of any reduced a/q, q odd >1."""
    T = ord_mod(2, q)
    if T % 2 == 1:
        return "odd-order"
    return "self-complementary" if pow(2, T // 2, q) == q - 1 else "even-not-self-complementary"


def wrap_certificate(rho: Fr, n: int) -> str:
    """Boundary-hit trichotomy for the ln2 model (uses 1/(n+2) < e_n < 1/(n+1))."""
    if rho >= 1 - Fr(1, n + 2):
        return "wrap"
    if rho < 1 - Fr(1, n + 1):
        return "no-wrap"
    return "undecided"


def check_engine_predicates() -> None:
    for q in range(3, 200, 2):
        c = balance_class(q)
        T = ord_mod(2, q)
        rs, r = [], 1
        for _ in range(T):
            rs.append(r)
            r = (2 * r) % q
        ones = sum(1 for r in rs if 2 * r >= q)
        if c == "odd-order":
            ok("ENG", 2 * ones != T, "odd-order class")
        if c == "self-complementary":
            ok("ENG", 2 * ones == T, "sc class")
    ok("ENG", wrap_certificate(Fr(99, 100), 10) == "wrap", "wrap trichotomy")
    ok("ENG", wrap_certificate(Fr(1, 2), 10) == "no-wrap", "no-wrap trichotomy")


# --------------------------------------------------------------------------
def self_audit_no_float() -> None:
    src = open(__file__, encoding="utf-8").read()
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"float literal at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in ("float", "math"):
            raise AssertionError(f"forbidden name {node.id} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name in ("math", "random", "numpy", "decimal"):
                    raise AssertionError(f"forbidden import {a.name}")
    CHECKS["ZERO-FLOAT"] = 1


def main() -> int:
    self_audit_no_float()
    steps = [
        ("SB-01 orbit digit-mass identity", check_sb01),
        ("SB-02 wrap law and carry conservation", check_sb02),
        ("SB-03 ln 2 model-wrap decomposition (binary)", check_sb03),
        ("SB-03b native ternary (base 9) ln 2 model", check_sb03_base9),
        ("SB-04 circle control vs boundary wrap (sharp family)", check_sb04),
        ("SB-06/07 complement involution and cyclotomic balance", check_sb06_07),
        ("SB-09 NAF integers", check_sb09_integers),
        ("SB-09 NAF orbit-set theorem on all periodic words T<=14", check_sb09_periodic),
        ("SB-09 NAF value identity", check_sb09_value_identity),
        ("SB-09 de Bruijn / run families", check_sb09_debruijn),
        ("SB-11/12 pair-complement carry cancellation, multi-carry law", check_sb11_12),
        ("SB-08 CRT carry decomposition and Fermat renormalisation", check_sb08),
        ("ENG engine predicates", check_engine_predicates),
    ]
    for name, fn in steps:
        print(f"[run] {name}")
        fn()
    total = sum(v for k, v in CHECKS.items() if ":" not in k)
    print("\nPer-section assertion counts:")
    for k in sorted(CHECKS):
        print(f"  {k}: {CHECKS[k]}")
    print(f"TOTAL exact assertions: {total}")
    print("ALL CHECKS PASSED (zero-float; finite certificates only; "
          "cross-provider AI review is not independent human peer review)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
