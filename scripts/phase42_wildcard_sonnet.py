"""Phase 42 W1-W-Wildcard-Sonnet: Mahler-Kempner quotient polygons.

Exact integer / Fraction replay for the quotients Y = m*K/d, K = sum_{n>=0} b^(-c^n).
Everything is integer or Fraction arithmetic; an embedded AST audit rejects float and
complex literals, true division, math imports and float calls.
Cross-provider AI review is not independent human peer review.
"""

import ast
from fractions import Fraction as F
from pathlib import Path


def audit():
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    banned_names = {"math", "cmath", "float", "complex", "sqrt", "round", "numpy", "decimal"}
    banned_types = {"float", "complex"}
    counts = {"float_or_complex_literals": 0, "true_divisions": 0, "math_or_float_calls": 0}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in banned_types:
            counts["float_or_complex_literals"] += 1
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            counts["true_divisions"] += 1
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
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
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            assert not isinstance(node.right, ast.UnaryOp), node
    assert all(v == 0 for v in counts.values()), counts
    print("AST audit: 0 float/complex literals, 0 true divisions, 0 math/float calls")


def gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def mult_order(b, d):
    """Multiplicative order of b modulo d (1 when d = 1)."""
    assert gcd(b, d) == 1
    if d == 1:
        return 1
    o, x = 1, b % d
    while x != 1:
        x = x * b % d
        o += 1
    return o


def inv(b, d):
    return pow(b, -1, d) if d > 1 else 0


# ---------------------------------------------------------------------------
# Section 1. Residue heads and the row laws
# ---------------------------------------------------------------------------

def head_cycle(b, c, d, m):
    """Eventual cycle of the pair (e_n, H_n), e_n = c^n mod o, H_n = m*sum_{i<=n} b^(-c^i) mod d.

    Returns (o, n0, cycle) where cycle[j] = H_{n0+j} and the pair sequence is periodic
    from row n0 on.
    """
    o = mult_order(b, d)
    bi = inv(b, d)
    e, head, n = 1 % o, 0, 0
    seen, heads = {}, []
    while True:
        head = (head + m * pow(bi, e, d)) % d if d > 1 else 0
        key = (e, head)
        if key in seen:
            n0 = seen[key]
            return o, n0, heads[n0:]
        seen[key] = n
        heads.append(head)
        e = e * c % o
        n += 1


def head_at(b, c, d, m, n):
    """H_n = m*sum_{i<=n} b^(-c^i) mod d, computed from the definition."""
    bi = inv(b, d)
    return sum(m * pow(bi, c**i, d) for i in range(n + 1)) % d if d > 1 else 0


def site_law(b, d, o, head):
    """Law on residues r (sites r/d) of b^u*head mod d for u uniform in Z/o."""
    v = [0] * d
    for u in range(o):
        v[pow(b, u, d) * head % d if d > 1 else 0] += 1
    return tuple(F(x, o) for x in v)


def polygon_sites(b, c, d, m):
    """Row laws nu_j and polygon vertices mu_j on sites, as in Theorem 1."""
    o, n0, cyc = head_cycle(b, c, d, m)
    q = len(cyc)
    nu = [site_law(b, d, o, h) for h in cyc]
    mu = []
    for j in range(q):
        vec = [F(0)] * d
        for i in range(1, q + 1):
            weight = F((c - 1) * c ** (q - i), c**q - 1)
            row = nu[(j - i) % q]
            for r in range(d):
                vec[r] += weight * row[r]
        mu.append(tuple(vec))
    for j in range(q):  # vertex recursion mu_{j+1} = mu_j/c + (1-1/c) nu_j
        nxt = tuple(mu[j][r] * F(1, c) + (1 - F(1, c)) * nu[j][r] for r in range(d))
        assert nxt == mu[(j + 1) % q], (b, c, d, m, j)
    for vec in mu + nu:
        assert sum(vec) == 1
    return o, n0, cyc, nu, mu


def words_of(b, d, L, sites):
    """Push a site measure to length-L words: word(r) = floor(b^L r / d)."""
    out = [F(0)] * (b**L)
    for r in range(d):
        out[(b**L * r) // d] += sites[r]
    return tuple(out)


def discrepancy(d, w):
    """Limiting extreme discrepancy of a measure on sites 0..d-1 (points just above r/d).

    D = max over cyclic arcs of h consecutive sites of (arc mass) - (h-1)/d.
    """
    best = F(-1)
    for i in range(d):
        mass = F(0)
        for h in range(1, d + 1):
            mass += w[(i + h - 1) % d]
            best = max(best, mass - F(h - 1, d))
    return best


def disc_min_on_segment(d, nu, mu, c):
    """Exact min of D((1-s) nu + s mu) over s in [1/c, 1]: a convex piecewise linear function."""
    lines = set()
    for i in range(d):
        a = F(0)
        s = F(0)
        for h in range(1, d + 1):
            a += nu[(i + h - 1) % d]
            s += mu[(i + h - 1) % d] - nu[(i + h - 1) % d]
            lines.add((s, a - F(h - 1, d)))
    lines = list(lines)

    def value(x):
        return max(sl * x + ic for sl, ic in lines)

    cands = {F(1, c), F(1)}
    for u in range(len(lines)):
        for v in range(u + 1, len(lines)):
            if lines[u][0] != lines[v][0]:
                den = lines[u][0] - lines[v][0]
                x = (lines[v][1] - lines[u][1]) * F(den.denominator, den.numerator)
                if F(1, c) < x < 1:
                    cands.add(x)
    return min(value(x) for x in cands)


# ---------------------------------------------------------------------------
# Section 2. Independent finite certificate of the Row Lemma
# ---------------------------------------------------------------------------

def digit_string(b, c, d, m, T):
    """First T base-b digits of frac(m*K/d), by exact integers only."""
    a = 0
    n = 0
    while c**n <= T:
        a += m * b ** (T - c**n)
        n += 1
    assert 2 * m < b ** (c**n - T), "truncation guard"
    x = (a // d) % (b**T)  # (A mod d) + tail < d because the tail F < 1
    digs = []
    for _ in range(T):
        x, r = divmod(x, b)
        digs.append(r)
    digs.reverse()
    return digs


def row_lemma_check(b, c, d, m, T, L):
    """Compare actual length-L words with the residue prediction; exceptions only in tails."""
    digs = digit_string(b, c, d, m, T)
    ell = 0
    while b**ell <= 2 * m:
        ell += 1
    lam = L + ell  # exceptional shifts per row: c^(n+1) - t < lam
    heads = {}
    exceptions = 0
    checked = 0
    counts = {}
    model = {}
    n = 0
    for t in range(1, T - L + 1):
        while c ** (n + 1) <= t:
            n += 1
        if n not in heads:
            heads[n] = head_at(b, c, d, m, n)
        r = pow(b, t, d) * heads[n] % d if d > 1 else 0
        pred = (b**L * r) // d
        word = 0
        for k in range(L):
            word = word * b + digs[t + k]
        checked += 1
        counts[word] = counts.get(word, 0) + 1
        model[pred] = model.get(pred, 0) + 1
        if word != pred:
            assert c ** (n + 1) - t < lam, (b, c, d, m, t, word, pred)
            exceptions += 1
    rows = n + 1
    o = mult_order(b, d)
    # per word the actual count and the unexceptional model differ by <= rows*(lam) shifts
    for w in set(counts) | set(model):
        assert abs(counts.get(w, 0) - model.get(w, 0)) <= exceptions
    assert exceptions <= rows * lam
    return checked, exceptions, rows, lam, o, counts


# ---------------------------------------------------------------------------
# Section 3. Reptend (prime, primitive root) dichotomy and scans
# ---------------------------------------------------------------------------

def primes_below(n):
    sieve = [True] * n
    sieve[0:2] = [False, False]
    for i in range(2, n):
        if sieve[i]:
            for j in range(i * i, n, i):
                sieve[j] = False
    return [i for i in range(n) if sieve[i]]


def is_primitive_root(b, d):
    return gcd(b, d) == 1 and mult_order(b, d) == d - 1


def exponent_cycle(c, o):
    """Pre-period n0 and period p of e_n = c^n mod o."""
    seen = {}
    e, n = 1 % o, 0
    while e not in seen:
        seen[e] = n
        e = e * c % o
        n += 1
    return seen[e], n - seen[e]


def zero_free_reptend(b, c, d, m=1):
    """For prime d, b a primitive root, m != 0 mod d: does the head cycle avoid 0?

    The period sum h of m*b^(-e_n) over the exponent cycle must vanish; otherwise the
    heads H_{n0+s+kp} = H_{n0+s} + k*h run through every residue.
    """
    o = d - 1
    n0, p = exponent_cycle(c, o)
    bi = inv(b, d)
    h = sum(m * pow(bi, pow(c, n, o), d) for n in range(n0, n0 + p)) % d
    if h != 0:
        return False
    head = head_at(b, c, d, m, n0 - 1) if n0 > 0 else 0
    for n in range(n0, n0 + p):
        head = (head + m * pow(bi, pow(c, n, o), d)) % d
        if head == 0:
            return False
    return True


def max_exact_order(b, d):
    k = 0
    while (d - 1) % b ** (k + 1) == 0:
        k += 1
    return k


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def reptend_frequencies(b, d, L):
    """Frequencies of length-L words for the uniform law on the nonzero sites j/d."""
    counts = [0] * (b**L)
    for j in range(1, d):
        counts[(b**L * j) // d] += 1
    return tuple(F(x, d - 1) for x in counts)


# ---------------------------------------------------------------------------
# Drivers
# ---------------------------------------------------------------------------

EXACT_DISCREPANCY = {  # (b, c, d) -> (D-, D+) for m = 1, as stated in the note (Section 5)
    (2, 2, 3): (F(1, 3), F(4, 7)),
    (2, 2, 5): (F(1, 5), F(16, 31)),
    (2, 2, 7): (F(2736, 16457), F(2816, 5461)),
    (10, 2, 7): (F(1, 7), F(2816, 5461)),
}


def show_polygon(b, c, d, m, L):
    o, n0, cyc, nu, mu = polygon_sites(b, c, d, m)
    wnu = [words_of(b, d, L, x) for x in nu]
    wmu = [words_of(b, d, L, x) for x in mu]
    lo = tuple(min(v[w] for v in wmu) for w in range(b**L))
    hi = tuple(max(v[w] for v in wmu) for w in range(b**L))
    return o, n0, cyc, nu, mu, wnu, wmu, lo, hi


def run():
    audit()
    # ---- Section 1: exact laws for the headline quotient 2^(-2^n)/37 ----
    b, c, d = 2, 2, 37
    o, n0, cyc, nu, mu = polygon_sites(b, c, d, 1)
    print("K_2/37: order of 2 mod 37 =", o, "preperiod rows", n0, "head cycle", cyc)
    assert o == 36 and 0 not in cyc and len(cyc) == 6 and len(set(nu)) == 1 and len(set(mu)) == 1
    star = reptend_frequencies(2, 37, 2)
    assert star == (F(1, 4),) * 4
    assert words_of(2, 37, 2, nu[0]) == star
    f3 = reptend_frequencies(2, 37, 3)
    print("3-bit word counts among the 36 units:", [int(x * 36) for x in f3])
    assert [int(x * 36) for x in f3] == [4, 5, 4, 5, 5, 4, 5, 4]
    disc = discrepancy(37, nu[0])
    print("K_2/37 limiting discrepancy", disc)
    assert disc == F(2, 37)
    assert max_exact_order(2, 37) == 2

    # ---- Section 2: independent digit-level certificate of the Row Lemma ----
    cases = [(2, 2, 37, 1, 4096), (2, 3, 13, 1, 4096), (3, 2, 163, 1, 3000), (3, 2, 19, 1, 3000),
             (2, 2, 57, 1, 4096), (2, 2, 3, 1, 4096), (2, 2, 5, 1, 4096), (10, 2, 7, 1, 2500),
             (2, 2, 1, 1, 2048), (2, 2, 37, 5, 4096)]
    for (b, c, d, m, T) in cases:
        for L in (1, 2, 3):
            checked, exc, rows, lam, o, counts = row_lemma_check(b, c, d, m, T, L)
            assert checked == T - L
            assert exc <= rows * lam
        print("row lemma", (b, c, d, m), "T =", T, "words checked", checked, "exceptions L=3:", exc,
              "(bound", rows * lam, ")")

    # frequency of the actual first-N digits for K_2/37 against the reptend law
    digs = digit_string(2, 2, 37, 1, 8192)
    n_two = {}
    for t in range(1, 8191):
        w = 2 * digs[t] + digs[t + 1]
        n_two[w] = n_two.get(w, 0) + 1
    print("K_2/37 two-bit counts in positions 2..8192:", [n_two[w] for w in range(4)])
    assert all(abs(F(n_two[w], 8190) - F(1, 4)) < F(1, 100) for w in range(4))

    # ---- Section 3: oscillation polygons ----
    print("--- polygons ---")
    for (b, c, d) in ((2, 2, 3), (2, 2, 5), (2, 2, 7), (10, 2, 7)):
        o, n0, cyc, nu, mu, wnu, wmu, lo, hi = show_polygon(b, c, d, 1, 1)
        print((b, c, d), "o", o, "n0", n0, "cycle", cyc, "digit-1 frequency liminf/limsup:",
              [(lo[w], hi[w]) for w in range(b)] if b == 2 else (lo[0], hi[0]))
        dplus = max(discrepancy(d, v) for v in mu)
        dminus = min(disc_min_on_segment(d, nu[j], mu[j], c) for j in range(len(cyc)))
        print("   D+ =", dplus, " D- =", dminus)
        assert 0 < dminus <= dplus < 1
        # exact regression values (these are the fractions stated in the note's table)
        assert (dminus, dplus) == EXACT_DISCREPANCY[(b, c, d)], (b, c, d, dminus, dplus)
        assert dminus >= F(1, d)  # every site measure has D >= 1/d (the full cyclic arc)
    o, n0, cyc, nu, mu, wnu, wmu, lo, hi = show_polygon(2, 2, 3, 1, 1)
    assert (lo[1], hi[1]) == (F(3, 14), F(3, 7)) and (lo[0], hi[0]) == (F(4, 7), F(11, 14))
    # Corollary 1, branch (i): (2,2,3) has head cycle [0,1,2] containing the zero head, the
    # digit-0 frequency oscillates, and (D-, D+) = (1/3, 4/7) rather than the branch-(ii) value 2/d.
    assert cyc == [0, 1, 2] and lo[0] < hi[0] and not zero_free_reptend(2, 2, 3, 1)
    assert [mu[j][0] for j in range(3)] == [F(1, 7), F(4, 7), F(2, 7)]
    o, n0, cyc, nu, mu, wnu, wmu, lo, hi = show_polygon(2, 2, 5, 1, 1)
    assert (lo[1], hi[1]) == (F(15, 62), F(15, 31))
    o, n0, cyc, nu, mu, wnu, wmu, lo, hi = show_polygon(2, 2, 7, 1, 1)
    assert (lo[1], hi[1]) == (F(4243, 16383), F(3391, 5461))
    # d | m: every head is 0, so every row law is the point mass at 0 and the discrepancy is 1
    for (bb, cc, dd, mm) in ((2, 2, 3, 3), (3, 2, 5, 10), (2, 3, 7, 14)):
        o, n0, cyc, nu, mu = polygon_sites(bb, cc, dd, mm)
        assert set(cyc) == {0}
        assert all(v[0] == 1 for v in nu + mu)
        assert discrepancy(dd, mu[0]) == 1
    # d = 2 with odd b: o = 1; odd m gives alternating heads 0, 1 (oscillating), even m the point mass
    o, n0, cyc, nu, mu = polygon_sites(3, 2, 2, 1)
    assert o == 1 and set(cyc) == {0, 1} and nu[0] != nu[1]
    o, n0, cyc, nu, mu = polygon_sites(3, 2, 2, 2)
    assert set(cyc) == {0} and all(v[0] == 1 for v in nu + mu)
    # branch (i) with b > d: only the d digits floor(b r / d) can occur, so most digits have
    # frequency 0 in every row law (here 10 > 3: only the digits 0, 3, 6 occur)
    o, n0, cyc, nu, mu = polygon_sites(10, 2, 3, 1)
    assert 0 in cyc and len({words_of(10, 3, 1, v) for v in nu}) > 1
    assert all(words_of(10, 3, 1, v)[w] == 0 for v in nu + mu for w in (1, 2, 4, 5, 7, 8, 9))
    # d = 1: K itself has the degenerate polygon (all mass on the word 0^L)
    o, n0, cyc, nu, mu, wnu, wmu, lo, hi = show_polygon(2, 2, 1, 1, 3)
    assert lo == hi and lo[0] == 1

    # ---- simply normal but 2-block frequencies oscillate: 2^(-2^n)/57 ----
    o, n0, cyc, nu, mu, wnu, wmu1, lo1, hi1 = show_polygon(2, 2, 57, 1, 1)
    o, n0, cyc, nu, mu, wnu, wmu2, lo2, hi2 = show_polygon(2, 2, 57, 1, 2)
    print("K_2/57: o", o, "n0", n0, "cycle length", len(cyc), "cycle", cyc)
    assert lo1 == hi1 == (F(1, 2), F(1, 2))
    print("  two-bit liminf", lo2, "limsup", hi2)
    assert lo2 == (F(68, 567), F(235, 1134), F(235, 1134), F(68, 567))
    assert hi2 == (F(166, 567), F(431, 1134), F(431, 1134), F(166, 567))
    dplus57 = max(discrepancy(57, v) for v in mu)
    print("  D+ (limsup extreme discrepancy) =", dplus57)
    assert dplus57 == F(202, 567)  # cyclic-arc maximum of Theorem 1(d), stated in the note
    assert all(discrepancy(57, v) <= dplus57 for v in mu)
    assert any(discrepancy(57, v) == dplus57 for v in mu)

    # ---- Section 4: reptend scan and quadratic-reciprocity barrier ----
    print("--- reptend scan (prime d < 1600, b primitive root, m = 1) ---")
    primes = [p for p in primes_below(1600) if p > 2]
    # (i) cross-check the shortcut against brute force on small d
    for b in (2, 3, 6, 7, 10):
        for c in (2, 3, 4, 5):
            for d in primes:
                if d > 160 or not is_primitive_root(b, d):
                    continue
                o2, n02, cyc2 = head_cycle(b, c, d, 1)
                assert (0 not in cyc2) == zero_free_reptend(b, c, d, 1), (b, c, d)
    found = {}
    for b in (2, 3, 6, 7, 10, 11):
        for c in (2, 3, 4, 5):
            for d in primes:
                if is_primitive_root(b, d) and zero_free_reptend(b, c, d, 1):
                    found.setdefault((b, c), []).append(d)
    best = {}
    for (b, c), ds in sorted(found.items()):
        for d in ds:
            k = max_exact_order(b, d)
            if k > best.get(b, (0, 0, 0))[0]:
                best[b] = (k, c, d)
        print("(b, c) =", (b, c), "zero-free primes:", ds[:8], "...", len(ds), "total")
    print("max exact order per base (d < 1600):", best)
    # exact order of the first-found 2-normal / order-4 examples
    assert best[2][0] == 2 and best[3][0] >= 4 and best[6][0] <= 2
    d = 163
    assert is_primitive_root(3, d) and zero_free_reptend(3, 2, d) and max_exact_order(3, d) == 4
    star = reptend_frequencies(3, 163, 4)
    assert star == (F(1, 81),) * 81
    assert reptend_frequencies(3, 163, 5)[0] != F(1, 243)
    print("K_{3,2}/163: ternary exact normality order 4, discrepancy", discrepancy(163, tuple(
        [F(0)] + [F(1, 162)] * 162)))

    # (ii) quadratic-reciprocity barrier checked for ALL primes d < 20000 and bases b <= 60
    checked = 0
    for d in primes_below(20000):
        if d == 2:
            continue
        for b in range(2, 61):
            if (d - 1) % b != 0 or not is_primitive_root(b, d):
                continue
            k = max_exact_order(b, d)
            checked += 1
            if b % 2:
                assert b % 4 == 3 and d % 4 == 3, (b, d)
            else:
                assert b % 4 == 2 and k <= 2, (b, d, k)
                if b == 2:
                    assert d % 8 in (3, 5)
    # brute-force confirmation of the order-6 ternary example (no shortcut): d = 1459, c = 4
    o, n0, cyc = head_cycle(3, 4, 1459, 1)
    assert o == 1458 and 0 not in cyc and len(cyc) > 1
    laws = {site_law(3, 1459, o, h) for h in set(cyc)}
    assert len(laws) == 1
    assert max_exact_order(3, 1459) == 6
    assert reptend_frequencies(3, 1459, 6) == (F(1, 729),) * 729
    assert reptend_frequencies(3, 1459, 7)[0] != F(1, 2187)
    checked_t, exc_t, rows_t, lam_t, o_t, counts_t = row_lemma_check(3, 4, 1459, 1, 3000, 3)
    print("K_{3,4}/1459: head cycle length", len(cyc), "preperiod", n0, "exact ternary order 6;",
          "row lemma exceptions", exc_t, "of", checked_t)
    # finite search (all d, not only primes): binary order >= 3 with m = 1, 2 <= c <= 5, d < 200
    hits = []
    for c in (2, 3, 4, 5):
        for d in range(9, 200):
            if d % 2 == 0:
                continue
            o, n0, cyc = head_cycle(2, c, d, 1)
            laws = {words_of(2, d, 3, site_law(2, d, o, h)) for h in set(cyc)}
            if len(laws) == 1 and laws.pop() == (F(1, 8),) * 8:
                hits.append((c, d))
    print("binary 3-normal quotients K_{2,c}/d with c <= 5, d < 200:", hits)
    assert hits == []
    # d < 8 is excluded a priori by the site-support bound: a vertex measure lives on at most d
    # sites, hence on at most d words, while all eight 3-bit words need positive mass.  Check that
    # the scan agrees for the odd d = 1, 3, 5, 7 (and that the support bound is what fails).
    for c in (2, 3, 4, 5):
        for d in (1, 3, 5, 7):
            o, n0, cyc = head_cycle(2, c, d, 1)
            for h in set(cyc):
                law = words_of(2, d, 3, site_law(2, d, o, h))
                assert law != (F(1, 8),) * 8
                assert sum(1 for x in law if x != 0) <= d < 8
    print("barrier verified on", checked, "pairs (b prim. root mod prime d, b | d-1)")

    # ---- Section 5: sample of exact (b, c, d) with Dim_FS = 0 and block frequencies ----
    print("--- supports: at most d positive-mass words of any length ---")
    for (b, c, d) in ((2, 2, 37), (3, 2, 163), (2, 2, 57)):
        o, n0, cyc, nu, mu = polygon_sites(b, c, d, 1)
        support = set()
        for v in nu + mu:
            support |= {r for r in range(d) if v[r] != 0}
        assert len(support) <= d
        print((b, c, d), "sites with positive mass:", len(support))
    print("PHASE42 W1-SONNET WILDCARD: ALL CHECKS PASSED")


if __name__ == "__main__":
    run()
