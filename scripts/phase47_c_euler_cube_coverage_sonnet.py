#!/usr/bin/env python3
"""Phase 47 Lane C: growing-word coverage U(N) for Euler's cube E_2^3.

E_2^3 = sum_{n>=0} (-1)^n (2n+1) 2^{-T_n}   (Jacobi; External input).
U(N) = largest L with every binary word of length L inside the first N digits.

Integer arithmetic only: no floats, no assert statements (check() records
failures and sets a nonzero exit status), so the run is identical under
`python` and `python -O`.  Usage:  python scripts/phase47_c_euler_cube_coverage_sonnet.py
"""
import sys
from math import isqrt

FAILS = []
NCHECK = [0]


def check(name, cond):
    NCHECK[0] += 1
    if not cond:
        FAILS.append(name)
        print("FAIL:", name)


def tri(n):
    return n * (n + 1) // 2


def A(n):
    """Effective signed coefficient: 2n (n even), -(2n+1) (n odd)."""
    return 2 * n if n % 2 == 0 else -(2 * n + 1)


def Araw(n):
    """Negative control: omit the alternating-tail carry."""
    return (2 * n + 1) if n % 2 == 0 else -(2 * n + 1)


def bitlen(x):
    return x.bit_length()


def T_nmin(L):
    """Closed form candidate T_{2^L-10} - 2."""
    n = (1 << L) - 10
    return tri(n) - 2


# ---------------------------------------------------------------- digits
def formula_digits(N, b=2, coef=A):
    """Digit list of E_b^3 from the block formula; block 1 is one digit."""
    out = []
    n = 1
    while len(out) < N:
        a = coef(n) % (b ** n)
        if n == 1 and b == 2:
            a = 0  # the alternating-tail bound fails at n = 1 in base 2; d_1 = 0
        d = []
        for _ in range(n):
            d.append(a % b)
            a //= b
        d.reverse()
        out.extend(d)
        n += 1
    return out[:N]


def bracket_digits(N, b=2):
    """Independent exact digits: floor(b^N x) from consecutive alternating
    partial sums X_K / b^{T_K}; the value lies strictly between S_K and S_{K+1}."""
    K = 2
    while tri(K) < N + 64:
        K += 1
    X = 1
    xs = {}
    for k in range(1, K + 2):
        X = X * (b ** k) + (-1) ** k * (2 * k + 1)
        xs[k] = X
    a = xs[K] // (b ** (tri(K) - N))
    c = xs[K + 1] // (b ** (tri(K + 1) - N))
    if a != c:
        raise RuntimeError("bracket does not determine the digits")
    d = []
    for _ in range(N):
        d.append(a % b)
        a //= b
    d.reverse()
    return d


def bracket_digits_binary_string(N):
    """Fast path for b = 2: string of N bits (bit shifts instead of division)."""
    K = 2
    while tri(K) < N + 64:
        K += 1
    X = 1
    xs = {}
    for k in range(1, K + 2):
        X = (X << k) + (-1) ** k * (2 * k + 1)
        xs[k] = X
    a = xs[K] >> (tri(K) - N)
    c = xs[K + 1] >> (tri(K + 1) - N)
    if a != c:
        raise RuntimeError("bracket does not determine the digits")
    return format(a, "0%db" % N)


# ----------------------------------------------- structured exact N_min(L)
def tail_digits(n, k):
    """Integer of the last k digits ending at position T_{n-1}, or -1 if fewer exist."""
    val = 0
    got = 0
    m = n - 1
    while got < k and m >= 1:
        t = min(k - got, m)
        piece = 0 if m == 1 else (A(m) & ((1 << t) - 1))
        val += piece << got
        got += t
        m -= 1
    if got < k:
        return -1
    return val


def head_digits(n, s):
    """First s digits of block n (s <= n)."""
    if n == 1:
        return 0
    return (A(n) >> (n - s)) & ((1 << s) - 1)


def nmin_struct(L, targets=()):
    """Exact N_min(L) and first end of selected target words, using only the
    block formula (valid for n >= 2) and explicit seams.  Ends are scanned in
    increasing order inside each block."""
    seen = bytearray(1 << L)
    cnt = 0
    first = {}
    tset = set(targets)
    full = 1 << L
    n = 1
    mask = full - 1
    while True:
        base = tri(n - 1)
        events = []
        for s in range(1, min(L - 1, n) + 1):
            if base + s < L:
                continue
            tl = tail_digits(n, L - s)
            if tl < 0:
                continue
            events.append((base + s, (tl << s) | head_digits(n, s)))
        if n >= L:
            if n == 1:
                events.append((1, 0))
            else:
                ell = bitlen(2 * n)
                const = 0 if n % 2 == 0 else mask
                hmax = n - L
                if hmax >= ell:
                    events.append((tri(n) - hmax, const))
                    hmax = ell - 1
                for h in range(hmax, -1, -1):
                    events.append((tri(n) - h, (A(n) >> h) & mask))
        for J, c in events:
            if not seen[c]:
                seen[c] = 1
                cnt += 1
                if c in tset and c not in first:
                    first[c] = J
                if cnt == full:
                    return J, first
            elif c in tset and c not in first:
                first[c] = J
        n += 1


def hard_word(L, r):
    """Code of w_{L,r} = 0 1^{L-2-r} 0 1^r  =  2^{L-1} - 2^r - 1."""
    return (1 << (L - 1)) - (1 << r) - 1


def type_a_bad(L, r):
    """Is w_{L,r} produced by a leading-run seam at an odd block n with
    n - bitlen(2n) = L-2-r and bin(2n) starting with 1 0^r ?"""
    a = L - 2 - r
    for n in range(max(3, a), a + 80):
        if n % 2 == 1 and n - bitlen(2 * n) == a:
            ell = bitlen(2 * n)
            if ell >= r + 1 and (2 * n) >> (ell - r - 1) == (1 << r):
                return n
    return 0


# ---------------------------------------------------------------- cover rep
def g_of(L):
    g = 0
    while (1 << (g + 1)) < L + g + 4:
        g += 1
    return g


def ceil_div(a, b):
    return -((-a) // b)


def rep(v, L):
    """Explicit hit of the word with code v: returns (kind, n, h_or_s)."""
    top = 1 << (L - 1)
    full = 1 << L
    va = ceil_div(L + 2, 2)
    tb = ceil_div(L + 1, 2)
    g = g_of(L)
    if v < va:
        i = (v + 1) * (1 << g) - 1
        return ("int", 2 * i, g + 2)
    if v <= top - 6:
        return ("int", 2 * v, 2)
    if v <= top + 4:
        d = v - top
        if d == -5:
            return ("int", full - 10, 2)
        if d == -1:
            return ("seamS1", 2 * L + 1, L - 1)
        if d == 3:
            return ("seamS2", (1 << (L - 4)) + 1, 2)
        if v % 2 == 0:
            return ("int", v, 1)
        return ("int", (full - v - 1) // 2, 0)
    t = full - 1 - v
    if t >= tb:
        return ("int", 2 * t + 1, 2)
    i = (t + 1) * (1 << g) - 1
    return ("int", 2 * i + 1, g + 2)


def rep_check(v, L):
    kind, n, x = rep(v, L)
    full = 1 << L
    mask = full - 1
    if kind == "int":
        h = x
        if n < 2 or n < L + h:
            return False
        if (A(n) >> h) & mask != v:
            return False
        if v == (1 << (L - 1)) - 5:
            return n == full - 10
        return n <= full - 11
    s = x
    if kind == "seamS1":
        s = L - 1
    else:
        s = 2
    if n < s or n < 2 or n > full - 11:
        return False
    tl = tail_digits(n, L - s)
    if tl < 0:
        return False
    return ((tl << s) | head_digits(n, s)) == v


# ------------------------------------------------------------------ main
def main():
    print("Phase 47 Lane C: coverage U(N) of E_2^3")

    # 1. Jacobi identity, finite q-expansion check (External input, finite instance)
    m = 600
    poly = [0] * (m + 1)
    poly[0] = 1
    for k in range(1, m + 1):
        for _ in range(3):
            for i in range(m, k - 1, -1):
                poly[i] -= poly[i - k]
    jac = [0] * (m + 1)
    n = 0
    while tri(n) <= m:
        jac[tri(n)] = (-1) ** n * (2 * n + 1)
        n += 1
    check("jacobi_q_expansion_to_%d" % m, poly == jac)

    # 2. independent digits vs block formula
    NB = 1 << 21
    sdig = bracket_digits_binary_string(NB)
    fdig = "".join(str(d) for d in formula_digits(NB))
    check("formula_digits_equal_bracket_digits_2^21", sdig == fdig)
    print("first 64 digits:", sdig[:64])
    for b in (3, 4, 10):
        nb = 20000
        check("formula_digits_base_%d" % b, bracket_digits(nb, b) == formula_digits(nb, b))

    # negative control: omit the carry
    wrong = formula_digits(NB, 2, Araw)
    wrongs = "".join(str(d) for d in wrong)
    first_bad = -1
    for i in range(NB):
        if wrongs[i] != sdig[i]:
            first_bad = i + 1
            break
    nbad = sum(1 for i in range(0, 40000) if wrongs[i] != sdig[i])
    check("carry_omitted_control_differs", first_bad > 0)
    print("negative control (A_n=2n+1 for even n): first wrong digit", first_bad,
          "wrong digits among first 40000:", nbad)

    # 3. brute-force N_min(L) on the independent digits
    Lmax = 12
    seen = [bytearray(1 << L) for L in range(Lmax + 1)]
    cnt = [0] * (Lmax + 1)
    nm = [None] * (Lmax + 1)
    mskall = (1 << Lmax) - 1
    w = 0
    active = list(range(1, Lmax + 1))
    for j in range(NB):
        w = ((w << 1) | (1 if sdig[j] == "1" else 0)) & mskall
        pos = j + 1
        for L in active:
            if pos >= L:
                c = w & ((1 << L) - 1)
                sl = seen[L]
                if not sl[c]:
                    sl[c] = 1
                    cnt[L] += 1
                    if cnt[L] == (1 << L):
                        nm[L] = pos
        if pos % 4096 == 0:
            active = [L for L in active if nm[L] is None]
    print("brute-force N_min(L) on 2^21 independent digits:")
    for L in range(1, Lmax + 1):
        print("  L=%2d  N_min=%s  distinct=%d/%d" % (L, nm[L], cnt[L], 1 << L))
    check("L12_not_covered_in_2^21", nm[12] is None)

    # 4. structured exact N_min(L) and closed form
    print("structured exact N_min(L) vs closed form T_{2^L-10}-2:")
    nstruct = {}
    exc_found = []
    for L in range(1, 19):
        tg = [hard_word(L, 2), hard_word(L, 3)] if L >= 5 else []
        J, first = nmin_struct(L, tg)
        nstruct[L] = J
        if L <= 11:
            check("struct_equals_brute_L%d" % L, nm[L] == J)
        if L >= 5:
            closed = T_nmin(L)
            eq = (J == closed)
            if not eq:
                exc_found.append(L)
            lo = tri((1 << L) - 18) - 2
            check("sandwich_L%d" % L, lo <= J <= closed)
            f2 = first.get(hard_word(L, 2))
            pred_first = tri(2 * hard_word(L, 2)) - 2
            bad2 = type_a_bad(L, 2)
            if bad2 == 0:
                check("w_L2_first_at_T_{2v}-2_L%d" % L, f2 == pred_first)
            else:
                check("w_L2_seam_early_L%d" % L, f2 is not None and f2 < pred_first)
            print("  L=%2d  N_min=%d  closed=%d  equal=%s  w_{L,2}: first=%s  type-A n=%d"
                  % (L, J, closed, eq, f2, bad2))
        else:
            print("  L=%2d  N_min=%d" % (L, J))
    print("L in 5..18 with N_min != T_{2^L-10}-2:", exc_found)
    for L in range(5, 19):
        eq = (nstruct[L] == T_nmin(L))
        check("exceptional_iff_typeA_L%d" % L, eq == (type_a_bad(L, 2) == 0))

    # 5. covering representation lemma
    okrange = 0
    for L in range(5, 17):
        good = True
        for v in range(1 << L):
            if L >= 8 and not rep_check(v, L):
                good = False
                break
        if L >= 8:
            check("cover_rep_all_words_L%d" % L, good)
            okrange += 1
    for L in range(17, 64):
        full = 1 << L
        sample = list(range(0, 4 * L)) + list(range(full - 4 * L, full))
        top = 1 << (L - 1)
        sample += list(range(top - 30, top + 30))
        va = ceil_div(L + 2, 2)
        tb = ceil_div(L + 1, 2)
        sample += list(range(va - 3, va + 3)) + list(range(full - tb - 3, full - tb + 3))
        good = all(rep_check(v, L) for v in sample if 0 <= v < full)
        check("cover_rep_regions_L%d" % L, good)

    # 6. necessity: all interior hits of w_{L,r}
    for L in range(5, 17):
        for r in (2, 3):
            v = hard_word(L, r)
            mask = (1 << L) - 1
            hits = []
            for n in range(max(2, L), (1 << L) + 40):
                hmx = min(n - L, L + 3)
                for h in range(0, hmx + 1):
                    if (A(n) >> h) & mask == v:
                        hits.append((n, h))
                # constant-region h are 0^L or 1^L, never v
            nmn = min(hits)[0] if hits else None
            check("interior_min_n_L%d_r%d" % (L, r), nmn == (1 << L) - (1 << (r + 1)) - 2)
            check("interior_first_hit_h2_L%d_r%d" % (L, r), min(hits) == ((1 << L) - (1 << (r + 1)) - 2, 2))
            check("interior_hits_even_n_h2_or_odd_big_L%d_r%d" % (L, r),
                  all((n % 2 == 0 and h == 2) or (n % 2 == 1 and h == 2 and n > (1 << L)) or n > 2 * v for n, h in hits))
    # at least one of r=2,3 not type A, L from 16 to 20000
    allgood = True
    exc_list = []
    for L in range(16, 20001):
        b2 = type_a_bad(L, 2)
        b3 = type_a_bad(L, 3)
        if b2:
            exc_list.append(L)
        if b2 and b3:
            allgood = False
    check("not_both_r2_r3_bad_16_to_20000", allgood)
    print("L in 16..300 with w_{L,2} seam-covered (type A):",
          [L for L in exc_list if L <= 300])

    # 7. run structure lemma on actual digits
    pos = 1
    runs_ok = True
    blockstart = {}
    n = 1
    while tri(n) <= NB - 1:
        blockstart[n] = tri(n - 1)
        n += 1
    nb_max = n - 1
    for n in range(5, min(nb_max, 1500)):
        s0 = tri(n - 1)
        blk = sdig[s0:s0 + n]
        ell = bitlen(2 * n)
        if n % 2 == 0:
            exp = "0" * (n - ell) + format(2 * n, "b")
        else:
            exp = "1" * (n - ell) + format((~(2 * n)) & ((1 << ell) - 1), "0%db" % ell)
        if blk != exp:
            runs_ok = False
        if n % 2 == 1:
            # leading run is maximal on the left (previous digit 0) and exactly n-ell long
            if sdig[s0 - 1] != "0":
                runs_ok = False
            tail = blk[n - ell:]
            inner = max(len(x) for x in tail.split("0"))
            if inner > ell - 2:
                runs_ok = False
    check("block_run_structure_5_to_1499", runs_ok)

    # 8. capacity route (prefix 10, suffix 101/110): inequality and exact counts
    capok = True
    for L in range(4, 10):
        lo = 1 << (L - 1)
        hi = 3 << (L - 2)
        for n in range(max(2, L), 700):
            for h in range(0, n - L + 1):
                c = (A(n) >> h) & ((1 << L) - 1)
                if lo <= c < hi:
                    if n % 2 == 0:
                        okh = (1 << (h + L - 2)) <= n
                    else:
                        okh = (1 << (h + L - 2)) <= 2 * n
                    if not okh:
                        capok = False
    check("prefix10_interior_inequality", capok)
    # seam-free suffixes: every seam end with n>=n0 avoids suffix 101 and 110
    seamok = True
    for L in range(6, 13):
        n0 = L + 8
        for n in range(n0, 600):
            if 2 * n + 1 > (1 << (n - L + 1)):
                continue
            for s in range(1, L):
                tl = tail_digits(n, L - s)
                c = (tl << s) | head_digits(n, s)
                if c & 7 in (5, 6):
                    seamok = False
    check("seam_words_avoid_suffix_101_110", seamok)
    # cover position of S_L = {prefix 10, suffix 101 or 110}
    print("cover position of S_L (prefix 10, suffix 101/110) on the independent digits:")
    for L in range(5, 12):
        S = set()
        for v in range(1 << L):
            if (v >> (L - 2)) == 2 and (v & 7) in (5, 6):
                S.add(v)
        got = set()
        wv = 0
        done = None
        mk = (1 << L) - 1
        for j in range(NB):
            wv = ((wv << 1) | (1 if sdig[j] == "1" else 0)) & mk
            if j + 1 >= L and wv in S:
                got.add(wv)
                if len(got) == len(S):
                    done = j + 1
                    break
        print("  L=%2d |S_L|=%4d  covered at N=%s   (N_min=%s)" % (L, len(S), done, nm[L]))

    # 9. exact table and sandwich for U(N)
    print("U(N) at N = 2^k (from exact N_min):")
    nmin_all = dict(nstruct)
    row = []
    for k in range(3, 41):
        N = 1 << k
        u = 0
        for L in sorted(nmin_all):
            if nmin_all[L] <= N:
                u = L
        # beyond L=18 use the sandwich bounds
        if u == 18:
            while True:
                Ln = u + 1
                if tri((1 << Ln) - 10) - 2 <= N:
                    u = Ln
                else:
                    break
        row.append((k, u))
    print("  ", row)
    for L in range(5, 19):
        N = nstruct[L]
        mp = (isqrt(8 * (N + 2) + 1) - 1) // 2
        lo = (mp + 10).bit_length() - 1
        hi = (mp + 18).bit_length() - 1
        check("U_sandwich_at_Nmin_L%d" % L, lo <= L <= hi)
        # integer form of -1/2 < U - (1/2)log2 N < 1/2 + eps
        check("U_upper_integer_L%d" % L, nstruct[L] < (1 << (2 * L + 1)))
        check("U_lower_integer_L%d" % L, nstruct[L] >= tri((1 << L) - 18) - 2)
    # all N in [251, 2^21]: sandwich at every N via monotone nmin
    mism = 0
    Ls = [L for L in range(5, 12)]
    Lcur = 4
    for N in range(251, NB):
        while Lcur + 1 <= 11 and nm[Lcur + 1] <= N:
            Lcur += 1
        mp = (isqrt(8 * (N + 2) + 1) - 1) // 2
        lo = (mp + 10).bit_length() - 1
        hi = (mp + 18).bit_length() - 1
        if not (lo <= Lcur <= hi):
            mism += 1
    check("U_sandwich_every_N_251_to_2^21", mism == 0)

    # 10. generalizations and negative controls (finite measurements)
    print("N_min(L) for E_b^3, base b (finite measurements):")
    for b, Lm in ((3, 6), (4, 5)):
        dg = formula_digits(1 << 21, b)
        nmt = []
        seenb = [bytearray(b ** L) for L in range(Lm + 1)]
        cb = [0] * (Lm + 1)
        res = [None] * (Lm + 1)
        wb = 0
        Mb = b ** Lm
        for j, d in enumerate(dg, 1):
            wb = (wb * b + d) % Mb
            for L in range(1, Lm + 1):
                if res[L] is None and j >= L:
                    c = wb % (b ** L)
                    if not seenb[L][c]:
                        seenb[L][c] = 1
                        cb[L] += 1
                        if cb[L] == b ** L:
                            res[L] = j
        print("  b=%d:" % b, [(L, res[L]) for L in range(1, Lm + 1)])
    print("phase-restricted N_min (b=2, starts j = a mod r), r=2,3,4, L<=9:")
    dig = [1 if ch == "1" else 0 for ch in sdig]
    for r in (2, 3, 4):
        for a in range(r):
            Lm = 9
            seenp = [bytearray(1 << L) for L in range(Lm + 1)]
            cp = [0] * (Lm + 1)
            resp = [None] * (Lm + 1)
            wp = 0
            mk = (1 << Lm) - 1
            for j in range(NB):
                wp = ((wp << 1) | dig[j]) & mk
                pos = j + 1
                for L in range(1, Lm + 1):
                    if resp[L] is None and pos >= L and (pos - L) % r == a:
                        c = wp & ((1 << L) - 1)
                        if not seenp[L][c]:
                            seenp[L][c] = 1
                            cp[L] += 1
                            if cp[L] == (1 << L):
                                resp[L] = pos
            print("  r=%d a=%d:" % (r, a), [(L, resp[L]) for L in range(1, Lm + 1)])

    # negative control: E_2 itself (pentagonal series) is not disjunctive
    NE = 1 << 17
    K = 2
    pent = []
    k = 1
    while True:
        pm = k * (3 * k - 1) // 2
        pp = k * (3 * k + 1) // 2
        if pm > NE + 2000:
            break
        pent.append((pm, (-1) ** k))
        pent.append((pp, (-1) ** k))
        k += 1
    pent.sort()
    # exact bracket for E_2 = 1 + sum: use partial sums over sorted exponents
    maxe = pent[-1][0]
    big = 1 << (maxe + 8)
    # numerator over 2^(maxe+8): sum exact (tail beyond the cutoff is < 2^-(NE+60))
    num = big
    for e, sgn in pent:
        num += sgn * (1 << (maxe + 8 - e))
    e2digits = format(num >> (maxe + 8 - NE), "0%db" % NE)
    # num/big is within 2^{-(NE+60)} of E_2; reduce to the fractional part
    check("E2_starts_010", e2digits[:3] == "010")
    gf = "0100"
    jj = 1
    while len(gf) < NE:
        gf += "1" + "0" * (2 * jj) + "1" * (4 * jj) + "0" + "1" * (2 * jj + 1) + "0" * (4 * jj + 2)
        jj += 1
    check("E2_digits_equal_GF03_blocks", gf[:NE] == e2digits)
    wordset = {}
    for L in range(1, 8):
        S = set()
        for j in range(0, NE - L + 1):
            S.add(e2digits[j:j + L])
        wordset[L] = len(S)
    print("E_2 control: distinct binary words of length L in %d digits:" % NE, wordset)
    check("E2_not_covering_L5", wordset[5] < 32)
    miss4 = sorted(set(format(v, "04b") for v in range(16)) - set(e2digits[j:j + 4] for j in range(NE - 3)))
    print("E_2 missing 4-words:", miss4)

    print("checks run:", NCHECK[0], " failures:", len(FAILS))
    if FAILS:
        print("FAILED:", FAILS)
        sys.exit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
