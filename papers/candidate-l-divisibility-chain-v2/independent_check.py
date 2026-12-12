"""Independent exact check for the Candidate L v2 manuscript (divisibility-chain Lambert series).

Standard library only; integers and fractions.Fraction only.  The source audits itself at start-up and rejects float or
complex literals, true division, the math module and dynamic execution.  It imports no project module and does not read
the project's verifiers (scripts/phase44_wildcard_sonnet.py, scripts/phase43_*): every quantity is recomputed from the
definitions in the manuscript.

Run:  python -I -B independent_check.py          (about one minute)

Every statement checked here is a finite exact computation.  Digit counts of finite prefixes are finite measurements and
are never evidence for a limit; the limits are proved in the manuscript.
"""

import ast
import sys
from fractions import Fraction

COUNT = [0]


def audit_source(path):
    tree = ast.parse(open(path, encoding="utf-8").read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            raise SystemExit("audit: float or complex literal")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise SystemExit("audit: true division")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            raise SystemExit("audit: augmented true division")
        if isinstance(node, ast.Name) and node.id in {"float", "complex", "eval", "exec", "__import__"}:
            raise SystemExit("audit: forbidden name " + node.id)
        if isinstance(node, ast.Import) and any(a.name not in {"ast", "sys"} for a in node.names):
            raise SystemExit("audit: unexpected import")
        if isinstance(node, ast.ImportFrom) and not (
            node.module == "fractions" and [a.name for a in node.names] == ["Fraction"]
        ):
            raise SystemExit("audit: unexpected from-import")


def ok(cond, msg):
    COUNT[0] += 1
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)


# ----------------------------------------------------------------------------------------------------------------
# chains: a(n) for n >= 1, divisibility chains with multipliers >= 2
# ----------------------------------------------------------------------------------------------------------------
def make_chain(first, mults):
    """first = a_1; mults(k) = m_k = a_{k+1}/a_k for k >= 1."""
    cache = {1: first}

    def a(n):
        if n not in cache:
            cache[n] = a(n - 1) * mults(n - 1)
        return cache[n]

    return a


def primorial_chain():
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101]
    return make_chain(2, lambda k: primes[k])


CHAINS = {
    "2^n": make_chain(2, lambda k: 2),
    "3^n": make_chain(3, lambda k: 3),
    "4^n": make_chain(4, lambda k: 4),
    "(n+1)!": make_chain(2, lambda k: k + 2),
    "2*3^(n-1)": make_chain(2, lambda k: 3),
    "m1=50,m=2": make_chain(2, lambda k: 50 if k == 1 else 2),
    "mult 3,4,2,3,4,...": make_chain(2, lambda k: (3, 4, 2)[(k - 1) % 3]),
    "primorials": primorial_chain(),
    "a1=3,m=2": make_chain(3, lambda k: 2),
    "a1=6,m=2,3,2,3": make_chain(6, lambda k: 2 + (k - 1) % 2),
}
BASES = (2, 3, 4, 5, 7, 10)


def nu(a, i):
    """number of n >= 1 with a_n | i, for i >= 1."""
    c = 0
    n = 1
    while a(n) <= i:
        if i % a(n) == 0:
            c += 1
        n += 1
    return c


def digits_of(w, b, length):
    out = []
    for _ in range(length):
        out.append(w % b)
        w //= b
    ok(w == 0, "digit string overflow")
    out.reverse()
    return out


def level_values(a, b, kmax):
    """w_1..w_kmax by the recursion w_{k+1} = Phi_k w_k + 1."""
    w = {1: 1}
    for k in range(1, kmax):
        B = b ** a(k)
        m = a(k + 1) // a(k)
        Phi = (B ** m - 1) // (B - 1)
        w[k + 1] = Phi * w[k] + 1
    return w


def max_level(a, limit):
    k = 1
    while a(k + 1) <= limit:
        k += 1
    return k


def uinf_residue(a, b, n):
    """u_infty mod b^n, from the definition sum_{i>=1} nu(i) b^i."""
    return sum(nu(a, i) * b ** i for i in range(1, n)) % (b ** n)


def run_len_top(digs, top):
    best = cur = 0
    for d in digs:
        cur = cur + 1 if d == top else 0
        best = max(best, cur)
    return best


def trailing(digs, top):
    t = 0
    while t < len(digs) and digs[len(digs) - 1 - t] == top:
        t += 1
    return t


# ----------------------------------------------------------------------------------------------------------------
# 1. prefix law, reflection identity, counter law, run bound, t_k from u_infty
# ----------------------------------------------------------------------------------------------------------------
def check_prefix_and_reflection():
    levels = 0
    for name, a in CHAINS.items():
        for b in BASES:
            kmax = max_level(a, 3000)
            w = level_values(a, b, kmax + 1)
            for k in range(1, kmax + 1):
                B = b ** a(k)
                # reflection identity (Theorem A(b))
                refl = k + sum(nu(a, i) * b ** i for i in range(1, a(k)))
                ok(w[k] == refl, "reflection %s b=%d k=%d" % (name, b, k))
                # floor(B_k R) = w_k from an exact interval for R: S_n <= R <= S_n + 2/(b^{a_{n+1}}-1)
                n = k + 1
                S = sum(Fraction(1, b ** a(j) - 1) for j in range(1, n + 1))
                lo, hi = S, S + Fraction(2, b ** a(n + 1) - 1)
                ok((B * lo) // 1 == w[k] and (B * hi) // 1 == w[k], "floor %s b=%d k=%d" % (name, b, k))
                ok(w[k] + 1 <= B // b, "w_k + 1 <= B_k/b %s b=%d k=%d" % (name, b, k))
                # concatenation D_{k+1} = D_k^{m-1} (D_k+1)
                m = a(k + 1) // a(k)
                Dk = digits_of(w[k], b, a(k))
                Dk1 = digits_of(w[k] + 1, b, a(k))
                ok(digits_of(w[k + 1], b, a(k + 1)) == Dk * (m - 1) + Dk1, "concatenation %s b=%d k=%d" % (name, b, k))
                levels += 1
                # counter law
                for k0 in range(1, k + 1):
                    ok((w[k] - w[k0] - (k - k0)) % (b ** a(k0)) == 0, "counter %s b=%d %d %d" % (name, b, k0, k))
                # run bound and t_k from digits and from the b-adic Lambert value
                ok(run_len_top(Dk, b - 1) <= k, "run bound %s b=%d k=%d" % (name, b, k))
                t = trailing(Dk, b - 1)
                ok(t <= k, "t_k <= k")
                u = uinf_residue(a, b, k + 3)
                X = k + 1 + u
                tf = 0
                while tf < a(k) and X % (b ** (tf + 1)) == 0:
                    tf += 1
                ok(tf == t, "t_k formula %s b=%d k=%d: %d vs %d" % (name, b, k, tf, t))
    return levels


def check_binary_nu2():
    a = CHAINS["2^n"]
    w = level_values(a, 2, 8)
    ok(w[3] == 103 and w[4] == 26472, "w_3, w_4")
    for k in range(3, 8):
        t = trailing(digits_of(w[k], 2, a(k)), 1)
        ok(t == (k + 101 & -(k + 101)).bit_length() - 1, "t_k = nu_2(k+101), k=%d" % k)
    ok(uinf_residue(a, 2, 8) == 100, "u_infty = 100 mod 256")
    # for k up to 154 using the residue modulo 2^9 and counter law from k0 = 3 modulo 2^8
    for k in range(3, 155):
        X = k + 101
        ok(X % 256 != 0, "k+101 not divisible by 256")


# ----------------------------------------------------------------------------------------------------------------
# 2. block identity and its overflow control
# ----------------------------------------------------------------------------------------------------------------
def check_blocks():
    cnt = 0
    for name, a in CHAINS.items():
        for b in (2, 3, 5):
            kmax = max_level(a, 6000)
            w = level_values(a, b, kmax + 1)
            for k in range(1, kmax):
                for J in range(1, kmax - k + 1):
                    if not (w[k] + J < b ** a(k)):
                        continue
                    M = a(k + J) // a(k)
                    blocks = []
                    for m in range(1, M + 1):
                        g = sum(1 for n in range(1, J + 1) if m % (a(k + n) // a(k)) == 0)
                        blocks += digits_of(w[k] + g, b, a(k))
                    ok(blocks == digits_of(w[k + J], b, a(k + J)), "block identity %s b=%d k=%d J=%d" % (name, b, k, J))
                    cnt += 1
    # overflow control: (2, 2^n), k = 1, J = 3: w_1 + 3 = 4 = B_1, aligned 2-blocks are 1,2,1,3,1,2,2,0
    a = CHAINS["2^n"]
    w = level_values(a, 2, 5)
    ok(w[1] + 3 == 2 ** a(1), "overflow at J=3")
    D4 = digits_of(w[4], 2, 16)
    aligned = [2 * D4[2 * i] + D4[2 * i + 1] for i in range(8)]
    ok(aligned == [1, 2, 1, 3, 1, 2, 2, 0], "aligned blocks of D_4")
    ok(aligned != [1, 2, 1, 3, 1, 2, 1, 4], "overflow control")
    return cnt


# ----------------------------------------------------------------------------------------------------------------
# 3. cyclic step (Lemma A), against brute-force window counts
# ----------------------------------------------------------------------------------------------------------------
def j0_of(a, L):
    j = 1
    while a(j) < L + j + 1:
        j += 1
    return j


def cyc_counts(D, L):
    n = len(D)
    out = {}
    for i in range(n):
        key = tuple(D[(i + r) % n] for r in range(L))
        out[key] = out.get(key, 0) + 1
    return out


def delta_formula(a, b, j, L, H):
    """Delta_v(j) from the b-adic residue only: last t+L digits of D_j and D_j+1, then H."""
    u = uinf_residue(a, b, j + L + 6)
    X = j + 1 + u
    t = 0
    while X % (b ** (t + 1)) == 0:
        t += 1
    n = t + L
    xo = digits_of((j + u) % (b ** n), b, n)
    xn = digits_of((j + 1 + u) % (b ** n), b, n)
    out = {}
    for s, sign in ((xo + H, -1), (xn + H, 1)):
        for i in range(n):
            key = tuple(s[i:i + L])
            out[key] = out.get(key, 0) + sign
    return {k: v for k, v in out.items() if v != 0}, t


def check_cyclic_step():
    triples = 0
    for name, a in CHAINS.items():
        for b in (2, 3):
            kmax = max_level(a, 3000)
            w = level_values(a, b, kmax + 1)
            for L in (1, 2, 3, 4):
                j0 = j0_of(a, L)
                for j in range(j0, kmax):
                    D = digits_of(w[j], b, a(j))
                    D1 = digits_of(w[j + 1], b, a(j + 1))
                    H = D[:L - 1]
                    m = a(j + 1) // a(j)
                    c0 = cyc_counts(D, L)
                    c1 = cyc_counts(D1, L)
                    actual = {}
                    for key in set(c0) | set(c1):
                        d = c1.get(key, 0) - m * c0.get(key, 0)
                        if d:
                            actual[key] = d
                    pred, t = delta_formula(a, b, j, L, H)
                    ok(actual == pred, "Lemma A %s b=%d L=%d j=%d" % (name, b, L, j))
                    ok(t == trailing(D, b - 1), "t_j")
                    ok(sum(abs(v) for v in pred.values()) <= 2 * (t + L), "l1 bound of Delta")
                    triples += 1
    return triples


# ----------------------------------------------------------------------------------------------------------------
# 4. word frequencies by the recursion, tail bound, and the counting theorem for every N <= 2^12
# ----------------------------------------------------------------------------------------------------------------
def word_table(a, b, L, K, w_seed_level=None):
    """C_K(v) = a_K f_K(v) for all words of length L, by C_{j+1} = m_j C_j + Delta(j), from the seed level j0."""
    j0 = j0_of(a, L)
    w = level_values(a, b, j0)
    D = digits_of(w[j0], b, a(j0))
    H = D[:L - 1]
    C = cyc_counts(D, L)
    for j in range(j0, K):
        m = a(j + 1) // a(j)
        d, _ = delta_formula(a, b, j, L, H)
        C = {k: m * v for k, v in C.items()}
        for key, v in d.items():
            C[key] = C.get(key, 0) + v
    ok(sum(C.values()) == a(K), "table mass")
    return {k: v for k, v in C.items() if v}, j0


def check_counts_real():
    inst = 0
    for name, b in (("2^n", 2), ("3^n", 2), ("(n+1)!", 2), ("2^n", 3), ("m1=50,m=2", 2)):
        a = CHAINS[name]
        kk = max_level(a, 6000)
        wv = level_values(a, b, kk)
        digs = digits_of(wv[kk], b, a(kk))[:4096]
        for L in (1, 2, 3):
            K = 40
            C, j0 = word_table(a, b, L, K)
            aK = a(K)
            tau = Fraction(2 * (K + L + 1), 2 ** K)
            # L1 tail certificate of the table itself is part of the theorem; check mass and consistency
            ok(sum(C.values()) == aK, "mass")
            words = sorted(C)
            # marginal consistency of word counts: summing over the last letter gives the (L-1)-table
            if L >= 2:
                C1, _ = word_table(a, b, L - 1, K)
                marg = {}
                for k, v in C.items():
                    marg[k[:-1]] = marg.get(k[:-1], 0) + v
                # the cyclic table for L-1 starts at a different seed level; both are exact limits up to tau
                ok(marg == C1, "marginal consistency of cyclic tables (exact)")
            # counting theorem for every N <= 4096 and every word present in the table, plus one absent word if any
            allw = set(C)
            absent = None
            for tup in cartesian(b, L):
                if tup not in allw:
                    absent = tup
                    break
            testwords = words + ([absent] if absent is not None else [])
            a_j0 = a(j0)
            bounds = {}
            refined = {}
            for N in range(1, len(digs) + 1):
                Kn = 0
                while a(Kn + 1) <= N:
                    Kn += 1
                bounds[N] = a_j0 if Kn < j0 else a_j0 + L * sum(3 * i + 7 for i in range(j0, Kn + 1))
                # Proposition (logarithmic remainder): a_{j0} + (5L+6) K_N + 2L + 4
                refined[N] = a_j0 if Kn < j0 else a_j0 + (5 * L + 6) * Kn + 2 * L + 4
            for v in testwords:
                cum = [0] * (len(digs) + 1)
                for i in range(len(digs) + 1):
                    # cum[N] = number of starts s with s + L <= N and digits[s:s+L] == v
                    if i >= L and tuple(digs[i - L:i]) == v:
                        cum[i] = cum[i - 1] + 1
                    elif i >= 1:
                        cum[i] = cum[i - 1]
                f = Fraction(C.get(v, 0), aK)
                for N in range(1, len(digs) + 1):
                    bound = bounds[N]
                    dev = abs(cum[N] - f * N) + tau * N
                    ok(dev <= bound, "count bound %s b=%d L=%d v=%s N=%d" % (name, b, L, v, N))
                    ok(dev <= refined[N], "logarithmic count bound %s b=%d L=%d v=%s N=%d" % (name, b, L, v, N))
                    inst += 1
    return inst


def cartesian(b, L):
    out = [()]
    for _ in range(L):
        out = [t + (d,) for t in out for d in range(b)]
    return out


# ----------------------------------------------------------------------------------------------------------------
# 5. digit laws, p_1, Fermat complement
# ----------------------------------------------------------------------------------------------------------------
def level_te_all(a, b, K):
    """(k, t_k, e_k) for 1 <= k <= K from the b-adic Lambert value u_infty: t_k = max{t : b^t | k + 1 + u_infty} and
    e_k the digit of w_k just above the trailing run (w_k = k + u_infty modulo b^(k+4))."""
    U = sum(nu(a, i) * b ** i for i in range(1, K + 4))
    out = []
    for k in range(1, K + 1):
        u = U % (b ** (k + 4))
        X = k + u
        t = 0
        while (X + 1) % (b ** (t + 1)) == 0:
            t += 1
        out.append((k, t, (X // (b ** t)) % b))
    return out


def digit_law(a, b, K):
    """Enclosure of the digit frequencies from Corollary (digit recursion), K terms and tail (K+3)/2^(K+1)."""
    p = [Fraction(0)] * b
    p[0] += Fraction(a(1) - 1, a(1))
    p[1] += Fraction(1, a(1))
    for k, t, e in level_te_all(a, b, K):
        ok(e < b - 1, "e_k < b-1")
        for j in range(b):
            dl = t * ((1 if j == 0 else 0) - (1 if j == b - 1 else 0)) - (1 if j == e else 0) + (1 if j == e + 1 else 0)
            p[j] += Fraction(dl, a(k + 1))
    tail = Fraction(K + 3, 2 ** (K + 1))
    return p, tail


def floor_scaled(x, digits):
    return (x * 10 ** digits) // 1


def check_digit_laws():
    a = CHAINS["2^n"]
    p, tail = digit_law(a, 2, 120)
    lo, hi = p[1] - tail, p[1] + tail
    ok(floor_scaled(lo, 19) == floor_scaled(hi, 19) == 5370107464345662747, "p_1(R_{2,2})")
    ok(abs(p[0] + p[1] - 1) <= Fraction(0), "sum of digit frequencies")
    f1 = 1 - p[1]
    ok(floor_scaled(1 - hi, 19) == floor_scaled(1 - lo, 19) == 4629892535654337252, "f_1(Fermat)")
    ok(hi - lo < Fraction(1, 2 ** 100), "width")
    ok(Fraction(5367, 10000) < lo and hi < Fraction(5371, 10000), "bounds of Theorem F")
    # S = sum t_k 2^-k and the series identity p_1 = 1 - S/2
    S = Fraction(0)
    for k in range(1, 121):
        u = uinf_residue(a, 2, k + 4)
        t = 0
        while (k + u + 1) % (2 ** (t + 1)) == 0:
            t += 1
        S += Fraction(t, 2 ** k)
    ok(p[1] == 1 - Fraction(1, 2 ** 121) - S * Fraction(1, 2), "p_1 = 1 - S/2 up to the truncation term")
    # other tabulated laws (finite certificates)
    cases = (
        ("3^n", 2, 18, 362195145178252471, 1),
        ("(n+1)!", 2, 16, 5264112117742901, 1),
        ("m1=50,m=2", 2, 16, 5014706646794106, 1),
    )
    for name, b, dg, val, j in cases:
        pp, tl = digit_law(CHAINS[name], b, 100)
        ok(floor_scaled(pp[j] - tl, dg) == floor_scaled(pp[j] + tl, dg) == val, "p_1 %s: %s" % (name, floor_scaled(pp[j], dg)))
    # simple nonnormality bounds
    for b, c in ((2, 3), (2, 4), (3, 2), (3, 3), (4, 2), (10, 2)):
        pp, tl = digit_law(make_chain(c, lambda k, c=c: c), b, 80)
        if b >= 3:
            ok(pp[0] - tl >= Fraction(3, 7) and Fraction(3, 7) > Fraction(1, b), "p_0 >= 3/7 (b=%d,c=%d)" % (b, c))
        else:
            ok(pp[1] + tl <= Fraction(3, 8), "p_1 <= 3/8 (c=%d)" % c)
    # complement: binary digits of 1 - R_{2,2}
    w = level_values(a, 2, 10)
    n = 2 ** 9
    Rtr = sum(Fraction(1, 2 ** (2 ** k) - 1) for k in range(1, 12))
    Frm = sum(Fraction(1, 2 ** (2 ** k) + 1) for k in range(0, 12))
    ok(abs(Frm + Rtr - 1) < Fraction(1, 2 ** (2 ** 11)), "F = 1 - R")
    ok((2 ** n * Rtr) // 1 == w[9] and (2 ** n * Frm) // 1 == 2 ** n - 1 - w[9], "bitwise complement of the prefix")


# ----------------------------------------------------------------------------------------------------------------
# 6. support bound, waiting times, constants and caps
# ----------------------------------------------------------------------------------------------------------------
def check_support_and_caps():
    a = CHAINS["2^n"]
    w = level_values(a, 2, 15)
    for L in range(1, 7):
        j0 = j0_of(a, L)
        s0 = L + 1 if j0 == 1 else min(a(j0), 2 * a(j0 - 1) + L - 1)
        D = digits_of(w[14], 2, a(14))
        words = set(cyc_counts(D, L))
        bound = s0 + sum(trailing(digits_of(w[j], 2, a(j)), 1) + L for j in range(j0, 14))
        ok(len(words) <= bound, "support bound L=%d: %d <= %d" % (L, len(words), bound))
    # seed bound at every chain with j0 >= 2
    cnt = 0
    for name, ch in CHAINS.items():
        for b in (2, 3):
            kmax = max_level(ch, 3000)
            wv = level_values(ch, b, kmax + 1)
            for L in range(1, 30):
                j0 = j0_of(ch, L)
                if j0 > kmax:
                    continue
                D = digits_of(wv[j0], b, ch(j0))
                s = len(cyc_counts(D, L))
                if j0 == 1:
                    ok(s <= L + 1, "seed j0=1")
                else:
                    ok(s <= min(ch(j0), 2 * ch(j0 - 1) + L - 1), "seed bound %s b=%d L=%d" % (name, b, L))
                    ok(2 * ch(j0 - 1) + L - 1 <= 3 * L + 2 * j0 - 3, "seed <= 3L+2j0-3")
                cnt += 1
    # uniform constant A <= 2L^2+22L+50 over the bank, for the real j0 and s0
    for name, ch in CHAINS.items():
        for L in range(1, 70):
            j0 = j0_of(ch, L)
            s0 = L + 1 if j0 == 1 else min(ch(j0), 2 * ch(j0 - 1) + L - 1)
            K = L + 8
            ok(j0 <= K, "j0 <= L+8")
            A = s0 + (K - j0) * (K + L - 1)
            ok(A <= 2 * L * L + 22 * L + 50, "A bound %s L=%d" % (name, L))
    # caps
    caps = []
    for b in range(2, 11):
        L = 1
        while b ** L <= 2 * (2 * L * L + 22 * L + 50):
            L += 1
        ok(all(b ** M > 2 * (2 * M * M + 22 * M + 50) for M in range(L, 400)), "caps persist b=%d" % b)
        caps.append(L)
    ok(caps == [10, 6, 5, 4, 4, 3, 3, 3, 3], "caps %s" % caps)
    ok(2 ** 10 > 940 and 2 ** 9 < 820, "2^10 > 940, 2^9 < 820")
    # waiting times (2,2): T_L = 2, 5, 16, 2048 from the prefix of D_14
    D = digits_of(w[14], 2, a(14))
    for L, T in ((1, 2), (2, 5), (3, 16), (4, 2048)):
        seen = set()
        n = None
        for i in range(len(D) - L + 1):
            seen.add(tuple(D[i:i + L]))
            if len(seen) == 2 ** L:
                n = i + L
                break
        ok(n == T, "T_%d = %s" % (L, n))
    return cnt


# ----------------------------------------------------------------------------------------------------------------
# 7. schedule
# ----------------------------------------------------------------------------------------------------------------
def check_schedule():
    cnt = 0
    for name in ("2^n", "3^n", "(n+1)!"):
        a = CHAINS[name]
        for b, L in ((2, 3), (3, 2), (2, 2)):
            kmax = max_level(a, 20000) if name != "(n+1)!" else max_level(a, 20000)
            w = level_values(a, b, kmax + 1)
            s = 1
            while a(s) < L:
                s += 1
            for val in range(b ** L):
                for k in range(s, kmax + 1):
                    ends = (w[k] % (b ** L)) == val
                    sched = ((k - s - (val - w[s])) % (b ** L)) == 0
                    ok(ends == sched, "schedule %s b=%d L=%d val=%d k=%d" % (name, b, L, val, k))
                    cnt += 1
    return cnt


# ----------------------------------------------------------------------------------------------------------------
# 8. discrepancy enclosure
# ----------------------------------------------------------------------------------------------------------------
def disc_enclosure(a, b, L, K):
    C, j0 = word_table(a, b, L, K)
    aK = a(K)
    keys = sorted(
        (sum(d * b ** (L - 1 - i) for i, d in enumerate(w_)), v) for w_, v in C.items()
    )
    cum = 0
    nodes = [(0, 0), (b ** L, aK)]
    for val, v in keys:
        nodes.append((val, cum))
        cum += v
        nodes.append((val + 1, cum))
    ok(cum == aK, "cum total")
    hs = [Fraction(c, aK) - Fraction(n, b ** L) for n, c in nodes]
    d = max(hs) - min(hs)
    tau = Fraction(2 * (K + L + 1), 2 ** K)
    return d - 2 * tau, d + 2 * tau + Fraction(2, b ** L), len(C)


def dec(s):
    ip, fp = s.split(".")
    return Fraction(int(ip + fp), 10 ** len(fp))


TABLE = (
    ("2^n", 2, "0.211806683357029269532497753", "0.211806683357029269532497755", 11518),
    ("2^n", 3, "0.374715324615749501953192917", "0.374715324615749501953192918", 11662),
    ("3^n", 2, "0.363157361649048093979959275", "0.363157361649048093979959276", 11815),
    ("2^n", 4, "0.476795557946443100172423594", "0.476795557946443100172423595", 11707),
    ("2^n", 10, "0.684401761380444689521298087", "0.684401761380444689521298088", 11810),
)


def check_discrepancy():
    # the pairs in the manuscript table are (base b, chain); chain names 3^n with b=2 is the third row
    for name, b, lo_s, hi_s, supp in TABLE:
        a = CHAINS[name]
        lo, hi, size = disc_enclosure(a, b, 120, 105)
        ok(size == supp, "support size %s b=%d: %d" % (name, b, size))
        ok(dec(lo_s) <= lo and hi <= dec(hi_s), "enclosure inside the tabulated one: %s b=%d" % (name, b))
        ok(hi - lo < Fraction(1, 10 ** 27), "width")
        print("   D_inf(b=%d, a_n=%s) in [%s, %s]" % (b, name, floor_dec(lo, 27), ceil_dec(hi, 27)))
    # coarse level: the v1 grid enclosure at L = K = 21 (b = c = 2): 3725803421895/17592186044416 <= D <= 3726468153145/...
    a = CHAINS["2^n"]
    lo, hi, _ = disc_enclosure(a, 2, 21, 21)
    ok(Fraction(3725803421895, 17592186044416) <= hi and lo <= Fraction(3726468153145, 17592186044416), "overlap with v1 enclosure")
    ok(lo <= dec("0.211806683357029269532497754") <= hi, "coarse enclosure contains the 27-digit value")


def floor_dec(x, n):
    v = (x * 10 ** n) // 1
    s = str(v).rjust(n + 1, "0")
    return s[:-n] + "." + s[-n:]


def ceil_dec(x, n):
    v = -((-x * 10 ** n) // 1)
    s = str(v).rjust(n + 1, "0")
    return s[:-n] + "." + s[-n:]


# ----------------------------------------------------------------------------------------------------------------
# 9. simple nonnormality of every chain (Corollary on simple nonnormality) and the finite ones-count remainder
# ----------------------------------------------------------------------------------------------------------------
def check_simple_nonnormality():
    """Level-by-level facts behind the corollary and enclosure of the bias, over a bank of 729 chains x bases:
    first multiplier a_1 in {2,3,4}, multipliers m_1..m_4 in {2,3,4}, m_k = 2 afterwards, bases b = 2, 3, 4."""
    inst = 0
    K = 40
    for a1 in (2, 3, 4):
        for code in cartesian(3, 4):
            ms = tuple(c + 2 for c in code)
            a = make_chain(a1, lambda k, ms=ms: ms[k - 1] if k <= 4 else 2)
            for b in (2, 3, 4):
                for k, t, e in level_te_all(a, b, K):
                    ok(t <= k, "t_k <= k")
                    if t == 0:
                        ok(e == k % b, "last digit of w_k is k mod b when t_k = 0")
                    if b >= 3:
                        # delta_0(k) = t_k - [e_k = 0] is negative only at multiples of b, where it equals -1
                        d0 = t - (1 if e == 0 else 0)
                        ok(d0 >= 0 or (d0 == -1 and k % b == 0), "delta_0 loss only at multiples of b")
                    elif a1 >= 3:
                        ok((k % 2 == 1 and t >= 1) or (k % 2 == 0 and t == 0), "binary, a_1 >= 3: parity of k")
                    else:
                        r = k % 4
                        ok((r == 1 and t == 1) or (r in (0, 2) and t == 0) or (r == 3 and 2 <= t <= k), "binary, a_1 = 2: k mod 4")
                    inst += 1
                p, tl = digit_law(a, b, K)
                if b >= 3:
                    lower = 1 - Fraction(2 ** b, (2 ** b - 1) * a1)
                    ok(lower >= Fraction(3, 7) and p[0] + tl >= lower, "p_0 >= 1 - 2^b/((2^b-1) a_1)")
                    ok(p[0] - tl > Fraction(1, b), "p_0 > 1/b certified")
                elif a1 >= 3:
                    ok(p[1] + tl <= Fraction(4, 3 * a1) <= Fraction(4, 9), "p_1 <= 4/(3 a_1)")
                    ok(p[1] + tl < Fraction(1, 2), "p_1 < 1/2 certified")
                else:
                    ok(p[1] + tl >= Fraction(1, 2) + Fraction(37, 225 * a(5)), "p_1 >= 1/2 + 37/(225 a_5)")
                    ok(p[1] - tl > Fraction(1, 2), "p_1 > 1/2 certified")
                inst += 1
    # the series used in the binary a_1 = 2 argument: sum_m (6+4m)/2^(3+4m) = 188/225
    ok(sum(Fraction(6 + 4 * m, 2 ** (3 + 4 * m)) for m in range(0, 200)) < Fraction(188, 225)
       and Fraction(188, 225) - sum(Fraction(6 + 4 * m, 2 ** (3 + 4 * m)) for m in range(0, 200)) < Fraction(1, 2 ** 150), "188/225")
    ok(Fraction(1, 2) - Fraction(1, 2) + 1 - Fraction(188, 225) == Fraction(37, 225), "1 - 188/225 = 37/225")
    return inst


def check_ones_remainder():
    """(2,2): the exact one-count remainder |ones(N) - p_1 N| for N <= 2^16, and the proof bounds at N = 29045 and 2^16."""
    a = CHAINS["2^n"]
    w = level_values(a, 2, 16)
    D = digits_of(w[16], 2, a(16))
    p, tl = digit_law(a, 2, 120)
    lo, hi = p[1] - tl, p[1] + tl
    mid = (lo + hi) * Fraction(1, 2)
    ones = 0
    best, arg = Fraction(0), 0
    for N in range(1, len(D) + 1):
        ones += D[N - 1]
        dev = abs(ones - mid * N)
        if dev > best:
            best, arg = dev, N
    ok(arg == 29045, "argmax of the ones-count remainder is N = 29045 (got %d)" % arg)
    ok(best + (hi - lo) * len(D) < Fraction(34772, 10000) and best - (hi - lo) * len(D) > Fraction(34771, 10000), "3.4771 < max < 3.4772")
    # proof bounds for L = 1, j0 = 2, a_{j0} = 4: a_{j0} + sum_{i=2}^{K} (3i+7); refined: a_{j0} + 11 K + 6
    ok(j0_of(a, 1) == 2 and a(2) == 4, "j0 = 2 for (2,2), L = 1")
    for N, K, first, coarse, ref in ((29045, 14, 407, None, 164), (65536, 16, 514, 1087, 186)):
        ok(a(K) <= N < a(K + 1), "K_N")
        ok(4 + sum(3 * i + 7 for i in range(2, K + 1)) == first, "elementary bound at N=%d" % N)
        if coarse is not None:
            ok(4 + 3 * (16 + 3) ** 2 == coarse, "displayed coarse bound at N = 2^16")
        ok(4 + 11 * K + 2 + 4 == ref, "refined bound at N=%d" % N)
        ok(best <= ref, "the measured remainder is below the proof bound")


def main():
    audit_source(__file__)
    print("1. prefix law, reflection identity, counter law, run bound (10 chains x 6 bases)")
    lv = check_prefix_and_reflection()
    check_binary_nu2()
    print("   %d (chain, base, level) triples; t_k = nu_2(k+101) verified" % lv)
    print("2. carry-free block identity and its overflow control")
    n = check_blocks()
    print("   %d block identities" % n)
    print("3. cyclic step against brute force")
    n = check_cyclic_step()
    print("   %d (chain, base, L, level) triples" % n)
    print("4. word-frequency recursion and counting theorem for every N <= 4096")
    n = check_counts_real()
    print("   %d (word, N) instances" % n)
    print("5. digit laws and the Fermat complement")
    check_digit_laws()
    print("6. support bound, seed bound, uniform constant, nonnormality caps, waiting times")
    n = check_support_and_caps()
    print("   %d seed checks" % n)
    print("7. disjunctive schedule")
    n = check_schedule()
    print("   %d schedule instances" % n)
    print("8. discrepancy enclosures (L = 120, K = 105) against the manuscript table")
    check_discrepancy()
    print("9. simple nonnormality of every chain (729 chains x 3 bases) and the finite ones-count remainder")
    n = check_simple_nonnormality()
    print("   %d (chain, base, level) and (chain, base) instances" % n)
    check_ones_remainder()
    print("independent exact checks: %d assertions" % COUNT[0])
    print("all independent checks passed")


if __name__ == "__main__":
    main()
