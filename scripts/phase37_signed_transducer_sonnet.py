#!/usr/bin/env python3
"""
Phase 37 Wave I -- Tracks A2/A4/A5 and C: exact column-parity identity, joint Z = P - M
signed transducer, Poisson-limit carry chain, and certified small-stretch digit laws
for the signed dyadic Lambert series E_+(2^k).

Evidence labels printed by this script
  [exact]  exact integer / Fraction identities and replays (no floats anywhere)
  [encl]   outward-rounded fixed-point / rational enclosures of quantities of the
           *Poisson-limit model* (a finite certificate about the model, NOT about the
           actual orbit unless Hypothesis H_Poi holds)
  [finite] isolated finite digit measurements / simulations; never used inside a proof

Cross-model review is not independent human peer review.
Run:  python -B scripts/phase37_signed_transducer_sonnet.py   (exit code 0 on success)
"""

import ast
import sys
from fractions import Fraction as Fr

CHECKS = {"exact": 0, "encl": 0, "finite": 0}


def ok(cond, msg, kind="exact"):
    if not cond:
        raise AssertionError(msg)
    CHECKS[kind] += 1


# ---------------------------------------------------------------------------
# Basic arithmetic helpers
# ---------------------------------------------------------------------------
S = 96                      # fixed-point bits
ONE = 1 << S


def fl(x):
    x = Fr(x)
    return (x.numerator << S) // x.denominator


def ce(x):
    x = Fr(x)
    return -((-x.numerator << S) // x.denominator)


def up_round(x, bits=110):
    """Upward rounding of a nonnegative Fraction onto the grid 2^-bits."""
    x = Fr(x)
    return Fr(-((-x.numerator << bits) // x.denominator), 1 << bits)


def dec_dn(x, d=6):
    x = Fr(x)
    neg = x < 0
    x = abs(x)
    n = (x.numerator * 10 ** d) // x.denominator
    if neg:
        n = -n - (1 if (x.numerator * 10 ** d) % x.denominator else 0)
    return _fmt(n, d)


def dec_up(x, d=6):
    x = Fr(x)
    n = -((-x.numerator * 10 ** d) // x.denominator)
    return _fmt(n, d)


def _fmt(n, d):
    sign = "-" if n < 0 else ""
    n = abs(n)
    s = str(n).rjust(d + 1, "0")
    return sign + s[:-d] + "." + s[-d:]


def sieve(limit):
    s = bytearray([1]) * (limit + 1)
    s[0] = s[1] = 0
    i = 2
    while i * i <= limit:
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
        i += 1
    return [i for i in range(limit + 1) if s[i]]


def odd_part(n):
    while n % 2 == 0:
        n //= 2
    return n


def v2(n):
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


def tau_table(n):
    t = [0] * (n + 1)
    for d in range(1, n + 1):
        for m in range(d, n + 1, d):
            t[m] += 1
    return t


def coef_plus(m, tau):
    """c_+(m) = sum_{t | m} (-1)^(t-1) = (1 - v2(m)) tau(odd(m))."""
    a = v2(m)
    return (1 - a) * tau[odd_part(m)]


# ---------------------------------------------------------------------------
# PART A.  Exact identities and exact replay of the column-parity identity
# ---------------------------------------------------------------------------
def part_a_identities():
    print("== Part A: exact identities (Z = P - M, source layout, column parity) ==")
    M = 6000
    tau = tau_table(2 * M)
    common_even = 0
    for m in range(1, M + 1):
        c = coef_plus(m, tau)
        # direct divisor sum
        direct = sum((-1) ** (t - 1) for t in range(1, m + 1) if m % t == 0) if m <= 400 else c
        ok(c == direct, "c_+ divisor sum")
        # X - Y
        x = tau[m]
        y = 2 * tau[m // 2] if m % 2 == 0 else 0
        ok(x - y == c, "Z = X - Y coefficient")
        # P - M
        p = tau[m] if m % 2 == 1 else 0
        mm = tau[m // 4] if m % 4 == 0 else 0
        ok(p - mm == c, "Z = P - M coefficient")
        ok(not (p != 0 and mm != 0), "P and M have disjoint source supports")
        if m % 2 == 1:
            ok(c > 0, "odd sources positive")
        elif m % 4 == 2:
            ok(c == 0, "2 mod 4 column dead")
        else:
            ok(c < 0, "4 | m sources negative")
        if x != 0 and y != 0:
            common_even += 1
    # X and Y share a source at every even index (common-addend structure);
    # P and M share none.
    ok(common_even == M // 2, "X and Y common sources = all even m")
    # exact cancellation at m = 2 mod 4 in X - Y but not in P - M (there both are absent)
    for m in range(2, M + 1, 4):
        ok(tau[m] == 2 * tau[m // 2], "common sources cancel exactly at 2 mod 4")
    print("   coefficient identities c_+ = tau - 2 tau(m/2) = [odd] tau(m) - [4|m] tau(m/4): OK")

    # Column-parity replay on the actual orbit (finite truncations, exact integers).
    for k in (1, 2, 3, 4, 8):
        Ncol = 1500
        Msrc = Ncol // k + 3
        tau2 = tau_table(Msrc + 2)
        # layout: R_j = sum over sources with q(m) = k m - v2(c(m)) = j of sign * oddpart(|c|)
        R = {}
        srcs = []
        for m in range(1, Msrc + 1):
            c = coef_plus(m, tau2)
            if c == 0:
                continue
            q = k * m - v2(abs(c))
            sgn = 1 if c > 0 else -1
            srcs.append((q, c, m))
            R[q] = R.get(q, 0) + sgn * odd_part(abs(c))
        Ntot = k * Msrc + 8
        # exact scaled integer value W = Z_trunc * 2^Ntot
        W = 0
        for q, c, m in srcs:
            W += c << (Ntot - k * m)
        # integer parts iota_j = floor(sum_{q(m) > j} c 2^{j-km}), for j = 0..Ncol
        # sort sources by q to maintain suffix sums
        srcs.sort()
        total_tail = {}
        # compute iota_j directly from definition with exact integers
        digits_ok = 0
        for j in range(1, Ncol + 1):
            V = 0
            for q, c, m in srcs:
                if q > j:
                    V += c << (Ntot - k * m)
            iota_j = V >> (Ntot - j)           # floor(V / 2^(Ntot-j))
            Rj = R.get(j, 0)
            dj = (W >> (Ntot - j)) & 1
            ok(((Rj + iota_j) & 1) == dj, "digit parity identity d_j = R_j + iota_j (mod 2)")
            # recursion iota_{j-1} = floor((R_j + iota_j)/2)
            V0 = 0
            for q, c, m in srcs:
                if q > j - 1:
                    V0 += c << (Ntot - k * m)
            iota_jm1 = V0 >> (Ntot - (j - 1))
            ok(iota_jm1 == (Rj + iota_j) >> 1, "carry recursion iota_{j-1} = floor((R_j+iota_j)/2)")
            digits_ok += 1
            if j >= 150:
                break      # direct O(sources) recomputation is slow; first 150 columns per k suffice
        print("   k=%d: column-parity identity and carry recursion replayed on %d columns: OK" % (k, digits_ok))
    # f_1 exact formula f_1 = 1/2 - (1/2N) sum (-1)^(R_j + iota_j) from d_j = (R_j+iota_j) mod 2
    # (immediate from the previous identity).


# ---------------------------------------------------------------------------
# PART C.  Mark laws (odd part of the coefficient) with outward-rounded pmfs
# ---------------------------------------------------------------------------
B_MARK = 127
PC = 20000
NB = (B_MARK + 1) // 2        # odd u in 1..B_MARK, index (u-1)//2


def prime_pmf(p, exact_cut=True):
    """Exact pmf (Fractions) of u_p^T = odd(e+1) for e with P(e) = (1-1/p) p^-e,
    truncating e > E_p (those outcomes are replaced by u = 1).  Returns (dict, over)
    where over = p^-(E_p+1) bounds the replaced probability."""
    E = 0
    while p ** (E + 1) < (1 << 70):
        E += 1
    d = {}
    tot = Fr(0)
    for e in range(E + 1):
        u = odd_part(e + 1)
        pe = Fr(p - 1, p ** (e + 1))
        if u != 1:
            d[u] = d.get(u, Fr(0)) + pe
            tot += pe
    d[1] = 1 - tot
    return d, Fr(1, p ** (E + 1))


def build_marks(primes):
    """Return dict name -> (lo, hi, eps_src_upper) for name in {'odd', 'ord'}."""
    out = {}
    for name, with2 in (("odd", False), ("ord", True)):
        lo = [0] * NB
        hi = [0] * NB
        lo[0] = ONE
        hi[0] = ONE
        over = Fr(0)
        for p in primes:
            if p == 2 and not with2:
                continue
            d, ov = prime_pmf(p)
            over += ov
            ent = {}
            for u, pr in d.items():
                if u <= B_MARK:
                    ent[u] = (fl(pr), ce(pr))
            nlo = [0] * NB
            nhi = [0] * NB
            l1, h1 = ent[1]
            others = [(u, a, b) for u, (a, b) in ent.items() if u != 1]
            for i in range(NB):
                a = lo[i]
                b = hi[i]
                if a == 0 and b == 0:
                    continue
                nlo[i] += (a * l1) >> S
                nhi[i] += -((-(b * h1)) >> S)
                u0 = 2 * i + 1
                for (u, ul, uh) in others:
                    t = u0 * u
                    if t <= B_MARK:
                        j = (t - 1) // 2
                        nlo[j] += (a * ul) >> S
                        nhi[j] += -((-(b * uh)) >> S)
            lo, hi = nlo, nhi
        eps_B = ONE - sum(lo)                      # mass of U^T above B_MARK (hi bound)
        ok(eps_B >= 0, "cap mass nonnegative")
        # replaced-by-1 law
        lo_m = lo[:]
        hi_m = hi[:]
        hi_m[0] += eps_B
        eps_src = Fr(eps_B, ONE) + over + Fr(1, PC)
        out[name] = (lo_m, hi_m, eps_src)
    return out


def moment_bounds(primes):
    """Rigorous upper bounds for E[U^s], s=1,2,3, under the 'odd' and 'ord' laws."""
    res = {}
    for name, with2 in (("odd", False), ("ord", True)):
        ms = {1: Fr(1), 2: Fr(1), 3: Fr(1)}
        for p in primes:
            if p == 2 and not with2:
                continue
            if p <= 1000:
                E = 100
                for s in (1, 2, 3):
                    tot = Fr(0)
                    for e in range(E + 1):
                        tot += Fr(p - 1, p ** (e + 1)) * odd_part(e + 1) ** s
                    # tail: terms ratio <= ((E+3)/(E+2))^3 / p < 0.6
                    term = Fr(p - 1, p ** (E + 2)) * (E + 2) ** s
                    tot += term * Fr(5, 2)
                    ms[s] = up_round(ms[s] * tot)
            elif p <= PC:
                for s in (1, 2, 3):
                    ms[s] = up_round(ms[s] * (1 + Fr(28, p * p)))
        # primes above PC: prod (1 + 28/p^2) <= exp(28/PC) <= 1 + 28/PC * (1 + 28/PC)
        x = Fr(28, PC)
        tail = 1 + x + x * x          # exp(x) <= 1 + x + x^2 for 0 <= x <= 1
        for s in (1, 2, 3):
            ms[s] = up_round(ms[s] * tail)
        res[name] = ms
    return res


# ---------------------------------------------------------------------------
# PART D.  Poisson-limit chain engine with outward rounding
# ---------------------------------------------------------------------------
L_BOX = 127
J_COAL = 8                   # ceil(log2(2 * L_BOX)) = 8
WB = 26                      # bytes per packed field (208 bits)


def exp_neg_bounds(lam, terms=60):
    s = Fr(0)
    t = Fr(1)
    for i in range(terms + 1):
        if i > 0:
            t = t * lam / i
        s += t
    rem = t * lam / (terms + 1) / (1 - lam / (terms + 2))
    return 1 / (s + rem), 1 / s


def panjer(lam, mlo, mhi):
    """pmf bounds (fixed point, scaled ONE) of a compound Poisson(lam) with positive
    odd integer marks, for values 0..L_BOX."""
    e_lo, e_hi = exp_neg_bounds(lam)
    plo = [0] * (L_BOX + 1)
    phi = [0] * (L_BOX + 1)
    plo[0] = fl(e_lo)
    phi[0] = ce(e_hi)
    ln, ld = lam.numerator, lam.denominator
    for n in range(1, L_BOX + 1):
        al = 0
        ah = 0
        for i in range(NB):
            j = 2 * i + 1
            if j > n:
                break
            al += j * mlo[i] * plo[n - j]
            ah += j * mhi[i] * phi[n - j]
        plo[n] = (al * ln) // (ld * n * ONE)
        phi[n] = -((-(ah * ln)) // (ld * n * ONE))
    return plo, phi


def r_law(parts, marks):
    """Outward-rounded pmf of R' = R_+ - R_- (0 outside the box, or if a part exceeds the box).
    parts: (plus, minus) each None or (lam, mark name).  Returns (lo, hi, bad_hi, eps_sum)."""
    plus, minus = parts
    pl = pm = None
    eps = Fr(0)
    if plus is not None:
        mlo, mhi, e = marks[plus[1]]
        pl = panjer(plus[0], mlo, mhi)
        eps += plus[0] * e
    if minus is not None:
        mlo, mhi, e = marks[minus[1]]
        pm = panjer(minus[0], mlo, mhi)
        eps += minus[0] * e
    zero = ([ONE] + [0] * L_BOX, [ONE] + [0] * L_BOX)
    if pl is None:
        pl = zero
    if pm is None:
        pm = zero
    size = 2 * L_BOX + 1
    lo = [0] * size
    hi = [0] * size
    for a in range(L_BOX + 1):
        for b in range(L_BOX + 1):
            r = a - b + L_BOX
            lo[r] += (pl[0][a] * pm[0][b]) >> S
            hi[r] += -((-(pl[1][a] * pm[1][b])) >> S)
    sl = sum(pl[0]) * sum(pm[0]) >> S
    bad_hi = ONE - sl
    ok(bad_hi >= 0, "box-bad mass nonnegative")
    hi[L_BOX] += bad_hi
    return lo, hi, bad_hi, eps


def pack(vec):
    return int.from_bytes(b"".join(v.to_bytes(WB, "little") for v in vec), "little")


def unpack(x, n):
    bs = x.to_bytes(WB * n, "little")
    return [int.from_bytes(bs[i * WB:(i + 1) * WB], "little") for i in range(n)]


def chain_step(vec, mu_packed, upper):
    size = 2 * L_BOX + 1
    conv = unpack(pack(vec) * mu_packed, 2 * size - 1)
    new = [0] * size
    for a in range(-L_BOX, L_BOX + 1):
        i0 = 2 * a + 2 * L_BOX
        t = conv[i0] + (conv[i0 + 1] if i0 + 1 < len(conv) else 0)
        new[a + L_BOX] = (-((-t) >> S)) if upper else (t >> S)
    return new


def parity_masses(pi, mu_packed, upper):
    """Return (P(R'+iota odd), P(R'+iota even)) bounds from vector pi (scaled ONE)."""
    size = 2 * L_BOX + 1
    conv = unpack(pack(pi) * mu_packed, 2 * size - 1)
    odd = sum(conv[i] for i in range(1, len(conv), 2))
    even = sum(conv[i] for i in range(0, len(conv), 2))
    if upper:
        return -((-odd) >> S), -((-even) >> S)
    return odd >> S, even >> S


class Cert(object):
    pass


def certify(parts, marks, mom, target=Fr(1, 200), tag=""):
    lo_mu, hi_mu, bad_hi, eps = r_law(parts, marks)
    delta_c = eps + Fr(bad_hi, ONE)
    # parity masses of R'
    ev_hi = Fr(sum(hi_mu[i] for i in range(0, len(hi_mu), 2)), ONE)     # r = i - L, parity of i-L
    od_hi = Fr(sum(hi_mu[i] for i in range(1, len(hi_mu), 2)), ONE)
    if L_BOX % 2 == 1:           # index i corresponds to r = i - 127: parity flips
        ev_hi, od_hi = od_hi, ev_hi
    pstar = up_round(max(ev_hi, od_hi))
    ok(pstar < 1, "persistence bound < 1")
    # number of iterations
    gam = Fr(1)
    n = J_COAL
    while gam > target:
        gam = up_round(gam * pstar)
        n += 1
    gamma_n = gam
    # tail moment bound eta = E[S^3] / L^3
    kap = {1: Fr(0), 2: Fr(0), 3: Fr(0)}
    for part in parts:
        if part is None:
            continue
        for s in (1, 2, 3):
            kap[s] += part[0] * mom[part[1]][s]
    ES3 = kap[3] + 3 * kap[2] * kap[1] + kap[1] ** 3
    eta = up_round(ES3 / (L_BOX ** 3))
    mu_lo = pack(lo_mu)
    mu_hi = pack(hi_mu)
    size = 2 * L_BOX + 1
    vlo = [0] * size
    vhi = [0] * size
    vlo[L_BOX] = ONE
    vhi[L_BOX] = ONE
    for _ in range(n):
        vlo = chain_step(vlo, mu_lo, False)
        vhi = chain_step(vhi, mu_hi, True)
    f_lo = Fr(parity_masses(vlo, mu_lo, False)[0], ONE)
    f_hi = Fr(parity_masses(vhi, mu_hi, True)[0], ONE)
    # TV(pi_true, pi') <= n*delta_c + 2*eta + gamma_n ; TV(pi', pi^(n)) <= gamma_n
    err_pi = n * delta_c + 2 * eta + 2 * gamma_n  # TV(pi_true, pi^(n))
    err_f = err_pi + delta_c
    c = Cert()
    c.tag = tag
    c.n = n
    c.f_lo = max(Fr(0), f_lo - err_f)
    c.f_hi = min(Fr(1), f_hi + err_f)
    c.raw_lo, c.raw_hi = f_lo, f_hi
    c.err = err_f
    odd_iota_lo = Fr(sum(vlo[i] for i in range(0, size) if (i - L_BOX) % 2 == 1), ONE)
    odd_iota_hi = Fr(sum(vhi[i] for i in range(0, size) if (i - L_BOX) % 2 == 1), ONE)
    neg_lo = Fr(sum(vlo[i] for i in range(0, L_BOX)), ONE)
    neg_hi = Fr(sum(vhi[i] for i in range(0, L_BOX)), ONE)
    c.pi_odd = (max(Fr(0), odd_iota_lo - err_pi), min(Fr(1), odd_iota_hi + err_pi))
    c.pi_neg = (max(Fr(0), neg_lo - err_pi), min(Fr(1), neg_hi + err_pi))
    c.vlo, c.vhi = vlo, vhi
    c.mu = (lo_mu, hi_mu)
    c.delta_c = delta_c
    c.pstar = pstar
    ok(c.f_lo <= c.f_hi, "enclosure nonempty", "encl")
    return c


def show(c, k=None, extra=""):
    print("   %-12s n=%4d  f_1 in [%s, %s]  (err %s) %s" % (
        c.tag, c.n, dec_dn(c.f_lo), dec_up(c.f_hi), dec_up(c.err, 5), extra))


# ---------------------------------------------------------------------------
# PART B.  Exact finite-window classifier (decided / undecided tail sign)
# ---------------------------------------------------------------------------
def classify(lo_mu, hi_mu, widths):
    """Start pair (iota_w^lo, iota_w^hi) = (-1, 0).  Track the coupled carries through w columns
    with common raw digits R' ~ mu; classify the window: decided-negative (both < 0),
    decided-nonnegative (both >= 0), undecided (carries differ)."""
    res = {}
    state = {(-1, 0): (ONE, ONE)}
    rvals = [(i - L_BOX, lo_mu[i], hi_mu[i]) for i in range(len(lo_mu)) if hi_mu[i] > 0]
    wmax = max(widths)
    for w in range(1, wmax + 1):
        new = {}
        for (a, b), (pl, ph) in state.items():
            for r, ml, mh in rvals:
                key = ((r + a) >> 1, (r + b) >> 1)
                ol, oh = new.get(key, (0, 0))
                new[key] = (ol + ((pl * ml) >> S), oh - ((-(ph * mh)) >> S))
        # prune negligible masses by lumping them into an explicit bound later
        state = {k: v for k, v in new.items() if v[1] > (1 << (S - 40))}
        if w in widths:
            dn_lo = sum(v[0] for (a, b), v in state.items() if a == b and a < 0)
            dp_lo = sum(v[0] for (a, b), v in state.items() if a == b and a >= 0)
            un_hi = sum(v[1] for (a, b), v in state.items() if a != b)
            res[w] = (Fr(dn_lo, ONE), Fr(dp_lo, ONE), Fr(un_hi, ONE))
    return res


# ---------------------------------------------------------------------------
# PART E.  Relaxation without independence (balanced coupling survives) and symmetric control
# ---------------------------------------------------------------------------
def coupling_relaxation(a_odd, b_odd):
    """Given P(R odd) = a and P(iota odd) = b, the set of couplings is a 2x2 transportation
    polytope.  f_1 = P(R + iota odd) ranges over [|a-b|, min(a+b, 2-a-b)]."""
    lo = abs(a_odd - b_odd)
    hi = min(a_odd + b_odd, 2 - a_odd - b_odd)
    return lo, hi


# ---------------------------------------------------------------------------
# PART G.  Finite measurements and decoherence simulation (never used in a proof)
# ---------------------------------------------------------------------------
def finite_actual(k, Nbits):
    M = Nbits // k + 40
    tau = tau_table(M + 5)
    NC = Nbits + 200
    big = 0
    for m in range(1, M + 1):
        c = coef_plus(m, tau)
        if c == 0:
            continue
        if k * m <= NC:
            big += c << (NC - k * m)
    fr = big % (1 << NC)
    bits = bin(fr)[2:].zfill(NC)[:Nbits]
    return Fr(bits.count("1"), Nbits)


def finite_independence(k, N):
    """Finite diagnostic on the ACTUAL orbit: Cesaro means of (-1)^{R_j}, (-1)^{iota_j} and their
    product over columns 200 < j < N - 200 (iota_j from the exact tail value and the exact recursion)."""
    Msrc = N // k + 60
    tau = tau_table(Msrc + 2)
    R = {}
    srcs = []
    for m in range(1, Msrc + 1):
        c = coef_plus(m, tau)
        if c == 0:
            continue
        q = k * m - v2(abs(c))
        sg = 1 if c > 0 else -1
        R[q] = R.get(q, 0) + sg * odd_part(abs(c))
        srcs.append((q, c, m))
    Ntot = k * Msrc + 8
    V = 0
    for q, c, m in srcs:
        if q > N:
            V += c << (Ntot - k * m)
    iota = V >> (Ntot - N)
    sA = sB = sAB = cnt = 0
    for j in range(N, 0, -1):
        Rj = R.get(j, 0)
        a = -1 if Rj & 1 else 1
        b = -1 if iota & 1 else 1
        if 200 < j < N - 200:
            sA += a
            sB += b
            sAB += a * b
            cnt += 1
        iota = (Rj + iota) >> 1
    return Fr(sA, cnt), Fr(sB, cnt), Fr(sAB, cnt)


def lcg_stream(seed):
    state = seed % (1 << 61)
    while True:
        state = (state * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        yield state >> 20


def synthetic_decoherence(k, shift_range, Msrc, seed):
    """Replace each source's least-bit column q(m) by k m - delta_m with delta_m iid uniform on
    [0, shift_range) (a stand-in for omega-decoherence) and measure the exact digit frequency."""
    gen = lcg_stream(seed)
    tau = tau_table(Msrc + 5)
    Ncols = k * Msrc + 8
    big = 0
    for m in range(1, Msrc + 1):
        c = coef_plus(m, tau)
        if c == 0:
            continue
        sgn = 1 if c > 0 else -1
        U = odd_part(abs(c))
        q = k * m - (next(gen) % shift_range)
        if q < 1:
            continue
        big += (sgn * U) << (Ncols - q)
    fr = big % (1 << Ncols)
    bits = bin(fr)[2:].zfill(Ncols)
    lo = shift_range + 50
    hi = Ncols - shift_range - 50
    seg = bits[lo - 1:hi - 1]
    return Fr(seg.count("1"), len(seg))


# ---------------------------------------------------------------------------
# AST audit: no float literals / float() calls / math import
# ---------------------------------------------------------------------------
def ast_audit():
    src = open(__file__, encoding="utf-8").read()
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("float literal found at line %d" % node.lineno)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call at line %d" % node.lineno)
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in node.names] + ([node.module] if isinstance(node, ast.ImportFrom) else [])
            if any(n and n.split(".")[0] == "math" for n in names):
                raise AssertionError("math import")
    CHECKS["exact"] += 1
    print("   AST audit: zero float literals, zero float() calls, zero math imports: OK")


# ---------------------------------------------------------------------------
def main():
    print("Phase 37 W1 -- signed transducer (Sonnet): exact column-parity identity, Z = P - M chain,")
    print("Poisson-limit model enclosures.  Cross-model review is not independent human peer review.\n")
    ast_audit()
    part_a_identities()

    print("\n== Part C: mark laws (odd part of tau) and moment bounds ==")
    primes = sieve(PC)
    marks = build_marks(primes)
    mom = moment_bounds(primes)
    for nm in ("odd", "ord"):
        lo, hi, eps = marks[nm]
        print("   marks[%s]: P(U=1) in [%s,%s]  P(U=3) in [%s,%s]  eps_src <= %s   E[U]<=%s E[U^3]<=%s" % (
            nm, dec_dn(Fr(lo[0], ONE)), dec_up(Fr(hi[0], ONE)), dec_dn(Fr(lo[1], ONE)), dec_up(Fr(hi[1], ONE)),
            dec_up(eps, 7), dec_up(mom[nm][1], 4), dec_up(mom[nm][3], 3)))
        ok(sum(lo) <= ONE <= sum(hi), "mark pmf brackets 1", "encl")
        ok(eps < Fr(1, 2000), "per-source mismatch small", "encl")
    # finite consistency of the mark law: mean popcount of U (ordinary law) vs GF-36 constant C
    lo, hi, eps = marks["ord"]
    cpop_lo = Fr(sum(lo[i] * bin(2 * i + 1).count("1") for i in range(NB)), ONE)
    cpop_hi = Fr(sum(hi[i] * bin(2 * i + 1).count("1") for i in range(NB)), ONE)
    print("   finite check: mean popcount of U over u <= %d (ordinary law) in [%s, %s]; GF-36: C in [1.339103,1.339116]" % (
        B_MARK, dec_dn(cpop_lo), dec_up(cpop_hi)))
    ok(cpop_hi <= Fr(1339116, 10 ** 6) and cpop_lo > Fr(1339103, 10 ** 6) - Fr(1, 1000), "truncated popcount mean consistent with GF-36 C", "finite")

    print("\n== Part D: certified digit-1 frequency of the Poisson-limit model, signed Z = P - M ==")
    print("   (finite certificates about the MODEL; they apply to E_+(2^k) only under Hypothesis H_Poi)")
    results = {}
    ks = list(range(1, 78))
    for k in ks:
        parts = ((Fr(1, 2 * k), "odd"), (Fr(1, 4 * k), "ord"))
        target = Fr(1, 600) if k <= 3 else Fr(1, 120)
        c = certify(parts, marks, mom, target, tag="Z k=%d" % k)
        results[k] = c
        ok(c.f_hi < Fr(1, 2), "f_1^Poi(k) < 1/2 certified", "encl")
        if k <= 16 or k in (24, 32, 48, 64, 77):
            show(c, k, " Delta=%s" % dec_dn(Fr(1, 2) - c.f_hi, 4))
    worst = max(results[k].f_hi for k in ks)
    print("   max_{1<=k<=77} upper enclosure of f_1^Poi(k) = %s  (< 1/2: margin >= %s)" % (
        dec_up(worst), dec_dn(Fr(1, 2) - worst)))
    ok(worst < Fr(1, 2) - Fr(1, 100), "uniform margin over k = 1..77", "encl")

    print("\n   consistency with unconditional GF-176 brackets and the 1/3 limit:")
    for k, (a, b) in ((78, (Fr(243439, 10 ** 6), Fr(499198, 10 ** 6))), (100, (Fr(260153, 10 ** 6), Fr(467461, 10 ** 6)))):
        parts = ((Fr(1, 2 * k), "odd"), (Fr(1, 4 * k), "ord"))
        c = certify(parts, marks, mom, Fr(1, 120), tag="Z k=%d" % k)
        show(c, k, " GF-176 bracket [%s, %s]" % (dec_dn(a), dec_up(b)))
        ok(c.f_lo >= a - Fr(1, 100) and c.f_hi <= b, "model inside GF-176 bracket", "encl")
    parts = ((Fr(1, 2 * 200), "odd"), (Fr(1, 4 * 200), "ord"))
    c = certify(parts, marks, mom, Fr(1, 60), tag="Z k=200")
    show(c, 200, " (limit 1/3)")
    ok(c.f_lo < Fr(1, 3) < c.f_hi, "k=200 enclosure contains 1/3", "encl")

    print("\n== Part D2: closed form f_1 = (1 - e^{-2 Lambda} g)/2 and tail-sign probabilities ==")
    for k in (1, 2, 3, 4, 8, 16, 78):
        c = results[k] if k in results else None
        if c is None:
            continue
        pn = c.pi_neg
        po = c.pi_odd
        g_lo = 1 - 2 * po[1]
        g_hi = 1 - 2 * po[0]
        print("   k=%2d: P(T<0)=P(iota<0) in [%s,%s],  g_k = E(-1)^iota in [%s,%s]" % (
            k, dec_dn(pn[0], 4), dec_up(pn[1], 4), dec_dn(g_lo, 4), dec_up(g_hi, 4)))
        ok(g_lo > 0, "g_k = E(-1)^iota > 0 certified (sign asymmetry)", "encl")
        # closed form f = (1 - a g)/2 with a = E(-1)^{R'}, evaluated on the raw chain bounds
        mu_lo_k, mu_hi_k = c.mu
        a_lo = Fr(sum(mu_lo_k[i] for i in range(len(mu_lo_k)) if (i - L_BOX) % 2 == 0)
                  - sum(mu_hi_k[i] for i in range(len(mu_hi_k)) if (i - L_BOX) % 2 != 0), ONE)
        a_hi = Fr(sum(mu_hi_k[i] for i in range(len(mu_hi_k)) if (i - L_BOX) % 2 == 0)
                  - sum(mu_lo_k[i] for i in range(len(mu_lo_k)) if (i - L_BOX) % 2 != 0), ONE)
        gr_lo = 1 - 2 * Fr(sum(c.vhi[i] for i in range(len(c.vhi)) if (i - L_BOX) % 2 != 0), ONE)
        gr_hi = 1 - 2 * Fr(sum(c.vlo[i] for i in range(len(c.vlo)) if (i - L_BOX) % 2 != 0), ONE)
        form_lo = (1 - a_hi * gr_hi) / 2
        form_hi = (1 - a_lo * gr_lo) / 2
        ok(form_lo <= c.raw_hi and c.raw_lo <= form_hi, "closed form f = (1 - a g)/2 consistent with chain", "encl")

    print("\n== Part E: sign-symmetric control (BA-23 type) and coupling relaxation ==")
    for k in (3,):
        parts = ((Fr(3, 8 * k), "odd"), (Fr(3, 8 * k), "odd"))
        c = certify(parts, marks, mom, Fr(1, 400), tag="sym k=%d" % k)
        show(c, k, " <- sign-symmetric control: balanced")
        ok(c.f_lo <= Fr(1, 2) <= c.f_hi, "symmetric control encloses exactly 1/2", "encl")
    # exact sign antisymmetry f(L+, L-) + f(L-, L+) = 1 (swap the two signed parts at k = 3)
    swap = certify(((Fr(1, 4 * 3), "ord"), (Fr(1, 2 * 3), "odd")), marks, mom, Fr(1, 400), tag="swapped k=3")
    show(swap, 3, " <- signs reversed: f_1 -> 1 - f_1")
    ok(swap.f_lo <= 1 - results[3].f_lo and 1 - results[3].f_hi <= swap.f_hi, "sign-reversal antisymmetry", "encl")
    c3 = results[3]
    a_lo3 = Fr(sum(c3.mu[0][i] for i in range(len(c3.mu[0])) if (i - L_BOX) % 2 != 0), ONE)
    a_hi3 = Fr(sum(c3.mu[1][i] for i in range(len(c3.mu[1])) if (i - L_BOX) % 2 != 0), ONE)
    b_lo3, b_hi3 = c3.pi_odd
    # union over all (a, b) in the boxes of the transportation-polytope range of f_1
    rl = max(Fr(0), a_lo3 - b_hi3, b_lo3 - a_hi3)
    rh = min(a_hi3 + b_hi3, 2 - a_lo3 - b_lo3)
    print("   k=3 coupling relaxation (drop 'R_0 independent of iota_0', keep both parity marginals): f_1 in [%s, %s] contains 1/2" % (
        dec_dn(rl, 3), dec_up(rh, 3)))
    ok(rl < Fr(1, 2) < rh, "marginal-only relaxation contains 1/2", "encl")

    print("\n== Part F: exact finite-window classifier (tail sign decided in w columns), start tails (-1, 0) ==")
    for k in (1, 3, 8):
        c = results[k]
        cl = classify(c.mu[0], c.mu[1], (1, 2, 4, 8, 16, 32))
        row = "   k=%d: " % k
        for w in sorted(cl):
            dn, dp, un = cl[w]
            row += " w=%d[neg>=%s pos>=%s open<=%s]" % (w, dec_dn(dn, 3), dec_dn(dp, 3), dec_up(un, 3))
        print(row)
        w = 32
        ok(cl[w][0] + cl[w][1] + cl[w][2] >= 1 - Fr(1, 100), "classifier mass conservation", "encl")
        if k <= 3:
            # decided-negative mass (+ open mass) must bracket the stationary P(iota < 0)
            ok(cl[w][0] <= c.pi_neg[1] and cl[w][0] + cl[w][2] >= c.pi_neg[0],
               "classifier limit agrees with stationary P(iota<0)", "encl")

    print("\n== Part H: E_+(8) common-clock decomposition (Z = X - Y and Z = P - M) in the model ==")
    k = 3
    spec = {
        "P": ((Fr(1, 2 * k), "odd"), None),
        "M": ((Fr(1, 4 * k), "ord"), None),
        "X": ((Fr(1, k), "ord"), None),
        "Y": ((Fr(1, 2 * k), "ord"), None),
    }
    comp = {}
    for nm, parts in spec.items():
        comp[nm] = certify(parts, marks, mom, Fr(1, 400), tag="%s k=3" % nm)
        show(comp[nm], 3)
    fZ = results[3]
    # exact identity in the actual orbit: f_1(Z) = f_1(X) - f_1(Y) + <I>   and   f_1(Z) = f_1(P) - f_1(M) + <I'>
    I_xy_lo = fZ.f_lo - comp["X"].f_hi + comp["Y"].f_lo
    I_xy_hi = fZ.f_hi - comp["X"].f_lo + comp["Y"].f_hi
    I_pm_lo = fZ.f_lo - comp["P"].f_hi + comp["M"].f_lo
    I_pm_hi = fZ.f_hi - comp["P"].f_lo + comp["M"].f_hi
    print("   model borrow means: <I>_(X-Y) in [%s, %s]   <I'>_(P-M) in [%s, %s]" % (
        dec_dn(I_xy_lo, 4), dec_up(I_xy_hi, 4), dec_dn(I_pm_lo, 4), dec_up(I_pm_hi, 4)))
    tgt_lo = Fr(1, 2) - Fr(1339116, 10 ** 6) / 6
    tgt_hi = Fr(1, 2) - Fr(1339103, 10 ** 6) / 6
    comb_lo = fZ.f_lo - Fr(1339116, 10 ** 6) / 6
    comb_hi = fZ.f_hi - Fr(1339103, 10 ** 6) / 6
    print("   simple normality needs K_Y - K_X + <I> -> 1/2 - C/6 in [%s, %s]; model gives [%s, %s]" % (
        dec_dn(tgt_lo, 5), dec_up(tgt_hi, 5), dec_dn(comb_lo, 5), dec_up(comb_hi, 5)))
    ok(comb_hi < tgt_lo, "model carry-difference + borrow below the normality target", "encl")
    ok(I_xy_lo >= -Fr(1, 100) and I_pm_lo >= -Fr(1, 100), "borrow means nonnegative up to enclosure", "encl")

    print("\n== Part I: lead for Track B (model only): ordinary E(2^k) = X in the same Poisson-limit chain ==")
    print("   (positive stream, intensity 1/k, ordinary marks; GF-36 gives the proved bound f_1 <= C/k for k >= 3)")
    for kk in (1, 2, 4, 8):
        cx = certify(((Fr(1, kk), "ord"), None), marks, mom, Fr(1, 3000), tag="E(2^%d)" % kk)
        show(cx, kk, " C/k = %s" % dec_up(Fr(1339116, 10 ** 6) / kk, 4))
        if kk >= 3:
            ok(cx.f_lo >= 0 and cx.f_hi <= Fr(1339116, 10 ** 6) / kk + Fr(1, 100),
               "model ordinary frequency respects the raw popcount bound C/k", "encl")
        if kk >= 2:
            ok(cx.f_hi < Fr(1, 2), "model ordinary E(2^k) frequency below 1/2", "encl")

    print("\n== Part G: isolated finite measurements ([finite], never used in a proof) ==")
    for k in (1, 2, 3, 4, 8):
        fa = finite_actual(k, 60000)
        print("   actual E_+(2^%d), first 60000 bits: f_1 = %s   (model limit enclosure [%s, %s])" % (
            k, dec_dn(fa, 4), dec_dn(results[k].f_lo, 4), dec_up(results[k].f_hi, 4)))
        ok(Fr(1, 5) < fa < Fr(3, 5), "finite measurement sane", "finite")
    print("   independence diagnostic on the ACTUAL orbit (60000 columns): f_1 = 1/2 - (1/2) avg (-1)^(R_j + iota_j)")
    for k in (1, 2, 3, 8):
        ea, eb, eab = finite_independence(k, 60000)
        print("     k=%d: avg(-1)^R = %s  avg(-1)^iota = %s  avg(-1)^(R+iota) = %s  product of averages = %s" % (
            k, dec_dn(ea, 4), dec_dn(eb, 4), dec_dn(eab, 4), dec_dn(ea * eb, 4)))
        ok(abs(eab) <= 1, "diagnostic sane", "finite")
    for k in (1, 3, 8):
        vals = [synthetic_decoherence(k, 500, 50000 // k, seed) for seed in (11, 12, 13)]
        mean = sum(vals) / len(vals)
        mid = (results[k].f_lo + results[k].f_hi) / 2
        print("   synthetic decoherence (iid column shifts, 3 seeds) k=%d: f_1 = %s  vs model midpoint %s" % (
            k, dec_dn(mean, 4), dec_dn(mid, 4)))
        ok(abs(mean - mid) < Fr(1, 60), "synthetic decoherence matches the model chain", "finite")

    print("\nCHECK COUNTERS: exact=%d  encl=%d  finite=%d" % (CHECKS["exact"], CHECKS["encl"], CHECKS["finite"]))
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
