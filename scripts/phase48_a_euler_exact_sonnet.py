#!/usr/bin/env python3
"""Phase 48 Lane W1-A: exact binary word-coverage classification for Euler's cube.

Kernel object: S = sum_{n>=0} (-1)^n (2n+1) 2^(-T_n), T_n = n(n+1) divided by 2
(Jacobi's triangular series, eulerCubeSum 2).  Identification of S with the
product E_2^3 is Jacobi's cube identity (External input); only a finite
coefficient check is done here.

Claim audited (L >= 5, M = 2^L):
    N_min(L) = T_{M-18} - 2   if L >= 6 and typeA(L, 2)
    N_min(L) = T_{M-10} - 2   otherwise.

Integer arithmetic only: no floats, no true division, no assert statements
(check() records failures and the exit status is nonzero on any failure), so the
run is identical under `python` and `python -O`.
Usage:  python scripts\\phase48_a_euler_exact_sonnet.py
"""
import sys

FAILS = []
NCHECK = [0]


def check(name, cond):
    NCHECK[0] += 1
    if not cond:
        FAILS.append(name)
        print("FAIL:", name)


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def tri(n):
    return n * (n + 1) // 2


def A(n):
    """Signed block coefficient: 2n for n even, -(2n+1) for n odd."""
    return 2 * n if n % 2 == 0 else -(2 * n + 1)


def hard_word(L, r):
    """Lean hardWord L r = 2^(L-1) - 2^r - 1."""
    return (1 << (L - 1)) - (1 << r) - 1


def type_a_witnesses(L, r, nmax=None):
    """All n with n odd, L-1 <= n, (2n) div 2^(n-(L-1)) = 2^r  (Lean def typeA)."""
    if nmax is None:
        nmax = 8 * L + 40
    return [n for n in range(L - 1, nmax + 1)
            if n % 2 == 1 and (2 * n) // (1 << (n - (L - 1))) == (1 << r)]


def type_a(L, r=2):
    return len(type_a_witnesses(L, r)) > 0


def exact_threshold(L):
    """Proposed exactThreshold L."""
    M = 1 << L
    if L >= 6 and type_a(L, 2):
        return tri(M - 18) - 2
    return tri(M - 10) - 2


def hard_target_end(L):
    """End position of the hard word at the proposed threshold, and the word."""
    M = 1 << L
    if L >= 6 and type_a(L, 2):
        return tri(M - 18) - 2, hard_word(L, 3)
    return tri(M - 10) - 2, hard_word(L, 2)


# ------------------------------------------------------------------ digits
def block_bits_string(n):
    """The n-bit two's complement digits of A(n), most significant first (n >= 2)."""
    return format(A(n) % (1 << n), "0%db" % n)


def formula_digit_string(minlen):
    """Digits d_1 d_2 ... of S: d_1 = 0, then blocks n >= 2 (block formula)."""
    parts = ["0"]
    total = 1
    n = 2
    while total < minlen:
        parts.append(block_bits_string(n))
        total += n
        n += 1
    return "".join(parts)


# ----------------------------------------------------- Section 1: Jacobi check
def jacobi_check(N):
    poly = [0] * (N + 1)
    poly[0] = 1
    for _ in range(3):
        for m in range(1, N + 1):
            for k in range(N, m - 1, -1):
                poly[k] -= poly[k - m]
    target = [0] * (N + 1)
    n = 0
    while tri(n) <= N:
        target[tri(n)] = (2 * n + 1) * (1 if n % 2 == 0 else -1)
        n += 1
    return poly == target


def section_jacobi():
    print("[1] Jacobi cube identity, finite coefficient check (External input, finite only)")
    check("jacobi q-series to q^600", jacobi_check(600))
    print("    prod (1-q^n)^3 = sum (-1)^n (2n+1) q^T_n  verified through q^600")


# --------------------------------------------- Section 2: independent digit check
def section_bracket_digits():
    print("[2] Block digit formula versus exact alternating-series brackets")
    K = 80
    SC = tri(K + 2)
    XK = 0
    for n in range(K + 1):
        XK += (1 if n % 2 == 0 else -1) * (2 * n + 1) * (1 << (SC - tri(n)))
    XK1 = XK + (1 if (K + 1) % 2 == 0 else -1) * (2 * (K + 1) + 1) * (1 << (SC - tri(K + 1)))
    dstr = formula_digit_string(3100)
    Jmax = 3000
    bad = 0
    straddle = 0
    for J in range(1, Jmax + 1):
        f1 = XK >> (SC - J)
        f2 = XK1 >> (SC - J)
        if f1 != f2:
            straddle += 1
            continue
        if (f1 & 1) != int(dstr[J - 1]):
            bad += 1
    check("bracket digits equal block digits (J <= 3000)", bad == 0 and straddle == 0)
    print("    digits 1..%d agree with brackets (mismatches %d, undecided %d)" % (Jmax, bad, straddle))
    print("    first digits:", dstr[:28])


# ------------------------------------------------------------ Section 3: engine
SENT = 1 << 62


def first_occurrences(L):
    """first[v] = least end position J (L <= J) of an occurrence of word v, exact.

    Blocks n <= L+1 are read from explicit digits.  For n >= L+2 every window ending
    in block n is either interior (end T_n - h, 0 <= h <= n-L, code floor(A_n div 2^h)
    mod 2^L; constant tail of h collapsed to its earliest end h = n-L) or a seam window
    (end T_{n-1}+s, 1 <= s <= L-1, last L-s bits of block n-1 then first s bits of block n).
    """
    M = 1 << L
    first = [SENT] * M
    remaining = [M]

    def upd(v, J):
        cur = first[v]
        if cur == SENT:
            remaining[0] -= 1
            first[v] = J
        elif J < cur:
            first[v] = J

    nS = L + 1
    dstr = formula_digit_string(tri(nS))
    dstr = dstr[:tri(nS)]
    code = 0
    mask = M - 1
    for J in range(1, len(dstr) + 1):
        code = ((code << 1) | (1 if dstr[J - 1] == "1" else 0)) & mask
        if J >= L:
            upd(code, J)
    n = nS + 1
    while remaining[0] > 0:
        An = A(n)
        Ap = A(n - 1)
        T = tri(n)
        hcap = (2 * n + 1).bit_length() + 1
        top = min(n - L, hcap)
        for h in range(0, top + 1):
            upd((An >> h) & mask, T - h)
        if n - L > top:
            upd((An >> (n - L)) & mask, T - (n - L))
        Tp = tri(n - 1)
        for s in range(1, L):
            c = ((Ap % (1 << (L - s))) << s) | ((An >> (n - s)) % (1 << s))
            upd(c, Tp + s)
        n += 1
        require(n < 4 * M + 100, "engine failed to cover all words, L=%d" % L)
    return first, n - 1


def brute_first(L, dstr, limit):
    """Independent first occurrences from explicit digits (rolling code)."""
    M = 1 << L
    mask = M - 1
    first = [SENT] * M
    code = 0
    for J in range(1, limit + 1):
        code = ((code << 1) | (1 if dstr[J - 1] == "1" else 0)) & mask
        if J >= L and first[code] == SENT:
            first[code] = J
    return first


def section_engine(Lmax_full, spot):
    print("[8] Exact first-occurrence engine; N_min(L) and missing word at N_min(L)-1")
    results = {}
    big = formula_digit_string(2100000)
    for L in list(range(5, Lmax_full + 1)) + list(spot):
        M = 1 << L
        first, lastblock = first_occurrences(L)
        mx = max(first)
        last_words = [v for v in range(M) if first[v] == mx]
        pred = exact_threshold(L)
        hard_end, hard_v = hard_target_end(L)
        ta = (L >= 6 and type_a(L, 2))
        check("N_min(%d) equals exactThreshold" % L, mx == pred)
        check("unique missing word at N_min(%d)-1" % L, last_words == [hard_v])
        check("hard word end equals threshold L=%d" % L, hard_end == pred)
        if ta:
            check("type-A L=%d: M//2-9 is the last word" % L, last_words == [(M >> 1) - 9])
            check("type-A L=%d: M//2-5 occurs earlier by a seam" % L, first[(M >> 1) - 5] < mx)
        else:
            check("ordinary L=%d: M//2-5 is the last word" % L, last_words == [(M >> 1) - 5])
            check("ordinary L=%d: M//2-9 occurs by T_{M-18}-2" % L,
                  first[(M >> 1) - 9] <= tri(M - 18) - 2)
        # every word occurs, and not later than the threshold
        check("all words covered by threshold L=%d" % L, max(first) <= pred)
        # prefix of length pred-1 omits exactly one word
        omitted = [v for v in range(M) if first[v] > pred - 1]
        check("exactly one word omitted at N_min-1, L=%d" % L, omitted == [hard_v])
        # independent brute force on explicit digits
        if L <= 11:
            bf = brute_first(L, big, pred)
            check("brute-force digits equal structured first[], L=%d" % L, bf == first)
        results[L] = (mx, hard_v, ta, lastblock)
    print("    L   N_min(L)         typeA  missing word at N_min-1   word")
    for L in sorted(results):
        mx, hv, ta, lb = results[L]
        print("   %2d  %-15d  %-5s  %-22d    %s" % (
            L, mx, "yes" if ta else "no", hv, format(hv, "0%db" % L)))
    return results


# ------------------------------------------------------- Section 4: typeA table
def section_type_a():
    print("[3] typeA(L, 2) for 5 <= L <= 40 (Lean definition), exclusion with r = 3")
    ta = []
    for L in range(5, 41):
        w2 = type_a_witnesses(L, 2)
        w3 = type_a_witnesses(L, 3)
        wide2 = type_a_witnesses(L, 2, 60 * L + 400)
        check("type-A witness search saturates, L=%d" % L, w2 == wide2)
        if w2:
            ta.append(L)
            check("witness bound n <= 2L-2, L=%d" % L, all(n <= 2 * L - 2 for n in w2))
            check("witness unique, L=%d" % L, len(w2) == 1)
        if L >= 6:
            check("typeA 2 and typeA 3 exclusive, L=%d" % L, not (w2 and w3))
    check("typeA list below 41", ta == [8, 15, 17, 30, 32, 34, 36])
    print("    typeA(L,2) holds exactly for L in", ta)
    print("    witnesses n:", [(L, type_a_witnesses(L, 2)[0]) for L in ta])
    print("    typeA(L,3) holds for L in",
          [L for L in range(6, 41) if type_a(L, 3)])
    print("    typeA(L,2) is False for L = 5,6,7:", [type_a(L, 2) for L in (5, 6, 7)])
    # equivalent length form: L = n - bitlen(2n) + 4 with top bits 100
    for L in ta:
        n = type_a_witnesses(L, 2)[0]
        l_n = (2 * n).bit_length()
        top = format(2 * n, "b")[:3]
        check("length form L = n - l_n + 4, top bits 100, L=%d" % L,
              L == n - l_n + 4 and top == "100")


# --------------------------------------------------- Section 5: witness table
def code_interior(L, n, h):
    return (A(n) >> h) % (1 << L)


def code_seam(L, n, s):
    return ((A(n - 1) % (1 << (L - s))) << s) | ((A(n) >> (n - s)) % (1 << s))


def witness(L, v, mode, tn):
    """Return ('int', n, h) or ('seam', n, s) or None.

    mode 'A': type-A deadline T_{M-18}-2 (tn is the type-A seam block, or None).
    mode 'O': ordinary deadline T_{M-10}-2.
    """
    M = 1 << L
    half = M >> 1
    P = M >> 4
    g = (L >> 1) - 1
    Pg = 1 << g
    cut = 9 if mode == "A" else 5
    if 2 * v < L + 2:
        i = (v + 1) * Pg - 1
        return ("int", 2 * i, g + 2)
    t = M - 1 - v
    if 2 * t + 1 < L + 2:
        i = (t + 1) * Pg - 1
        return ("int", 2 * i + 1, g + 2)
    if v + cut <= half:
        return ("int", 2 * v, 2)
    if v >= half + cut:
        return ("int", 2 * t + 1, 2)
    d = v - half
    if d % 2 == 0:
        return ("int", v, 1)
    if d % 4 == 1:
        return ("int", (M - 1 - v) // 2, 0)
    if d == -1:
        return ("seam", 2 * L + 1, L - 1)
    if d == 3:
        return ("seam", P + 1, 2)
    if mode == "A" and d == -5:
        if tn is None:
            return None
        return ("seam", tn, L - 1)
    if mode == "A" and d == 7:
        return ("seam", (P >> 1) + 1, 3)
    return None


def eval_witness(L, v, w, deadline):
    """Validate the witness: block fit, exact code, end position within deadline."""
    if w is None:
        return False, None
    kind, n, x = w
    M = 1 << L
    if kind == "int":
        if n < 2 or n < L + x:
            return False, None
        J = tri(n) - x
        ok = code_interior(L, n, x) == v
    else:
        s = x
        if not (1 <= s <= L - 1 and s <= n and n - 1 >= max(2, L - s)):
            return False, None
        J = tri(n - 1) + s
        ok = code_seam(L, n, s) == v
    if J < L or J > deadline:
        return False, J
    return ok, J


def sample_codes(L):
    M = 1 << L
    half = M >> 1
    S = set()
    for v in range(0, 4 * L + 8):
        S.add(v)
        S.add(M - 1 - v)
    for d in range(-80, 81):
        S.add(half + d)
    step = M >> 12
    for k in range(4096):
        S.add(k * step + (k * 7919) % step)
    for v in (M >> 2, (M >> 2) + 1, (M >> 2) - 1, 3 * (M >> 2), (M >> 2) + 3):
        S.add(v)
    return sorted(x for x in S if 0 <= x < M)


def section_witnesses(Lfull_max, Lsample_max):
    print("[7] Formulaic witness tables (all codes up to L=%d, sampled to L=%d)" %
          (Lfull_max, Lsample_max))
    for L in range(8, Lsample_max + 1):
        M = 1 << L
        half = M >> 1
        full = (L <= Lfull_max)
        codes = range(M) if full else sample_codes(L)
        ta_w = type_a_witnesses(L, 2)
        tn = ta_w[0] if ta_w else None
        dl_A = tri(M - 18) - 2
        dl_O = tri(M - 10) - 2
        # mode O: ordinary table, ordinary deadline, every width >= 8
        bad_O = 0
        maxJ_O = 0
        for v in codes:
            ok, J = eval_witness(L, v, witness(L, v, "O", tn), dl_O)
            if not ok:
                bad_O += 1
            elif J > maxJ_O:
                maxJ_O = J
        check("mode O witnesses valid for all tested v, L=%d" % L, bad_O == 0)
        check("mode O max end = T_{M-10}-2 at v=M//2-5, L=%d" % L,
              maxJ_O == dl_O and eval_witness(L, half - 5, witness(L, half - 5, "O", tn), dl_O)[1] == dl_O)
        # mode A: tight deadline; only v = M//2-5 may fail, and only without type A
        missing = []
        maxJ_A = 0
        countmax = 0
        for v in codes:
            ok, J = eval_witness(L, v, witness(L, v, "A", tn), dl_A)
            if not ok:
                missing.append(v)
            else:
                if J > maxJ_A:
                    maxJ_A = J
                    countmax = 1
                elif J == maxJ_A:
                    countmax += 1
        if tn is not None:
            check("mode A (type-A deadline) all witnesses valid, L=%d" % L, missing == [])
            check("mode A max end = T_{M-18}-2, attained once, L=%d" % L,
                  maxJ_A == dl_A and countmax == 1)
        else:
            check("mode A fails exactly at M//2-5 without type A, L=%d" % L,
                  missing == [half - 5])
            check("mode A without type A: remaining ends <= T_{M-18}-2, L=%d" % L,
                  maxJ_A <= dl_A)
    print("    mode O: Lean table with deadline T_{M-10}-2, rows lowreg v+5<=M//2, upreg v>=M//2+5")
    print("    mode A: lowreg v+9<=M//2, upreg v>=M//2+9, central d in [-8,8], d=-5 by typeA seam,")
    print("            d=-1 (n=2L+1,s=L-1), d=3 (n=2^(L-4)+1,s=2), d=7 (n=2^(L-5)+1,s=3)")


# --------------------------------------------- Section 6: boundary inequalities
def section_inequalities(Lmin, Lmax):
    print("[4] Boundary inequalities for the central, small and large rows, %d <= L <= %d" % (Lmin, Lmax))
    for L in range(Lmin, Lmax + 1):
        M = 1 << L
        half = M >> 1
        P = M >> 4
        g = (L >> 1) - 1
        Pg = 1 << g
        # small codes: v = t, 2t < L+2 ; n = 2i, i = (t+1) Pg - 1, h = g+2
        for t in (0, (L + 1) // 2):
            i = (t + 1) * Pg - 1
            check("small row fit L+g+2 <= n and n+19 <= M, L=%d t=%d" % (L, t),
                  L + g + 2 <= 2 * i and 2 * i + 19 <= M)
        # large codes: t = M-1-v, 2t+1 < L+2 ; n = 2i+1
        for t in (0, L // 2):
            i = (t + 1) * Pg - 1
            check("large row fit L+g+2 <= n and n+19 <= M, L=%d t=%d" % (L, t),
                  L + g + 2 <= 2 * i + 1 and 2 * i + 1 + 19 <= M)
        # ranges partition [0, M)
        vsmall_max = (L + 1) // 2
        vlarge_min = M - 1 - (L // 2)
        check("small below lowreg start, large above upreg, L=%d" % L,
              vsmall_max < half - 8 and vlarge_min > half + 8)
        # lower regular range: n = 2v from v >= ceil((L+2) div 2) up to half-9
        vlo = (L + 3) // 2
        check("lowreg fit n=2v >= L+2 at the low end, L=%d" % L, 2 * vlo >= L + 2)
        check("lowreg end n = M-18 with h=2, L=%d" % L, 2 * (half - 9) == M - 18)
        # upper regular range: v >= half+9, t = M-1-v <= half-10, n = 2t+1 <= M-19
        check("upreg end n = M-19, L=%d" % L, 2 * (half - 10) + 1 == M - 19)
        tmin_up = (L + 1) // 2 + 0
        check("upreg fit n=2t+1 >= L+2 for t above large cut, L=%d" % L,
              2 * (L // 2 + 1) + 1 >= L + 2)
        # central, even d: n = v, h = 1
        check("even row: n=M//2-8 >= L+1 and n+19<=M, L=%d" % L,
              half - 8 >= L + 1 and half + 8 + 19 <= M)
        # central, d = 1 mod 4: n = M//4 - (d+1)//2 odd, h = 0
        for d in (-7, -3, 1, 5):
            n = (M - 1 - (half + d)) // 2
            check("h=0 row parity and fit, L=%d d=%d" % (L, d),
                  n % 2 == 1 and n >= L and n + 19 <= M and
                  (-(2 * n + 1)) % M == half + d)
        # d = -1: odd block 2L+1, s = L-1
        n = 2 * L + 1
        check("d=-1 seam: 2n+1 <= 2^(n-(L-1)), L=%d" % L,
              2 * n + 1 <= (1 << (n - (L - 1))) and A(n - 1) % 2 == 0 and n + 19 <= M)
        # d = 3: odd block P+1, s = 2
        n = P + 1
        check("d=3 seam: 2n+1 <= 2^(n-2), predecessor length P >= L-2, L=%d" % L,
              2 * n + 1 <= (1 << (n - 2)) and P >= L - 2 and n % 2 == 1 and n + 19 <= M
              and A(P) % (1 << (L - 2)) == 1 << (L - 3))
        # d = 7: odd block Q+1, Q = M//32, s = 3
        Q = M >> 5
        n = Q + 1
        check("d=7 seam: 2n+1 <= 2^(n-3), predecessor length Q >= L-3, L=%d" % L,
              2 * n + 1 <= (1 << (n - 3)) and Q >= L - 3 and n % 2 == 1 and n + 19 <= M
              and A(Q) % (1 << (L - 3)) == 1 << (L - 4))
        check("d=7 word is 1 0^(L-4) 111, L=%d" % L,
              code_seam(L, n, 3) == half + 7 and
              format(code_seam(L, n, 3), "0%db" % L) == "1" + "0" * (L - 4) + "111")
        # d = -5: type-A seam end below the deadline
        w2 = type_a_witnesses(L, 2)
        if w2:
            nn = w2[0]
            J = tri(nn - 1) + L - 1
            check("typeA seam end <= T_{M-18}-2, code = M//2-5, L=%d" % L,
                  J <= tri(M - 18) - 2 and code_seam(L, nn, L - 1) == half - 5)
        # hard word v_{L,3}: interior at n = M-18, h = 2, equality with the threshold
        check("hard word M//2-9 at (M-18, 2), L=%d" % L,
              code_interior(L, M - 18, 2) == half - 9 and M - 18 >= L + 2)
        check("hard word M//2-5 at (M-10, 2), L=%d" % L,
              code_interior(L, M - 10, 2) == half - 5 and M - 10 >= L + 2)
        # deadline arithmetic: T_{M-19} <= T_{M-18} - 2
        check("T_{M-19} <= T_{M-18}-2, L=%d" % L, tri(M - 19) <= tri(M - 18) - 2)
    print("    all row inequalities hold for every width in the range")


def section_sharp_thresholds():
    print("[5] Sharp threshold bookkeeping")
    # d = 7 seam inequality 2n+1 <= 2^(n-3), n = 2^(L-5)+1, first width
    pat = []
    for L in range(6, 14):
        Q = 1 << (L - 5)
        n = Q + 1
        pat.append((L, n - 3 >= 0 and 2 * n + 1 <= (1 << (n - 3)) and Q >= L - 3))
    first = [L for (L, ok) in pat if ok][0]
    check("d=7 seam first valid at L=8 and valid after", first == 8 and all(ok for (L, ok) in pat if L >= 8))
    print("    d=7 seam validity by L:", pat)
    # polynomial majorant 4(L+4)(2L+3) < 2^L - 19
    good = [L for L in range(4, 80) if 4 * (L + 4) * (2 * L + 3) < (1 << L) - 19]
    check("majorant 4(L+4)(2L+3) < M-19 exactly for L >= 11", good == list(range(11, 80)))
    print("    4(L+4)(2L+3) < 2^L - 19 first holds at L = %d (fails at L = 10: %d vs %d)" %
          (good[0], 4 * 14 * 23, (1 << 10) - 19))
    # sharper majorants 2(L+3)(L+1), 2(L+2)(L+1)-1 (from 2^g <= L+g+2, g <= L)
    ok_sharp = [L for L in range(4, 80) if 2 * (L + 3) * (L + 1) + 19 <= (1 << L)]
    check("2(L+3)(L+1)+19 <= 2^L exactly for L >= 8", ok_sharp == list(range(8, 80)))
    print("    2(L+3)(L+1) + 19 <= 2^L first holds at L = %d" % ok_sharp[0])
    # Phase 47 minimal-g rows against the tighter deadline
    rows = []
    for L in range(8, 61):
        M = 1 << L
        g = 0
        while (1 << (g + 1)) < L + g + 4:
            g += 1
        tau = (L + 3) // 2
        sig = (L + 2) // 2
        smax = tau * (1 << (g + 1)) - 2
        lmax = sig * (1 << (g + 1)) - 1
        rows.append((L, g, smax, lmax))
        check("minimal-g small and large rows within n+19 <= M, L=%d" % L,
              smax + 19 <= M and lmax + 19 <= M and (1 << (g + 1)) - 2 >= L + g + 2)
    print("    minimal-g rows (L, g, small max n, large max n):", rows[:7])
    # type-A: M-18 >= 3 so the deadline is an actual end
    check("deadline T_{M-18}-2 >= 1 for L >= 5", all(tri((1 << L) - 18) - 2 >= 1 for L in range(5, 60)))


# ------------------------------------------- Section 8: small-width certificates
# Witness end positions copied from smallCoverEnds in NormalityChecker\EulerCubeCoverage.lean
LEAN_SMALL_ENDS = {
    5: [
        5, 6, 12, 7, 30, 13, 8, 24, 31, 18, 14, 251, 9, 45, 25, 40,
        36, 11, 67, 19, 17, 15, 44, 151, 10, 22, 46, 43, 26, 42, 41, 60,
    ],
    6: [
        72, 6, 52, 7, 30, 13, 8, 39, 31, 169, 14, 251, 9, 325, 25, 40,
        36, 32, 67, 19, 17, 15, 252, 1079, 10, 22, 46, 1483, 26, 153, 41, 60,
        50, 37, 12, 80, 68, 91, 20, 24, 48, 18, 16, 859, 189, 45, 152, 559,
        119, 11, 90, 23, 47, 229, 44, 151, 27, 89, 64, 43, 88, 42, 62, 61,
    ],
    7: [
        73, 74, 52, 7, 122, 53, 8, 39, 31, 169, 14, 251, 9, 349, 104, 40,
        36, 32, 170, 173, 55, 15, 252, 1079, 10, 22, 326, 1483, 26, 1225, 41, 60,
        50, 37, 33, 212, 68, 1035, 20, 58, 94, 18, 16, 3739, 253, 861, 1080, 4463,
        300, 11, 191, 23, 47, 703, 1484, 6103, 27, 106, 154, 7019, 465, 42, 1952, 61,
        72, 51, 121, 38, 30, 13, 1652, 81, 69, 172, 92, 5563, 21, 325, 25, 59,
        49, 211, 67, 19, 17, 231, 860, 3319, 779, 190, 46, 2699, 629, 153, 560, 2143,
        495, 120, 12, 80, 192, 91, 324, 24, 48, 66, 230, 859, 189, 45, 152, 559,
        119, 28, 90, 107, 65, 229, 44, 151, 118, 89, 64, 43, 88, 63, 62, 85,
    ],
}


def prefix_int(n):
    s = 0
    for k in range(n):
        s += (1 if k % 2 == 0 else -1) * (2 * k + 1) * (1 << (tri(n) - tri(k)))
    return s


def section_small_widths():
    print("[6] Lean smallCoverEnds lists (L = 5, 6, 7) replayed against exact block integers")
    for L in (5, 6, 7):
        M = 1 << L
        n = M - 10
        F = prefix_int(n) + A(n)
        ends = LEAN_SMALL_ENDS[L]
        check("list length 2^L, L=%d" % L, len(ends) == M)
        okc = True
        for v in range(M):
            j = ends[v]
            code = (F >> (tri(n) - j)) % M
            if not (L <= j <= tri(n) - 2 and code == v):
                okc = False
        check("Lean witness list valid, L=%d" % L, okc)
        check("Lean witness list max equals N_min, L=%d" % L, max(ends) == tri(n) - 2)
        check("Lean witness list attained once, L=%d" % L, ends.count(max(ends)) == 1)
    print("    all 224 listed witnesses valid; maxima 251, 1483, 7019")
    print("    L=5 hard word 01011 (code 11): (A_22 >> 2) mod 32 =", (A(22) >> 2) % 32,
          "; end T_22 - 2 =", tri(22) - 2)
    print("    L=5 not type A:", not type_a(5, 2), "; threshold T_{2^5-10}-2 = T_22 - 2 = 251 = exactThreshold(5):",
          exact_threshold(5) == 251)
    check("L=5 threshold 251", exact_threshold(5) == 251 == tri(22) - 2)
    check("L=6 threshold 1483", exact_threshold(6) == 1483)
    check("L=7 threshold 7019", exact_threshold(7) == 7019)


# -------------------------------------------------------------- Section 9: controls
def section_controls():
    print("[9] Controls")
    # ordinary control L = 10
    L = 10
    M = 1 << L
    check("L=10 threshold 514603", exact_threshold(10) == 514603 == tri(M - 10) - 2 == 514603)
    check("L=10 hard word 507 = M//2-5", hard_word(10, 2) == 507 == (M >> 1) - 5)
    check("L=10 hard word read at (1014, 2)", code_interior(10, M - 10, 2) == 507)
    first, _ = first_occurrences(10)
    check("L=10 word 507 first at 514603", first[507] == 514603)
    check("L=10 no word first later than 514603", max(first) == 514603)
    check("L=10 word 503 (M//2-9) first at its n=2v end", first[503] == tri(M - 18) - 2)
    print("    L=10: N_min = 514603, last word 507 = 0111111011 =", format(507, "010b"))
    # type-A controls
    ctrl = {8: (28439, 119), 15: (536297623, 16375), 17: (8587640983, 65527)}
    for L, (nm, w) in ctrl.items():
        M = 1 << L
        check("type-A control L=%d threshold" % L, exact_threshold(L) == nm == tri(M - 18) - 2)
        check("type-A control L=%d word" % L, hard_word(L, 3) == w == (M >> 1) - 9)
        check("type-A control L=%d word read at (M-18, 2)" % L, code_interior(L, M - 18, 2) == w)
        n = type_a_witnesses(L, 2)[0]
        print("    L=%2d: typeA via odd n=%d, seam end T_%d + %d = %d; N_min = %d, last word %d = %s" % (
            L, n, n - 1, L - 1, tri(n - 1) + L - 1, nm, w, format(w, "0%db" % L)))
        # the wrong (ordinary) formula would overshoot
        check("type-A control L=%d: ordinary formula is strictly larger" % L, tri(M - 10) - 2 > nm)
    # difference in thresholds
    print("    ordinary versus type-A: T_{M-10}-2 minus T_{M-18}-2 at L=8 is", tri(246) - tri(238))
    # kernel statement versus product statement
    print("    scope: kernel object is S = sum (-1)^n (2n+1) 2^-T_n (eulerCubeSum 2);")
    print("           E_2^3 = prod (1-2^-j)^3 equals S by Jacobi (External input)")


def main():
    section_jacobi()
    section_bracket_digits()
    section_type_a()
    section_inequalities(8, 40)
    section_sharp_thresholds()
    section_small_widths()
    section_witnesses(18, 30)
    section_engine(16, (17, 18))
    section_controls()
    print("checks run: %d" % NCHECK[0])
    if FAILS:
        print("FAILED checks: %d" % len(FAILS))
        for f in FAILS:
            print("  ", f)
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
