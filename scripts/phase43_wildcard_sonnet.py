"""Phase 43 W1-W2-Wildcard-Sonnet: increment-doubling words for Lambert-type constants.

For integers b, c >= 2 let R(b, c) = sum_{n>=1} 1/(b^(c^n) - 1).  The script certifies, in exact
integer / Fraction arithmetic only, the finite witnesses and negative controls behind

  Theorem 1 (prefix law)      w_1 = 1, w_{k+1} = (1 + B_k + ... + B_k^(c-1)) w_k + 1, B_k = b^(c^k);
  Lemma 2   (block identity)  w_{k+J} = sum_m (w_k + nu_c(m)) B_k^(c^J - m);
  Theorem 3 (counter law)     w_k = w_{k0} + (k - k0) mod b^(c^k0), in particular w_k = k mod b^c;
  Theorem 4 (digit series)    p_j = [j=0](c-1)/c + [j=1]/c + sum_k c^-(k+1) delta_j(k);
  Theorem 5 (nonnormality)    simple nonnormality for (b, c) != (2, 2) elementary, (2, 2) by interval;
  Proposition 6 (Fermat dual) sum_{n>=0} 1/(b^(2^n)+1) = 1/(b-1) - R(b, 2), binary complement for b = 2.

An embedded AST audit rejects float and complex literals, true division, math imports and float
calls.  Cross-provider AI review is not independent human peer review.
"""

import ast
from fractions import Fraction as F
from pathlib import Path

HALF = F(1, 2)


def audit():
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    banned_names = {"math", "cmath", "float", "complex", "sqrt", "round", "numpy", "decimal"}
    counts = {"float_or_complex_literals": 0, "true_divisions": 0, "math_or_float_calls": 0}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            counts["float_or_complex_literals"] += 1
        if isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(node.op, ast.Div):
            counts["true_divisions"] += 1
        if isinstance(node, ast.Name) and node.id in banned_names:
            counts["math_or_float_calls"] += 1
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) \
                and node.value.id in banned_names:
            counts["math_or_float_calls"] += 1
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [item.name for item in node.names]
            module = getattr(node, "module", None)
            assert "math" not in names and module != "math", node
    assert all(v == 0 for v in counts.values()), counts
    print("AST audit: 0 float/complex literals, 0 true divisions, 0 math/float calls")


# ---------------------------------------------------------------------------
# Core objects
# ---------------------------------------------------------------------------

def nu(c, m):
    """nu_c(m) = #{n >= 1 : c^n divides m}."""
    n, p = 0, c
    while m % p == 0:
        n += 1
        p *= c
    return n


def phi(b, c, k):
    B = b ** (c ** k)
    return sum(B ** i for i in range(c))


def w_list(b, c, K):
    """[None, w_1, ..., w_K] from the prefix recursion."""
    w = [None, 1]
    for k in range(1, K):
        w.append(phi(b, c, k) * w[k] + 1)
    return w


def dc_digits(n, b, length):
    """Big-endian base-b digits of n padded to `length` digits (divide and conquer)."""
    if length <= 32:
        out = []
        for _ in range(length):
            out.append(n % b)
            n //= b
        assert n == 0
        return out[::-1]
    low = length // 2
    q, r = divmod(n, b ** low)
    return dc_digits(q, b, length - low) + dc_digits(r, b, low)


def count_digit(w, b, length):
    cnt = [0] * b
    for d in dc_digits(w, b, length):
        cnt[d] += 1
    return cnt


def trailing_run(digits, b):
    """(t, e): trailing run of the digit b-1 and the digit just before it (big-endian input)."""
    t = 0
    while t < len(digits) and digits[len(digits) - 1 - t] == b - 1:
        t += 1
    assert t < len(digits)
    return t, digits[len(digits) - 1 - t]


def longest_run(digits, v):
    best = cur = 0
    for d in digits:
        cur = cur + 1 if d == v else 0
        best = max(best, cur)
    return best


def occurrences(seq, word):
    L = len(word)
    return sum(1 for i in range(len(seq) - L + 1) if tuple(seq[i:i + L]) == word)


def R_partial(b, c, J):
    return sum(F(1, b ** (c ** n) - 1) for n in range(1, J + 1))


def tail_weight(c, K):
    """Exact sum_{i>K} (i+1) c^-(i+1) (bound for |tail of the delta series|)."""
    x = F(1, c)
    N = K + 2
    return x ** N * (N - (N - 1) * x) * (1 - x) ** -2


def floor_scaled(q, digits):
    """floor(q * 10^digits) for a nonnegative Fraction, as a decimal string."""
    n = (q.numerator * 10 ** digits) // q.denominator
    s = str(n).rjust(digits + 1, "0")
    return s[:-digits] + "." + s[-digits:]


# ---------------------------------------------------------------------------
# Theorem 1: prefix law, certified by interval arithmetic on the exact series
# ---------------------------------------------------------------------------

def certify_prefix(b, c, k, w):
    B = b ** (c ** k)
    J = 1
    while c ** (J + 1) <= c ** k + 64:
        J += 1
    S = R_partial(b, c, J)
    U = F(2, b ** (c ** (J + 1)) - 1)       # tail of the series after J terms is <= U
    lo, hi = B * S, B * (S + U)
    assert lo.numerator // lo.denominator == w[k] == hi.numerator // hi.denominator, (b, c, k)


def check_prefix_law():
    grid = [(2, 2, 8), (3, 2, 6), (4, 2, 5), (10, 2, 5), (2, 3, 5), (3, 3, 4), (2, 4, 4),
            (5, 3, 4), (2, 5, 3), (7, 5, 3)]
    total = 0
    for b, c, K in grid:
        w = w_list(b, c, K + 1)
        for k in range(1, K + 1):
            certify_prefix(b, c, k, w)
            total += 1
        # leading digit zero and no overflow: w_k < B_k / b
        for k in range(1, K + 1):
            assert w[k] * b < b ** (c ** k)
    print("Theorem 1: floor(B_k R) = w_k certified by interval arithmetic for", total, "(b,c,k)")
    # the first words of (2,2)
    w = w_list(2, 2, 5)
    assert [bin(w[k])[2:].zfill(2 ** k) for k in (1, 2, 3, 4)] == [
        "01", "0110", "01100111", "0110011101101000"]
    print("  (2,2) prefixes: 01, 0110, 01100111, 0110011101101000")
    # the inequality P_k + E_k < 1 used in the proof: P_k <= R < 0.41, E_k <= (2B-1)/(B-1)^2
    R22 = R_partial(2, 2, 6) + F(2, 2 ** 128 - 1)
    assert R22 < F(41, 100)
    for B in (4, 8, 9, 16, 256):
        assert F(2 * B - 1, (B - 1) ** 2) < F(78, 100)
    assert F(2 * 16 - 1, 15 ** 2) + F(41, 100) < 1
    print("  proof inequality: R <= R(2,2) < 0.41 and E_k <= (2B-1)/(B-1)^2 verified")


# ---------------------------------------------------------------------------
# Lemma 2: block identity
# ---------------------------------------------------------------------------

def check_block_identity():
    n, fits, overflow = 0, 0, []
    for b, c, kmax, Jmax in [(2, 2, 5, 7), (3, 2, 4, 6), (10, 2, 3, 6), (2, 3, 3, 4), (3, 3, 3, 3),
                             (2, 4, 3, 3), (4, 5, 2, 3)]:
        w = w_list(b, c, kmax + Jmax + 1)
        for k in range(1, kmax + 1):
            B = b ** (c ** k)
            for J in range(0, Jmax + 1):
                rhs = sum((w[k] + nu(c, m)) * B ** (c ** J - m) for m in range(1, c ** J + 1))
                assert w[k + J] == rhs, (b, c, k, J)
                n += 1
                if w[k] + J < B:             # every block fits: the identity is a digit statement
                    fits += 1
                else:                        # overflow: blocks are no longer base-B digits
                    overflow.append((b, c, k, J))
    print("Lemma 2: w_{k+J} = sum_m (w_k + nu(m)) B_k^(c^J-m) verified for", n, "(b,c,k,J);",
          fits, "satisfy w_k + J < B_k (blocks are digits)")
    assert (2, 2, 1, 3) in overflow and (2, 2, 2, 7) not in overflow
    print("  honest boundary: (2,2,k=1,J=3) overflows (w_1 + nu(8) = 4 = B_1), so Lemma 2 is a digit statement"
          " only for J <= B_k - w_k - 1")


# ---------------------------------------------------------------------------
# Theorem 3: counter law, run bound
# ---------------------------------------------------------------------------

def check_counter_law():
    n = 0
    for b, c, K in [(2, 2, 12), (3, 2, 10), (10, 2, 8), (2, 3, 6), (3, 3, 6), (2, 4, 5), (5, 3, 5)]:
        w = w_list(b, c, K + 1)
        for k0 in range(1, K + 1):
            mod = b ** (c ** k0)
            for k in range(k0, K + 1):
                assert (w[k] - w[k0] - (k - k0)) % mod == 0, (b, c, k0, k)
                n += 1
        for k in range(1, K + 1):
            assert (w[k] - k) % (b ** c) == 0
            digits = dc_digits(w[k], b, c ** k)
            assert digits[0] == 0                       # leading digit zero
            rho = longest_run(digits, b - 1)
            t, e = trailing_run(digits, b)
            assert rho <= k and t <= k, (b, c, k, rho, t)
            assert t <= rho
    print("Theorem 3: w_k = w_k0 + k - k0 mod b^(c^k0), w_k = k mod b^c, and the run bound rho <= k:",
          n, "congruences")
    # sharpness: the congruence cannot be taken modulo b^(c^k0) * b in general
    w = w_list(2, 2, 8)
    broke = [k0 for k0 in range(1, 6) if (w[k0 + 1] - w[k0] - 1) % (2 ** (2 ** k0 + 1)) != 0]
    print("  negative control (modulus doubled) fails at k0 =", broke)
    assert broke != []


def check_run_boundaries():
    # Theorem 3(d): no run of b-1 crosses a block boundary of [w_k]^(c-1)[w_k + 1] when both w_k and
    # w_k + 1 begin with the digit 0, i.e. (w_k + 1) b < B_k.  This holds for every k >= 2, and for
    # k = 1 exactly when (b, c) != (2, 2), where w_1 + 1 = 10 begins with the digit 1 = b - 1.
    checked = 0
    for b, c, K in [(2, 2, 12), (3, 2, 10), (4, 2, 8), (10, 2, 7), (2, 3, 6), (3, 3, 5), (2, 4, 5),
                    (5, 3, 4), (2, 5, 3), (7, 5, 3), (2, 6, 3), (3, 7, 2)]:
        w = w_list(b, c, K + 1)
        for k in range(1, K + 1):
            B = b ** (c ** k)
            starts_zero = (w[k] + 1) * b < B
            if k == 1:
                assert starts_zero == ((b, c) != (2, 2)), (b, c)
            else:
                assert starts_zero, (b, c, k)
            checked += 1
    # the exact inequalities R + 1/B_k < 1/b behind that claim (k >= 2), with the constants of the proof
    assert F(41, 100) + F(1, 16) < HALF                                          # (b, c) = (2, 2)
    for c in range(3, 9):                                                         # b = 2, c >= 3
        r_upper = F(1, 2 ** c - 1) + F(2, 2 ** (c * c) - 1)
        assert R_partial(2, c, 6) + F(2, 2 ** (c ** 7) - 1) <= r_upper < F(147, 1000)
        assert r_upper + F(1, 2 ** (c * c)) < HALF
    for b in range(3, 80):                                                        # b >= 3
        assert F(2, b * b - 1) <= F(9, 4 * b * b) <= F(3, 4 * b) and F(1, b ** 4) < F(1, 4 * b)
        assert F(2, b * b - 1) + F(1, b ** 4) < F(1, b)
    # (2, 2): the boundary run exists at k = 1 and the bound rho(w_k) <= k still holds at k = 2
    w = w_list(2, 2, 4)
    s1, s2, s3 = (dc_digits(w[k], 2, 2 ** k) for k in (1, 2, 3))
    assert s1 == [0, 1] and dc_digits(w[1] + 1, 2, 2) == [1, 0] and s2 == [0, 1, 1, 0]
    assert longest_run(s1, 1) == 1 and longest_run(s2, 1) == 2 and longest_run(s3, 1) == 3
    # a run of 1s does cross the boundary of 01|10: the induction therefore starts at k = 2 for (2, 2)
    assert s2[1] == 1 and s2[2] == 1
    print("Theorem 3(d): (w_k + 1) b < B_k for all k >= 2 (and k = 1 iff (b,c) != (2,2)) on", checked,
          "(b,c,k); (2,2): rho(w_1) = 1, rho(w_2) = 2 checked directly (run 1|1 crosses 01|10)")


# ---------------------------------------------------------------------------
# Theorem 4: digit series, certified intervals
# ---------------------------------------------------------------------------

def low_part_deltas(b, c, K, M):
    """(t_k, e_k) for k = 1..K using only the last M digits (counter law), exact."""
    k0 = 1
    while c ** k0 < M:
        k0 += 1
    w = w_list(b, c, k0 + 1)
    mod = b ** M
    out = []
    for k in range(1, K + 1):
        if k <= k0:
            wm = w[k] % mod
        else:
            wm = (w[k0] + (k - k0)) % mod
        digits = dc_digits(wm, b, M)
        t, e = trailing_run(digits, b)
        assert t <= k
        out.append((t, e))
    return out


def delta_vec(b, t, e):
    d = [0] * b
    d[0] += t
    d[b - 1] -= t
    d[e] -= 1
    d[e + 1] += 1
    return d


def series_interval(b, c, K, M):
    """Exact partial sums and rigorous interval for (p_0, ..., p_{b-1})."""
    te = low_part_deltas(b, c, K, M)
    p = [F(0)] * b
    p[0] += F(c - 1, c)
    p[1] += F(1, c)
    for k, (t, e) in enumerate(te, start=1):
        d = delta_vec(b, t, e)
        for j in range(b):
            p[j] += F(d[j], c ** (k + 1))
    tw = tail_weight(c, K)
    return [(x - tw, x + tw) for x in p], te


def check_digit_series():
    # (i) recursion against actual digit counts
    for b, c, K in [(2, 2, 13), (3, 2, 11), (10, 2, 9), (2, 3, 7), (3, 3, 6), (2, 4, 5), (4, 3, 5)]:
        w = w_list(b, c, K + 1)
        te, cnt = {}, {}
        for k in range(1, K + 1):
            digits = dc_digits(w[k], b, c ** k)
            te[k] = trailing_run(digits, b)
            cnt[k] = count_digit(w[k], b, c ** k)
        assert cnt[1] == [c - 1, 1] + [0] * (b - 2)
        for k in range(1, K):
            d = delta_vec(b, *te[k])
            for j in range(b):
                assert cnt[k + 1][j] == c * cnt[k][j] + d[j], (b, c, k, j)
        # (ii) the finite-k approximants converge inside the rigorous radius
        iv, _ = series_interval(b, c, 600, 1024)
        for j in range(b):
            lo, hi = iv[j]
            approx = F(cnt[K][j], c ** K)
            # N_j(w_K)/c^K is the partial sum through delta_j(K-1); the omitted series is bounded by
            # the exact tail weight sum_{i >= K} (i + 1) c^-(i+1) = tail_weight(c, K - 1)
            assert abs(approx - (lo + hi) * HALF) <= tail_weight(c, K - 1) + (hi - lo) * HALF
    print("Theorem 4 recursion N_j(w_{k+1}) = c N_j(w_k) + delta_j(k) verified on exact digit counts")

    # (iii) certified digit frequencies
    table = {}
    for b, c in [(2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (4, 2), (10, 2)]:
        iv, te = series_interval(b, c, 1500, 2048)
        total_lo = sum(lo for lo, hi in iv)
        total_hi = sum(hi for lo, hi in iv)
        assert total_lo <= 1 <= total_hi
        table[(b, c)] = iv
        row = ", ".join("p%d=%s" % (j, floor_scaled(lo, 18)) for j, (lo, hi) in enumerate(iv))
        print("  (b,c)=(%d,%d): %s" % (b, c, row))
    return table


# ---------------------------------------------------------------------------
# Theorem 5: simple nonnormality
# ---------------------------------------------------------------------------

def cf_prefix(q, limit):
    out = []
    while len(out) < limit and q.denominator != 1:
        a = q.numerator // q.denominator
        out.append(a)
        q = (q - a) ** -1
    return out


def check_nonnormality(table):
    # b >= 3: p_0 >= (c-1)/c - 1/(c (c^b - 1)) > 1/b (digit 0 is overweight)
    for b in range(3, 13):
        for c in range(2, 7):
            if (b, c) in table:
                lo0 = table[(b, c)][0][0]
                assert lo0 >= F(c - 1, c) - F(1, c * (c ** b - 1))
            bound = F(c - 1, c) - F(1, c * (c ** b - 1))
            assert bound > F(1, b)
            iv, _ = series_interval(b, c, 200, 256) if b <= 6 and c <= 3 else (None, None)
            if iv is not None:
                assert iv[0][0] >= bound and iv[0][0] > F(1, b)
    print("Theorem 5(a): for 3<=b<=12, 2<=c<=6 the bound p_0 >= (c-1)/c - 1/(c(c^b-1)) > 1/b holds;"
          " cross-checked against the series for b<=6, c<=3")
    # b = 2, c >= 3: p_1 <= 1/c + 1/(c (c^2-1)) < 1/2
    for c in range(3, 9):
        assert F(1, c) + F(1, c * (c * c - 1)) < F(1, 2)
        iv, _ = series_interval(2, c, 200, 256) if c <= 5 else (None, None)
        if iv is not None:
            assert iv[1][1] <= F(1, c) + F(1, c * (c * c - 1))
    print("Theorem 5(b): for b=2, c>=3: p_1 <= 1/c + 1/(c(c^2-1)) <= 3/8 < 1/2 (checked on series c<=5)")
    # (2,2): p_1 interval excludes 1/2
    lo, hi = table[(2, 2)][1]
    assert lo > F(1, 2) and hi - lo < F(1, 10 ** 400)
    print("Theorem 5(c): (2,2): p_1 in [%s, %s], width < 1e-400, excludes 1/2" % (
        floor_scaled(lo, 40), floor_scaled(hi, 40)))
    # no rational with small denominator in the interval: the continued fractions agree
    cl, ch = cf_prefix(lo, 60), cf_prefix(hi, 60)
    agree = 0
    while agree < min(len(cl), len(ch)) and cl[agree] == ch[agree]:
        agree += 1
    print("  continued fraction of p_1 (certified first %d partial quotients): %s" % (
        agree, cl[:12]))
    assert agree >= 30
    # negative controls: tempting closed forms
    for cand in (F(29, 54), F(1, 2), F(15, 28), F(43, 80), F(7, 13)):
        assert not (lo <= cand <= hi)
    print("  negative control: 29/54, 1/2, 15/28, 43/80, 7/13 are all outside the interval")
    # the series identity p_1 = 1 - (1/2) sum t_k 2^-k
    te = low_part_deltas(2, 2, 300, 512)
    s = sum(F(t, 2 ** k) for k, (t, e) in enumerate(te, start=1))
    approx = 1 - s * HALF
    assert lo - F(1, 10 ** 80) <= approx <= hi + F(1, 10 ** 80)
    assert [t for t, e in te[:12]] == [1, 0, 3, 0, 1, 0, 2, 0, 1, 0, 4, 0]
    print("  p_1 = 1 - (1/2) sum_k nu_2(w_k + 1) 2^-k confirmed; t_1..t_16 =", [t for t, e in te[:16]])
    # counter law for t_k: t_k = nu_2(k + 101) while that valuation is < 8 and k >= 3
    for k in range(3, 150):
        v = 0
        x = k + 101
        while x % 2 == 0:
            x //= 2
            v += 1
        assert te[k - 1][0] == v, k
    print("  t_k = nu_2(k + 101) for 3 <= k < 150 (counter law mod 2^8)")


# ---------------------------------------------------------------------------
# Proposition 6: Fermat-type dual
# ---------------------------------------------------------------------------

def check_fermat_dual():
    for b in (2, 3, 5, 10):
        for J in range(1, 7):
            lhs = sum(F(1, b ** (2 ** n) + 1) for n in range(0, J + 1))
            rhs = F(1, b - 1) - R_partial(b, 2, J) - F(2, b ** (2 ** (J + 1)) - 1)
            assert lhs == rhs, (b, J)
    print("Proposition 6: sum_{n<=J} 1/(b^(2^n)+1) = 1/(b-1) - R_J - 2/(b^(2^(J+1))-1) exact, b in {2,3,5,10}")
    # binary digit complement: first 2^10 digits
    T = 1024
    G = T + 96
    x = sum(F(1, 2 ** (2 ** n) - 1) for n in range(1, 13))
    y = sum(F(1, 2 ** (2 ** n) + 1) for n in range(0, 13))
    xd = (x.numerator * 2 ** G) // x.denominator
    yd = (y.numerator * 2 ** G) // y.denominator
    xs = bin(xd)[2:].zfill(G)[:T]
    ys = bin(yd)[2:].zfill(G)[:T]
    assert all(a != c for a, c in zip(xs, ys))
    print("  first 1024 binary digits of sum 1/F_n are the complement of those of R(2,2)")


# ---------------------------------------------------------------------------
# Corollary: near-geometric digit law for large b, c = 2; word frequencies; dimension
# ---------------------------------------------------------------------------

def check_geometric_law():
    worst = []
    for b in range(3, 17):
        # M = 512 > K = 300 digits: t_k <= k <= K < M holds a priori by Theorem 3(d)
        iv, _ = series_interval(b, 2, 300, 512)
        q = [F(1, 2)] + [F(1, 2 ** (j + 1)) for j in range(1, b)]
        # worst case over the certified interval endpoints, not the midpoint
        dev = max(max(abs(lo - q[j]), abs(hi - q[j])) for j, (lo, hi) in enumerate(iv))
        assert dev <= F(4, 2 ** b), (b, dev)
        worst.append((b, floor_scaled(dev * 2 ** b, 6)))
    print("Corollary (geometric limit): max_j |p_j(b,2) - q_j| * 2^b for b=3..16 (interval endpoints):", worst)


def check_word_frequencies():
    # |O_v(w_{k+1}) - c O_v(w_k)| <= L (t_k + 1) + (c-1)(L-1)
    n = 0
    for b, c, K in [(2, 2, 11), (3, 2, 9), (2, 3, 6), (3, 3, 5)]:
        w = w_list(b, c, K + 1)
        digs = {k: dc_digits(w[k], b, c ** k) for k in range(1, K + 1)}
        for k in range(2, K):
            t, e = trailing_run(digs[k], b)
            for L in (1, 2, 3, 4, 5):
                if L > c ** k:
                    continue
                words = {tuple(digs[k + 1][i:i + L]) for i in range(0, c ** (k + 1) - L + 1, 7)}
                for v in list(words)[:25]:
                    big = occurrences(digs[k + 1], v)
                    small = occurrences(digs[k], v)
                    assert abs(big - c * small) <= L * (t + 1) + (c - 1) * (L - 1), (b, c, k, v)
                    n += 1
    print("Theorem 4': block-frequency recursion error bound L(t_k+1)+(c-1)(L-1) verified on", n, "words")
    # 2-block frequencies of (2,2): limits from counts at k = 15
    w = w_list(2, 2, 16)
    s = bin(w[15])[2:].zfill(2 ** 15)
    N = len(s) - 1
    freq = {v: F(sum(1 for i in range(N) if s[i:i + 2] == v), N) for v in ("00", "01", "10", "11")}
    assert sum(freq.values()) == 1
    print("  (2,2) 2-block frequencies at 2^15 digits:", {v: floor_scaled(f, 5) for v, f in freq.items()})
    assert abs(freq["01"] - freq["10"]) < F(1, 1000)


def carry_decomposition(a, B):
    """Base-B digits D_1..D_n and carries kappa_1..kappa_{n+1} of sum_m a_m B^(n-m), a_m >= 0.

    kappa_m is the carry out of position m (position n is the units digit), kappa_{n+1} = 0.
    Returns (D, kappa), both 1-indexed (index 0 unused).
    """
    n = len(a) - 1
    kappa = [0] * (n + 2)
    D = [0] * (n + 1)
    for m in range(n, 0, -1):
        s = a[m] + kappa[m + 1]
        D[m], kappa[m] = s % B, s // B
    return D, kappa


def check_aligned_blocks():
    # Control: Lemma 2 is a digit statement only below the overflow threshold.  For fixed r and
    # M -> infinity the aligned c^r-blocks of the prefix are NOT w_r + nu(m): at (2, 2), r = 1,
    # M = 8 blocks 7 and 8 of w_4 differ, because block 8 (w_1 + nu(8) = 4 = B_1) overflows.
    w = w_list(2, 2, 5)
    true_blocks = dc_digits(w[4], 4, 8)
    naive_blocks = [w[1] + nu(2, m) for m in range(1, 9)]
    assert true_blocks == [1, 2, 1, 3, 1, 2, 2, 0], true_blocks
    assert naive_blocks == [1, 2, 1, 3, 1, 2, 1, 4], naive_blocks
    print("  control: (2,2), r=1, M=8: true aligned 2-blocks", true_blocks, "vs w_1 + nu(m)", naive_blocks)

    # Theorem 5(d) carry balance.  With a_m = w_r + nu(m), n = c^J, B = B_r and the carries kappa_m of
    # sum_m a_m B^(n-m) (which equals w_{r+J} < B^n by Lemma 2), for r >= 2 (so w_r < B/b <= B/2):
    #   (B/2) kappa_m <= nu(m) + kappa_{m+1};   (B/2 - 1) sum kappa_m <= sum nu(m) <= c^J/(c-1);
    #   D_m = w_r + nu(m) unless kappa_m or kappa_{m+1} is positive;
    #   for c^(J-1) < M <= c^J the fraction of affected blocks among the first M is at most
    #   delta_r = 2c / ((c-1)(B/2 - 1)) = 4c / ((c-1)(B-2));  mean of nu over m <= M is <= 1/(c-1).
    cases, carried, worst_affected = 0, 0, 0
    for b, c, r, Jmax in [(2, 2, 2, 12), (2, 2, 3, 10), (2, 2, 4, 8), (2, 2, 5, 7), (3, 2, 2, 9),
                          (10, 2, 2, 8), (2, 3, 2, 6), (3, 3, 2, 5), (2, 4, 2, 4), (4, 2, 3, 8)]:
        w = w_list(b, c, r + Jmax + 1)
        B = b ** (c ** r)
        assert w[r] * b < B and B >= 16
        for J in range(0, Jmax + 1):
            n = c ** J
            a = [None] + [w[r] + nu(c, m) for m in range(1, n + 1)]
            D, kappa = carry_decomposition(a, B)
            assert kappa[1] == 0 and D[1:] == dc_digits(w[r + J], B, n), (b, c, r, J)
            for m in range(1, n + 1):
                assert B * kappa[m] <= 2 * (nu(c, m) + kappa[m + 1]), (b, c, r, J, m)
            sum_kappa = sum(kappa)
            sum_nu = sum(nu(c, m) for m in range(1, n + 1))
            assert sum_nu * (c - 1) <= n
            assert (B - 2) * sum_kappa <= 2 * sum_nu, (b, c, r, J)
            affected_prefix = [0] * (n + 1)
            for m in range(1, n + 1):
                affected = D[m] != a[m]
                assert affected or (kappa[m] == 0 and kappa[m + 1] == 0)
                affected_prefix[m] = affected_prefix[m - 1] + (1 if affected else 0)
            nu_prefix = 0
            for M in range(1, n + 1):
                nu_prefix += nu(c, M)
                assert nu_prefix * (c - 1) <= M
                if J == 0 or M > c ** (J - 1):
                    assert affected_prefix[M] * (c - 1) * (B - 2) <= 4 * c * M, (b, c, r, J, M)
                    worst_affected = max(worst_affected, affected_prefix[M])
            carried += 1 if sum_kappa > 0 else 0
            cases += 1
    print("Theorem 5(d) carry balance (B/2-1) sum kappa <= sum nu <= c^J/(c-1) and affected fraction <= delta_r"
          " verified on", cases, "(b,c,r,J) cases,", carried, "with a genuine carry (max affected prefix count",
          worst_affected, ")")
    assert carried > 0


# ---------------------------------------------------------------------------
# Negative controls on the recursion itself
# ---------------------------------------------------------------------------

def check_negative_controls():
    w = w_list(2, 2, 6)
    truth = bin(w[5])[2:].zfill(32)
    for name, rule in [("[w][w+2]", lambda x, B: x * B + x + 2),
                       ("[w][w-1]", lambda x, B: x * B + x - 1),
                       ("[w][~w] (Thue-Morse)", lambda x, B: x * B + (B - 1 - x)),
                       ("[w][w]", lambda x, B: x * B + x)]:
        x = 1
        for k in range(1, 5):
            B = 2 ** (2 ** k)
            x = rule(x, B)
        assert bin(x)[2:].zfill(32) != truth, name
    print("negative controls: [w][w+2], [w][w-1], Thue-Morse complement, plain repetition all differ")
    # the naive heuristic 'digit = nu_2(u) mod b' is false at b = 2 (carries) ...
    iv, _ = series_interval(2, 2, 300, 512)
    p1 = (iv[1][0] + iv[1][1]) * HALF
    # P(nu_2 odd) = 1/3 for the ruler digits; carries change it
    ruler_odd = sum(F(1, 2 ** (2 * i + 2)) for i in range(0, 200))   # P(nu_2 = 2i+1) = 2^-(2i+2)
    assert ruler_odd < F(1, 3) and abs(p1 - ruler_odd) > F(1, 10)
    print("  naive ruler heuristic (P[nu_2 odd] = 1/3) misses the true binary frequency by > 0.1")
    # simple normality fails for every (b,c) in the grid; a normal-looking 2-block law fails too
    w = w_list(2, 2, 14)
    s = bin(w[13])[2:].zfill(2 ** 13)
    n1 = s.count("1")
    assert abs(F(n1, 2 ** 13) - F(1, 2)) > F(1, 40)
    print("  prefix 2^13 has ones-frequency", floor_scaled(F(n1, 2 ** 13), 5), "(not 1/2)")


def check_bootstrap_with_exact_digits():
    # independent route: digits of R from floor(b^T * partial sum), compared with prefix words
    for b, c, T in [(2, 2, 2048), (3, 2, 1024), (7, 3, 729), (2, 3, 2187)]:
        G = T + 200
        J = 1
        while c ** J <= G + 5:
            J += 1
        S = R_partial(b, c, J)
        scaled = (S.numerator * b ** G) // S.denominator
        digits = dc_digits(scaled, b, G)[:T]
        K = 1
        while c ** (K + 1) <= T:
            K += 1
        w = w_list(b, c, K + 1)
        for k in range(1, K + 1):
            assert digits[:c ** k] == dc_digits(w[k], b, c ** k), (b, c, k)
    print("independent digit extraction (floor of b^T times exact partial sum) agrees with w_k")


def run():
    audit()
    check_prefix_law()
    check_block_identity()
    check_counter_law()
    check_run_boundaries()
    table = check_digit_series()
    check_nonnormality(table)
    check_fermat_dual()
    check_geometric_law()
    check_word_frequencies()
    check_aligned_blocks()
    check_negative_controls()
    check_bootstrap_with_exact_digits()
    print("PHASE43 W1-W2 SONNET WILDCARD: ALL CHECKS PASSED")


if __name__ == "__main__":
    run()
