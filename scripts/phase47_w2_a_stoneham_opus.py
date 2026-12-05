#!/usr/bin/env python3
"""Phase 47 Wave 2, Lane W2-A (Opus): exact finite checks for
notes/phase47/w2-a-stoneham-escalation-opus.md  (alpha_{3,5} in base 6).

Finite certificate only.  Integer and Fraction arithmetic throughout: no float
literals, no float constructors, no true division, no assert statements, so
`python` and `python -O` behave identically.  Every check prints PASS/FAIL and
the exit status is nonzero if any check fails.

Notation (as in the Wave 1 notes): q = 5^k, D = q 3^q, A_1 = 1,
A_{k+1} = 1 + 5 3^{4q} A_k, P_k = A_k / D, s_k = min{s : 6^s >= D},
g = q - s_k, gap = shifts n in [s_k, q).  The digit "at shift n" is the base-6
digit of x at position n+1.  Reading order lists the gap digits from n = s_k.

Sections
  1. gap digits: closed form (Theorem 1.3 of W1-A2) vs remainder loop
  2. longest repeated factor R_max(k): three exact algorithms, witnesses,
     A2 excess E(k), squares L_sq(k), comparison with 2*ceil(log_6 g)
  3. 3-D S-unit vector at the witness: approximation, local product identity,
     plane identity, non-degeneracy
  4. gap vs following cleared window: longest common factor
  5. negative controls (periodic cleared window, pre-gap region, planted
     repeat, random words)
  6. matched models: Thue-Morse, de Bruijn and forced two-letter skeletons
  7. cross-level dictionary identity xi_{k+1} = Phi_k(xi_k) mod 6^{g_k}
"""
import sys
from fractions import Fraction

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

RESULTS = []


def check(name, cond):
    RESULTS.append((name, bool(cond)))
    print(("PASS  " if cond else "FAIL  ") + name)


def info(line):
    print("      " + line)


KMIN, KMAX = 3, 7
R0 = 10

# ----------------------------------------------------------------- basics


def a_list(kmax):
    a = [0, 1]
    for k in range(1, kmax):
        a.append(1 + 5 * 3 ** (4 * 5 ** k) * a[k])
    return a


A = a_list(KMAX + 1)


def s_of(k):
    d = 5 ** k * 3 ** (5 ** k)
    lo, hi = 0, 2 * 5 ** k
    while lo < hi:
        mid = (lo + hi) // 2
        if 6 ** mid >= d:
            hi = mid
        else:
            lo = mid + 1
    return lo


_P6 = {}


def p6(h):
    v = _P6.get(h)
    if v is None:
        v = 6 ** h
        _P6[h] = v
    return v


def base6_digits(n, length):
    """Exactly `length` base-6 digits of 0 <= n < 6^length, most significant first."""
    if length <= 48:
        out = [0] * length
        for i in range(length - 1, -1, -1):
            n, r = divmod(n, 6)
            out[i] = r
        return out
    h = length // 2
    hi, lo = divmod(n, p6(h))
    return base6_digits(hi, length - h) + base6_digits(lo, h)


def from_base6(digs):
    """Inverse of base6_digits (most significant first)."""
    length = len(digs)
    if length <= 48:
        v = 0
        for x in digs:
            v = 6 * v + x
        return v
    h = length // 2
    return from_base6(digs[: length - h]) * p6(h) + from_base6(digs[length - h:])


def gap_closed(k, numer):
    q = 5 ** k
    g = q - s_of(k)
    xi = ((2 ** q * numer) // q) % p6(g)
    return base6_digits(xi, g), xi


def digits_loop(k, numer, n0, n1):
    """Digits of numer/D at shifts n0..n1-1 by the remainder loop."""
    q = 5 ** k
    d = q * 3 ** q
    f = (pow(6, n0, d) * numer) % d
    out = []
    for _ in range(n0, n1):
        x, f = divmod(6 * f, d)
        out.append(x)
    return out


def counts(w):
    c = [0] * 6
    for x in w:
        c[x] += 1
    return c


def ceil_log6(n):
    t = 0
    while 6 ** t < n:
        t += 1
    return t


def floor_log6_frac(r):
    """Largest t with 6^t <= r, for a Fraction r >= 1."""
    t = 0
    while 6 ** (t + 1) * r.denominator <= r.numerator:
        t += 1
    return t


def v_p(n, p):
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


# ----------------------------------------------------- repeated factors


def has_repeat(wb, L):
    seen = {}
    for i in range(len(wb) - L + 1):
        key = wb[i:i + L]
        j = seen.get(key)
        if j is not None:
            return (j, i)
        seen[key] = i
    return None


def rmax_bs(w):
    """Longest factor with two occurrences at distinct positions; (R, i, i')."""
    wb = bytes(w)
    if len(wb) < 2:
        return (0, 0, 0)
    lo, hi = 0, len(wb) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if has_repeat(wb, mid) is not None:
            lo = mid
        else:
            hi = mid - 1
    wit = has_repeat(wb, lo)
    return (lo, wit[0], wit[1])


def rmax_sam(w):
    """Same quantity by a suffix automaton with end-position counts."""
    length = [0]
    link = [-1]
    nxt = [dict()]
    cnt = [0]
    last = 0
    for ch in w:
        cur = len(length)
        length.append(length[last] + 1)
        link.append(-1)
        nxt.append(dict())
        cnt.append(1)
        p = last
        while p != -1 and ch not in nxt[p]:
            nxt[p][ch] = cur
            p = link[p]
        if p == -1:
            link[cur] = 0
        else:
            qq = nxt[p][ch]
            if length[p] + 1 == length[qq]:
                link[cur] = qq
            else:
                cl = len(length)
                length.append(length[p] + 1)
                link.append(link[qq])
                nxt.append(dict(nxt[qq]))
                cnt.append(0)
                while p != -1 and nxt[p].get(ch) == qq:
                    nxt[p][ch] = cl
                    p = link[p]
                link[qq] = cl
                link[cur] = cl
        last = cur
    buckets = [[] for _ in range(len(w) + 1)]
    for v in range(len(length)):
        buckets[length[v]].append(v)
    best = 0
    for ln in range(len(w), 0, -1):
        for v in buckets[ln]:
            if link[v] >= 0:
                cnt[link[v]] += cnt[v]
    for v in range(1, len(length)):
        if cnt[v] >= 2 and length[v] > best:
            best = length[v]
    return best


def runs(w, dmax):
    """run[d] = longest run of w[i] == w[i+d], for 1 <= d <= dmax."""
    n = len(w)
    out = [0] * (dmax + 1)
    for d in range(1, min(dmax, n - 1) + 1):
        run = 0
        longest = 0
        for i in range(d, n):
            if w[i] == w[i - d]:
                run += 1
                if run > longest:
                    longest = run
            else:
                run = 0
        out[d] = longest
    return out


def lcf(w1, w2):
    """Longest common factor of w1 and w2: (L, i1, i2)."""
    b1, b2 = bytes(w1), bytes(w2)

    def hit(L):
        s = {}
        for i in range(len(b1) - L + 1):
            s.setdefault(b1[i:i + L], i)
        for j in range(len(b2) - L + 1):
            i = s.get(b2[j:j + L])
            if i is not None:
                return (i, j)
        return None

    lo, hi = 0, min(len(b1), len(b2))
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if hit(mid) is not None:
            lo = mid
        else:
            hi = mid - 1
    wit = hit(lo)
    return (lo, wit[0], wit[1])


def thue_morse(j):
    return bin(j).count("1") & 1


def de_bruijn_binary(m):
    a = [0] * (2 * m + 2)
    seq = []

    def db(t, p):
        if t > m:
            if m % p == 0:
                seq.extend(a[1:p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, 2):
                a[t] = j
                db(t + 1, t)

    db(1, 1)
    return seq


# ======================================================================
print("== 1. gap digits: closed form vs remainder loop ==")
GAP = {}
XI = {}
for k in range(KMIN, KMAX + 1):
    q = 5 ** k
    s = s_of(k)
    g = q - s
    dc, xi = gap_closed(k, A[k])
    dl = digits_loop(k, A[k], s, q)
    GAP[k] = dc
    XI[k] = xi
    check("k=%d: q=%d s_k=%d g=%d, closed-form gap digits = remainder-loop digits" % (k, q, s, g), dc == dl)
    check("k=%d: 6^(s-1) < D <= 6^s and A_k = 1 mod 3^(4q/5)" % k,
          6 ** (s - 1) < q * 3 ** q <= 6 ** s and (A[k] - 1) % 3 ** (4 * q // 5) == 0)
    info("counts 0..5 = %s" % (counts(dc),))
check("k=7 digit counts equal the W1-A1 published row (4969,5052,5111,5030,4989,5065)",
      counts(GAP[7]) == [4969, 5052, 5111, 5030, 4989, 5065])

# ======================================================================
print("== 2. longest repeated factor R_max(k) ==")
A2_EXCESS = {3: 1, 4: 2, 5: 2, 6: 3}
RMAX = {}
for k in range(KMIN, KMAX + 1):
    q = 5 ** k
    w = GAP[k]
    g = len(w)
    R, i1, i2 = rmax_bs(w)
    Rs = rmax_sam(w)
    RMAX[k] = (R, i1, i2)
    check("k=%d: R_max by binary search/set = R_max by suffix automaton (= %d)" % (k, R), R == Rs)
    check("k=%d: witness occurrences equal and distinct (i=%d, i'=%d)" % (k, i1, i2),
          i1 != i2 and w[i1:i1 + R] == w[i2:i2 + R])
    check("k=%d: no repeat of length R_max+1" % k, has_repeat(bytes(w), R + 1) is None)
    if k <= 5:
        rb = runs(w, g - 1)
        check("k=%d: R_max = max_d run_d over all d (brute force)" % k, max(rb[1:]) == R)
    rr = runs(w, R + 1)
    excess = max(rr[d] - d for d in range(1, R + 2))
    squares = [rr[d] + d for d in range(1, R + 2) if rr[d] >= d]
    lsq = max(squares) if squares else 0
    if k in A2_EXCESS:
        check("k=%d: A2 excess max_d(run_d - d) = %d reproduces the W1-A2 table" % (k, excess),
              excess == A2_EXCESS[k])
    t6 = ceil_log6(g)
    info("R_max=%d  R_max/g=%s  R_max/q=%s  2*ceil(log6 g)=%d  E(k)=%d  L_sq(k)=%d  witness d=%d at shift n=%d"
         % (R, Fraction(R, g), Fraction(R, q), 2 * t6, excess, lsq, i2 - i1, s_of(k) + i1))
    check("k=%d: R_max <= 2*ceil(log6 g) + 2 (finite measurement)" % k, R <= 2 * t6 + 2)

# ======================================================================
print("== 3. three-dimensional S-unit vector at the witness ==")
for k in range(KMIN, KMAX + 1):
    q = 5 ** k
    s = s_of(k)
    R, i1, i2 = RMAX[k]
    n = s + i1
    d = i2 - i1
    ell = R
    e = q - n
    h = 6 ** d - 1
    t3 = 3 ** e
    num = h * 2 ** n
    u = (2 * num + t3) // (2 * t3)
    x1, x2, x3 = t3 * u, 2 ** (n + d) * 3 ** d, 2 ** n
    L1 = x1 - x2 + x3
    check("k=%d: n+d+l <= q, e = q-n >= 1, n >= q/5" % k, n + d + ell <= q and e >= 1 and 5 * n >= q)
    check("k=%d: 3^e | A_k - 1, so q 6^n P_k = S = 2^n/3^e mod 1" % k, (A[k] - 1) % t3 == 0)
    check("k=%d: S >= q, i.e. 2^n >= q 3^e" % k, 2 ** n >= q * t3)
    check("k=%d: L1 = x1 - x2 + x3 = 3^e u - (6^d-1) 2^n" % k, L1 == t3 * u - num)
    check("k=%d: digit repeat gives |u - (6^d-1)S| < q 6^-l  (|L1| 6^l < q 3^e)" % k,
          abs(L1) * 6 ** ell < q * t3)
    prod = Fraction(abs(L1) * x2 * x3, 1)
    for p in (2, 3):
        for xv in (x1, x2, x3):
            prod = prod * Fraction(1, p ** v_p(xv, p))
    target = Fraction(abs(L1), t3) * Fraction(1, 2 ** v_p(u, 2) * 3 ** v_p(u, 3))
    check("k=%d: local product over {inf,2,3} = |u-hS| 2^-v2(u) 3^-v3(u) (no 6^d factor)" % k,
          u >= 1 and prod == target and prod <= Fraction(abs(L1), t3))
    prod2 = Fraction(abs(t3 * u - h * x3) * x3, 1) * Fraction(1, 2 ** v_p(t3 * u, 2) * 2 ** n) \
        * Fraction(1, 3 ** v_p(t3 * u, 3))
    check("k=%d: fixed-d 2-D product (forms X-hY, Y on (3^e u, 2^n)) equals the same value" % k, prod2 == target)
    ok = True
    for a in range(-3, 4):
        for b in range(-3, 4):
            for c in range(-3, 4):
                if a * x1 + b * x2 + c * x3 != a * L1 + 2 ** n * ((a + b) * 6 ** d + (c - a)):
                    ok = False
    check("k=%d: plane identity a x1 + b x2 + c x3 = a L1 + 2^n((a+b)6^d + c - a) on a 7^3 grid" % k, ok)
    check("k=%d: L1 != 0 since 3 | 3^e u but 3 does not divide (6^d-1) 2^n" % k, L1 != 0 and num % 3 != 0)
    check("k=%d: fixed-d plane x2 - 6^d x3 = 0 contains the vector (the a=0 degeneracy)" % k,
          x2 - 6 ** d * x3 == 0)
    H = max(x1, x2, x3)
    info("k=%d: n=%d d=%d l=%d e=%d; floor log6(1/product)=%d, floor log6 H=%d"
         % (k, n, d, ell, e, floor_log6_frac(Fraction(prod.denominator, prod.numerator)), floor_log6_frac(Fraction(H))))

# ======================================================================
print("== 4. gap vs following cleared window ==")
CLEARED = {}
for k in range(KMIN, KMAX + 1):
    q = 5 ** k
    m5 = 5 ** k
    dk1 = 5 ** (k + 1) * 3 ** (5 ** (k + 1))
    nend = q
    lo, hi = q, 4 * q
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if 12 * 6 ** mid * m5 < dk1:
            lo = mid
        else:
            hi = mid - 1
    nend = lo
    r = (2 ** q * A[k]) % m5
    cw = []
    for _ in range(q, nend + 1):
        cw.append((6 * r) // m5)
        r = (6 * r) % m5
    CLEARED[k] = cw
    sk1 = s_of(k + 1)
    check("k=%d: guard 12*6^n*5^k < d_{k+1} up to n=%d, s_{k+1}=%d" % (k, nend, sk1),
          nend + 10 >= sk1 and 12 * 6 ** nend * m5 < dk1)
    if k <= 5:
        ref = digits_loop(k + 1, A[k + 1], q, nend + 1)
        check("k=%d: cleared-window digits = digits of P_{k+1} (independent loop)" % k, ref == cw)
    L, j1, j2 = lcf(GAP[k], cw)
    info("k=%d: cleared window [q, %d] length %d; longest common factor with gap = %d (gap idx %d, window idx %d)"
         % (k, nend, len(cw), L, j1, j2))
    check("k=%d: gap/cleared longest common factor <= 2*ceil(log6 g)+2 (finite measurement)" % k,
          L <= 2 * ceil_log6(len(GAP[k])) + 2)

# ======================================================================
print("== 5. negative controls ==")
for k in range(KMIN, KMAX + 1):
    cw = CLEARED[k]
    per = 5 ** (k - 1)
    check("k=%d: cleared window has period 5^(k-1) = %d" % (k, per),
          all(cw[i] == cw[i + per] for i in range(len(cw) - per)))
    Rc = rmax_bs(cw)[0]
    check("k=%d: cleared window R_max = %d >= len - 5^(k-1) = %d (macroscopic repeats where e <= 0)"
          % (k, Rc, len(cw) - per), Rc >= len(cw) - per)
for k in (4, 5, 6):
    q = 5 ** k
    s = s_of(k)
    pre = digits_loop(k, A[k], q // 5, s)
    Rp = rmax_bs(pre)[0]
    check("k=%d: pre-gap region [q/5, s_k) (S < q) has R_max = %d >= (s_k - q/5)/2 = %d"
          % (k, Rp, (s - q // 5) // 2), 2 * Rp >= s - q // 5)
for k in (5, 6, 7):
    w = list(GAP[k])
    B = len(w) // 10
    w2 = w[:]
    w2[B + 7:2 * B + 7] = w[:B]
    check("k=%d: planted repeat of length %d detected by both algorithms" % (k, B),
          rmax_bs(w2)[0] >= B and rmax_sam(w2) >= B)
seed = 12345
ok_bs = True
ok_sam = True
for trial in range(60):
    seed = (1103515245 * seed + 12345) % 2 ** 31
    ln = 2 + seed % 150
    alph = 2 + (seed >> 8) % 5
    w = []
    for _ in range(ln):
        seed = (1103515245 * seed + 12345) % 2 ** 31
        w.append((seed >> 16) % alph)
    brute = max(runs(w, ln - 1)[1:]) if ln >= 2 else 0
    if rmax_bs(w)[0] != brute:
        ok_bs = False
    if rmax_sam(w) != brute:
        ok_sam = False
check("60 pseudo-random words: binary search = brute force", ok_bs)
check("60 pseudo-random words: suffix automaton = brute force", ok_sam)
check("periodic control: (012345)^50 has R_max = 300 - 6", rmax_bs([0, 1, 2, 3, 4, 5] * 50)[0] == 294)

# ======================================================================
print("== 6. matched models ==")


def build_model(k, r0, skel):
    """Matched model with skeleton c_j = skel(j) for j > r0 (j counted from the right).

    Returns (digits in reading order, A', ok_conditions)."""
    q = 5 ** k
    g = q - s_of(k)
    xi = XI[k]
    m2 = 2 ** g
    X = xi % m2
    t3 = 1
    digs_r = []
    for j in range(1, g + 1):
        if j <= r0:
            dj = (xi // p6(j - 1)) % 6
        else:
            dj = (X & 1) + 2 * skel(j)
        digs_r.append(dj)
        X = ((X - dj * t3) >> 1) % (m2 >> j) if j < g else 0
        t3 = (3 * t3) % m2
    digs = digs_r[::-1]
    xp = from_base6(digs)
    diff = xp - xi
    ok = diff % m2 == 0 and diff % 3 ** r0 == 0 and 0 <= xp < p6(g)
    mod = 3 ** (g - r0)
    z = (((diff // 3 ** r0) % mod) * pow(2 ** q % mod, -1, mod)) % mod
    ap = A[k] + 3 ** r0 * 5 ** k * z
    return digs, ap, ok


for k in range(KMIN, KMAX + 1):
    q = 5 ** k
    g = q - s_of(k)
    m0 = 1
    while 2 ** m0 < g:
        m0 += 1
    cyc = de_bruijn_binary(m0)
    lin = cyc + cyc[:m0 - 1]
    wins = set(tuple(lin[i:i + m0]) for i in range(len(cyc)))
    check("k=%d: binary de Bruijn sequence of order m0=%d: 2^m0 distinct windows, covers the free region"
          % (k, m0), len(cyc) == 2 ** m0 and len(wins) == 2 ** m0 and len(lin) >= g - R0)
    models = [
        ("TM01", lambda j: thue_morse(j), (4, 5)),
        ("TM12", lambda j: 1 + thue_morse(j), (0, 1)),
        ("TM02", lambda j: 2 * thue_morse(j), (2, 3)),
        ("DB01", lambda j, L=lin, G=g: L[G - j], (4, 5)),
        ("DB12", lambda j, L=lin, G=g: 1 + L[G - j], (0, 1)),
        ("DB02", lambda j, L=lin, G=g: 2 * L[G - j], (2, 3)),
        ("C0", lambda j: 0, (2, 3, 4, 5)),
    ]
    for name, sk, omit in models:
        digs, ap, ok = build_model(k, R0, sk)
        free = digs[: g - R0]
        closed = gap_closed(k, ap)[0]
        cond = (ok and ap % (5 ** k * 3 ** R0) == A[k] % (5 ** k * 3 ** R0)
                and closed == digs and digs[g - R0:] == GAP[k][g - R0:]
                and all(x not in omit for x in free))
        if k <= 5:
            cond = cond and digits_loop(k, ap, s_of(k), q) == digs
        Rm, mi1, mi2 = rmax_bs(digs)
        skel_read = [x // 2 for x in free]
        Rsk = rmax_bs(skel_read)[0]
        check("k=%d %s: matched (2-adic, 3^r0, 5^k, last r0 digits), digits of A'/D, omits %s"
              % (k, name, omit), cond)
        if name.startswith("DB"):
            check("k=%d %s: proved bound R_max(model) <= m0 + r0 - 1 = %d (measured %d)"
                  % (k, name, m0 + R0 - 1, Rm), Rm <= m0 + R0 - 1)
        info("k=%d %s: R_max(digits)=%d  R_max(skeleton)=%d  counts=%s" % (k, name, Rm, Rsk, counts(free)))
        if name == "TM01" and k == KMAX:
            check("k=%d TM01: skeleton has a macroscopic repeat (R_max(skeleton) >= g/8) but the digits"
                  " do not (1000 R_max(digits) < g): the forced parity layer breaks skeleton repeats" % k,
                  8 * Rsk >= g and 1000 * Rm < g)

# ======================================================================
print("== 7. cross-level dictionary ==")
for k in range(2, KMAX):
    q = 5 ** k
    g = q - s_of(k)
    g1 = 5 * q - s_of(k + 1)
    xi_k = ((2 ** q * A[k]) // q) % p6(g)
    xi_k1 = ((2 ** (5 * q) * A[k + 1]) // (5 * q)) % p6(g1)
    rho_k = (2 ** q * A[k]) % q
    rho_k1 = (2 ** (5 * q) * A[k + 1]) % (5 * q)
    M = p6(g)
    check("k=%d: rho_k = -2^(q-2) mod q, 2^(4q) = 1 mod 5q, rho_{k+1} = rho_k mod q" % k,
          (rho_k + pow(2, q - 2, q)) % q == 0 and pow(2, 4 * q, 5 * q) == 1 and (rho_k1 - rho_k) % q == 0)
    check("k=%d: q xi_k + rho_k = 2^q mod 6^g" % k, (q * xi_k + rho_k - pow(2, q, M)) % M == 0)
    rhs = ((pow(q * xi_k + rho_k, 5, M) - rho_k1) * pow(5 * q, -1, M)) % M
    check("k=%d: xi_{k+1} = ((q xi_k + rho_k)^5 - rho_{k+1}) (5q)^-1 mod 6^{g_k}" % k, xi_k1 % M == rhs)
    if k >= KMIN:
        term = base6_digits(xi_k1 % M, g)
        info("k=%d: counts(gap k)=%s  counts(last g_k digits of gap k+1)=%s" % (k, counts(GAP[k]), counts(term)))
        rev = base6_digits(xi_k, g)[::-1]
        xs = from_base6(rev)
        img = base6_digits(((pow(q * xs + rho_k, 5, M) - rho_k1) * pow(5 * q, -1, M)) % M, g)
        check("k=%d: control: digit reversal keeps counts but Phi changes the image counts" % k,
              counts(rev) == counts(GAP[k]) and counts(img) != counts(term))
ok_bij = True
ok_iso = True
for j in range(1, 9):
    mod = 3 ** j
    units = [y for y in range(mod) if y % 3 != 0]
    if sorted(pow(y, 5, mod) for y in units) != units:
        ok_bij = False
    for y1 in units[:40]:
        for y2 in units[:40]:
            if y1 != y2 and (y1 - y2) % 3 == 0:
                if min(v_p(pow(y1, 5) - pow(y2, 5), 3), j) != min(v_p(y1 - y2, 3), j):
                    ok_iso = False
check("y -> y^5 permutes the units mod 3^j, j <= 8", ok_bij)
check("y -> y^5 preserves v_3(y1 - y2) on each unit class mod 3 (sample)", ok_iso)

# ======================================================================
npass = sum(1 for _, c in RESULTS if c)
print("== summary: %d / %d checks passed ==" % (npass, len(RESULTS)))
sys.exit(0 if npass == len(RESULTS) else 1)
