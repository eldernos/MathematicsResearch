"""Phase 44 W1-W2-Wildcard-Sonnet: divisibility-chain Lambert numbers, b-adic reflection and polylogarithmic digit counts.

A *chain* is an integer sequence 2 <= a_1 | a_2 | ... with a_{k+1} >= 2 a_k.  For a base b >= 2 put

    R = sum_{k>=1} 1/(b^(a_k) - 1) = sum_{u>=1} nu(u) b^(-u),   nu(u) = #{k : a_k | u}.

The script certifies, in exact integer / Fraction arithmetic only, the finite witnesses and negative controls behind

  Theorem 1 (prefix law)       floor(B_k R) = w_k, w_1 = 1, w_{k+1} = (1 + B_k + ... + B_k^(m_k - 1)) w_k + 1;
  Theorem 2 (reflection)       w_k = k + sum_{1 <= i < a_k} nu(i) b^i, so u_inf = lim (w_k - k) = sum_i nu(i) b^i in Z_b;
  Theorem 3 (counter, runs)    w_k = w_k0 + (k - k0) mod B_k0, trailing run t_k <= k;
  Theorem 4 (local recursion)  cocc_v(w_{j+1}) = m_j cocc_v(w_j) + Delta_v(j), Delta_v(j) read off the last t_j + L digits
                               of w_j (a b-adic residue of j + u_inf) and the first L - 1 digits of R; so every word
                               frequency is an explicit series computed from O(K + L) digits;
  Theorem 5 (polylog counts)   |occ_v(first N digits) - p(v) N| <= a_j0 + L sum_{i=j0}^{K(N)} (3 i + 7);
  Corollary 6 (sparse support) at most s_0 + (K + 1)(K + L) distinct L-words occur in the first a_{K+1} digits
                               (s_0 = L + 1 if j0 = 1, else at most 3 L + 2 j0 - 3);
  Corollary 7 (waiting time)   lower bound for the first prefix containing every word of length L.

An embedded AST audit rejects float and complex literals, true division, math imports and float calls.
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


def dec(x, places):
    """Truncated decimal expansion of a Fraction (no floats)."""
    sign = "-" if x < 0 else ""
    x = abs(x)
    scaled = (x.numerator * 10 ** places) // x.denominator
    s = str(scaled).rjust(places + 1, "0")
    return sign + s[:-places] + "." + s[-places:]


def enclose_decimal(lo, hi, places):
    """Outward-rounded decimal enclosure of the exact interval [lo, hi]: returns (shown_lo, shown_hi, S) with
    shown_lo = floor(lo S)/S and shown_hi = -floor(-hi S)/S, S = 10^places (scaled integers; no truncation of the upper end)."""
    S = 10 ** places
    lo_s = (lo.numerator * S) // lo.denominator
    hi_s = -((-hi.numerator * S) // hi.denominator)
    assert F(lo_s, S) <= lo <= hi <= F(hi_s, S)
    return F(lo_s, S), F(hi_s, S), S


def dec_scaled(x, S, places):
    """Exact decimal rendering of x with x * S an integer (S = 10^places)."""
    assert (x * S).denominator == 1
    n = (x * S).numerator
    sign = "-" if n < 0 else ""
    t = str(abs(n)).rjust(places + 1, "0")
    return sign + t[:-places] + "." + t[-places:]


# ---------------------------------------------------------------------------
# Chains
# ---------------------------------------------------------------------------

class Chain:
    """b >= 2, a_1 >= 2, multipliers m_k = a_{k+1}/a_k >= 2 given by a function mult(k) (k >= 1)."""

    def __init__(self, b, a1, mult, name=""):
        assert b >= 2 and a1 >= 2
        self.b, self.name = b, name
        self.mult = mult
        self._a = [None, a1]          # _a[k] = a_k
        self._ucum = [0, 0]           # _ucum[M] = sum_{1 <= i < M} nu(i) b^i

    def a(self, k):
        while len(self._a) <= k:
            j = len(self._a) - 1
            m = self.mult(j)
            assert m >= 2, (j, m)
            self._a.append(self._a[j] * m)
        return self._a[k]

    def m(self, k):
        return self.a(k + 1) // self.a(k)

    def nu(self, i):
        """#{k >= 1 : a_k | i}."""
        k, n = 1, 0
        while self.a(k) <= i:
            if i % self.a(k) == 0:
                n += 1
            k += 1
        return n

    def B(self, k):
        return self.b ** self.a(k)

    def Phi(self, k):
        B = self.B(k)
        return sum(B ** i for i in range(self.m(k)))

    def w_list(self, K):
        """[None, w_1, ..., w_K] by the prefix recursion."""
        w = [None, 1]
        for k in range(1, K):
            w.append(self.Phi(k) * w[k] + 1)
        return w

    def u_partial(self, M):
        """sum_{1 <= i < M} nu(i) b^i (exact integer), cached cumulatively."""
        while len(self._ucum) <= M:
            i = len(self._ucum) - 1
            self._ucum.append(self._ucum[i] + (self.nu(i) * self.b ** i if i >= 1 else 0))
        return self._ucum[M]

    def R_partial(self, J):
        return sum(F(1, self.B(k) - 1) for k in range(1, J + 1))

    def R_enclosure(self, J):
        """Rigorous enclosure [lo, hi] of R from J terms (consecutive terms at least halve)."""
        lo = self.R_partial(J)
        return lo, lo + F(2, self.B(J + 1) - 1)


def digits_be(n, b, length):
    """Big-endian base-b digits of 0 <= n < b^length, padded to `length` (divide and conquer)."""
    assert 0 <= n < b ** length
    if length <= 48:
        out = []
        for _ in range(length):
            out.append(n % b)
            n //= b
        out.reverse()
        return out
    h = length // 2
    hi, lo = divmod(n, b ** h)
    return digits_be(hi, b, length - h) + digits_be(lo, b, h)


def v_b(n, b):
    """Largest t with b^t | n (n >= 1)."""
    t = 0
    while n % b == 0:
        n //= b
        t += 1
    return t


def occ(s, v):
    """Non-cyclic occurrences of the tuple v in the sequence s."""
    L = len(v)
    return sum(1 for i in range(len(s) - L + 1) if tuple(s[i:i + L]) == v)


def cocc(s, v):
    """Cyclic occurrences of the tuple v in the cyclic sequence s (len(s) >= len(v))."""
    L = len(v)
    t = list(s) + list(s[:L - 1])
    return sum(1 for i in range(len(s)) if tuple(t[i:i + L]) == v)


def run_bound(s, b):
    """Longest run of the digit b - 1."""
    best = cur = 0
    for d in s:
        cur = cur + 1 if d == b - 1 else 0
        best = max(best, cur)
    return best


# ---------------------------------------------------------------------------
# Theorem 1-3
# ---------------------------------------------------------------------------

def check_prefix_law(ch, K):
    """floor(B_k R) = w_k for k <= K via rigorous enclosures, and prefix = concatenation."""
    w = ch.w_list(K)
    for k in range(1, K + 1):
        lo, hi = ch.R_enclosure(k + 1)
        Bk = ch.B(k)
        assert (Bk * lo.numerator) // lo.denominator == w[k], (ch.name, k)
        assert (Bk * hi.numerator) // hi.denominator == w[k], (ch.name, k)
    # recursion as digit concatenation
    for k in range(1, K):
        if ch.a(k + 1) > 3000:
            break
        D = digits_be(w[k], ch.b, ch.a(k))
        Dn = digits_be(w[k + 1], ch.b, ch.a(k + 1))
        m = ch.m(k)
        D1 = digits_be(w[k] + 1, ch.b, ch.a(k)) if w[k] + 1 < ch.B(k) else None
        assert D1 is not None and Dn == D * (m - 1) + D1, (ch.name, k)
    return w


def check_reflection(ch, K, w):
    for k in range(1, K + 1):
        refl = k + ch.u_partial(ch.a(k))
        assert w[k] == refl, (ch.name, k)
    return True


def check_counter(ch, K, w):
    for k0 in range(1, K + 1):
        mod = ch.B(k0)
        for k in range(k0, K + 1):
            assert (w[k] - w[k0] - (k - k0)) % mod == 0, (ch.name, k0, k)
    return True


def trailing_run(ch, k, w=None):
    """t_k = trailing run of b - 1 in the a_k-digit string w_k, from the b-adic residue of k + 1 + u_inf."""
    b = ch.b
    M = min(k + 2, ch.a(k))
    res = (k + 1 + ch.u_partial(M)) % b ** M
    assert res != 0
    t = v_b(res, b)
    assert t <= k, (ch.name, k, t)
    return t


def check_runs(ch, K, w):
    b = ch.b
    for k in range(1, K + 1):
        if ch.a(k) > 6000:
            break
        D = digits_be(w[k], b, ch.a(k))
        t_direct = 0
        for d in reversed(D):
            if d == b - 1:
                t_direct += 1
            else:
                break
        assert t_direct == trailing_run(ch, k), (ch.name, k)
        assert run_bound(D, b) <= k, (ch.name, k)
    return True


# ---------------------------------------------------------------------------
# Theorem 4: local recursion
# ---------------------------------------------------------------------------

def j0_for(ch, L):
    """Smallest j with a_j >= L + j + 1 (then it holds for all larger j)."""
    j = 1
    while ch.a(j) < L + j + 1:
        j += 1
    return j


def head_digits(ch, L, j0):
    """First L - 1 base-b digits of R (a prefix of w_{j0})."""
    w = ch.w_list(j0)
    D = digits_be(w[j0], ch.b, ch.a(j0))
    return D[:L - 1]


def local_delta(ch, j, L, head):
    """Delta_v(j) as a dict {word: integer}: windows meeting the modified trailing t_j + 1 digits."""
    b = ch.b
    t = trailing_run(ch, j)
    n = t + L
    assert n <= ch.a(j)
    U = ch.u_partial(max(n, j + 2)) if max(n, j + 2) <= ch.a(j) else None
    assert U is not None
    low = (j + U) % b ** n            # last n digits of w_j (counter law + reflection)
    new = (low + 1) % b ** n          # last n digits of w_j + 1 (no overflow: digit t+1 of low is < b - 1)
    assert new == (low + 1)
    old_s = digits_be(low, b, n) + list(head)
    new_s = digits_be(new, b, n) + list(head)
    delta = {}
    for i in range(n):
        wo = tuple(old_s[i:i + L])
        wn = tuple(new_s[i:i + L])
        if wo != wn:
            delta[wo] = delta.get(wo, 0) - 1
            delta[wn] = delta.get(wn, 0) + 1
    return {k: v for k, v in delta.items() if v}, t


def local_counts(ch, L, K):
    """Exact cyclic L-word counts C_j (dict) of the strings D_j for j = j0..K by the local recursion.

    Returns (j0, [None]*..., counts at K, list of Delta data); counts[j] = dict word -> cocc_v(D_j)."""
    j0 = j0_for(ch, L)
    w = ch.w_list(j0)
    D = digits_be(w[j0], ch.b, ch.a(j0))
    head = D[:L - 1]
    cnt = {}
    t_ = D + D[:L - 1]
    for i in range(len(D)):
        key = tuple(t_[i:i + L])
        cnt[key] = cnt.get(key, 0) + 1
    levels = {j0: dict(cnt)}
    for j in range(j0, K):
        delta, t = local_delta(ch, j, L, head)
        m = ch.m(j)
        nxt = {k: m * v for k, v in cnt.items()}
        for k, v in delta.items():
            nxt[k] = nxt.get(k, 0) + v
        cnt = {k: v for k, v in nxt.items() if v}
        levels[j + 1] = dict(cnt)
    return j0, levels


def signed_final_counts(ch, L, K):
    """Exact cyclic L-word counts of D_K without scaling the table at every level:

        C_K = (a_K / a_j0) C_j0 + sum_{j = j0}^{K-1} (a_K / a_{j+1}) Delta(j),

    where a_K / a_{j+1} = m_{j+1} ... m_{K-1} is an integer.  The initial table has at most a_j0 entries and each Delta
    at most 2 (t_j + L) entries, so the work is one scaling of the seed table plus K sparse additions.
    Returns (j0, counts at K)."""
    j0 = j0_for(ch, L)
    w = ch.w_list(j0)
    D = digits_be(w[j0], ch.b, ch.a(j0))
    head = D[:L - 1]
    t_ = D + D[:L - 1]
    aK = ch.a(K)
    seed_w = aK // ch.a(j0)
    out = {}
    for i in range(len(D)):
        key = tuple(t_[i:i + L])
        out[key] = out.get(key, 0) + seed_w
    for j in range(j0, K):
        delta, _t = local_delta(ch, j, L, head)
        wt = aK // ch.a(j + 1)
        for k, v in delta.items():
            out[k] = out.get(k, 0) + wt * v
    return j0, {k: v for k, v in out.items() if v}


def tail_tv_bound(ch, K, L):
    """Rigorous bound on sum_v |p(v) - f_K(v)| <= sum_{j >= K} 2 (j + L) / a_{j+1}, using a_{j+1} >= 2^(j+1)."""
    # sum_{j>=K} (j + L) 2^-(j+1) = (K + L + 1) 2^-K
    return F(2 * (K + L + 1), 2 ** K)


def word_freq_enclosure(ch, L, K):
    """dict word -> (f_K(v), per-word tail bound) and the total variation tail bound."""
    j0, counts = signed_final_counts(ch, L, K)
    aK = ch.a(K)
    f = {k: F(v, aK) for k, v in counts.items()}
    return f, tail_tv_bound(ch, K, L), None, j0


def prefix_digits(ch, N, L):
    """First N + L digits of R as a list (via the first prefix w_k with a_k >= N + L)."""
    k = 1
    while ch.a(k) < N + L:
        k += 1
    w = ch.w_list(k)
    return digits_be(w[k], ch.b, ch.a(k))[:N + L], k


# ---------------------------------------------------------------------------
# Corollaries 6-9: sparse support, waiting time, universal nonnormality
# ---------------------------------------------------------------------------

def seed_support_bound(ch, L, j0):
    """s_0: bound on the number of distinct cyclic L-words of D_j0.  j0 = 1: D_1 = 0^(a_1 - 1) 1 has L + 1 windows
    (a_1 >= L + 2); j0 >= 2: min(a_j0, 2 a_(j0-1) + L - 1) <= 3 L + 2 j0 - 3 because a_(j0-1) < L + j0."""
    if j0 == 1:
        return L + 1
    return min(ch.a(j0), 2 * ch.a(j0 - 1) + L - 1)


def support_bound(ch, L, K):
    """Upper bound on #distinct cyclic L-words of D_K: s_0 + sum_{j=j0}^{K-1} (t_j + L)."""
    j0 = j0_for(ch, L)
    s0 = seed_support_bound(ch, L, j0)
    return s0 + sum(trailing_run(ch, j) + L for j in range(j0, K))


def waiting_lower_bound(ch, L):
    """Lower bound for T_L, the least N such that every word of length L occurs in the first N digits.

    Trivially T_L >= b^L + L - 1.  If a_j0 <= b^L + L - 1 then N >= a_j0 automatically, and when N < a_{K+1} the
    first N digits have at most support_bound(K + 1) distinct L-words, so N >= a_{K*} with K* the least K such that
    support_bound(K + 1) >= b^L."""
    trivial = ch.b ** L + L - 1
    j0 = j0_for(ch, L)
    if support_bound(ch, L, j0) >= ch.b ** L:
        return None, trivial              # the seed bound alone already allows all words: only the trivial bound
    K = j0
    while support_bound(ch, L, K + 1) < ch.b ** L:
        K += 1
    return K, max(trivial, ch.a(K))       # first a_K digits lie in D_K, which has fewer than b^L distinct cyclic L-words


def normality_cap(ch, L_max=400):
    """Smallest L with b^L > 2 * (s_0 + (L + 8 - j0)(2 L + 7)) (so R is not L-normal), where s_0 = 2 a_(j0-1) + L - 1
    (or a_1 if j0 = 1) and K = L + 8; returns None if not reached below L_max."""
    for L in range(1, L_max):
        j0 = j0_for(ch, L)
        K = L + 8
        A = seed_support_bound(ch, L, j0) + (K - j0) * (K + L - 1)
        if ch.b ** L > 2 * A and tail_tv_bound(ch, K, L) < F(1, 2):
            return L
    return None


def decimal_value(s):
    return F(s)


# ---------------------------------------------------------------------------
# Limiting extreme discrepancy from the sparse word-frequency vector
# ---------------------------------------------------------------------------

def discrepancy_interval(ch, L, K):
    """Rigorous enclosure of D_inf = max H - min H, H(x) = nu[0, x] - x, from depth-L cylinders and K levels.

    nu is the limit measure with cylinder masses p(v); H is evaluated at the nodes k b^-L (only cylinder endpoints
    matter because the approximating CDF is flat between support words), and the true CDF differs from the
    approximating one by at most the total-variation tail tau_K(L) at every node."""
    f, tv, _, _ = word_freq_enclosure(ch, L, K)
    b = ch.b
    items = sorted((sum(d * b ** (L - 1 - i) for i, d in enumerate(w)), v) for w, v in f.items())
    assert sum(v for _, v in items) == 1
    S = b ** L
    cum = F(0)
    nodes = [(0, F(0))]
    for x, v in items:
        nodes.append((x, cum))
        cum += v
        nodes.append((x + 1, cum))
    nodes.append((S, cum))
    H = [(c - F(k, S), k) for k, c in nodes]
    mx, mn = max(H), min(H)
    d = mx[0] - mn[0]
    return d - 2 * tv, d + 2 * tv + F(2, S), mx, mn, len(items)


def bits_of(k, L, b):
    return "".join(map(str, digits_be(k, b, L)))


# ---------------------------------------------------------------------------
# Check groups
# ---------------------------------------------------------------------------

def chain_bank():
    return [
        Chain(2, 2, lambda k: 2, "2^k, b=2"),
        Chain(3, 2, lambda k: 2, "2^k, b=3"),
        Chain(2, 3, lambda k: 3, "3^k, b=2"),
        Chain(4, 2, lambda k: 2, "2^k, b=4"),
        Chain(10, 2, lambda k: 2, "2^k, b=10"),
        Chain(6, 2, lambda k: 3, "2*3^(k-1), b=6"),
        Chain(2, 2, lambda k: k + 2, "(k+1)!, b=2"),
        Chain(2, 3, lambda k: 2 + (k % 3), "mixed multipliers 3,4,2,3,..., b=2"),
        Chain(2, 2, lambda k: 50 if k == 1 else 2, "a_1=2, m_1=50, b=2"),
        Chain(2, 2, lambda k: 2 ** k, "m_k=2^k, b=2"),
    ]


def group_prefix_reflection_counter():
    n = 0
    for ch in chain_bank():
        K = 6
        while ch.a(K) > 5000:
            K -= 1
        w = check_prefix_law(ch, K)
        check_reflection(ch, K, w)
        check_counter(ch, K, w)
        check_runs(ch, K, w)
        n += 4 * K
    # Phase 43 cross-check: (2,2) has u_inf = 100 mod 256 and t_k = nu_2(k + 101) for 3 <= k < 155
    ch = Chain(2, 2, lambda k: 2)
    assert ch.u_partial(8) % 256 == 100
    for k in range(3, 155):
        assert trailing_run(ch, k) == v_b(k + 101, 2), k
    print("Theorems 1-3: prefix law, reflection identity, counter law, run bound verified on %d chain levels"
          " (10 chains); (2,2): u_inf = 100 mod 256 and t_k = nu_2(k + 101) for 3 <= k < 155 reproduced" % n)


def group_negative_reflection():
    ch = Chain(2, 2, lambda k: 2)
    w = ch.w_list(5)
    wrong = 0
    for k in range(2, 6):
        base = ch.u_partial(ch.a(k))
        assert w[k] == k + base
        for variant in (k + 1 + base, base, k + base + ch.nu(ch.a(k)) * ch.b ** ch.a(k), k - 1 + base):
            assert variant != w[k]
            wrong += 1
    # a_1 = 1 is outside the hypotheses: floor(B_1 R) != w_1 = 1 (R has integer part 1 + ...)
    terms = [F(1, 2 ** (2 ** n) - 1) for n in range(0, 7)]      # a = 1, 2, 4, ...
    R1 = sum(terms)
    assert (2 * R1.numerator) // R1.denominator == 2 and 2 != 1
    print("negative controls: 16 wrong reflection variants rejected; a_1 = 1 violates the prefix law (floor(2R) = 2 != w_1 = 1)")


def group_local_recursion():
    cnt = 0
    for ch in chain_bank():
        for L in (1, 2, 3, 4):
            Kmax = 0
            while ch.a(Kmax + 1) <= 3000:
                Kmax += 1
            j0, levels = local_counts(ch, L, Kmax)
            w = ch.w_list(Kmax)
            for K in range(j0, Kmax + 1):
                D = digits_be(w[K], ch.b, ch.a(K))
                brute = {}
                t = D + D[:L - 1]
                for i in range(len(D)):
                    key = tuple(t[i:i + L])
                    brute[key] = brute.get(key, 0) + 1
                assert brute == levels[K], (ch.name, L, K)
                assert sum(levels[K].values()) == ch.a(K)
                assert signed_final_counts(ch, L, K)[1] == levels[K], ("signed accumulation", ch.name, L, K)
                cnt += 1
    # marginal consistency of the local counts across L (exact at every finite level)
    ch = Chain(2, 2, lambda k: 2)
    K = 40
    j2, lev2 = local_counts(ch, 2, K)
    j3, lev3 = local_counts(ch, 3, K)
    for v, c in lev2[K].items():
        assert c == sum(lev3[K].get(v + (d,), 0) for d in range(2))
        assert c == sum(lev3[K].get((d,) + v, 0) for d in range(2))
    print("Theorem 4: local recursion equals brute-force cyclic counts at %d (chain, L, level) triples; marginals consistent"
          % cnt)


def group_phase43_values():
    table = [
        (2, 2, ["0.462989253565433725", "0.537010746434566274"]),
        (2, 3, ["0.637804854821747528", "0.362195145178252471"]),
        (2, 4, ["0.737270161448342297", "0.262729838551657702"]),
        (3, 2, ["0.448140892745142485", "0.393354023943442065", "0.158505083311415448"]),
        (3, 3, ["0.655268776080065254", "0.266487140452671141", "0.078244083467263603"]),
        (4, 2, ["0.470847638666361486", "0.325246051960921978", "0.137010757144772330", "0.066895552227944203"]),
        (10, 2, ["0.499512196053274682", "0.251219988102320934", "0.125123142381312502", "0.062561095749572415",
                 "0.031280547410488274"]),
    ]
    tol = F(1, 10 ** 17)
    for b, c, vals in table:
        ch = Chain(b, c, lambda k, c=c: c)
        f, tv, _, _ = word_freq_enclosure(ch, 1, 70)
        assert tv < F(1, 10 ** 18)
        for d, s in enumerate(vals):
            assert abs(f.get((d,), F(0)) - decimal_value(s)) < tol, (b, c, d)
        assert sum(f.values()) == 1
    ch = Chain(2, 2, lambda k: 2)
    f, tv, _, _ = word_freq_enclosure(ch, 1, 70)
    p1 = f[(1,)]
    # the Phase 43 series p_1 = 1 - (1/2) sum_k nu_2(w_k + 1) / 2^k, evaluated from the b-adic residue u_inf + k + 1
    s = F(0)
    for k in range(1, 70):
        s += F(trailing_run(ch, k), 2 ** k)
    assert abs(p1 - (1 - s * F(1, 2))) < F(1, 10 ** 15)
    print("Theorem 4 values: 7 base/multiplier pairs reproduce the independent Phase 43 digit frequencies to 10^-17 "
          "using only O(K) digits; p_1(2,2) = %s (tail width < 1.3e-19)" % dec(p1, 20))


def group_polylog_counts():
    def bound(ch, L, N, j0):
        K = 0
        while ch.a(K + 1) <= N:
            K += 1
        if K < j0:
            return ch.a(j0)
        return ch.a(j0) + L * sum(3 * i + 7 for i in range(j0, K + 1))

    Nmax = 1 << 13
    checks = 0
    worst_overall = F(0)
    worst_ratio = (F(0), F(1))          # (dev + tail, bound) with the largest ratio, compared by cross-multiplication
    for ch in chain_bank():
        for L in (1, 2, 3):
            f, tv, _, j0 = word_freq_enclosure(ch, L, 70)
            dig, _ = prefix_digits(ch, Nmax, L)
            words = [w for w, _ in sorted(f.items(), key=lambda kv: -kv[1])[:3]]
            words += [w for w, _ in sorted(f.items(), key=lambda kv: kv[1])[:1]]
            for wd in words:
                pre = [0] * (Nmax + L + 3)
                c = 0
                for i in range(Nmax + 1):
                    if tuple(dig[i:i + L]) == wd:
                        c += 1
                    pre[i + L] = c
                for N in range(1, Nmax + 1):
                    occN = pre[N] if N >= L else 0
                    dev = abs(F(occN) - f[wd] * N)
                    # the true limit satisfies |p(v) - f_70(v)| <= tv, so dev + tv N bounds |occ - p N| for every p in the enclosure
                    devt = dev + tv * N
                    bd = bound(ch, L, N, j0)
                    assert devt <= bd, (ch.name, L, wd, N)
                    checks += 1
                    if dev > worst_overall:
                        worst_overall = dev
                    if devt * worst_ratio[1] > worst_ratio[0] * bd:
                        worst_ratio = (devt, bd)
    assert worst_ratio[0] < worst_ratio[1]
    ratio = F(worst_ratio[0].numerator * worst_ratio[1].denominator,
              worst_ratio[0].denominator * worst_ratio[1].numerator)
    print("Theorem 5: |occ_v(first N) - p(v) N| <= a_j0 + L sum_{i=j0}^{K(N)} (3 i + 7) verified for %d (chain, word, N) "
          "triples with N <= 2^13 (10 chains, 3 word lengths, 4 words each), for every p(v) in the f_70 +- tail enclosure; "
          "largest observed deviation %s; largest measured fraction of the allowed deviation %s (finite measurement)"
          % (checks, dec(worst_overall, 3), dec(ratio, 4)))
    # exact counting remainder for the digit 1 of the reciprocal-Fermat complement constant (2,2), N <= 2^16
    ch = Chain(2, 2, lambda k: 2)
    f, tv, _, _ = word_freq_enclosure(ch, 1, 70)
    p1 = f[(1,)]
    N2 = 1 << 16
    dig, _ = prefix_digits(ch, N2, 1)
    ones = 0
    top = [(F(-1), 0), (F(-1), 0)]       # largest and second-largest |ones(N) - f N|, with their indices
    for N in range(1, N2 + 1):
        ones += dig[N - 1]
        d = abs(F(ones) - p1 * N)
        if d > top[0][0]:
            top = [(d, N), top[0]]
        elif d > top[1][0]:
            top[1] = (d, N)
    (mx, at), (mx2, at2) = top
    assert mx < 6 and mx + tv * at <= bound(ch, 1, at, 2)
    # certify the maximising index and the 4-digit rounding against the tail enclosure |p_1 - f_70| <= tv
    assert mx - tv * at > mx2 + tv * at2, "maximiser not certified"
    lo4 = ((mx - tv * at) * 10 ** 4).numerator // ((mx - tv * at) * 10 ** 4).denominator
    hi4 = ((mx + tv * at) * 10 ** 4).numerator // ((mx + tv * at) * 10 ** 4).denominator
    assert lo4 == hi4 == 34771, (lo4, hi4)
    print("   (2,2) ones-count remainder: max_{N<=2^16} |ones(N) - p_1 N| = 3.4771... at N = %d (certified: 4-digit truncation %d "
          "and unique maximiser within the tail enclosure; theorem bound there: %d); the Phase 43 rate O(log N / sqrt N) is "
          "far from the truth" % (at, lo4, bound(ch, 1, at, 2)))


def group_support_waiting_cap():
    ch = Chain(2, 2, lambda k: 2)
    rows = []
    for L in range(1, 7):
        j0, lev = local_counts(ch, L, 24)
        size = len(lev[24])
        assert size <= support_bound(ch, L, 24)
        rows.append((L, size, support_bound(ch, L, 24)))
    print("Corollary 6: distinct cyclic L-words in D_24 (first 2^24 digits of R_(2,2)) vs bound, L = 1..6:", rows)
    # direct scan: first prefix containing every word of length L, versus the rigorous lower bound
    dig, _ = prefix_digits(ch, 1 << 21, 0)
    firsts = []
    for L in range(1, 5):
        seen, T = set(), None
        for i in range(len(dig) - L + 1):
            seen.add(tuple(dig[i:i + L]))
            if len(seen) == 2 ** L:
                T = i + L
                break
        K, lb = waiting_lower_bound(ch, L)
        assert T is not None and T >= lb
        firsts.append((L, T, lb))
    seen = set()
    for i in range(len(dig) - 4):
        seen.add(tuple(dig[i:i + 5]))
    assert len(seen) == 31       # one binary 5-word is absent from the first 2^21 digits
    print("Corollary 7: (L, first N containing all words, proven lower bound) =", firsts,
          "; for L = 5 exactly 31 of 32 words occur in the first 2^21 digits (finite measurement)")
    caps = []
    for b, c in [(2, 2), (3, 2), (2, 3), (4, 2), (10, 2), (2, 50)]:
        caps.append((b, c, normality_cap(Chain(b, c, lambda k, c=c: c))))
    caps.append(("fact", normality_cap(Chain(2, 2, lambda k: k + 2))))
    caps.append(("a1=50", normality_cap(Chain(2, 50, lambda k: 3))))
    assert all(x[-1] is not None for x in caps)
    print("Corollary 8: smallest L with b^L > 2 (s_0 + (L + 8 - j0)(2L + 7)) (R is not L-normal from there):", caps)
    # regression: the level-j0 support really is at most 2 a_(j0-1) + L - 1 (and the weaker 3 a_(j0-1) was false by one word)
    checked = 0
    for ch in chain_bank():
        for L in range(1, 40):
            j0 = j0_for(ch, L)
            if j0 >= 2 and ch.a(j0) <= 20000:
                D = digits_be(ch.w_list(j0)[j0], ch.b, ch.a(j0))
                t = D + D[:L - 1]
                sup = {tuple(t[i:i + L]) for i in range(len(D))}
                assert len(sup) <= 2 * ch.a(j0 - 1) + L - 1, (ch.name, L)
                checked += 1
    ones_checked = 0
    for ch in chain_bank():
        for L in range(1, 40):
            if j0_for(ch, L) == 1 and ch.a(1) <= 20000:
                D = digits_be(ch.w_list(1)[1], ch.b, ch.a(1))
                t = D + D[:L - 1]
                sup = {tuple(t[i:i + L]) for i in range(len(D))}
                assert len(sup) == L + 1 and D == [0] * (ch.a(1) - 1) + [1], (ch.name, L)
                ones_checked += 1
    print("   level-j0 support bound 2 a_(j0-1) + L - 1 verified at %d (chain, L) pairs; at j0 = 1 the seed has exactly "
          "L + 1 windows (%d pairs)" % (checked, ones_checked))
    # chain-uniform bound A <= 2 L^2 + 22 L + 50 on the level-(L+8) support bound (j0 <= L + 8, s_0 <= 3 L + 2 j0 - 3 for j0 >= 2)
    for ch in chain_bank():
        for L in range(1, 70):
            j0 = j0_for(ch, L)
            K = L + 8
            assert j0 <= K, (ch.name, L)
            assert j0 == 1 or ch.a(j0 - 1) < L + j0
            assert j0 == 1 or seed_support_bound(ch, L, j0) <= 3 * L + 2 * j0 - 3
            A = seed_support_bound(ch, L, j0) + (K - j0) * (K + L - 1)
            assert A <= 2 * L * L + 22 * L + 50, (ch.name, L)
    # the universal inequality b^L > 2 (2 L^2 + 22 L + 50) at the caps, and for all larger L (checked to L = 400), b = 2..10
    caps_universal = {}
    for b in range(2, 11):
        L0 = next(L for L in range(1, 100) if b ** L > 2 * (2 * L * L + 22 * L + 50))
        for L in range(L0, 401):
            assert b ** L > 2 * (2 * L * L + 22 * L + 50)
            assert tail_tv_bound(Chain(b, 2, lambda k: 2), L + 8, L) < F(1, 2)
        caps_universal[b] = L0
    assert (caps_universal[2], caps_universal[3], caps_universal[4], caps_universal[10]) == (10, 6, 5, 3)
    print("   chain-uniform cap: b^L > 2 (2 L^2 + 22 L + 50) first holds at L = %s for b = 2..10, hence for EVERY chain R is not "
          "L-normal in base b from those L on" % [caps_universal[b] for b in range(2, 11)])
    # no admissible chain is normal: for every b the inequality holds for large L on the whole bank
    for ch in chain_bank():
        assert normality_cap(ch) is not None


# Independent rational enclosures of D_inf by the R5 referee (L = 120, K = 105, rounded outward at 27 places).
R5_INTERVALS = {
    (2, 2): ("0.211806683357029269532497753", "0.211806683357029269532497755"),
    (3, 2): ("0.374715324615749501953192917", "0.374715324615749501953192918"),
    (2, 3): ("0.363157361649048093979959275", "0.363157361649048093979959276"),
    (4, 2): ("0.476795557946443100172423594", "0.476795557946443100172423595"),
    (10, 2): ("0.684401761380444689521298087", "0.684401761380444689521298088"),
}
W1_GHJ_22 = ("0.211806683357029269532497", "0.211806683357029269532498")     # W1-GHJ Q41 binary certificate


def group_discrepancy():
    L, K, places = 120, 105, 27
    rows = []
    for b, c in [(2, 2), (3, 2), (2, 3), (4, 2), (10, 2)]:
        ch = Chain(b, c, lambda k, c=c: c)
        lo, hi, mx, mn, ns = discrepancy_interval(ch, L, K)
        assert hi - lo < F(1, 10 ** 27)
        slo, shi, S = enclose_decimal(lo, hi, places)         # outward rounding: floor of lo, ceiling of hi
        assert slo <= lo <= hi <= shi
        rows.append((b, c, dec_scaled(slo, S, places), dec_scaled(shi, S, places), ns))
        # the independent R5 interval must meet ours; ours (an exact enclosure) must not exclude the R5 value
        r5lo, r5hi = F(R5_INTERVALS[(b, c)][0]), F(R5_INTERVALS[(b, c)][1])
        assert slo <= r5hi and r5lo <= shi, (b, c)
        assert slo >= r5lo - F(1, 10 ** places) and shi <= r5hi + F(1, 10 ** places), (b, c)
    # GF-298 and W1-GHJ comparisons for (2, 2)
    lo22, hi22 = F(rows[0][2]), F(rows[0][3])
    assert F("0.211787") < lo22 and hi22 < F("0.211826")
    assert F(W1_GHJ_22[0]) < lo22 and hi22 < F(W1_GHJ_22[1]), "must lie inside the W1-GHJ interval"
    for r in rows:
        print("   D_inf(R_(%d,%d); %d) in [%s, %s]  (support %d cylinders at L = %d, K = %d; outward-rounded)"
              % (r[0], r[1], r[0], r[2], r[3], r[4], L, K))
    ch = Chain(2, 2, lambda k: 2)
    lo, hi, mx, mn, _ = discrepancy_interval(ch, L, K)
    Rbits = prefix_digits(ch, 4000, 0)[0]
    Rstr = "".join(map(str, Rbits))
    assert bits_of(mn[1], L, 2) == Rstr[:L]           # the minimiser of H is R itself to L binary digits
    xb = bits_of(mx[1], L, 2)
    big = prefix_digits(ch, 1 << 15, L)[0]
    bigstr = "".join(map(str, big))
    matching = set()
    for u in range(0, (1 << 15) - 2):
        seg = bigstr[u:u + L]
        n = 0
        while n < L and seg[n] == xb[n]:
            n += 1
        if n >= 90:
            matching.add(u)
    cls = {u for u in range(0, (1 << 15) - 2) if u % 1024 == 502}
    assert matching == cls, (sorted(matching)[:5], sorted(cls)[:5])
    print("Discrepancy: min H attained at x = R (agreeing to %d binary digits); max H attained at the right endpoint of a "
          "cylinder whose digits agree to at least 90 places with the digits of R after position u exactly for the %d starts "
          "u < 2^15 with u = 502 mod 1024 (every start in that class matches and no other start does; finite measurement; "
          "both identifications Open)" % (L, len(cls)))
    print("   max H = %s, min H = %s (nu[0,R] - R); all five enclosures have width below 1e-27" % (dec(mx[0], 18), dec(mn[0], 18)))


def group_controls():
    # non-cyclic recursion fails: occ(D_{j+1}) - m occ(D_j) is not O(L (t + 1)) when the multiplier is large
    ch = Chain(2, 2, lambda k: 50 if k == 1 else 2)
    w = ch.w_list(3)
    D1 = digits_be(w[1], 2, 2)
    D2 = digits_be(w[2], 2, 100)
    v = (1, 0)
    noncyc = occ(D2, v) - 50 * occ(D1, v)
    cyc = cocc(D2, v) - 50 * cocc(D1, v)
    assert noncyc == 49 and abs(cyc) <= 2 * (trailing_run(ch, 1) + 1)
    # no chain in the bank has uniform digit frequencies
    smallest = None
    for ch in chain_bank():
        f, tv, _, _ = word_freq_enclosure(ch, 1, 60)
        dev = max(abs(f.get((d,), F(0)) - F(1, ch.b)) for d in range(ch.b))
        assert dev > F(1, 10 ** 4) + tv, ch.name
        smallest = dev if smallest is None or dev < smallest else smallest
    # optional strengthening: t_i >= r confines i to one residue class mod b^r, so sum_{i <= K} t_i <= 2K
    for ch in chain_bank():
        Kt = 150
        ts = [None] + [trailing_run(ch, i) for i in range(1, Kt + 1)]
        for K in range(1, Kt + 1):
            assert sum(ts[1:K + 1]) <= 2 * K, (ch.name, K)
        for r in range(1, 8):
            cls = {i % ch.b ** r for i in range(r, Kt + 1) if ts[i] >= r}
            assert len(cls) <= 1, (ch.name, r, cls)
    # u_inf is not a rational of height below 2^1000 (finite measurement)
    ch = Chain(2, 2, lambda k: 2)
    n = 4096
    x = ch.u_partial(n) % (1 << n)
    m = 1 << n
    r0, r1, s0, s1 = m, x, 0, 1
    while r1 >= (1 << (n // 2)):
        q = r0 // r1
        r0, r1, s0, s1 = r1, r0 - q * r1, s1, s0 - q * s1
    assert abs(r1).bit_length() >= 1000 and abs(s1).bit_length() >= 1000
    print("controls: at m_1 = 50 the non-cyclic recursion error is %d against %d for the cyclic one; no bank chain has "
          "uniform digit frequencies (smallest max deviation from 1/b is %s); sum_{i<=K} t_i <= 2K and {i : t_i >= r} lies in "
          "one residue class mod b^r on all ten chains for K <= 150; u_inf mod 2^4096 has no rational reconstruction with "
          "numerator and denominator below 2^1000 (finite measurement over that range only)"
          % (noncyc, cyc, dec(smallest, 6)))


def main():
    audit()
    group_prefix_reflection_counter()
    group_negative_reflection()
    group_local_recursion()
    group_phase43_values()
    group_polylog_counts()
    group_support_waiting_cap()
    group_discrepancy()
    group_controls()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
