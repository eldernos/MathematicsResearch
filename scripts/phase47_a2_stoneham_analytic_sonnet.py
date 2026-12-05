#!/usr/bin/env python3
"""Phase 47 Wave 1, Lane A2: exact finite checks for the analytic/obstruction note
notes/phase47/w1-a2-stoneham-analytic-sonnet.md  (alpha_{3,5}, base 6).

Finite certificate only.  Integer and Fraction arithmetic throughout: no floats,
no assert statements (so `python` and `python -O` behave identically).
Every check records PASS/FAIL; the exit status is nonzero if any check fails.

Notation (see the note): q = 5^k, D = q 3^q, A_1 = 1, A_{k+1} = 1 + 5 3^{4q} A_k,
s_k = min{s : 6^s >= D}, g = q - s_k, gap = shifts n in [s_k, q).
"""
import sys
from fractions import Fraction

sys.set_int_max_str_digits(0)

RESULTS = []


def check(name, cond):
    RESULTS.append((name, bool(cond)))
    print(("PASS  " if cond else "FAIL  ") + name)


def a_list(kmax):
    a = [0, 1]
    for k in range(1, kmax):
        a.append(1 + 5 * 3 ** (4 * 5 ** k) * a[k])
    return a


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


def direct_gap_digits(k, numer):
    """Digits of numer/D at positions n+1, n = s_k..q-1, by exact integer extraction."""
    q = 5 ** k
    d = q * 3 ** q
    s = s_of(k)
    out = []
    for n in range(s, q):
        num = (pow(6, n, d) * numer) % d
        out.append((6 * num) // d)
    return out


def closed_form_digits(k, numer):
    """Gap digits (n = s_k first) from N = floor(2^q numer / q) mod 6^g."""
    q = 5 ** k
    g = q - s_of(k)
    xi = ((2 ** q * numer) // q) % (6 ** g)
    out = []
    for _ in range(g):
        out.append(xi % 6)
        xi //= 6
    out.reverse()
    return out


def thue_morse(j):
    return bin(j).count("1") & 1


def build_model(k, r0, skeleton, a):
    """Matched model A' = A_k + 3^r0 5^k z with prescribed skeleton c_j (j > r0).

    Greedy 2-adic construction of xi' (digits j = 1..g from the right).  Returns
    (A', digits_from_right, ok) with ok False if a divisibility test fails.
    """
    q = 5 ** k
    s = s_of(k)
    g = q - s
    ak = a[k]
    xi = ((2 ** q * ak) // q) % (6 ** g)
    xp = 0
    digs = []
    for j in range(1, g + 1):
        if j <= r0:
            d = (xi // 6 ** (j - 1)) % 6
        else:
            x = (xi - xp) // 2 ** (j - 1)
            d = (x & 1) + 2 * skeleton(j)
        xp += d * 6 ** (j - 1)
        digs.append(d)
    diff = xp - xi
    ok = (diff % (2 ** g) == 0) and (diff % (3 ** r0) == 0)
    m = 3 ** (g - r0)
    if m == 1:
        z = 0
    else:
        z = (((diff // 3 ** r0) % m) * pow(2 ** q, -1, m)) % m
    return ak + 3 ** r0 * 5 ** k * z, digs, ok


def longest_period_excess(w):
    """max over d of (longest factor of period d) - 2d, and the maximiser (value, d, length)."""
    n = len(w)
    best = (-10 ** 9, 0, 0)
    for d in range(1, n // 2 + 1):
        run = 0
        longest = 0
        for i in range(d, n):
            if w[i] == w[i - d]:
                run += 1
                if run > longest:
                    longest = run
            else:
                run = 0
        val = longest + d - 2 * d
        if val > best[0]:
            best = (val, d, longest + d)
    return best


def main():
    kmax = 7
    a = a_list(kmax + 1)

    # ---- 1. closed form of A_k modulo 5^k ---------------------------------------
    ok = True
    for k in range(1, kmax + 1):
        q = 5 ** k
        if a[k] % q != (q - 1) // 4:
            ok = False
    check("A_k = (5^k-1)/4 mod 5^k for k=1..%d" % kmax, ok)

    ok = True
    for k in range(1, kmax):
        q = 5 ** k
        if (3 ** (4 * q) - 1) % (5 ** (k + 1)) != 0:
            ok = False
    check("3^(4*5^k) = 1 mod 5^(k+1), k=1..%d" % (kmax - 1), ok)

    # ---- 2. endpoints, new-layer size at s_k ------------------------------------
    ok = True
    for k in range(2, kmax + 1):
        q = 5 ** k
        d = q * 3 ** q
        s = s_of(k)
        if not (6 ** s >= d and 6 ** (s - 1) < d and 6 ** s < 6 * d):
            ok = False
    check("6^(s_k-1) < D <= 6^(s_k) < 6D  (new layer theta_k in [1,6))", ok)

    check("known gaps: k=5 gap [1921,3125)", s_of(5) == 1921 and 5 ** 5 == 3125)

    # ---- 3. dictionary: direct digits = closed form = 2^(q-2) v_k - t_k ----------
    for k in range(2, 7):
        q = 5 ** k
        s = s_of(k)
        g = q - s
        direct = direct_gap_digits(k, a[k])
        closed = closed_form_digits(k, a[k])
        check("k=%d: gap digits (direct) == low-g digits of floor(2^q A_k/q)" % k,
              direct == closed)
        rho = (2 ** q * a[k]) % q
        xi = ((2 ** q * a[k]) // q) % (6 ** g)
        xi2 = ((2 ** q - rho) * pow(q, -1, 6 ** g)) % (6 ** g)
        check("k=%d: xi == (2^q - rho) q^{-1} mod 6^g" % k, xi == xi2)
        t = -((-(2 ** (q - 2))) // q)
        v_num = 4 * a[k] + 1
        v_ok = (v_num % q == 0)
        v = v_num // q
        check("k=%d: xi == 2^(q-2) v_k - ceil(2^(q-2)/q) mod 6^g, v_k=(4A_k+1)/q integer" % k,
              v_ok and (2 ** (q - 2) * v - t) % (6 ** g) == xi)
        check("k=%d: v_k = 5^(1-k) mod 3^g  (A_k = 1 mod 3^g)" % k,
              (v * 5 ** (k - 1) - 1) % (3 ** g) == 0 and (a[k] - 1) % (3 ** g) == 0)

    # ---- 4. layer decomposition y_n = {R_n/5^(k-1) + {nu_n}} --------------------
    for k in (3, 4):
        q = 5 ** k
        d = q * 3 ** q
        s = s_of(k)
        w = 2 ** q // q
        r = 2 ** q % q
        qq = q // 5
        inv3 = pow(3 ** qq, -1, 5 ** (k - 1))
        good = True
        for n in range(s, q):
            e = q - n
            y = Fraction((pow(6, n, d) * a[k]) % d, d)
            rn = (a[k - 1] * pow(6, n, 5 ** (k - 1)) * inv3) % (5 ** (k - 1))
            nu_frac = Fraction(w % 6 ** e, 6 ** e) + Fraction(r, q * 6 ** e)
            tot = Fraction(rn, 5 ** (k - 1)) + nu_frac
            tot = tot - (tot.numerator // tot.denominator)
            if y != tot:
                good = False
                break
        check("k=%d: y_n = {R_n/5^(k-1) + (W mod 6^e)/6^e + r/(q 6^e)} on all gap shifts" % k, good)

    # ---- 5. shift identity (differencing does not lower complexity) -------------
    k = 4
    q = 5 ** k
    d = q * 3 ** q
    good = True
    for n in range(q - 40, q + 5):
        for m in (1, 2, 5):
            ya = (pow(6, n + m, d) * a[k]) % d
            yb = (pow(6, m, d) * ((pow(6, n, d) * a[k]) % d)) % d
            if ya != yb:
                good = False
    check("y_{n+m} = {6^m y_n} exactly (so Weyl shift m multiplies the frequency by 6^m - 1)", good)

    # ---- 6. completion is vacuous: 3^(M/2) > M, i.e. 3^M > M^2 ------------------
    check("3^M > M^2 for M=1..400 (window length M <= e < sqrt(3^e))",
          all(3 ** m > m * m for m in range(1, 401)))

    # ---- 7. matched obstruction -------------------------------------------------
    for k in (3, 4, 5):
        q = 5 ** k
        d = q * 3 ** q
        s = s_of(k)
        g = q - s
        r0 = 10
        actual = direct_gap_digits(k, a[k])
        actual_from_right = list(reversed(actual))
        families = (
            ("B01 digits{0..3}", lambda j: thue_morse(j), set([0, 1, 2, 3])),
            ("B12 digits{2..5}", lambda j: 1 + thue_morse(j), set([2, 3, 4, 5])),
            ("B02 digits{0,1,4,5}", lambda j: 2 * thue_morse(j), set([0, 1, 4, 5])),
        )
        for name, skel, allowed in families:
            ap, digs, okc = build_model(k, r0, skel, a)
            model = direct_gap_digits(k, ap)
            model_from_right = list(reversed(model))
            check("k=%d %s: construction divisibility tests pass" % (k, name), okc)
            check("k=%d %s: model gap digits == greedy digits" % (k, name),
                  model_from_right == digs)
            check("k=%d %s: A' = A_k mod 5^k and mod 3^r0" % (k, name),
                  (ap - a[k]) % (5 ** k) == 0 and (ap - a[k]) % (3 ** r0) == 0)
            cleared = True
            for n in range(q - r0, q + 40):
                if (pow(6, n, d) * ap) % d != (pow(6, n, d) * a[k]) % d:
                    cleared = False
            check("k=%d %s: rational-model orbit matches P_k on q-r0 <= n < q+40" % (k, name), cleared)
            check("k=%d %s: last r0 gap digits equal the actual ones" % (k, name),
                  model_from_right[:r0] == actual_from_right[:r0])
            check("k=%d %s: digits at j>r0 lie in %s" % (k, name, sorted(allowed)),
                  set(model_from_right[r0:]) <= allowed)
            ex = longest_period_excess(model)
            check("k=%d %s: max (periodic-factor length - 2 period) = %d <= 3" % (k, name, ex[0]),
                  ex[0] <= 3)
        # pair-class frequencies of the B01 model (c_j = floor(d_j/2)) follow Thue-Morse
        ap, digs, okc = build_model(k, r0, lambda j: thue_morse(j), a)
        c_counts = [0, 0, 0]
        for j in range(r0, g):
            c_counts[digs[j] // 2] += 1
        check("k=%d B01: pair-class counts (c=0,1,2) = %s, class 2 absent" % (k, c_counts),
              c_counts[2] == 0 and c_counts[0] + c_counts[1] == g - r0)

    # ---- 8. negative controls ---------------------------------------------------
    k = 4
    q = 5 ** k
    d = q * 3 ** q
    s = s_of(k)
    g = q - s
    # (a) change A mod 5^k: the cleared orbit changes
    ap = a[k] + 3 ** 10
    check("control: A' != A_k mod 5^k changes the cleared orbit",
          (pow(6, q + 3, d) * ap) % d != (pow(6, q + 3, d) * a[k]) % d)
    # (b) r0 = g leaves no freedom: z = 0 and the model is the actual number
    ap, digs, okc = build_model(k, g, lambda j: 0, a)
    check("control: r0 = g forces A' = A_k", okc and ap == a[k])
    # (c) wrong parity breaks the 2-adic divisibility
    q5 = 5 ** 3
    s5 = s_of(3)
    g5 = q5 - s5
    xi = ((2 ** q5 * a[3]) // q5) % (6 ** g5)
    r0 = 10
    xp = 0
    for j in range(1, g5 + 1):
        if j <= r0:
            dg = (xi // 6 ** (j - 1)) % 6
        else:
            x = (xi - xp) // 2 ** (j - 1)
            dg = ((x & 1) ^ 1) + 0  # deliberately wrong parity
        xp += dg * 6 ** (j - 1)
    check("control: wrong parity digits violate xi' = xi mod 2^g", (xp - xi) % (2 ** g5) != 0)

    # ---- 9. finite measurements (not evidence for normality) --------------------
    print("")
    print("finite measurements of the ACTUAL gap (finite scope only):")
    for k in range(3, 7):
        w = closed_form_digits(k, a[k])
        cnt = [w.count(c) for c in range(6)]
        ex = longest_period_excess(w)
        print("  k=%d gap length %d digit counts %s; max(L-2d)=%d at d=%d (L=%d)"
              % (k, len(w), cnt, ex[0], ex[1], ex[2]))
    ex_small = True
    for k in range(3, 7):
        w = closed_form_digits(k, a[k])
        if longest_period_excess(w)[0] > 6:
            ex_small = False
    check("actual gaps k=3..6: periodic factors satisfy L <= 2d + 6 (finite measurement)", ex_small)

    # guard: digits of the gap are unchanged when the next truncation is used
    for k in (3, 4, 5):
        q = 5 ** k
        s = s_of(k)
        q2 = 5 ** (k + 1)
        d2 = q2 * 3 ** q2
        w2 = []
        for n in range(s, q):
            num = (pow(6, n, d2) * a[k + 1]) % d2
            w2.append((6 * num) // d2)
        check("k=%d: gap digits of P_k equal those of P_{k+1} (word guard)" % k,
              w2 == direct_gap_digits(k, a[k]))

    fails = [n for n, ok_ in RESULTS if not ok_]
    print("")
    print("%d checks, %d failed" % (len(RESULTS), len(fails)))
    if fails:
        for n in fails:
            print("FAILED: " + n)
        raise SystemExit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
