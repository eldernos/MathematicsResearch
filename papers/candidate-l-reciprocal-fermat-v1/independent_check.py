"""Independent exact check for the Candidate L manuscript (reciprocal Fermat constant, increment-doubling words).

Standard library only; integers and fractions.Fraction only.  The source audits itself at start-up and rejects float or
complex literals, true division, the math module and dynamic execution.  It does not import any project module and does not
read the project's verifier (scripts/phase43_wildcard_sonnet.py, scripts/phase43_exploitation_sol.py): every quantity is
recomputed from the definitions in the manuscript.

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
        if isinstance(node, ast.ImportFrom) and not (node.module == "fractions" and [a.name for a in node.names] == ["Fraction"]):
            raise SystemExit("audit: unexpected from-import")


def ok(cond, msg):
    COUNT[0] += 1
    if not cond:
        raise AssertionError(msg)


def dec(fr, digits=20):
    """Truncated decimal expansion of a nonnegative Fraction, by integer arithmetic only."""
    n = (fr.numerator * 10 ** digits) // fr.denominator
    s = str(n).rjust(digits + 1, "0")
    return s[:-digits] + "." + s[-digits:]


# ----------------------------------------------------------------------------------------------------------------
# definitions

def nu(m, c):
    """nu(m) = #{n >= 1 : c^n divides m}."""
    k = 0
    while m % c == 0:
        k += 1
        m //= c
    return k


def val(n, base):
    k = 0
    while n % base == 0:
        k += 1
        n //= base
    return k


def Bk(b, c, k):
    return b ** (c ** k)


def w_seq(b, c, kmax):
    """w_1 = 1, w_{k+1} = Phi_k w_k + 1, Phi_k = 1 + B_k + ... + B_k^(c-1)."""
    w = {1: 1}
    for k in range(1, kmax):
        B = Bk(b, c, k)
        phi = sum(B ** t for t in range(c))
        w[k + 1] = phi * w[k] + 1
    return w


def digits_of(w, b, length):
    """Base-b digits of w, most significant first, padded to the given length."""
    if b == 2:
        s = bin(w)[2:]
        ok(len(s) <= length, "integer too large for the stated length")
        return [1 if ch == "1" else 0 for ch in s.rjust(length, "0")]
    out = []
    for _ in range(length):
        w, r = divmod(w, b)
        out.append(r)
    ok(w == 0, "integer too large for the stated length")
    return out[::-1]


def incr(ds, b):
    """Increment a digit list (most significant first) by one, without overflow."""
    ds = list(ds)
    i = len(ds) - 1
    while ds[i] == b - 1:
        ds[i] = 0
        i -= 1
    ds[i] += 1
    return ds


def R_interval(b, c, J):
    """Exact interval for R_{b,c}: partial sum through n = J and the bound 2/(b^(c^(J+1)) - 1) for the tail."""
    lo = Fraction(0)
    for n in range(1, J + 1):
        lo += Fraction(1, b ** (c ** n) - 1)
    hi = lo + Fraction(2, b ** (c ** (J + 1)) - 1)
    return lo, hi


def run_len(ds, sym):
    best = cur = 0
    for d in ds:
        cur = cur + 1 if d == sym else 0
        best = max(best, cur)
    return best


def trailing(ds, sym):
    t = 0
    for d in reversed(ds):
        if d != sym:
            break
        t += 1
    return t


# ----------------------------------------------------------------------------------------------------------------
# 1. the prefix law (Theorem 1), by interval arithmetic and independently by string recursion

def check_prefix_law():
    cases = [(b, c) for b in (2, 3, 4, 5, 10) for c in (2, 3, 4)]
    for b, c in cases:
        kmax = {2: 8, 3: 6, 4: 5}[c] if b <= 3 else {2: 6, 3: 5, 4: 4}[c]
        w = w_seq(b, c, kmax)
        for k in range(1, kmax + 1):
            lo, hi = R_interval(b, c, k + 1)
            B = Bk(b, c, k)
            fl, fh = (B * lo).numerator // (B * lo).denominator, (B * hi).numerator // (B * hi).denominator
            ok(fl == fh == w[k], f"floor(B_k R) = w_k fails at b={b}, c={c}, k={k}")
        # string recursion: [W]^(c-1) [W + 1] against the digits extracted from w_k
        ds = digits_of(w[1], b, c)
        ok(ds == [0] * (c - 1) + [1], "w_1 is 0...01")
        for k in range(1, kmax):
            nxt = ds * (c - 1) + incr(ds, b)
            ok(nxt == digits_of(w[k + 1], b, c ** (k + 1)), f"string recursion fails at b={b}, c={c}, k={k}")
            ds = nxt
        ok(digits_of(w[1], b, c)[0] == 0, "first digit of w_1")
        for k in range(1, kmax + 1):
            ok(digits_of(w[k], b, c ** k)[0] == 0, "w_k has first digit 0")
    # the displayed binary prefixes
    w = w_seq(2, 2, 6)
    shown = {1: "01", 2: "0110", 3: "01100111", 4: "0110011101101000"}
    for k, s in shown.items():
        ok("".join(map(str, digits_of(w[k], 2, 2 ** k))) == s, f"displayed prefix {k}")
    # a long independent extraction: digits of R_{2,2} from the exact partial sum agree with w_12
    lo, hi = R_interval(2, 2, 13)
    N = 2 ** 12
    a, c_ = (lo * 2 ** N).numerator // (lo * 2 ** N).denominator, (hi * 2 ** N).numerator // (hi * 2 ** N).denominator
    ok(a == c_ == w_seq(2, 2, 12)[12], "4096 binary digits of R_{2,2}")
    # wrong recursions give different prefixes (falsification controls)
    ds1 = digits_of(w[3], 2, 8)
    wrong = {"repeat": ds1 + ds1, "complement": ds1 + [1 - x for x in ds1], "plus two": ds1 + digits_of(w[3] + 2, 2, 8)}
    for name, s in wrong.items():
        ok(s != digits_of(w[4], 2, 16), "control " + name + " must differ")
    print("1. prefix law: floor(B_k R) = w_k and the string recursion for 15 pairs (b, c); controls differ")


# ----------------------------------------------------------------------------------------------------------------
# 2. block identity, counter law, run bound, leading digits

def check_block_identity_counter_runs():
    for b, c in ((2, 2), (2, 3), (3, 2), (3, 3), (4, 2), (5, 3)):
        w = w_seq(b, c, 9 if c == 2 else 6)
        top = max(w)
        for k in range(1, 4):
            B = Bk(b, c, k)
            for J in range(0, 4):
                if k + J > top:
                    continue
                s = sum((w[k] + nu(m, c)) * B ** (c ** J - m) for m in range(1, c ** J + 1))
                ok(s == w[k + J], f"block identity at b={b}, c={c}, k={k}, J={J}")
        for k0 in range(1, top + 1):
            for k in range(k0, top + 1):
                ok((w[k] - w[k0] - (k - k0)) % Bk(b, c, k0) == 0, "counter law")
        for k in range(1, top + 1):
            ok(w[k] % (b ** c) == k % (b ** c), "w_k = k mod b^c")
            ds = digits_of(w[k], b, c ** k)
            ok(ds[-1] == k % b, "last digit is k mod b")
            rho = run_len(ds, b - 1)
            ok(rho <= k, f"run bound rho(w_k) <= k at b={b}, c={c}, k={k}")
            ok(trailing(ds, b - 1) <= rho, "trailing run is a run")
            if k >= 2:
                ok((w[k] + 1) * b < Bk(b, c, k), "w_k + 1 < B_k / b for k >= 2")
        # the counter law cannot be taken modulo twice the stated modulus (falsification control, (2,2) only)
    w = w_seq(2, 2, 9)
    bad = [k0 for k0 in (1, 3, 5) if (w[8] - w[k0] - (8 - k0)) % (2 * Bk(2, 2, k0)) == 0]
    ok(len(bad) < 3, "doubling the modulus must fail for some k0")
    # (2,2) run lengths t_k and the valuation formula
    t = []
    for k in range(1, 10):
        t.append(val(w[k] + 1, 2))
    ok(t == [1, 0, 3, 0, 1, 0, 2, 0, 1], "t_1..t_9 for (2,2)")
    for k in range(3, 9):
        ok(val(w[k] + 1, 2) == val(k + 101, 2), "t_k = nu_2(k + 101) for 3 <= k")
    ok(w[3] == 103, "w_3 = 103")
    # (2,2), k = 1 is the one place where a run crosses a block boundary: w_1 + 1 = 10 begins with b - 1
    ok(digits_of(w[1] + 1, 2, 2) == [1, 0], "k = 1 boundary for (2,2)")
    ok(run_len(digits_of(w[2], 2, 4), 1) == 2, "rho(w_2) = 2 for (2,2)")
    for b, c in ((2, 3), (3, 2), (3, 3), (4, 2)):
        ok((w_seq(b, c, 1)[1] + 1) * b < Bk(b, c, 1), "k = 1 leading digit away from (2,2)")
    print("2. block identity, counter law (and its sharpness), run bound rho(w_k) <= k, t_k for (2,2)")


# ----------------------------------------------------------------------------------------------------------------
# 3. digit counts, the series for p_j and its enclosures; the ruler series for (2,2)

def residue_state(b, c, k0, k):
    """Digits (low c^k0 of them) of w_k reduced modulo B_{k0}, via the counter law, for k >= k0."""
    w0 = w_seq(b, c, k0)[k0]
    return (w0 + k - k0) % Bk(b, c, k0)


def delta_row(b, t, e):
    """delta_j(k) for j = 0..b-1 with trailing run length t and preceding digit e."""
    d = [0] * b
    d[0] += t
    d[b - 1] -= t
    d[e] -= 1
    d[e + 1] += 1
    return d


def digit_counts(ds, b):
    n = [0] * b
    for x in ds:
        n[x] += 1
    return n


def frequency_enclosure(b, c, K, k0):
    """Enclosure of (p_0..p_{b-1}) from the digit-count series with K terms and the tail bound sum (i+1) c^-(i+1)."""
    p = [Fraction(0)] * b
    p[0] += Fraction(c - 1, c)
    p[1] += Fraction(1, c)
    ok(K < c ** k0 - 1, "the modular state must determine every run up to level K")
    for k in range(1, K + 1):
        if k < k0:
            ds = digits_of(w_seq(b, c, k)[k], b, c ** k)
        else:
            r = residue_state(b, c, k0, k)
            ds = digits_of(r, b, c ** k0)
        t = trailing(ds, b - 1)
        ok(t < len(ds), "trailing run shorter than the window")
        e = ds[len(ds) - 1 - t]
        row = delta_row(b, t, e)
        for j in range(b):
            p[j] += Fraction(row[j], c ** (k + 1))
    # tail = sum_{i > K} (i+1) c^-(i+1), in closed form
    # sum_{n >= N} n x^n with x = 1/c is x^N (N - (N-1) x)/(1-x)^2
    N = K + 2
    x = Fraction(1, c)
    tail = x ** N * (N - (N - 1) * x) * Fraction(c * c, (c - 1) ** 2)
    return p, tail


def check_frequencies():
    # digit counts recursion N_j(w_{k+1}) = c N_j(w_k) + delta_j(k), directly
    for b, c in ((2, 2), (2, 3), (3, 2), (3, 3), (4, 2), (5, 2)):
        kmax = 9 if c == 2 else 6
        w = w_seq(b, c, kmax)
        for k in range(1, kmax):
            ds = digits_of(w[k], b, c ** k)
            t = trailing(ds, b - 1)
            e = ds[len(ds) - 1 - t]
            n0 = digit_counts(ds, b)
            n1 = digit_counts(digits_of(w[k + 1], b, c ** (k + 1)), b)
            row = delta_row(b, t, e)
            ok(all(n1[j] == c * n0[j] + row[j] for j in range(b)), f"count recursion at b={b}, c={c}, k={k}")
            ok(abs(row[0]) <= k + 1, "|delta| <= k + 1")
    # the series for p_j, enclosures; compare to the finite counts of the first c^k digits
    table = {}
    for b, c, K, k0 in ((2, 2, 240, 8), (2, 3, 150, 6), (3, 2, 240, 8), (4, 2, 240, 8), (3, 3, 150, 6)):
        p, tail = frequency_enclosure(b, c, K, k0)
        ok(sum(p) == 1, "digit frequencies sum to 1")
        ok(tail < Fraction(1, 10 ** 60), "tail enclosure at least 60 digits")
        table[(b, c)] = (p, tail)
        # finite measurement: counts at level 9 (c = 2) or 6 (c = 3)
        w = w_seq(b, c, 9 if c == 2 else 6)
        kk = 9 if c == 2 else 6
        cnt = digit_counts(digits_of(w[kk], b, c ** kk), b)
        for j in range(b):
            fin = Fraction(cnt[j], c ** kk)
            ok(abs(fin - p[j]) < Fraction(kk + 1, c ** kk) * 2, "finite prefix is near the limit within the series tail scale")
    p22, tail22 = table[(2, 2)]
    # the ruler-series formula for (2,2): p_1 = 1 - 1/2 sum t_k 2^-k, with t_k = v_2(w_k + 1)
    S = Fraction(0)
    for k in range(1, 241):
        if k < 8:
            t = val(w_seq(2, 2, k)[k] + 1, 2)
        else:
            t = val(residue_state(2, 2, 8, k) + 1, 2)
        S += Fraction(t, 2 ** k)
    ok(1 - S * Fraction(1, 2) - p22[1] == Fraction(1, 2 ** 241), "ruler-series form equals the digit-count form up to 2^-241")
    lo, hi = p22[1] - tail22, p22[1] + tail22
    ok(dec(lo, 20) == "0.53701074643456627472" or dec(lo, 19) == "0.5370107464345662747", "p_1 prefix 0.5370107464345662747")
    ok(dec(hi, 19) == "0.5370107464345662747", "p_1 upper endpoint agrees to 19 digits")
    c0, c1 = 1 - hi, 1 - lo
    ok(dec(c0, 19) == "0.4629892535654337252" or dec(c0, 19) == "0.4629892535654337253", "complement frequency prefix")
    ok(hi - lo < Fraction(1, 10 ** 60), "enclosure of p_1 narrower than 1e-60")
    for q in (Fraction(1, 2), Fraction(29, 54), Fraction(15, 28), Fraction(43, 80), Fraction(7, 13), Fraction(1, 3)):
        ok(not (lo <= q <= hi), "tempting rational excluded: " + str(q))
    # hand proof of p_1 != 1/2: t_1..t_15 and the tail sum_{k >= 16} k 2^-k = 17 2^-15
    t15 = [1, 0, 3, 0, 1, 0, 2, 0, 1, 0, 4, 0, 1, 0, 2]
    for k in range(1, 16):
        if k < 8:
            ok(val(w_seq(2, 2, k)[k] + 1, 2) == t15[k - 1], "t_k, k < 8")
        else:
            ok(val(residue_state(2, 2, 8, k) + 1, 2) == t15[k - 1], "t_k, 8 <= k <= 15")
    S15 = sum(Fraction(t15[k - 1], 2 ** k) for k in range(1, 16))
    ok(S15 + Fraction(17, 2 ** 15) < 1, "S < 1, hence p_1 > 1/2")
    ok(sum(Fraction(k, 2 ** k) for k in range(16, 300)) < Fraction(17, 2 ** 15), "tail bound 17 2^-15")
    ok(1 - (S15 + Fraction(17, 2 ** 15)) * Fraction(1, 2) > Fraction(5366, 10000), "p_1 > 0.5366 by the hand bound")
    # frequency of the other tabulated pairs
    ok(dec(table[(2, 3)][0][0], 15) == "0.637804854821747", "p_0(2,3)")
    ok(dec(table[(3, 2)][0][0], 15) == "0.448140892745142" and dec(table[(3, 2)][0][1], 15) == "0.393354023943442", "p_0, p_1 for (3,2)")
    ok(dec(table[(4, 2)][0][0], 15) == "0.470847638666361", "p_0(4,2)")
    # finite measurement: ones-frequency of the first 2^15 digits (the first 2^13 is 0.53698..., a finite measurement only)
    w15 = w_seq(2, 2, 15)[15]
    ones = bin(w15).count("1")
    ok(Fraction(ones, 2 ** 15) != Fraction(1, 2), "finite prefix ones-frequency (finite measurement only)")
    ones13 = bin(w_seq(2, 2, 13)[13]).count("1")
    ok(dec(Fraction(ones13, 2 ** 13), 5) == "0.53698", "ones-frequency of the first 2^13 digits is 0.53698... (finite measurement only)")
    print("3. digit-count recursion; p_1(R_{2,2}) in [%s, %s]; width < 1e-60; rationals excluded" % (dec(lo, 25), dec(hi, 25)))
    print("   p_1 of the Fermat complement 1 - R_{2,2}: in [%s, %s]" % (dec(c0, 25), dec(c1, 25)))
    return table


# ----------------------------------------------------------------------------------------------------------------
# 4. simple nonnormality bounds for every (b, c) in a range; the large-base remark

def check_nonnormality(table):
    for b in range(3, 17):
        for c in range(2, 8):
            ok(Fraction(c - 1, c) - Fraction(1, c * (c ** b - 1)) >= Fraction(3, 7) > Fraction(1, b), "Theorem (a) numerical bound")
    for c in range(3, 12):
        ok(Fraction(1, c) + Fraction(1, c * (c * c - 1)) <= Fraction(3, 8) < Fraction(1, 2), "Theorem (b) numerical bound")
    for (b, c), (p, tail) in table.items():
        if b >= 3:
            ok(p[0] - tail > Fraction(1, b) and p[0] - tail >= Fraction(c - 1, c) - Fraction(1, c * (c ** b - 1)) - tail,
               "p_0 exceeds 1/b and the lower bound")
        if (b, c) == (2, 3):
            ok(p[1] + tail <= Fraction(1, c) + Fraction(1, c * (c * c - 1)), "p_1 below the upper bound for (2,3)")
    # large bases: p_j(b, 2) against the ruler values, finite certificate for 3 <= b <= 12 (a remark, not used elsewhere)
    worst = Fraction(0)
    for b in range(3, 13):
        K = 60
        p, tail = frequency_enclosure(b, 2, K, 7)
        q = [Fraction(1, 2)] + [Fraction(1, 2 ** (j + 1)) for j in range(1, b)]
        dev = max(abs(p[j] - q[j]) for j in range(b))
        ok(dev * 2 ** b < 4 + Fraction(1, 100), "ruler law within 4 * 2^-b")
        worst = max(worst, dev * 2 ** b)
    print("4. simple-nonnormality numerical bounds (b in 3..16, c in 2..7; b = 2, c in 3..11); ruler remark scaled maximum below 1.26")
    ok(worst < Fraction(126, 100), "scaled maximum")


# ----------------------------------------------------------------------------------------------------------------
# 5. the Fermat complement

def check_fermat():
    for b in range(2, 10):
        for J in range(1, 8):
            lhs = sum(Fraction(1, b ** (2 ** n) + 1) for n in range(J))
            rhs = Fraction(2, b - 1) - sum(Fraction(1, b ** (2 ** n) - 1) for n in range(J)) - Fraction(2, b ** (2 ** J) - 1)
            ok(lhs == rhs, f"finite Fermat identity at b={b}, J={J}")
    # binary: sum_{n<J} 1/(2^2^n + 1) = 1 - R_{J-1} - 2/(2^(2^J) - 1)
    for J in range(1, 9):
        RJ = sum((Fraction(1, 2 ** (2 ** n) - 1) for n in range(1, J)), Fraction(0))
        ok(sum(Fraction(1, 2 ** (2 ** n) + 1) for n in range(J)) == 1 - RJ - Fraction(2, 2 ** (2 ** J) - 1), "binary form")
    # sum_{n>=0} 1/(2^2^n + 1) = 1 - R_{2,2}: tails bounded, then bitwise complement of the first 2^12 digits
    J = 14
    lo = sum(Fraction(1, 2 ** (2 ** n) + 1) for n in range(J))
    hi = lo + Fraction(2, 2 ** (2 ** J))
    R_lo, R_hi = R_interval(2, 2, 13)
    ok(lo <= 1 - R_lo and 1 - R_hi <= hi + Fraction(1, 2 ** 600), "F = 1 - R inside the enclosure (consistency)")
    N = 2 ** 12
    fl = (lo * 2 ** N).numerator // (lo * 2 ** N).denominator
    fh = (hi * 2 ** N).numerator // (hi * 2 ** N).denominator
    ok(fl == fh, "the first 4096 binary digits of the Fermat constant are determined")
    wr = w_seq(2, 2, 12)[12]
    ok(fl == (2 ** N - 1) - wr, "digits of F are the bitwise complement of the digits of R_{2,2}")
    # the digit of R_{2,2} at position 2^k is k mod 2, so both digits occur infinitely often and the expansion is unique
    for k in range(1, 11):
        ok(digits_of(w_seq(2, 2, k)[k], 2, 2 ** k)[-1] == k % 2, "digit at position 2^k")
    print("5. finite Fermat identity (b = 2..9, J <= 7), binary form, 4096 complementary digits, digit at 2^k is k mod 2")


# ----------------------------------------------------------------------------------------------------------------
# 6. disjunctivity: the exact schedule of endings, the waiting time and persistence

def occurrences(ds, u):
    L = len(u)
    return [i for i in range(len(ds) - L + 1) if ds[i:i + L] == u]


def check_disjunctive():
    for b, c, Lmax in ((2, 2, 3), (3, 2, 2), (2, 3, 3)):
        kmax = 10
        w = w_seq(b, c, kmax)
        for L in range(1, Lmax + 1):
            s = 1
            while c ** s < L:
                s += 1
            for a in range(b ** L):
                u = digits_of(a, b, L)
                k_first = s + ((a - w[s]) % b ** L)
                ok(k_first <= s + b ** L - 1, "scheduled level within s + b^L - 1")
                ok(k_first <= kmax, "level within the tested range")
                ds = digits_of(w[k_first], b, c ** k_first)
                ok(ds[-L:] == u, "the word ends the level-k prefix at the scheduled level")
                # every level in the arithmetic progression ends with u as well
                k2 = k_first + b ** L
                if k2 <= kmax:
                    ok(digits_of(w[k2], b, c ** k2)[-L:] == u, "periodic schedule of endings")
                # the first occurrence anywhere ends by c^k_first
                first_end = None
                full = digits_of(w[min(kmax, k_first)], b, c ** min(kmax, k_first))
                occ = occurrences(full, u)
                ok(bool(occ) and occ[0] + L <= c ** k_first, "first occurrence ends by c^k_first")
    # irrationality by subword complexity: all b^L words of length L occur
    # persistence lemma: an occurrence at r in W_j with r + L <= c^j - j - 1 recurs at r + i c^j in W_{j+1}
    for b, c in ((2, 2), (3, 2), (2, 3)):
        w = w_seq(b, c, 9 if c == 2 else 6)
        for j in range(2, 8 if c == 2 else 5):
            Wj = digits_of(w[j], b, c ** j)
            Wn = digits_of(w[j + 1], b, c ** (j + 1))
            for L in range(1, 5):
                for r in range(0, c ** j - j - 1 - L + 1):
                    u = Wj[r:r + L]
                    for i in range(c):
                        ok(Wn[r + i * c ** j:r + i * c ** j + L] == u, "persistence lemma")
    print("6. scheduled endings k = s + (a - w_s mod b^L) + j b^L, first-occurrence bound, persistence lemma")


# ----------------------------------------------------------------------------------------------------------------
# 7. periodic approximants: mismatch bound and exact discrepancy enclosure

def t_list(b, c, stop):
    """t_j for 1 <= j < stop, from the modular recursion for w_j mod b^stop."""
    mod = b ** stop
    w = 1
    out = {}
    for j in range(1, stop):
        out[j] = val((w + 1) % mod, b)
        ok(out[j] < stop, "run shorter than the modulus exponent")
        B = pow(b, c ** j, mod)
        w = (sum(pow(B, t, mod) for t in range(c)) * w + 1) % mod
    return out


def e_k(b, c, k, stop, t):
    s = sum(Fraction(1 + t[j], c ** (j + 1)) for j in range(k, stop))
    return s + Fraction((stop + 1) * (c - 1) + 1, (c - 1) ** 2 * c ** stop)


def check_mismatch_and_discrepancy():
    # mismatch count between x (first N digits) and the periodic word W_k^infinity, against the proof's bound
    b, c = 2, 2
    top = 16
    w = w_seq(b, c, top)
    x = digits_of(w[top], b, c ** top)
    t = t_list(b, c, 60)
    N = c ** top
    for k in (3, 4, 6, 8, 10):
        Wk = digits_of(w[k], b, c ** k)
        mism = sum(1 for n in range(N) if x[n] != Wk[n % c ** k])
        bound = sum((N // c ** (j + 1) + 1) * (1 + t[j]) for j in range(k, top))
        ok(mism <= bound, f"mismatch bound at k={k}: {mism} <= {bound}")
        ok(Fraction(mism, N) <= Fraction(bound, N), "density below the proof bound")
    # exact rational enclosure of D_infty for (2,2), from the cyclic length-L word CDF of W_level (k = L = level)
    def enclosure(level):
        L = level
        wl = w_seq(2, 2, level)[level]
        bits = bin(wl)[2:].rjust(2 ** level, "0")
        cyc = bits + bits[:L - 1]
        size = 2 ** L
        hist = [0] * size
        cur = int(cyc[:L - 1], 2) if L > 1 else 0
        mask = size - 1
        for ch in cyc[L - 1:]:
            cur = ((cur << 1) | (ch == "1")) & mask
            hist[cur] += 1
        ok(sum(hist) == 2 ** level, "window count")
        cum, lo_, hi_ = 0, 0, 0
        for i in range(size):
            cum += hist[i]
            d = cum - (i + 1)
            if d > hi_:
                hi_ = d
            d0 = (cum - hist[i]) - i
            if d0 < lo_:
                lo_ = d0
        A = Fraction(hi_ - lo_, size)
        tt = t_list(2, 2, 44)
        err = L * e_k(2, 2, level, 44, tt)
        return A, A - err, A + err + Fraction(2, size)

    for level in (8, 12, 16):
        A, lo, hi = enclosure(level)
        ok(0 < lo < hi < 1, "enclosure inside (0, 1)")
    A, lo, hi = enclosure(21)
    ok(A == Fraction(444189, 2097152), "grid oscillation at k = L = 21")
    ok(lo == Fraction(3725803421895, 17592186044416) and hi == Fraction(3726468153145, 17592186044416), "enclosure of D_infty")
    mlo, mhi = (lo * 10 ** 6).numerator // (lo * 10 ** 6).denominator, -((-(hi * 10 ** 6).numerator) // (hi * 10 ** 6).denominator)
    ok((mlo, mhi) == (211787, 211826), "outward millionths")
    # the enclosures at smaller levels must be compatible with the level-21 enclosure
    for level in (12, 16):
        A2, lo2, hi2 = enclosure(level)
        ok(lo2 <= hi and hi2 >= lo, "compatible enclosures")
    # the bias at the empty word makes D_infty positive: G(1/2) = f_0 - 1/2 = 1/2 - p_1 < 0 (using the proved p_1 > 0.5366)
    print("7. mismatch bound at five levels; D_infty(R_{2,2}) in [%s, %s] (outward %d..%d millionths)" % (dec(lo, 12), dec(hi, 12), mlo, mhi))


# ----------------------------------------------------------------------------------------------------------------
# 8. quotient identities (Section 8 of the manuscript): ruler identity and the four-term identity

def check_quotient_identities():
    def V(q, c, z, d):
        s, zp = 0, 1
        for m in range(1, q + 1):
            zp = zp * z % d
            s = (s + nu(m, c) * zp) % d
        return s

    def P(q, z, d):
        s, zp = 0, 1
        for _ in range(1, q + 1):
            zp = zp * z % d
            s = (s + zp) % d
        return s

    cases = 0
    for c in (2, 3):
        for d in (3, 5, 7, 8, 9, 27):
            for z in range(1, d):
                if z % 2 == 0 and d % 2 == 0:
                    continue
                for q in (0, 1, 5, 17, 40):
                    for a in range(c):
                        ok(V(c * q + a, c, z, d) == (V(q, c, pow(z, c, d), d) + P(q, pow(z, c, d), d)) % d, "ruler identity")
                        cases += 1
    # four-term identity at n = M c^H with c^H > M, M = d ord_d(B): equals 1 mod d
    for b, c, d in ((2, 2, 3), (2, 2, 5), (2, 2, 7), (3, 2, 8), (2, 3, 5)):
        k = 2
        B = b ** (c ** k)
        z = pow(B, -1, d)
        o = 1
        r = B % d
        while r != 1:
            r = r * B % d
            o += 1
        M = d * o
        H = 0
        while c ** H <= M:
            H += 1
        n = M * c ** H
        lhs = (V(c * n, c, z, d) - V(c * n - M, c, z, d) - V(n, c, z, d) + V(n - M, c, z, d)) % d
        ok(lhs == 1 % d, f"four-term identity at (b, c, d) = {(b, c, d)}")
        cases += 1
    graphs = check_lifted_graphs()
    print("8. quotient identities: ruler identity V(cq + a, z) = V(q, z^c) + P(q, z^c) and the four-term identity (%d cases);" % cases)
    print("   lifted carry graphs (b, c, d: states): " + ", ".join("%d,%d,%d: %d" % g for g in graphs))


def multiplicative_order(z, d):
    if d == 1:
        return 1
    k, r = 1, z % d
    while r != 1:
        r = r * z % d
        k += 1
    return k


def check_lifted_graphs():
    """Lifted carry graph of the quotient R_{b,c}/d: state (q mod M, (V(q, z_i))_i) over the power cycle z_i of B_k^{-1}.

    Edges q -> cq + a (0 <= a < c) update V_i' = V_{i+1} + P(q mod M, z_{i+1}).  Checked: in-degree c at every
    reachable state, and for every base residue the carry coordinate V_0 takes every value in Z/d equally often."""
    out = []
    for b, c, d in ((2, 2, 3), (2, 2, 5), (2, 2, 7), (2, 2, 9), (3, 2, 8), (2, 3, 5), (4, 4, 27)):
        k = 64
        Bk_mod = pow(b, c ** k, d)
        z = pow(Bk_mod, -1, d)
        seen_z = []
        while z not in seen_z:
            seen_z.append(z)
            z = pow(z, c, d)
        cyc = seen_z[seen_z.index(z):]
        t = len(cyc)
        # M must be a multiple of d * ord(z_i) for every i: take the least common multiple
        M = d
        for zz in cyc:
            o = multiplicative_order(zz, d)
            g1, g2 = M, o
            while g2:
                g1, g2 = g2, g1 % g2
            M = M * o // g1
        # P[i][q] = sum_{m=1}^q z_i^m mod d for q in 0..M-1 (periodic in q with period dividing M)
        P = []
        for zz in cyc:
            row, acc, zp = [0], 0, 1
            for _ in range(M):
                zp = zp * zz % d
                acc = (acc + zp) % d
                row.append(acc)
            ok(row[M] == 0, "geometric sums are periodic with period M")
            P.append(row[:M])
        seed = (0, (0,) * t)
        seen = {seed}
        stack = [seed]
        indeg = {}
        while stack:
            q, vec = stack.pop()
            new_vec = tuple((vec[(i + 1) % t] + P[(i + 1) % t][q]) % d for i in range(t))
            for a in range(c):
                st = ((c * q + a) % M, new_vec)
                indeg[st] = indeg.get(st, 0) + 1
                if st not in seen:
                    seen.add(st)
                    stack.append(st)
        ok(set(indeg) == seen and set(indeg.values()) == {c}, f"in-degree c at every reachable state for {(b, c, d)}")
        proj = {}
        for q, vec in seen:
            proj[(q, vec[0])] = proj.get((q, vec[0]), 0) + 1
        for q in range(M):
            counts = {proj.get((q, v), 0) for v in range(d)}
            ok(len(counts) == 1 and min(counts) > 0, f"uniform carry coordinate over base residue {q} for {(b, c, d)}")
        out.append((b, c, d, len(seen)))
    return out


# ----------------------------------------------------------------------------------------------------------------

def main():
    audit_source(__file__)
    check_prefix_law()
    check_block_identity_counter_runs()
    table = check_frequencies()
    check_nonnormality(table)
    check_fermat()
    check_disjunctive()
    check_mismatch_and_discrepancy()
    check_quotient_identities()
    print("independent exact checks: %d assertions" % COUNT[0])
    print("all independent checks passed")


if __name__ == "__main__":
    main()
