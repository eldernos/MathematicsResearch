#!/usr/bin/env python3
"""
Phase 38, Wave I, Track D (D1, D3-D7), W1-D-Sonnet: interval and shell regrouping,
signed versus positive partitions, selective prime retention, unfinished-group
trade-offs and recursive partition rules.

Companion note: notes/phase38/w1-shell-regrouping-sonnet.md

Evidence labels printed by this script
  [exact]   exact integer / Fraction identities, constructions and replays over a stated
            finite range (no floats anywhere; every proof-relevant quantity is a Fraction
            or int). Each is still a finite certificate; the note's paper proofs cover
            the all-N statements.
  [finite]  exhaustive or bounded finite searches, reported as finite certificates only
  [table]   finite measurements that are displayed but never used inside a proof

Cross-model review is not independent human peer review.

Run:  python -B scripts/phase38_shell_regrouping_sonnet.py     (exit code 0 on success)
Standard library only.
"""

import itertools
import sys
import time
from fractions import Fraction as Fr
from math import factorial, gcd, isqrt

CHECKS = {"exact": 0, "finite": 0}
T0 = time.perf_counter_ns()


CUR = ["exact"]


def setkind(k):
    CUR[0] = k


def ok(cond, msg, kind=None):
    if not cond:
        raise AssertionError(msg)
    CHECKS[kind or CUR[0]] += 1


def section(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


# ---------------------------------------------------------------------------
# Elementary exact helpers
# ---------------------------------------------------------------------------
def v2(n):
    return (n & -n).bit_length() - 1


def odd(n):
    return n >> v2(n)


def vp(n, p):
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def lcm(a, b):
    return a // gcd(a, b) * b


def is_dyadic(t):
    d = t.denominator
    return d & (d - 1) == 0


def ctr(x, d):
    """Centered residue of x modulo d, in (-d/2, d/2]."""
    if d == 1:
        return 0
    x %= d
    return x - d if 2 * x > d else x


def sieve(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i :: i] = bytearray(len(s[i * i :: i]))
    return [i for i in range(n + 1) if s[i]]


def dec(x, d=3):
    x = Fr(x)
    neg = x < 0
    x = abs(x)
    n = x.numerator * 10 ** d // x.denominator
    s = str(n).rjust(d + 1, "0")
    return ("-" if neg else "") + s[:-d] + "." + s[-d:]


def egcd(a, b):
    x0, y0, x1, y1 = 1, 0, 0, 1
    while b:
        q = a // b
        a, b = b, a - q * b
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    return x0, y0, a  # a = x0*a_orig + y0*b_orig


def cls_res(t, D):
    """Class of the rational t in Q/Z[1/2], as an integer residue mod D (odd D
    divisible by the odd part of den t)."""
    t = Fr(t)
    d = odd(t.denominator)
    if d == 1:
        return 0
    ok(D % d == 0, "modulus must be a multiple of the odd denominator")
    a = v2(t.denominator)
    w = pow(pow(2, a, d), -1, d)
    return (t.numerator * w % d) * (D // d) % D


def bezout_combo(D, gens):
    """G = gcd(D, gens) together with integer coefficients c_i, G = sum c_i g_i (mod D)."""
    G = D
    coeffs = []
    for g in gens:
        x, y, h = egcd(G, g)
        coeffs = [c * x for c in coeffs] + [y]
        G = h
    return G, coeffs


PR = sieve(3200)
PR_ODD = [p for p in PR if p > 2]


def a_term(m):
    return Fr(1, m << m)


# ---------------------------------------------------------------------------
# Part 0. Setup: shifted prefixes P_N = sum_{m<=N} 1/(m 2^m), classes r_N
# ---------------------------------------------------------------------------
NMAX = 1500
P = [Fr(0)]
for _m in range(1, NMAX + 1):
    P.append(P[-1] + a_term(_m))


def eexp(N):
    """e_p(N) = v_p(den_odd P_N) for odd primes p (dict, only e >= 1)."""
    d = odd(P[N].denominator)
    out = {}
    for p in PR_ODD:
        if p > N:
            break
        if d % p == 0:
            e = 0
            while d % p == 0:
                d //= p
                e += 1
            out[p] = e
    ok(d == 1, "odd denominator of P_N must be supported on primes <= N")
    return out


def w_formula(N, excluded=()):
    """Optimal class-level window start: min over unprotected p of the last multiple
    of p^{e_p(N)} that is <= N.  Returns N+1 for an empty window."""
    best = N + 1
    for p, e in eexp(N).items():
        if p in excluded:
            continue
        q = p ** e
        best = min(best, q * (N // q))
    return best


def odd_prime_powers_upto(N):
    cnt = 0
    for p in PR_ODD:
        if p > N:
            break
        q = p
        while q <= N:
            cnt += 1
            q *= p
    return cnt


def pi_odd(N):
    return sum(1 for p in PR_ODD if p <= N)


def window_bruteforce(blocks, lo, N, excluded=()):
    """Generic exact class-level window.  blocks: index -> list of Fractions.
    Returns the largest start index w such that the elements with index >= w
    generate the class r_N = sum_{lo<=i<=N} class(block_i) in the cyclic group of
    odd torsion of Q/Z[1/2] modulo excluded primes; N+1 if r_N = 0."""
    D = 1
    for i in range(lo, N + 1):
        for t in blocks[i]:
            D = lcm(D, odd(t.denominator))
    for p in excluded:
        while D % p == 0:
            D //= p
    res = {}
    for i in range(lo, N + 1):
        row = []
        for t in blocks[i]:
            t = Fr(t)
            d = odd(t.denominator)
            for p in excluded:
                while d % p == 0:
                    d //= p
            if d == 1:
                row.append(0)
                continue
            num, den = t.numerator, t.denominator
            # remove excluded-prime and radix parts from the denominator
            q = den
            ex = 1
            for p in excluded:
                while q % p == 0:
                    q //= p
                    ex *= p
            a = v2(q)
            w = pow(pow(2, a, d) * ex % d, -1, d)
            row.append((num * w % d) * (D // d) % D)
        res[i] = row
    r = sum(sum(row) for row in res.values()) % D
    if r == 0:
        return N + 1
    g = D
    for i in range(N, lo - 1, -1):
        for x in res[i]:
            g = gcd(g, x)
        if r % g == 0:
            return i
    ok(False, "class not generated by all terms")


# ---------------------------------------------------------------------------
# Part 0b. Reconstruction replays (SY-15, SY-10, OP-13, OP-19, OP-22 ingredients)
# ---------------------------------------------------------------------------
section("Part 0b. Reconstruction replays of SY-15 / SY-10 / OP-13 / OP-19 / OP-22 ingredients")
setkind("exact")

# SY-15 (ln 2 half): on the ray {3*2^j}, a_m = 1/(3 2^(j+m)) with m = 3*2^j, so a pair is dyadic
# exactly when the exponents e = j + m differ by an odd number (3 | 2^e1 + 2^e2).
for j1 in range(0, 7):
    for j2 in range(j1 + 1, 7):
        e1 = j1 + (3 << j1)
        e2 = j2 + (3 << j2)
        ok(is_dyadic(a_term(3 << j1) + a_term(3 << j2)) == ((e1 - e2) % 2 == 1), f"3-ray pair criterion ({j1},{j2})")
ok(a_term(3) + a_term(12) == Fr(683, 1 << 14), "M_glob(3) = 12 group value 683/2^14")
print("[exact] SY-15 (ln 2 half): a pair on the ray 3*2^j is dyadic exactly when the exponents j + 3*2^j differ by an odd number (e.g. {0,2}); {3,12} sums to 683/2^14 (the earliest group for p=3)")

# Phase 19 explicit group for p=7
G7 = [3, 6, 7, 15, 21, 35, 42]
ok(sum(a_term(m) for m in G7) == Fr(399245531709, 1 << 43), "p=7 group of Phase 19")
print("[exact] OP-19 replay: the positive group {3,6,7,15,21,35,42} sums to 399245531709/2^43")

# OP-13 residues r_{j+1} = 2^(d 2^j + 1) r_j + 1 (mod d), r_0 = 1 (non-centered)
def r_seq(d, J):
    r = [1 % d]
    for j in range(J):
        r.append((pow(2, d * (1 << j) + 1, d) * r[j] + 1) % d)
    return r


ok(r_seq(3, 30) == [1] + [2] * 30, "OP-13: d=3 residues 1,2,2,2,...")
r5 = r_seq(5, 40)
ok(r5[0] == 1 and r5[1] == 0 and r5[2] == 1 and all(r5[j] == 0 for j in range(1, 41, 4)) and all(r5[j] != 0 for j in range(41) if j % 4 != 1), "OP-13: d=5 zero residue recurs every fourth plateau")
print("[exact] OP-13 replay: r_{j+1} = 2^(d 2^j+1) r_j + 1 (mod d) gives 1,2,2,... for d=3 and 1,0,1,3,2,0,... (zero at j = 1 mod 4) for d=5; this is the state of the signed ray automaton below")

# OP-22 ingredient: telescoping product prod_{j<=J} (1+x^(2^j)) = (1-x^(2^(J+1)))/(1-x) at x=1/2
x_ = Fr(1, 2)
for J in range(0, 11):
    prod = Fr(1)
    for j in range(J + 1):
        prod *= 1 + x_ ** (1 << j)
    ok(prod == (1 - x_ ** (1 << (J + 1))) / (1 - x_), f"OP-22 telescoping product at J={J}")
print("[exact] OP-22 ingredient: prod_{j<=J}(1+2^-(2^j)) = (1-2^-(2^(J+1)))/(1-1/2) for J<=10")

# ---------------------------------------------------------------------------
# Part 1. Open-state calculus for ln 2 and the optimal signed window
# ---------------------------------------------------------------------------
section("Part 1. Open-state calculus: window formula, ray automaton, sparse open states")

# 1a. window formula versus brute-force class computation
blocks_ln2 = {m: [a_term(m)] for m in range(1, 241)}
NB = 200
for N in range(1, NB + 1):
    wf = w_formula(N)
    wb = window_bruteforce(blocks_ln2, 1, N)
    ok(wf == wb, f"window formula mismatch at N={N}: {wf} vs {wb}", "exact")
print(f"[exact] w(N) = min_p p^e * floor(N / p^e) matches the brute-force class window for 1 <= N <= {NB}")

# bounds floor(N/2)+1 <= w(N) <= least prime in (N/2, N]
for N in range(3, 1500):
    wf = w_formula(N)
    pmin = next(p for p in PR_ODD if p > N // 2 and 2 * p > N)
    ok(N // 2 + 1 <= wf <= pmin, f"window bounds fail at N={N}")
print("[exact] floor(N/2)+1 <= w(N) <= least prime above N/2 for 3 <= N < 1500")
rows = []
for N in (50, 100, 200, 400, 800, 1499):
    rows.append((N, w_formula(N)))
print("[table] N, w(N), w(N)/N:", [(N, w, dec(Fr(w, N))) for N, w in rows])

# 1b. ray automaton
def ray_states(d, J, dprime=None):
    """u_0..u_J of the signed ray automaton for odd d, modulus d' (default d)."""
    mod = d if dprime is None else dprime
    if mod == 1:
        return [0] * (J + 1)
    u = [ctr(1, mod)]
    for j in range(J):
        mult = pow(2, d * (1 << j) + 1, mod)
        u.append(ctr(mult * u[j] + 1, mod))
    return u


def ray_groups(d, NR, dprime=None):
    """Groups G_{-1}, G_0, ... of the ray d with first index <= NR; list of dicts."""
    J = 0
    while (d << (J + 1)) <= NR:
        J += 1
    u = ray_states(d, J + 1, dprime)
    groups = [{d: 1 - u[0]}]
    for j in range(J + 1):
        g = {d << j: u[j], d << (j + 1): 1 - u[j + 1]}
        groups.append(g)
    return groups, u


NR = 256
total_cov = {}
maxh_ratio = Fr(0)
n_groups = 0
for d in range(1, NR + 1, 2):
    groups, u = ray_groups(d, NR)
    for g in groups:
        s = sum(c * a_term(m) for m, c in g.items())
        ok(is_dyadic(s), f"ray group not dyadic for d={d}")
        n_groups += 1
        for m, c in g.items():
            total_cov[m] = total_cov.get(m, 0) + c
    ok(all(2 * abs(x) <= max(d - 1, 0) for x in u), f"height bound for d={d}")
ok(all(total_cov.get(m, 0) == 1 for m in range(1, NR + 1)), "multiplicity identity on the ray automaton")
print(f"[exact] signed ray automaton: {n_groups} groups, every group sum in Z[1/2], every index m<=256 has total weight 1, heights <= (d-1)/2")

# eventual periodicity: exact cycle detection on (u_j, d 2^j mod ord_d(2))
def ord2(d):
    if d == 1:
        return 1
    x, k = 2 % d, 1
    while x != 1:
        x = x * 2 % d
        k += 1
    return k


max_pre, max_per = 0, 0
for d in range(3, 102, 2):
    t = ord2(d)
    state = (ctr(1, d), d % t if t > 1 else 0)
    seen = {}
    j = 0
    while state not in seen:
        seen[state] = j
        u_, ph = state
        mult = pow(2, ph + 1, d)  # 2^(d*2^j+1) = 2^((d*2^j mod t)+1) mod d
        state = (ctr(mult * u_ + 1, d), (2 * ph) % t if t > 1 else 0)
        j += 1
    pre, per = seen[state], j - seen[state]
    # cross-check with the direct recursion
    uu = ray_states(d, pre + 2 * per + 3)
    ok(all(uu[x] == uu[x + per] for x in range(pre, pre + per + 3)), f"periodicity d={d}")
    ok(pre + per <= d * t, f"pigeonhole bound d={d}")
    max_pre, max_per = max(max_pre, pre), max(max_per, per)
print(f"[exact] ray rule is eventually periodic for all odd d<=101 (max preperiod {max_pre}, max period {max_per}); bound preperiod+period <= d*ord_d(2)")

# 1c. open states of the ray automaton: class, window, mass, invariant
def ray_open_state(N):
    U = {}
    for d in range(1, N + 1, 2):
        J = 0
        while (d << (J + 1)) <= N:
            J += 1
        u = ray_states(d, J)[J]
        if u:
            U[d << J] = u
    return U


def inner(U):
    return sum(c * a_term(m) for m, c in U.items())


MAXN_OPEN = 160
for N in range(1, MAXN_OPEN + 1):
    U = ray_open_state(N)
    ok(all(2 * m > N and m <= N for m in U), f"ray open state support at N={N}")
    diff = P[N] - inner(U)
    ok(is_dyadic(diff), f"class of ray open state at N={N}")
    mass = abs(inner(U))
    ok(mass < Fr(1, 1 << (N // 2)) or N <= 3, f"mass bound at N={N}")
    if N <= 120:
        dU, dP = odd(inner(U).denominator) if inner(U) != 0 else 1, odd(P[N].denominator)
        for p in PR_ODD:
            if p > N:
                break
            ok(vp(dU, p) == vp(dP, p), f"odd-denominator invariant at N={N}, p={p}")
print(f"[exact] ray open states U_N (1<=N<={MAXN_OPEN}): support in (N/2,N], P_N-<U_N,a> dyadic, |<U_N,a>|<2^-floor(N/2), v_p(den U_N)=v_p(den P_N) for N<=120")

# 1d. sparse (staircase) open states: one index per demanded prime power
ODD_LCM = [1] * (2 * 90 + 2)
for _N in range(1, len(ODD_LCM)):
    ODD_LCM[_N] = lcm(ODD_LCM[_N - 1], odd(_N))


def sparse_state(T):
    E = eexp(T)
    if not E:
        return {}
    D = ODD_LCM[T]
    idx = sorted({p ** e * (T // p ** e) for p, e in E.items()})
    gens = [cls_res(a_term(m), D) for m in idx]
    r = cls_res(P[T], D)
    G, coeffs = bezout_combo(D, gens)
    ok(r % G == 0, f"hitting criterion violated at T={T}")
    scale = r // G
    U = {}
    for m, c in zip(idx, coeffs):
        x = ctr(scale * c, odd(m))
        if x:
            U[m] = x
    ok(is_dyadic(P[T] - inner(U)), f"sparse state class at T={T}")
    ok(all(2 * m > T for m in U), f"sparse state window at T={T}")
    ok(all(2 * abs(x) <= odd(m) for m, x in U.items()), f"sparse height at T={T}")
    return U


NS = 80
TMAX = 2 * NS
SP = {T: sparse_state(T) for T in range(1, TMAX + 1)}
print(f"[exact] sparse open states built for 1<=T<={TMAX}: each solves P_T = <U_T,a> mod Z[1/2], support in (T/2,T], heights <= odd(m)/2")

# lower bound on any open support, and the construction sizes
for T in range(4, TMAX + 1):
    E = eexp(T)
    lb = sum(1 for p in E if p * p > T)
    ok(lb <= len(SP[T]) <= len(E), f"support sandwich at T={T}")
tab = []
for T in (20, 40, 80, 120, 160):
    E = eexp(T)
    lb = sum(1 for p in E if p * p > T)
    ray = len(ray_open_state(T))
    tab.append((T, pi_odd(T), lb, len(SP[T]), ray))
print("[table] T, odd primes<=T, lower bound #{p>sqrt T: e_p=1}, sparse support, ray support:")
for row in tab:
    print("        ", row)

# releases R_T, multiplicity identity, completion function, membership counts
def release(T):
    R = {}
    for m, c in SP.get(T - 1, {}).items():
        R[m] = R.get(m, 0) + c
    R[T] = R.get(T, 0) + 1
    for m, c in SP[T].items():
        R[m] = R.get(m, 0) - c
    return {m: c for m, c in R.items() if c}


tot = {}
last_touch = {}
member = {}
for T in range(1, TMAX + 1):
    R = release(T)
    ok(is_dyadic(inner(R)), f"release dyadic at T={T}")
    ok(all(1 <= m <= T for m in R), f"release support at T={T}")
    for m, c in R.items():
        tot[m] = tot.get(m, 0) + c
        last_touch[m] = T
    member[T] = set(R)
ok(all(tot.get(m, 0) == 1 for m in range(1, NS + 1)), "multiplicity identity for the sparse regrouping")
ok(all(last_touch[m] <= 2 * m for m in range(1, NS + 1)), "completion index <= 2m for the sparse regrouping")
print(f"[exact] sparse regrouping: every release sums into Z[1/2], every index m<={NS} has total weight 1 and completion index <= 2m")
worst_ratio = Fr(0)
unfin = []
for N in range(2, NS + 1):
    S_un = set()
    for T in range(N + 1, TMAX + 1):
        S_un |= {m for m in member[T] if m <= N}
    bound = odd_prime_powers_upto(N)
    ok(len(S_un) <= bound, f"unfinished-membership bound at N={N}: {len(S_un)} > {bound}")
    unfin.append((N, len(S_un), bound, pi_odd(N)))
print("[exact] at every cutoff N<=80 the number of indices lying in unfinished groups is at most the number of odd prime powers <= N")
print("[table] N, indices in unfinished groups (sparse), odd prime powers<=N, odd primes<=N, N//2 (ray):")
for N, c, b, pi_ in unfin[:: max(1, len(unfin) // 8)]:
    print("        ", (N, c, b, pi_, N // 2))

# ---------------------------------------------------------------------------
# Part 2. Positive partitions: the OP-19 local problem and shell lag
# ---------------------------------------------------------------------------
section("Part 2. Positive partitions: exact k(p), shell lag, clocks")
setkind("finite")


def xs(p, K):
    return [pow(j * pow(2, j, p), -1, p) for j in range(1, K + 1)]


def k_pos(p):
    K = p - 1
    x = xs(p, K)
    full = (1 << p) - 1

    def rot(m, s):
        return ((m << s) | (m >> (p - s))) & full if s else m

    mask = 1
    target = (-x[0]) % p
    for k in range(2, K + 1):
        mask |= rot(mask, x[k - 1])
        if (mask >> target) & 1:
            return k
    return None


PMAX = 3000
KP = {p: k_pos(p) for p in PR_ODD if 5 <= p <= PMAX}
ok(KP[5] == 2 and KP[7] == 6 and KP[11] == 4 and KP[13] == 3 and KP[41] == 4, "known small k(p)")
ok(all(KP[p] is not None and KP[p] <= p - 1 for p in KP), "k(p) <= p-1")
# Theorem 3.1 of Phase 19: k(p) <= ceil(3 sqrt(4p-3)) for p >= 41, in exact integers
for p in KP:
    if p >= 41:
        m = 4 * p - 3
        c = 3 * isqrt(m)
        if c * c < 9 * m:
            c += 1  # ceil of 3 sqrt(m)
        ok(KP[p] <= c, f"k(p) square-root bound at p={p}")
print(f"[finite] exact k(p) for all odd primes 5<=p<={PMAX}: known values k(5)=2,k(13)=3,k(11)=k(41)=4,k(7)=6 reproduced; k(p)<=p-1 and k(p)<=ceil(3 sqrt(4p-3)) (p>=41)")


def shell(n):
    return n.bit_length() - 1


lagmax = 0
lag_hist = {}
for p, k in KP.items():
    lag = shell(p * k) - shell(p)
    ok(lag >= k.bit_length() - 1 and lag >= 1, f"shell lag lower bound at p={p}")
    lag_hist[lag] = lag_hist.get(lag, 0) + 1
    lagmax = max(lagmax, lag)
print(f"[finite] dyadic shell lag of the earliest positive group, lag = floor(log2(p k(p))) - floor(log2 p) >= max(1, floor(log2 k(p))): histogram {dict(sorted(lag_hist.items()))}")

# dyadic-block statistics of k(p)
print("[table] block (2^s,2^(s+1)]: #primes, mean k(p) (3 digits), max k(p)")
for s in range(3, 11):
    blk = [KP[p] for p in KP if (1 << s) < p <= (1 << (s + 1))]
    if blk:
        print("        ", (s, len(blk), dec(Fr(sum(blk), len(blk)), 3), max(blk)))

# shell clocks: unfinished primes at N = 2^t (positive lower bound versus signed exact)
print("[table] clock N=2^t: odd primes<=N, positive lower bound #{p: p*k(p)>N}, signed necessary #{p in (N/2,N]}:")
for t in range(4, 11):
    N = 1 << t
    pos = sum(1 for p in KP if p <= N and p * KP[p] > N)
    sgn = sum(1 for p in PR_ODD if N // 2 < p <= N)
    tot_ = pi_odd(N)
    # signed necessity is exact: every prime in (N/2,N] has e_p(N)=1 and w(N)<=p
    ok(all(eexp(N).get(p) == 1 for p in PR_ODD if N // 2 < p <= N), f"large primes demand at N={N}")
    print("        ", (t, tot_, pos, sgn, dec(Fr(pos, tot_), 3), dec(Fr(sgn, tot_), 3)))

# ---------------------------------------------------------------------------
# Part 3. Universal relations and the height-delay spectrum
# ---------------------------------------------------------------------------
section("Part 3. Exact relations among 1/(j 2^j): universal groups and the height spectrum")
setkind("exact")

# (1,-4):  a_p - 4 a_{2p} = q_p(2) 2^(1-2p), all odd primes p
for p in PR_ODD:
    if p > 1000:
        break
    q = (pow(2, p - 1) - 1) // p
    ok(a_term(p) - 4 * a_term(2 * p) == Fr(q, 1 << (2 * p - 1)), f"a_p-4a_2p at p={p}")
print("[exact] a_p - 4 a_{2p} = q_p(2) / 2^(2p-1) in Z[1/2] for every odd prime p < 1000")

# (1,-3,-3): a_p - 3 a_2p - 3 a_3p in Z[1/2] for every odd prime p (the coefficient 3 kills the 3-pole of a_3p)
for p in PR_ODD:
    if p > 1000:
        break
    s = a_term(p) - 3 * a_term(2 * p) - 3 * a_term(3 * p)
    ok(is_dyadic(s), f"(1,-3,-3) at p={p}")
ok(a_term(3) - 3 * a_term(6) - 3 * a_term(9) == Fr(17, 512), "p=3 value")
print("[exact] a_p - 3 a_{2p} - 3 a_{3p} in Z[1/2] for every odd prime p < 1000 (p=3 gives 17/512)")

# Fermat pair identity j a_{jp} - 2(j+1) a_{(j+1)p} = 2^{1-(j+1)p} q_p(2)
cnt = 0
for p in PR_ODD:
    if p > 200:
        break
    q = (pow(2, p - 1) - 1) // p
    for j in range(1, 41):
        ok(j * a_term(j * p) - 2 * (j + 1) * a_term((j + 1) * p) == Fr(q, 1 << ((j + 1) * p - 1)), f"Fermat pair p={p}, j={j}")
        cnt += 1
print(f"[exact] j a_(jp) - 2(j+1) a_((j+1)p) = q_p(2)/2^((j+1)p-1) for {cnt} pairs (odd primes p<200, 1<=j<=40)")


def universal_relations(H, K):
    S = 1
    for j in range(1, K + 1):
        S = lcm(S, j << j)
    vals = [S // (j << j) for j in range(1, K + 1)]
    h = K // 2

    def enum(vs, first_nonzero):
        cur = {0: [()]}
        for pos, v in enumerate(vs):
            new = {}
            rng = [c for c in range(-H, H + 1) if not (first_nonzero and pos == 0 and c == 0)]
            for s, lst in cur.items():
                for c in rng:
                    new.setdefault(s + c * v, []).extend([t + (c,) for t in lst] if len(lst) < 40 else [lst[0] + (c,)])
            cur = new
        return cur

    L = enum(vals[:h], True)
    R = enum(vals[h:], False)
    out = []
    for s, ll in L.items():
        if -s in R:
            for cl in ll:
                for cr in R[-s]:
                    out.append(cl + cr)
    return out


setkind("finite")
for H in (1, 2):
    rel = universal_relations(H, 14)
    ok(len(rel) == 0, f"no universal relation of height {H} with c_1 != 0 and support <= 14")
print("[finite] no integer relation sum c_j/(j 2^j)=0 with c_1 != 0, |c_j|<=2, support within [1,14]")
rel3 = universal_relations(3, 8)
ok(any(tuple(r[:3]) == (1, -3, -3) and not any(r[3:]) for r in rel3) or any(tuple(r[:3]) == (-1, 3, 3) and not any(r[3:]) for r in rel3), "height-3 relation (1,-3,-3)")
rel4 = universal_relations(4, 2)
ok(any(r == (1, -4) or r == (-1, 4) for r in rel4), "height-4 relation (1,-4)")
ok(not any(tuple(r) in ((1, -3), (-1, 3)) for r in rel4), "no height<=3 relation on support {1,2}")
print("[exact] minimal heights: support {1,2}: (1,-4), height 4; support {1,2,3}: (1,-3,-3), height 3 (exhaustive within these boxes)")


def k_H(p, H, Kmax=40):
    x = xs(p, min(Kmax, p - 1))
    full = (1 << p) - 1

    def rot(m, s):
        return ((m << s) | (m >> (p - s))) & full if s else m

    targets = [(-c1 * x[0]) % p for c1 in range(1, H + 1)]
    masks = 1
    for K in range(2, len(x) + 1):
        new = 0
        for c in range(-H, H + 1):
            new |= rot(masks, (c * x[K - 1]) % p)
        masks = new
        if any((masks >> t) & 1 for t in targets):
            return K
    return None


PL = [p for p in PR_ODD if 41 <= p <= 400]
stat = {}
for H in (1, 2, 3):
    vals = [k_H(p, H) for p in PL]
    ok(all(v is not None for v in vals), "k_H defined")
    stat[H] = vals
ok(all(v == 3 for v in stat[3]), "k_3(p)=3 for 41<=p<=400")
ok(all(stat[3][i] <= stat[2][i] <= stat[1][i] for i in range(len(PL))), "monotone in height")
ok(all(k_pos_ >= k1 for k_pos_, k1 in zip((KP[p] for p in PL), stat[1])), "k_1 <= k_pos")
print("[finite] p-local signed delays for 41<=p<=400 (exact):")
print("         positive k(p): mean", dec(Fr(sum(KP[p] for p in PL), len(PL)), 3), " max", max(KP[p] for p in PL))
for H in (1, 2, 3):
    print(f"         height<={H}: mean {dec(Fr(sum(stat[H]), len(PL)), 3)}  max {max(stat[H])}  values {sorted(set(stat[H]))}")

# ---------------------------------------------------------------------------
# Part 4. Factorial series: SY-15, 1/e, alternative representations, signed evasion
# ---------------------------------------------------------------------------
section("Part 4. Factorial series for e and 1/e: obstruction, spectrum and signed evasion")
setkind("finite")


def fact_classes(M, signs):
    D = 1
    for n in range(0, M + 1):
        D = lcm(D, odd(factorial(n)))
    return D, {n: cls_res(Fr(signs(n), factorial(n)), D) for n in range(0, M + 1)}


def dyadic_subsets(M, signs):
    D, g = fact_classes(M, signs)
    idx = list(range(3, M + 1))
    out = []
    for mask in range(1, 1 << len(idx)):
        s = 0
        G = []
        for i, n in enumerate(idx):
            if mask >> i & 1:
                s += g[n]
                G.append(n)
        if s % D == 0:
            out.append(tuple(G))
    return out


# (a) e: every finite subset of {0,...,15} with max >= 3 has a nondyadic sum
res_e = dyadic_subsets(15, lambda n: 1)
ok(res_e == [], "SY-15: no dyadic subset of {3..15} for e")
tot_sub = (1 << 16) - (1 << 3)
ok(tot_sub == 65528, "subset count")
print("[finite] SY-15 replay: all 65,528 subsets of {0,...,15} with max>=3 have nondyadic sum for e = sum 1/n! (classes of n=0,1,2 are trivial)")
# (b) 1/e
res_me = dyadic_subsets(15, lambda n: (-1) ** n)
ok(res_me == [(3, 4)], "1/e: only {3,4}")
ok(Fr(-1, 6) + Fr(1, 24) == Fr(-1, 8), "pair value")
print("[finite] 1/e = sum (-1)^n/n!: the only dyadic subset of {3,...,15} is {3,4}, with (-1)^3/3! + 1/4! = -1/8")


# (c) larger max indices by meet-in-the-middle on classes (positive unit weights)
def exists_group_with_max(M, signs):
    D, g = fact_classes(M, signs)
    reach = {0}
    for n in range(3, M):
        reach |= {(x + g[n]) % D for x in reach}
    return any((x + g[M]) % D == 0 for x in reach)


for name, sg in (("e", lambda n: 1), ("1/e", lambda n: (-1) ** n)):
    found = [M for M in range(5, 21) if exists_group_with_max(M, sg)]
    ok(found == [], f"{name}: no group with max in 5..20")
print("[finite] unit-weight groups: none with maximum index in [5,20] for e or 1/e (class-reachability, exact)")


# (d) bounded-height signed groups: minimal height by maximum index
def signed_groups(M, H):
    D, g = fact_classes(M, lambda n: 1)
    idx = list(range(3, M))
    h = len(idx) // 2
    A_, B_ = idx[:h], idx[h:]

    def enum(ids):
        cur = {0: [()]}
        for n in ids:
            new = {}
            for s, lst in cur.items():
                for c in range(-H, H + 1):
                    key = (s + c * g[n]) % D
                    new.setdefault(key, []).extend([t + (c,) for t in lst[:3]])
            cur = new
        return cur

    SA, SB = enum(A_), enum(B_)
    out = []
    for cM in range(1, H + 1):
        tgt = (-cM * g[M]) % D
        for s, la in SA.items():
            need = (tgt - s) % D
            if need in SB:
                out.append((cM, la[0], SB[need][0]))
    return out


spec = {}
for H in (1, 2, 3):
    Ms = []
    for M in range(3, 17 if H < 3 else 15):
        if M == 16 and H == 3:
            continue
        gp = signed_groups(M, H)
        if gp:
            Ms.append(M)
            ok(all(c % odd(M) == 0 for c, _, _ in gp), f"odd(M) | c_M at M={M}, H={H}")
    spec[H] = Ms
ok(spec[1] == [4], f"height 1 spectrum {spec[1]}")
ok(spec[2] == [4, 8], f"height 2 spectrum {spec[2]}")
ok(spec[3] == [3, 4, 6, 8, 12], f"height 3 spectrum {spec[3]}")
ok(all(odd(M) <= 3 for M in spec[3]), "odd(M) <= H necessary")
ok(len(signed_groups(16, 2)) == 0 and len(signed_groups(16, 3)) > 0, "M=16 needs height 3")
print(f"[finite] signed groups sum c_n/n! in Z[1/2] with max index M<=16 and |c_n|<=H: M-spectrum H=1: {spec[1]}, H=2: {spec[2]}, H=3 (M<=14): {spec[3]}; M=16 needs H>=3 (H=2: none, H=3: exists)")
print("         (necessary condition odd(M) | c_M verified on every solution found)")

# (e) alternative representations of e: no positive dyadic group with index <= 8
def small_spectrum(termfn, N):
    terms = [termfn(n) for n in range(N + 1)]
    idx = [n for n in range(N + 1) if not is_dyadic(terms[n])]
    D = 1
    for t in terms:
        D = lcm(D, odd(t.denominator))
    g = [cls_res(t, D) for t in terms]
    found = []
    for mask in range(1, 1 << len(idx)):
        s = 0
        G = []
        for i, n in enumerate(idx):
            if mask >> i & 1:
                s += g[n]
                G.append(n)
        if s % D == 0:
            found.append(tuple(G))
    return idx, found


alts = {
    "Brothers (3-4n^2)/(2n+1)!": lambda n: Fr(3 - 4 * n * n, factorial(2 * n + 1)),
    "2(n+1)/(2n+1)!": lambda n: Fr(2 * (n + 1), factorial(2 * n + 1)),
    "cosh 1: 1/(2n)!": lambda n: Fr(1, factorial(2 * n)),
    "sinh 1: 1/(2n+1)!": lambda n: Fr(1, factorial(2 * n + 1)),
    "cos 1: (-1)^n/(2n)!": lambda n: Fr((-1) ** n, factorial(2 * n)),
    "(n+1)/n!  (= 2e)": lambda n: Fr(n + 1, factorial(n)),
}
for name, f in alts.items():
    NN = 12 if name.startswith("(n+1)") else 8
    idx, found = small_spectrum(f, NN)
    if name.startswith("(n+1)"):
        ok(found == [(3, 4)], f"{name}: {found}")
    else:
        ok(found == [], f"{name}: unexpected dyadic subset {found[:3]}")
print("[finite] alternative representations (Brothers, 2(n+1)/(2n+1)!, cosh, sinh, cos) have no dyadic subset of terms with index <= 8; (n+1)/n! = 2e has only {3,4} (4/6+5/24 = 7/8)")

# (f) signed evasion for e: pair groups with delay +1, huge heights, circularity
setkind("exact")


def e_state(N):
    s = sum(factorial(N) // factorial(n) for n in range(N + 1))
    D = odd(factorial(N))
    return ctr(s, D)


UE = {N: e_state(N) for N in range(0, 61)}
PE = Fr(0)
partial = {}
sum_dy = Fr(0)
tot_e = {}
for N in range(0, 61):
    PE += Fr(1, factorial(N))
    # release R_N = u_{N-1} e_{N-1} + (1 - u_N) e_N  (u_{-1} = 0)
    R = {}
    if N >= 1 and UE[N - 1]:
        R[N - 1] = UE[N - 1]
    R[N] = R.get(N, 0) + 1 - UE[N]
    val = sum(c * Fr(1, factorial(m)) for m, c in R.items())
    ok(is_dyadic(val), f"e release dyadic at N={N}")
    sum_dy += val
    for m, c in R.items():
        tot_e[m] = tot_e.get(m, 0) + c
    ok(sum_dy == PE - Fr(UE[N], factorial(N)), f"e partial-sum identity at N={N}")
    ok(abs(Fr(UE[N], factorial(N))) <= Fr(1, 1 << (v2(factorial(N)) + 1)), f"e mass bound at N={N}")
ok(all(tot_e.get(m, 0) == 1 for m in range(0, 60)), "e multiplicity identity (indices 0..59)")
print("[exact] e: pair groups R_N = u_{N-1} e_{N-1} + (1-u_N) e_N with centered residues u_N = s_N mod odd(N!), s_N = floor(e N!): every R_N dyadic,")
print("        every index n<=59 has total weight 1, partial sums = P_N - u_N/N!, open mass <= 2^-(v_2(N!)+1)  [height ~ N!/2^N: circular dyadic truncation]")
for N in (10, 20, 40, 60):
    print(f"[table] N={N}: v_2(N!)={v2(factorial(N))}, bits of |u_N| = {abs(UE[N]).bit_length()}, bits of N!/2^v_2 = {odd(factorial(N)).bit_length()}")
# class-level window of e is one index
for N in range(3, 41):
    blocks_e = {n: [Fr(1, factorial(n))] for n in range(0, N + 1)}
    ok(window_bruteforce(blocks_e, 0, N) == N, f"e window at N={N}")
print("[exact] class-level optimal window of e is the single index N (3<=N<=40)")

# ---------------------------------------------------------------------------
# Part 5. BBP series for pi
# ---------------------------------------------------------------------------
section("Part 5. BBP series: two-slot structure and class-level shell windows")
setkind("exact")


def bbp_block(k):
    return [Fr(4, 16 ** k * (8 * k + 1)), Fr(-2, 16 ** k * (8 * k + 4)), Fr(-1, 16 ** k * (8 * k + 5)), Fr(-1, 16 ** k * (8 * k + 6))]


# every odd d occurs in exactly two slots
occ = {}
for k in range(0, 1001):
    for j, den in zip((1, 4, 5, 6), (8 * k + 1, 8 * k + 4, 8 * k + 5, 8 * k + 6)):
        occ.setdefault(odd(den), []).append((k, j))
for d in range(3, 1000, 2):
    ok(len(occ[d]) == 2, f"BBP odd part {d} multiplicity")
print("[exact] every odd d<1000 is the odd part of exactly two BBP denominators (slot 4 always, plus slot 1, 5 or 6 by d mod 8 / mod 4)")
# F5 two-slot nonvanishing at p
for p in PR_ODD:
    if p > 600:
        break
    (k1, j1), (k2, j2) = occ[p]
    t = bbp_block(k1)[(1, 4, 5, 6).index(j1)] + bbp_block(k2)[(1, 4, 5, 6).index(j2)]
    ok(t.denominator % p == 0, f"BBP two-slot pole survives at p={p}")
print("[exact] the two BBP slots of every odd prime p<=600 sum to a number with p still in the denominator (Phase 18 F5, replayed)")

setkind("finite")
BB = {k: bbp_block(k) for k in range(0, 161)}
prof = {}
for N in range(1, 151):
    prof[N] = window_bruteforce(BB, 0, N)
ratio_lo = min(Fr(prof[N], N) for N in range(40, 151))
ratio_hi = max(Fr(prof[N], N) for N in range(40, 151))
# rigorous upper bound: window start <= (p_+ - 1)/8 for the least prime p_+ = 1 mod 8 above 2N+1
for N in range(5, 151):
    pp = next(p for p in PR_ODD if p > 2 * N + 1 and p % 8 == 1)
    ok(prof[N] <= (pp - 1) // 8, f"BBP window upper bound at N={N}")
print(f"[exact] BBP class-level window start w(N) <= (p_+ - 1)/8, p_+ the least prime = 1 (mod 8) above 2N+1 (5<=N<=150); measured w(N)/N in [{dec(ratio_lo, 3)}, {dec(ratio_hi, 3)}] for 40<=N<=150")

# ---------------------------------------------------------------------------
# Part 6. Vacca series and harmonic shells for gamma
# ---------------------------------------------------------------------------
section("Part 6. Vacca series and harmonic dyadic shells for gamma")
setkind("exact")


def H_(n):
    return sum(Fr(1, i) for i in range(1, n + 1))


Hs = {n: H_(n) for n in (0, 1, 2, 3, 7, 15, 31, 63, 127, 255, 511, 1023)}
for m in range(1, 10):
    N = 1 << m
    lhs = sum(Fr((-1) ** k, k) for k in range(N, 2 * N))
    rhs = 2 * Hs[N - 1] - Hs[N // 2 - 1] - Hs[2 * N - 1]
    ok(lhs == rhs, f"Vacca shell identity at m={m}")
print("[exact] Vacca shell identity sum_{k=2^m}^{2^(m+1)-1} (-1)^k/k = 2H_(2^m-1) - H_(2^(m-1)-1) - H_(2^(m+1)-1) for 1<=m<=9")
# H_{2^M} = 1 + sum h_m
hm = lambda m: sum(Fr(1, k) for k in range((1 << m) + 1, (1 << (m + 1)) + 1))
acc = Fr(1)
for m in range(0, 9):
    acc += hm(m)
    ok(acc == H_(1 << (m + 1)), f"harmonic shell decomposition at m={m}")
print("[exact] H_(2^M) = 1 + sum_{m<M} (H_(2^(m+1)) - H_(2^m)) for M<=9 (gamma = 1 + sum_m (h_m - ln 2) is the harmonic-shell form)")

setkind("finite")
# window profile of Vacca terms b_k = (-1)^k floor(log2 k)/k
VN = 320
VB = {k: [Fr((-1) ** k * (k.bit_length() - 1), k) if k >= 2 else Fr(0)] for k in range(1, VN + 1)}
profV = {N: window_bruteforce(VB, 1, N) for N in range(3, VN + 1)}
runs = {}
for N, w in profV.items():
    runs.setdefault(w, []).append(N)
w98 = runs.get(98, [])
ok(len(w98) >= 60 and w98 == list(range(w98[0], w98[-1] + 1)), "Vacca window plateau at 98")
lo98, hi98 = w98[0], w98[-1]
v7 = lambda t: vp(odd(t.denominator), 7)
two = [k for k in range(2, 600) if v7(Fr((-1) ** k * (k.bit_length() - 1), k)) >= 2]
ok(two[:3] == [49, 98, 294], f"order-2 poles at 7: {two[:6]}")
ok(Fr(-5, 49) + Fr(6, 98) == Fr(-2, 49), "class of {49,98}")
print(f"[exact] Vacca weights floor(log2 k) vanish mod 7 on [128,255]: the only 7^2-poles among k<600 start {two[:6]}; consequently w(N)=98 for {lo98}<=N<={hi98} (class-level), so one of k in {{49,98}} stays open until k=294 (ratio 3)")
ratios = [Fr(profV[N], N) for N in range(40, VN + 1)]
print(f"[table] Vacca class-level window ratio w(N)/N over 40<=N<={VN}: min {dec(min(ratios))}, max {dec(max(ratios))}")

# ---------------------------------------------------------------------------
# Part 7. Lambert series E(2^k), E_odd, E_+ : level decomposition and no-carry shells
# ---------------------------------------------------------------------------
section("Part 7. Lambert series: 2-adic level decomposition, shell sums, no-carry digit shells")
setkind("exact")

LN = 4096
tau = [0] * (LN + 1)
for i in range(1, LN + 1):
    for j in range(i, LN + 1, i):
        tau[j] += 1
for n in range(1, LN + 1):
    a_ = v2(n)
    o_ = n >> a_
    # c_+(n) = tau(n) - 2 tau(n/2) = (1 - v_2(n)) tau(odd(n));  E(Q) coefficient tau(n) = (a+1) tau(odd)
    ok(tau[n] == (a_ + 1) * tau[o_], f"tau multiplicativity at n={n}")
    cplus = tau[n] - (2 * tau[n // 2] if n % 2 == 0 else 0)
    ok(cplus == (1 - a_) * tau[o_], f"signed coefficient law at n={n}")
    # E_odd coefficient: number of odd divisors = tau(odd(n))
    if n <= 400:
        ok(sum(1 for d_ in range(1, n + 1, 2) if n % d_ == 0) == tau[o_], f"odd divisor count at n={n}")
    # E_+ = 2 E_odd - E at coefficient level
    ok(cplus == 2 * tau[o_] - tau[n], f"E_+ = 2E_odd - E at n={n}")
ok(all((tau[n] - (2 * tau[n // 2] if n % 2 == 0 else 0)) == 0 for n in range(2, LN + 1, 4)), "c_+(n)=0 for n = 2 mod 4")
print(f"[exact] Lambert coefficients n<={LN}: tau(2^a o)=(a+1)tau(o); c_+(n)=tau(n)-2tau(n/2)=(1-v_2(n))tau(odd n) (zero for n=2 mod 4, negative for v_2>=2); E_+=2E_odd-E coefficientwise")
print("        so E(Q)=sum_a (a+1) W_0(Q^(2^a)), E_odd=sum_a W_0(Q^(2^a)), E_+=sum_a (1-a) W_0(Q^(2^a)), W_0(x)=sum_{o odd} tau(o) x^-o")

# dyadic shell sums of tau via Dirichlet's hyperbola identity
def Dsum(x):
    r = isqrt(x)
    return 2 * sum(x // i for i in range(1, r + 1)) - r * r


big = 1 << 16
tau_big = [0] * (big + 1)
for i in range(1, big + 1):
    for j in range(i, big + 1, i):
        tau_big[j] += 1
for s in range(0, 16):
    lo, hi = 1 << s, (1 << (s + 1)) - 1
    direct = sum(tau_big[n] for n in range(lo, hi + 1))
    ok(direct == Dsum(hi) - Dsum(lo - 1), f"shell sum at s={s}")
print("[exact] dyadic shell sums sum_{2^s<=n<2^(s+1)} tau(n) = D(2^(s+1)-1) - D(2^s - 1) with D from the hyperbola identity, s<=15")


def lambert_digits(k, nmax, tau_arr):
    Q = 1 << k
    T = nmax + 40
    I = sum(tau_arr[n] * Q ** (T - n) for n in range(1, T + 1))
    eps = 2 * (T + 2)  # tail < (T+2) Q^-T
    digs = []
    for n in range(1, nmax + 1):
        lo = I // Q ** (T - n)
        hi = (I + eps) // Q ** (T - n)
        ok(lo == hi, f"digit enclosure ambiguous k={k}, n={n}")
        digs.append(lo % Q)
    return digs


for k in (5, 6, 7):
    nmax = (1 << (2 * k)) // 16
    digs = lambert_digits(k, nmax, tau)
    ok(all(digs[n - 1] == tau[n] for n in range(1, nmax + 1)), f"no-carry shell k={k}")
print("[exact] base-2^k digit n of E(2^k) equals tau(n) for all n <= 2^(2k-4) (instances k=5,6,7: n<=64, 256, 1024), via exact enclosure of the tail")
digs3 = lambert_digits(3, 60, tau)
first_bad = next(n for n in range(1, 61) if digs3[n - 1] != tau[n])
ok(first_bad <= 24, "k=3 first deviation")
print(f"[exact] sanity: for k=3 the first position with digit != tau(n) is n={first_bad} (a carry from tau(24)=8, which overflows one octal digit)")

# ---------------------------------------------------------------------------
# Part 8. Selective retention (protected primes) and shell anatomy
# ---------------------------------------------------------------------------
section("Part 8. Selective prime retention, protected components and shell anatomy")


def strip(d, Pset):
    for q in Pset:
        while d % q == 0:
            d //= q
    return d


def prot_groups_check(Pset, NRr=256):
    cov = {}
    maxh = 0
    for d in range(1, NRr + 1, 2):
        dp = strip(d, Pset)
        groups, u = ray_groups(d, NRr, dp)
        maxh = max(maxh, max(abs(x) for x in u))
        ok(all(2 * abs(x) <= max(dp - 1, 0) for x in u), f"protected height bound d={d}")
        for g in groups:
            s = sum(c * a_term(m) for m, c in g.items())
            ok(strip(odd(s.denominator), Pset) == 1, f"group not P-integral for d={d}, P={Pset}")
            for m, c in g.items():
                cov[m] = cov.get(m, 0) + c
    ok(all(cov.get(m, 0) == 1 for m in range(1, NRr + 1)), f"multiplicity identity with protection {Pset}")
    return maxh


for Pset in ((), (3,), (5,), (3, 5), (3, 5, 7)):
    mh = prot_groups_check(Pset)
    print(f"[exact] protected set {set(Pset) or '{}'}: all group sums are Z[1/2,1/P]-valued, multiplicity identity holds on m<=256, max height {mh}")

# protected singleton check for P={3}: groups of rays d=3^a are singletons with weight 1
for d in (1, 3, 9, 27, 81, 243):
    groups, u = ray_groups(d, 256, 1)
    ok(all(x == 0 for x in u), "u=0 for d' = 1")
    nonzero = [g for g in groups if any(g.values())]
    ok(all(len({m for m, c in g.items() if c}) == 1 for g in nonzero), "protected singletons")
    ok(all(c == 1 for g in nonzero for c in g.values() if c), "unit weights")
print("[exact] with P={3}: every term a_m, m = 3^a 2^s, is a singleton group of weight 1: the Stoneham-type component sum_{m in <2,3>} a_m is a union of groups")

# window with protected primes
for Pset in ((3,), (5,), (3, 5)):
    strict = 0
    for N in range(3, 201):
        wp = w_formula(N, set(Pset))
        w0 = w_formula(N)
        ok(wp >= w0, "protection never lowers the window start")
        if wp > w0:
            strict += 1
        if N <= 120:
            ok(wp == window_bruteforce(blocks_ln2, 1, N, set(Pset)), f"protected window brute force N={N}, P={Pset}")
    print(f"[exact] P={set(Pset)}: protected class-level window w_P(N) >= w(N) for 3<=N<=200 (strictly larger for {strict} values of N); formula verified by brute force for N<=120")

# information accounting: protected part of the odd denominator
for N in (100, 300, 1000):
    d_ = odd(P[N].denominator)
    dprot = 1
    for q in (3, 5, 7):
        dprot *= q ** vp(d_, q)
    print(f"[table] N={N}: bits(den_odd P_N) = {d_.bit_length()}, bits of the {{3,5,7}}-part = {dprot.bit_length()}")

# shell anatomy for P={3}
print("[table] dyadic shell [2^t,2^(t+1)), protected P={3} automaton: protected / closed-prefix (u=0) / open (u!=0) index counts")
for t in range(4, 10):
    cnt = {"protected": 0, "closed": 0, "open": 0}
    for m in range(1 << t, 1 << (t + 1)):
        d = odd(m)
        j = v2(m)
        dp = strip(d, (3,))
        if dp == 1:
            cnt["protected"] += 1
        else:
            uj = ray_states(d, j, dp)[j]
            cnt["closed" if uj == 0 else "open"] += 1
    print("        ", (t, cnt["protected"], cnt["closed"], cnt["open"]))

# ---------------------------------------------------------------------------
# Part 9. Shell schedules: signed class-level lag versus positive lower bound
# ---------------------------------------------------------------------------
section("Part 9. Shell schedules: lag of the optimal signed window and of positive partitions")

WN = {N: w_formula(N) for N in range(1, 1500)}


def schedule_report(name, Ns):
    Ns = [x for x in Ns if 8 <= x < 1500]
    full = [0] + Ns
    out = []
    for t in range(1, len(full)):
        Nt = full[t]
        lag_s = 1
        while t - lag_s >= 0 and WN[Nt] <= full[t - lag_s]:
            lag_s += 1
        # positive lower bound: primes p in (N_{t-1}, N_t] need index p k(p)
        need = 0
        for p in KP:
            if full[t - 1] < p <= Nt:
                M_ = p * KP[p]
                lag_p = 0
                while t + lag_p < len(full) and full[t + lag_p] < M_:
                    lag_p += 1
                if t + lag_p >= len(full):
                    lag_p = None
                    need = None
                    break
                need = max(need, lag_p)
        out.append((Nt, lag_s, need))
    print(f"[table] {name}: (N_t, signed lag, positive lag lower bound or None if beyond table)")
    print("        ", out[:12])


schedule_report("dyadic 2^t", [1 << t for t in range(3, 11)])
sched = []
x = 8
while x < 1500:
    sched.append(x)
    x = (x * 3 + 1) // 2
schedule_report("ratio 3/2", sched)
sched = []
x = 8
while x < 1500:
    sched.append(x)
    x *= 3
schedule_report("ratio 3", sched)
schedule_report("polynomial t^2", [t * t for t in range(3, 39)])
schedule_report("factorial t!", [factorial(t) for t in range(4, 7)])
sched = []
x = 8
while x < 1500:
    sched.append(x)
    x = x * x.bit_length()
schedule_report("variable ratio N*bitlength(N)", sched)
schedule_report("consecutive primes", [p for p in PR if 11 <= p < 120])

# ---------------------------------------------------------------------------
section("Summary")
print(f"checks passed: exact={CHECKS['exact']}, finite={CHECKS['finite']}")
print(f"elapsed {(time.perf_counter_ns() - T0) // 1000000} ms")
print("All Phase 38 shell-regrouping checks passed.")
sys.exit(0)
