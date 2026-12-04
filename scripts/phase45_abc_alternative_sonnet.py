#!/usr/bin/env python3
"""Phase 45 W1-ABC-Alternative-Sonnet: exact verifier (Finite certificate).

Companion to notes/phase45/w1-abc-alternative-sonnet.md.  Pure exact arithmetic:
only ``int`` and ``fractions.Fraction`` are used (no runtime floats, no true
division of ints, no negative integer powers).  Every check is a finite exact
computation; none of them is a proof about the infinite expansions.  The
infinite statements are Paper proofs in the note.  Cross-provider AI review is
not independent human peer review.

An embedded AST audit (``audit_source``) rejects float/complex literals, true
division, float/complex names, math imports, negative literal exponents and
literal-true ``check`` conditions.

Exit status 0 iff every check passes.
"""
import ast
from fractions import Fraction as Fr
import sys

CHECKS = []


def audit_source():
    """Self-audit: no float arithmetic, no vacuous literal-true check."""
    with open(__file__, encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise SystemExit("float/complex literal found")
        if isinstance(node, ast.Div):
            raise SystemExit("true division found")
        if isinstance(node, ast.Name) and node.id in ("float", "complex"):
            raise SystemExit("float call found")
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in node.names] + ([node.module] if isinstance(node, ast.ImportFrom) else [])
            if any(n and n.split(".")[0] == "math" for n in names):
                raise SystemExit("math import found")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            e = node.right
            if (isinstance(e, ast.UnaryOp) and isinstance(e.op, ast.USub)) or                     (isinstance(e, ast.Constant) and isinstance(e.value, int) and e.value < 0):
                raise SystemExit("negative literal exponent found")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "check":
            if node.args and isinstance(node.args[0], ast.Constant) and node.args[0].value is True:
                raise SystemExit("literal-true check found")
    return True


def comb(n, k):
    """exact integer binomial coefficient"""
    k = min(k, n - k)
    out = 1
    for i in range(1, k + 1):
        out = out * (n - k + i) // i
    return out


def check(ok, label):
    if not ok:
        raise AssertionError("FAILED: " + label)
    CHECKS.append(label)
    print("OK  " + label)


def flr(q):
    q = Fr(q)
    return q.numerator // q.denominator


def flog2(y):
    assert y >= 1
    return y.bit_length() - 1


def clog2(y):
    assert y >= 1
    return (y - 1).bit_length()


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# ---------------------------------------------------------------------------
# Series  X = sum_{m>=1} a_m b^{-m}  with rigorous rational enclosures.
# ---------------------------------------------------------------------------
class Series:
    def __init__(self, name, b, a, bound):
        self.name, self.b, self.a, self.bound = name, b, a, bound

    def enclose(self, M):
        b = self.b
        lo = Fr(0)
        for m in range(1, M + 1):
            am = self.a(m)
            if am:
                lo += am * Fr(1, b ** m)
        hi = lo + self.bound(M + 1) * Fr(1, (b ** M) * (b - 1))
        return lo, hi

    def tail(self, n, J):
        """enclosure of t_n = sum_{j>=1} a_{n+j} b^{-j}"""
        b = self.b
        lo = Fr(0)
        for j in range(1, J + 1):
            am = self.a(n + j)
            if am:
                lo += am * Fr(1, b ** j)
        hi = lo + self.bound(n + J + 1) * Fr(1, (b ** J) * (b - 1))
        return lo, hi


def analyze(ser, N, pad=40, indep=None):
    """digits, floors, Taylor states and carries up to time N (certified)."""
    b = ser.b
    Nd = N + pad
    lo, hi = ser.enclose(Nd + 60)
    Ylo, Yhi = flr(lo * b ** Nd), flr(hi * b ** Nd)
    assert Ylo == Yhi, "digit enclosure straddles a cell boundary"
    digs = []
    Y = Ylo
    for _ in range(Nd):
        digs.append(Y % b)
        Y //= b
    digs.reverse()  # digs[k-1] = d_k
    floors = [Ylo // b ** (Nd - n) for n in range(N + 1)]  # floor(b^n X)
    S = [Fr(0)]
    for n in range(1, N + 1):
        S.append(b * S[-1] + ser.a(n))
    FS = [flr(s) for s in S]
    r = [s - f for s, f in zip(S, FS)]
    c = [floors[n] - FS[n] for n in range(N + 1)]
    # independent certification of c_n = floor(r_n + t_n) via a tail enclosure
    if indep:
        for n in range(1, indep + 1):
            tlo, thi = ser.tail(n, 70)
            f1, f2 = flr(r[n] + tlo), flr(r[n] + thi)
            assert f1 == f2 == c[n], "carry mismatch at n=%d" % n
    return dict(ser=ser, b=b, N=N, Nd=Nd, digs=digs, floors=floors, S=S,
                FS=FS, r=r, c=c, lo=lo, hi=hi)


def threshold_independent(an, ser, n, J=70):
    """Decide  u_n < t_n  from quantities independent of the carry c_n.

    u_n is enclosed by the certified digits d_{n+1}, ..., d_{Nd} (floor digits, so
    u_n lies in [u_lo, u_lo + b^-(Nd-n))); t_n by the tail enclosure of the series.
    Returns True/False if the comparison is decided, raises otherwise."""
    b, digs, Nd = an['b'], an['digs'], an['Nd']
    if an['r'][n] == 0:
        # u_n - t_n = r_n - c_n = -c_n, so the two quantities are equal when c_n = 0; the
        # comparison is then an exact tie (u_n < t_n is false) and cannot be enclosed.
        assert an['c'][n] == 0, "r_n = 0 forces a tie"
        return False
    u_lo = sum(Fr(digs[n + i - 1], b ** i) for i in range(1, Nd - n + 1))
    u_hi = u_lo + Fr(1, b ** (Nd - n))
    t_lo, t_hi = ser.tail(n, J)
    if u_hi < t_lo:
        return True
    if u_lo >= t_hi:
        return False
    raise AssertionError("threshold comparison undecided at n=%d" % n)


# ---------------------------------------------------------------------------
# Section 1.  Exact digit-sum identity (Theorem 1) and its corollaries.
# ---------------------------------------------------------------------------
def digit_identity(an, label, Aseq):
    b, N = an['b'], an['N']
    D = sum(an['digs'][:N])
    M = sum(an['r'][1:N + 1])
    W = sum(an['c'][1:N + 1])
    A = sum(Aseq(m) for m in range(1, N + 1))
    rhs = (b - 1) * (M - W) + A + b * an['c'][N] - b * an['r'][N]
    check(D == rhs, "Thm1 digit-sum identity (%s, N=%d): D = (b-1)(M-W)+A+b c_N - b r_N" % (label, N))
    # Sum_n S_n closed form: (b-1) sum S_n = b S_N - A_N
    check((b - 1) * sum(an['S'][1:N + 1]) == b * an['S'][N] - A,
          "(b-1) sum_{n<=N} S_n = b S_N - A_N (%s)" % label)
    return D, M, W, A


def section1():
    print("== Section 1: exact identities ==")
    one = lambda m: Fr(1, m)
    two = Series("ln2", 2, one, one)
    an = analyze(two, 300, indep=120)
    D, M, W, A = digit_identity(an, "ln2 base 2", one)
    ok = True
    for n in range(1, 301):
        ok = ok and (threshold_independent(an, two, n) == (an['c'][n] >= 1))
    check(ok, "Lemma 2.1: c_n>=1 iff u_n<t_n, u_n from certified digits, t_n from the tail enclosure (n<=300, ln2; the single exact tie r_1=0 is excluded)")
    check(all(x in (0, 1) for x in an['c'][1:]), "carries c_n in {0,1} (ln2)")

    # complementary series 1 - ln 2 = sum 2^{-m}/(m(m+1))
    comp = lambda m: Fr(1, m * (m + 1))
    cs = Series("1-ln2", 2, comp, comp)
    ac = analyze(cs, 300, indep=120)
    digit_identity(ac, "1-ln2 base 2", comp)
    N = 300
    ok = True
    for n in range(1, 301):
        ok = ok and (threshold_independent(ac, cs, n) == (ac['c'][n] >= 1))
    check(ok, "Lemma 2.1: c_n>=1 iff u_n<v_n, u_n from certified digits, v_n from the tail enclosure (n<=300, 1-ln2)")
    check(all(an['digs'][k] + ac['digs'][k] == 1 for k in range(N + 40)),
          "digits of 1-ln2 are the complements of those of ln2 (340 digits)")
    check(an['lo'] + ac['lo'] <= 1 <= an['hi'] + ac['hi'],
          "enclosures of ln2 and 1-ln2 are consistent with sum 1")
    # Phase 44 two-tail identity c+_n + c-_n = z_n
    ok = True
    for n in range(1, N + 1):
        z = 1 if an['r'][n] > 1 - Fr(1, n + 1) else 0
        ok = ok and (an['c'][n] + ac['c'][n] == z)
    check(ok, "two-tail identity c+_n + c-_n = 1[r_n > 1-1/(n+1)] (n<=300)")
    # Cross-check: both digit identities give the same D (consistency of Thm 1)
    Dc = sum(ac['digs'][:N])
    check(Dc == N - D, "ones of 1-ln2 = N - ones of ln2 (N=300)")

    # Sum of tails: sum_{n<=N} t_n = A_N - 2X + 2 t_N  (random-orbit expected wrap duration)
    Nt = 60
    lhs_lo = Fr(0)
    lhs_hi = Fr(0)
    for n in range(1, Nt + 1):
        tl, th = two.tail(n, 140)
        lhs_lo += tl
        lhs_hi += th
    X_lo, X_hi = two.enclose(200)
    tNl, tNh = two.tail(Nt, 140)
    H = sum(Fr(1, m) for m in range(1, Nt + 1))
    rl = H - 2 * X_hi + 2 * tNl
    rh = H - 2 * X_lo + 2 * tNh
    check(rl <= lhs_hi and lhs_lo <= rh and (rh - rl) < Fr(1, 2 ** 100),
          "sum_{n<=60} t_n vs H_N - 2 ln2 + 2 t_N: enclosures overlap (consistency with the true ln2, width < 2^-100; not an equality proof)")
    # exact identities for the tails truncated at the absolute index Mtr (pure rational arithmetic)
    Mtr = 200
    def tt(n):
        return sum(Fr(1, (2 ** j) * (n + j)) for j in range(1, Mtr - n + 1))
    Xtr = sum(Fr(1, (2 ** m) * m) for m in range(1, Mtr + 1))
    Hs = [Fr(0)]
    for m in range(1, Nt + 1):
        Hs.append(Hs[-1] + Fr(1, m))
    check(sum(tt(n) for n in range(1, Nt + 1)) == Hs[Nt] - 2 * Xtr + 2 * tt(Nt),
          "exact: sum_{n<=60} t_n^(M) = H_N - 2 X^(M) + 2 t_N^(M) for the tails truncated at M=200 (Fractions, equality)")
    # shadowing recursion t_{n+1} = 2 t_n - 1/(n+1)
    ok = True
    for n in range(1, 40):
        a1, b1 = two.tail(n, 120)
        a2, b2 = two.tail(n + 1, 120)
        lo_, hi_ = 2 * a1 - Fr(1, n + 1), 2 * b1 - Fr(1, n + 1)
        ok = ok and (lo_ <= b2 and a2 <= hi_)
    check(ok, "t_{n+1} vs 2 t_n - 1/(n+1): enclosures overlap (n<40; consistency only)")
    check(all(tt(n + 1) == 2 * tt(n) - Fr(1, n + 1) for n in range(1, 120)),
          "exact: t_{n+1}^(M) = 2 t_n^(M) - 1/(n+1) for the tails truncated at M=200 (Fractions, equality, n<120)")
    ok = all(two.tail(n, 140)[0] > two.tail(n + 1, 140)[1] for n in range(1, 80)) and         all(cs.tail(n, 140)[0] > cs.tail(n + 1, 140)[1] for n in range(1, 80))
    check(ok, "termwise decreasing tails: t_n > t_{n+1} and v_n > v_{n+1} (certified enclosures, n<80)")
    # Jensen tail bounds 1/(n+2) < t_n < 1/(n+1)
    ok = True
    for n in range(1, 80):
        tl, th = two.tail(n, 140)
        ok = ok and Fr(1, n + 2) < tl and th < Fr(1, n + 1)
    check(ok, "1/(n+2) < t_n < 1/(n+1) for n<80 (ln 2)")
    ok = True
    for n in range(1, 80):
        tl, th = cs.tail(n, 140)
        ok = ok and Fr(1, (n + 2) * (n + 3)) < tl and th < Fr(1, (n + 1) * (n + 2))
    check(ok, "1/((n+2)(n+3)) < v_n < 1/((n+1)(n+2)) for n<80 (1-ln 2)")
    return an, ac, two, cs


# ---------------------------------------------------------------------------
# Section 2.  Threshold lemma, zero-block sandwich, run formula.
# ---------------------------------------------------------------------------
def zeros_after(digs, n):
    k = 0
    while n + k < len(digs) and digs[n + k] == 0:
        k += 1
    return k


def sandwich(an, Pminus, Pplus, label, N):
    digs = an['digs']
    ok1 = ok2 = True
    cnt_lo = cnt_c = cnt_hi = 0
    for n in range(1, N + 1):
        kp = clog2(Pminus(n))       # zeros of this length force a wrap
        kk = flog2(Pplus(n))        # a wrap forces zeros of this length
        z = zeros_after(digs, n)
        assert n + kp < len(digs)
        if z >= kp:
            ok1 = ok1 and an['c'][n] == 1
            cnt_lo += 1
        if an['c'][n] == 1:
            ok2 = ok2 and z >= kk
            cnt_c += 1
        if z >= kk:
            cnt_hi += 1
    check(ok1 and ok2 and cnt_lo <= cnt_c <= cnt_hi,
          "zero-block sandwich (%s, n<=%d): #{0^K'} = %d <= W = %d <= #{0^K} = %d"
          % (label, N, cnt_lo, cnt_c, cnt_hi))


def runs(digs, N, Nd):
    """complete zero runs (a,L): digits a+1..a+L zero, d_a=1 (a>=1), d_{a+L+1}=1, a+L<=N."""
    out = []
    k = 1
    while k <= Nd:
        if digs[k - 1] == 0:
            a = k - 1
            L = 0
            while k <= Nd and digs[k - 1] == 0:
                L += 1
                k += 1
            if a >= 1 and k <= Nd and a + L <= N:
                out.append((a, L))
        else:
            k += 1
    return out


def run_formula(an, Pminus, Pplus, label, N):
    digs, c = an['digs'], an['c']
    tot_runs = 0
    longrun = 0
    ok = True
    for (a, L) in runs(digs, N, an['Nd']):
        e = a + L
        lam = sum(c[n] for n in range(a, e))
        lower = max(0, L - clog2(Pminus(e - 1)) + 1)
        upper = max(0, L - flog2(Pplus(a)) + 1)
        ok = ok and lower <= lam <= upper
        # the weaker printed inequalities, in integers:  L - log2 P^-(e-1) <= lam  and
        # lam <= max(0, L - log2 P^+(p) + 2)
        ok = ok and 2 ** (L - lam) <= Pminus(e - 1) and (lam == 0 or 2 ** (L - lam + 2) >= Pplus(a))
        # episode is an initial segment of the run
        seq = [c[n] for n in range(a, e)]
        ok = ok and seq == sorted(seq, reverse=True)
        tot_runs += 1
        longrun += 1 if lam > 0 else 0
    check(ok, "Thm 2.4 clamped run counts (L-ceil(log2 P^-(e-1))+1)^+ <= lam <= (L-floor(log2 P^+(p))+1)^+, weak printed bounds, initial segment (%s, %d complete runs, %d with a wrap)"
          % (label, tot_runs, longrun))


def section2(an, ac):
    print("== Section 2: threshold lemma, sandwich, runs ==")
    sandwich(an, lambda n: n + 2, lambda n: n + 1, "ln2 zero blocks", 300)
    sandwich(ac, lambda n: (n + 2) * (n + 3), lambda n: (n + 1) * (n + 2),
             "1-ln2 zero blocks = ln2 one blocks", 300)
    run_formula(an, lambda n: n + 2, lambda n: n + 1, "ln2", 300)
    run_formula(ac, lambda n: (n + 2) * (n + 3), lambda n: (n + 1) * (n + 2), "1-ln2", 300)
    # Lambda^+(2) <= W <= Lambda^+(0), blocks of length floor(log2 n)+s
    digs, c = an['digs'], an['c']
    def Lam(s):
        return sum(1 for n in range(1, 301) if zeros_after(digs, n) >= flog2(n) + s)
    W = sum(c[1:301])
    check(Lam(2) <= W <= Lam(0), "Lambda(2) <= W <= Lambda(0): %d <= %d <= %d (finite measurement)" % (Lam(2), W, Lam(0)))
    # K'_n - K_n in {1,2}
    check(all(clog2(n + 2) - flog2(n + 1) in (1, 2) for n in range(1, 5000)),
          "ceil(log2(n+2)) - floor(log2(n+1)) in {1,2} (n<5000)")
    # K_n >= k for n >= 2^k - 1
    check(all(flog2(n + 1) >= k for k in range(1, 12) for n in range(2 ** k - 1, 2 ** k + 5)),
          "floor(log2(n+1)) >= k once n >= 2^k - 1")


# ---------------------------------------------------------------------------
# Section 3.  Hypothesis (Z): run-density, atom at 0, transitions.
# ---------------------------------------------------------------------------
def section3():
    print("== Section 3: hypothesis (Z) ==")
    # non-constant k-blocks are covered by transition shifts: N - B_k(N) <= (k-1) T(N+k-2)
    # word[i] = d_{i+1}; block n is word[n:n+k]; transition shift j has word[j] != word[j+1];
    # a non-constant block n contains a transition shift j in [n, n+k-2], and each j lies in <= k-1 blocks.
    def lcg(s):
        return (s * 6364136223846793005 + 1442695040888963407) % (1 << 64)
    s = 12345
    ok = True
    for trial in range(40):
        word = []
        for _ in range(600):
            s = lcg(s)
            word.append((s >> 33) & 1 if trial % 3 else (1 if ((s >> 33) % 8) else 0))
        N = 500
        for k in (2, 3, 5, 8):
            const_blocks = sum(1 for n in range(N) if len(set(word[n:n + k])) == 1)
            trans = sum(1 for j in range(N + k - 2) if word[j] != word[j + 1])
            ok = ok and (N - const_blocks) <= (k - 1) * trans
    check(ok, "non-constant k-blocks are covered by transition shifts: N - #const <= (k-1) * T(N+k-2), k in {2,3,5,8} (40 random words)")

    # (Z) does not imply simple normality: periodic word 001...
    w = [0, 0, 1] * 400
    N = 1200
    check(sum(w[:N]) * 3 == N and max_run(w) == 2,
          "witness: 0.001001...: runs <= 2 so (Z) holds, one-frequency 1/3 (not simple normal)")
    # simple normality does not imply (Z): 0 1 00 11 000 111 ... (Phase 44 style word)
    word = []
    j = 1
    while len(word) < 20000:
        word += [0] * j + [1] * j
        j += 1
    word = word[:20000]
    dev = 0
    ones = 0
    for i, d in enumerate(word, 1):
        ones += d
        dev = max(dev, abs(2 * ones - i))
    check(dev <= 2 * 142 + 2 and max_run(word) >= 100,
          "witness: 0^1 1^1 0^2 1^2 ...: |2D_N - N| <= 286 for N=20000 (simply normal) yet runs >= 100 ((Z) fails)")
    # atom-at-zero criterion on a word: fraction of positions starting a constant k-block
    frac = lambda k: Fr(sum(1 for n in range(len(word) - k) if len(set(word[n:n + k])) == 1), len(word) - k)
    check(frac(8) > Fr(1, 2) and frac(40) > Fr(1, 3),
          "witness word: most starts begin a long constant block (finite measurement of Z_k = 1)")
    # exact counting behind Z_k = 1: only O(k sqrt N) starts are non-constant
    Nw = len(word)
    isq = 1
    while (isq + 1) * (isq + 1) <= Nw:
        isq += 1
    trans_w = sum(1 for j in range(Nw - 1) if word[j] != word[j + 1])
    ok = trans_w <= 2 * isq + 4
    for k in (8, 40):
        nonconst = sum(1 for n in range(Nw - k) if len(set(word[n:n + k])) > 1)
        ok = ok and nonconst <= (k - 1) * trans_w
    check(ok, "witness word: #transitions <= 2 sqrt(N) + 4 and #non-constant k-blocks <= (k-1)*#transitions (N=20000)")


def max_run(w):
    best = cur = 1
    for i in range(1, len(w)):
        cur = cur + 1 if w[i] == w[i - 1] else 1
        best = max(best, cur)
    return best


# ---------------------------------------------------------------------------
# Section 4.  Fourier / exponential-sum identities in Z[zeta] and barriers.
# ---------------------------------------------------------------------------
class Cyc:
    """element of Q(zeta_Q), Q = 2^l, as Fractions vector modulo x^{Q/2}+1"""

    def __init__(self, Q, v=None):
        self.Q = Q
        self.n = Q // 2
        self.v = list(v) if v is not None else [Fr(0)] * self.n

    @staticmethod
    def root(Q, k):
        e = Cyc(Q)
        k %= Q
        n = Q // 2
        if k < n:
            e.v[k] = Fr(1)
        else:
            e.v[k - n] = Fr(-1)
        return e

    def __add__(self, o):
        return Cyc(self.Q, [x + y for x, y in zip(self.v, o.v)])

    def scale(self, q):
        return Cyc(self.Q, [x * q for x in self.v])

    def __mul__(self, o):
        n = self.n
        out = [Fr(0)] * n
        for i, x in enumerate(self.v):
            if x == 0:
                continue
            for j, y in enumerate(o.v):
                if y == 0:
                    continue
                k = i + j
                if k < n:
                    out[k] += x * y
                else:
                    out[k - n] -= x * y
        return Cyc(self.Q, out)

    def conj(self):
        # zeta^k -> zeta^{-k}
        e = Cyc(self.Q)
        n = self.n
        for i, x in enumerate(self.v):
            e = e + Cyc.root(self.Q, -i).scale(x)
        return e

    def eq(self, o):
        return self.v == o.v

    def is_rational(self, q):
        return self.v[0] == q and all(x == 0 for x in self.v[1:])


def section4(an):
    print("== Section 4: Fourier identities and barriers ==")
    digs = an['digs']
    N = 250
    for ell in (2, 3, 4):
        Q = 2 ** ell
        blocks = []
        for n in range(1, N + 1):
            B = 0
            for t in range(ell):
                B = 2 * B + digs[n + t]
            blocks.append(B)
        a = [0] * Q
        for B in blocks:
            a[B] += 1
        S = []
        for h in range(Q):
            acc = Cyc(Q)
            for B in blocks:
                acc = acc + Cyc.root(Q, h * B)
            S.append(acc)
        total = Cyc(Q)
        for h in range(Q):
            total = total + S[h]
        check(total.is_rational(Fr(Q * a[0])),
              "DFT inversion at w=0: sum_h S_h = 2^l * #{zero %d-blocks} = %d (exact in Z[zeta], N=%d windows)" % (ell, Q * a[0], N))
        par = Cyc(Q)
        for h in range(Q):
            par = par + S[h] * S[h].conj()
        check(par.is_rational(Fr(Q * sum(x * x for x in a))),
              "DFT Parseval: sum_h |S_h|^2 = 2^l sum_w a_w^2 = %d (exact in Z[zeta], l=%d)" % (Q * sum(x * x for x in a), ell))
    # Fejer kernel identity in Q(zeta_16)
    Q = 16
    ok = True
    for H in range(1, 10):
        for k in range(Q):
            lhs = Cyc(Q)
            for h in range(-(H - 1), H):
                lhs = lhs + Cyc.root(Q, h * k).scale(Fr(H - abs(h), H))
            geo = Cyc(Q)
            for j in range(H):
                geo = geo + Cyc.root(Q, j * k)
            rhs = (geo * geo.conj()).scale(Fr(1, H))
            ok = ok and lhs.eq(rhs)
    check(ok, "Fejer kernel identity sum_{|h|<H}(1-|h|/H) e(hu) = |sum_{j<H} e(ju)|^2 / H in Q(zeta_16), H<=9")
    # odd-frequency reduction weights: sum_{h<H}(1-h/H) g(odd(h)) = sum_{o odd} w_H(o) g(o)
    def odd(h):
        while h % 2 == 0:
            h //= 2
        return h
    ok = True
    for H in (5, 16, 33, 64, 100):
        g = {o: Fr((7 * o * o + 3 * o) % 11 - 5, 3) for o in range(1, H, 2)}
        lhs = sum(Fr(H - h, H) * g[odd(h)] for h in range(1, H))
        rhs = Fr(0)
        for o in range(1, H, 2):
            wgt = Fr(0)
            h = o
            while h < H:
                wgt += Fr(H - h, H)
                h *= 2
            rhs += wgt * g[o]
        ok = ok and lhs == rhs
    check(ok, "doubling-invariance collapses Fejer weights onto odd frequencies (H in {5,16,33,64,100})")
    # Doubling relation and the 2-adic regrouping (Prop 4.3) on exact rational doubling orbits.
    # u_n = a_n/m with a_{n+1} = 2 a_n mod m; S_h(J) is the element sum_{n in J} x^{h a_n} of the group ring Z[x]/(x^m-1).
    def group_S(h, window, orbit, m):
        v = [Fr(0)] * m
        for n in window:
            v[(h * orbit[n]) % m] += 1
        return v

    def regroup_identity(orbit, m, H, I0, I1):
        I = range(I0, I1)
        lhs = [Fr(0)] * m
        for h in range(1, H):
            wgt = Fr(H - h, H)
            for i, x in enumerate(group_S(h, I, orbit, m)):
                lhs[i] += wgt * x
        rhs = [Fr(0)] * m
        for o in range(1, H, 2):
            j, h = 0, o
            while h < H:
                wgt = Fr(H - h, H)
                for i, x in enumerate(group_S(o, range(I0 + j, I1 + j), orbit, m)):
                    rhs[i] += wgt * x
                j += 1
                h *= 2
        return lhs == rhs

    ok = True
    for m, a0 in ((101, 1), (127, 5)):
        orbit = [a0 % m]
        for _ in range(400):
            orbit.append((2 * orbit[-1]) % m)
        for H in (9, 16, 33):
            ok = ok and regroup_identity(orbit, m, H, 3, 60)
        # S_{2h}(I) = S_h(I+1) in the group ring
        ok = ok and all(group_S(2 * h, range(3, 60), orbit, m) == group_S(h, range(4, 61), orbit, m) for h in range(1, 20))
    check(ok, "Prop 4.3: sum_{1<=h<H}(1-h/H) S_h(I) = sum_{o odd} sum_j (1-2^j o/H) S_o(I+j) in Z[x]/(x^m-1) on doubling orbits (m=101,127; H=9,16,33)")
    # control: the identity fails for a non-doubling sequence, so the test is not vacuous
    ctrl = [(3 ** n) % 101 for n in range(400)]
    check(not regroup_identity(ctrl, 101, 9, 3, 60),
          "control: the same regrouping identity fails for the tripling orbit 3^n mod 101 (the doubling relation is used)")
    # the fixed orbit u_n = 0 satisfies u_{n+1} = 2 u_n yet |S_h| = |I|: no saving follows from the doubling relation alone
    zero_orbit = [0] * 400
    check(all(group_S(h, range(5, 105), zero_orbit, 101)[0] == 100 for h in range(1, 30)),
          "u_n = 0 satisfies u_{n+1} = 2 u_n mod 1 and has S_h(I) = |I| for every h: doubling alone gives no cancellation")
    # vdC cannot improve a uniform saving:  eps^2 + (1-eps)(eps+1/H) = (1+(H-1)eps)/H >= eps^2
    ok = True
    for H in range(1, 60):
        for i in range(0, 21):
            e = Fr(i, 20)
            lhs = (1 + (H - 1) * e) * Fr(1, H)
            rhs = e * e + (1 - e) * (e + Fr(1, H))
            ok = ok and lhs == rhs and lhs >= e * e and lhs == e + (1 - e) * Fr(1, H)
    check(ok, "algebraic identity (1+(H-1)e)/H = e + (1-e)/H = e^2 + (1-e)(e+1/H) >= e^2 in exact rationals (1<=H<60, e=i/20)")
    # sum_{k=1}^{H-1}(1-k/H) = (H-1)/2
    check(all(sum(Fr(H - k, H) for k in range(1, H)) == Fr(H - 1, 2) for H in range(1, 80)),
          "sum_{k<H} (1-k/H) = (H-1)/2 (H<80)")


# ---------------------------------------------------------------------------
# Section 5.  Dyadic seam lemma for m(j) = j - floor(log2 j).
# ---------------------------------------------------------------------------
def section5():
    print("== Section 5: odd-denominator schedule combinatorics ==")
    J = 1 << 18
    m = [0] * (J + 2)
    for j in range(1, J + 2):
        m[j] = j - flog2(j)
    ok = all((m[j + 1] - m[j]) == (0 if ((j + 1) & j) == 0 else 1) for j in range(1, J + 1))
    check(ok, "m(j+1)-m(j) = 0 iff j+1 is a power of 2, else 1 (j <= 2^18)")
    from collections import Counter
    cnt = Counter(m[1:J + 1])
    twice = sorted(v for v, c in cnt.items() if c == 2)
    expect = [2 ** k - k for k in range(1, 18)]
    check(all(c <= 2 for c in cnt.values()) and [v for v in twice if v < 2 ** 17 - 17] == [v for v in expect if v < 2 ** 17 - 17]
          and all(v in cnt for v in range(1, m[J] + 1)),
          "every m >= 1 is attained, exactly twice iff m = 2^k - k (k>=1), once otherwise (j<=2^18)")
    check(all(r + v_p(r, 2) <= j for j in range(2, 3000) for r in range(1, m[j] + 1)),
          "r + v_2(r) <= j for every r <= m(j) = j - floor(log2 j) (j<3000): all Taylor terms entering the schedule are odd-denominator")
    # number of 'pure doubling' steps up to J is floor(log2 J)
    check(sum(1 for j in range(1, J + 1) if m[j + 1] == m[j]) == flog2(J + 1) ,
          "pure doubling steps j -> j+1 (m(j+1) = m(j), i.e. j+1 a power of 2, source j = 2^k - 1) with j <= 2^18: exactly floor(log2(J+1)) of them")


# ---------------------------------------------------------------------------
# Section 6.  Barriers: lacunary witness, BV non-mixing at cylinder scale.
# ---------------------------------------------------------------------------
def section6():
    print("== Section 6: barrier witnesses ==")
    K = 10
    N = 3 ** K
    ones = {3 ** k for k in range(1, K + 2)}
    w = [1 if k in ones else 0 for k in range(1, N + 60 + 1)]  # digits d_1..d_{N+60}
    # run-length bound  L <= (nu-1) a with nu = 3
    pts = sorted(ones)
    ok = all(pts[i + 1] - pts[i] - 1 < 2 * pts[i] for i in range(len(pts) - 1))
    check(ok, "lacunary word with ones at 3^k: every zero run has length L < (nu-1)a, nu=3 (K+1 consecutive runs)")
    # wrap-block density and transitions
    tr = sum(1 for n in range(N) if w[n] != w[n + 1])
    big = sum(1 for n in range(1, N + 1) if all(w[n + t] == 0 for t in range(flog2(n) + 2) if n + t < len(w)))
    bad = N - big
    ub = sum(flog2(3 ** k) + 2 for k in range(1, K + 1))
    lb = K * (K + 1) // 2
    check(tr <= 2 * K + 2 and lb <= bad <= ub,
          "witness: N=3^10: %d transitions <= 2K+2; %d bad shifts (no zero block of length floor(log2 n)+2) with K(K+1)/2 = %d <= bad <= sum_k (floor(log2 3^k)+2) = %d, i.e. Theta((log N)^2), good fraction %s"
          % (tr, bad, lb, ub, Fr(big, N)))
    check(Fr(2 * (K + 1), N) < Fr(1, 1000), "witness: transition density < 1/1000 at N=3^10 (finite illustration; the limit statement is the run argument in the note)")
    # Phase-44 style transition test is strictly stronger than run-length bound:
    # growth ratio 3 means total ones up to N is O(log N)
    # BV non-mixing at the cylinder scale: L^n(2^N 1_cell) = 2^{N-n} 1_{T^n cell}
    Ncell = 7
    f = [Fr(0)] * (2 ** Ncell)
    c0 = 37
    f[c0] = Fr(2 ** Ncell)
    ok = True
    g = f
    for n in range(1, Ncell + 1):
        half = len(g) // 2
        g = [(g[j] + g[j + half]) * Fr(1, 2) for j in range(half)]
        supp = c0 % half
        ok = ok and all(g[j] == (Fr(2 ** (Ncell - n)) if j == supp else Fr(0)) for j in range(half))
        sup_dev = max(abs(x - 1) for x in g)
        ok = ok and sup_dev == (2 ** (Ncell - n) - 1)
    check(ok and all(x == 1 for x in g),
          "transfer operator: L^n(2^N 1_cell) = 2^{N-n} 1_cell' exactly, sup|L^n f - 1| = max(2^{N-n}-1, 1) = 2^{N-n}-1 for n<N, 0 at n = N (N=7)")
    # Lasota-Yorke: Var(Lf) <= Var(f)/2 on step functions
    def var(v):
        return sum(abs(v[i + 1] - v[i]) for i in range(len(v) - 1))
    s = 99
    ok = True
    for trial in range(60):
        v = []
        for _ in range(64):
            s = (s * 6364136223846793005 + 1442695040888963407) % (1 << 64)
            v.append(Fr((s >> 40) % 17 - 8))
        half = len(v) // 2
        Lv = [(v[j] + v[j + half]) * Fr(1, 2) for j in range(half)]
        # total variation of the L f on [0,1] including the cell-boundary jumps equals var of Lv
        ok = ok and var(Lv) <= var(v) * Fr(1, 2)
    check(ok, "Lasota-Yorke: Var(Lf) <= Var(f)/2 on 60 random 64-cell step functions (finite instances)")
    # large deviation count: number of N-words with D far from N/2 is exponentially small but nonzero
    Nw = 64
    bad = sum(comb(Nw, k) for k in range(Nw + 1) if abs(2 * k - Nw) >= 24)
    check(Fr(bad, 2 ** Nw) < Fr(1, 100) and bad > 0, "exact binomial tail at N=64: 0 < P(|2D-N| >= 24) < 1/100 (counting only; it identifies nothing about the prefix of ln 2)")


# ---------------------------------------------------------------------------
# Section 7.  Track C: collective ledger (binary and ternary partitions).
# ---------------------------------------------------------------------------
def v_p(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def smooth_part(n, primes):
    g = 1
    for p in primes:
        while n % p == 0:
            n //= p
            g *= p
    return g, n


G_SEEDS = {5, 20, 7, 28, 10, 35, 14}


def bin_family(m):
    s = m
    while s % 3 == 0:
        s //= 3
    if s == 1:
        return 0
    t = s
    ok8 = False
    if t % 8 == 0:
        t //= 8
        while t % 5 == 0:
            t //= 5
        ok8 = (t == 1)
    if ok8:
        return 1
    g, a = smooth_part(s, (2, 5, 7))
    if g in G_SEEDS and gcd(a, 210) == 1:
        r = 0
        while 3 ** (r + 1) <= a:
            r += 1
        if 20 * a < 21 * 3 ** r:
            return 2
    return 3


def ter_family(n):
    if n % 2 == 0:
        return None
    m = n
    while m % 5 == 0:
        m //= 5
    if m == 1:
        return 0
    t = m
    for p in (7, 11):
        while t % p == 0:
            t //= p
    if t == 1:
        return 1
    return 2 if m % 4 == 1 else 3


def is_pow5(m):
    while m % 5 == 0:
        m //= 5
    return m == 1


def ledger(total, pieces, N, label):
    b = total['b']
    D = sum(total['digs'][:N])
    Dp = [sum(p['digs'][:N]) for p in pieces]
    M = sum(total['r'][1:N + 1])
    W = sum(total['c'][1:N + 1])
    Wp = [sum(p['c'][1:N + 1]) for p in pieces]
    kap = []
    for n in range(1, N + 1):
        k1 = flr(sum(p['r'][n] for p in pieces))
        k2 = total['FS'][n] - sum(p['FS'][n] for p in pieces)
        assert k1 == k2, "kappa_n integer-part defect identity fails"
        kap.append(k1)
    K = sum(kap)
    kN = kap[-1]
    lhs = D - sum(Dp)
    rhs = (b - 1) * (-K - W + sum(Wp)) + b * (total['c'][N] - sum(p['c'][N] for p in pieces)) + b * kN
    check(lhs == rhs, "collective ledger (%s, N=%d): D(X)-sum D(X_i) = (b-1)(-K_N - W + sum W_i) + b(c_N - sum c_i^N) + b kappa_N" % (label, N))
    check(all(0 <= k <= len(pieces) - 1 for k in kap), "kappa_n = floor(sum_i r_n^(i)) = floor(S_n) - sum floor(S_n^(i)) in [0, s] (%s)" % label)
    check(all(total['S'][n] == sum(p['S'][n] for p in pieces) for n in range(1, N + 1)),
          "S_n = sum_i S_n^(i) exactly for every n<=N (%s)" % label)
    # carries of the sum of the true fractional parts:  C_n = floor(sum_i u_n^(i)),  u_n = sum_i u_n^(i) - C_n
    b_ = total['b']
    Cn = []
    for n in range(1, N + 1):
        ui = [p['lo'] * b_ ** n - p['floors'][n] for p in pieces]
        Cn.append(flr(sum(ui)))
    check(all(Cn[n - 1] == kap[n - 1] + total['c'][n] - sum(p['c'][n] for p in pieces) and 0 <= Cn[n - 1] <= len(pieces) - 1
              for n in range(1, N + 1)),
          "C_n = floor(sum_i u_n^(i)) (certified fractional parts) equals kappa_n + c_n - sum_i c_n^(i) and lies in [0, s] (%s)" % label)
    check(lhs == -(b - 1) * sum(Cn) + b * Cn[-1],
          "ledger in carry form: D(X) - sum D(X_i) = -(b-1) sum_{n<=N} C_n + b C_N (%s, N=%d)" % (label, N))
    return D, Dp, K, W, Wp


def section7():
    print("== Section 7: collective ledger ==")
    N = 160
    one = lambda m: Fr(1, m)
    tot = analyze(Series("ln2", 2, one, one), N, indep=40)
    pieces = []
    for i in range(4):
        a = (lambda i: (lambda m: Fr(1, m) if bin_family(m) == i else Fr(0)))(i)
        pieces.append(analyze(Series("bin-fam-%d" % i, 2, a, one), N, indep=40))
    # coverage and disjointness
    fam = [bin_family(m) for m in range(1, 5000)]
    check(set(fam) == {0, 1, 2, 3}, "binary partition: all four families nonempty below 5000")
    check(all(bin_family(m) == 0 for m in (1, 3, 9, 27)) and all(bin_family(m) == 1 for m in (8, 24, 40, 72, 200))
          and all(bin_family(m) == 2 for m in (5, 7, 10, 14, 20, 28, 35, 15, 21)),
          "binary partition: A = {3^j}, R_1 = {8*5^a*3^j}, packet seeds in P (spot values)")
    D, Dp, K, W, Wp = ledger(tot, pieces, N, "binary ln2 = A+R1+R2+R3")
    # the harmonic drift cancels
    check(sum(sum(Fr(1, m) for m in range(1, N + 1) if bin_family(m) == i) for i in range(4)) ==
          sum(Fr(1, m) for m in range(1, N + 1)), "partial harmonic sums add: A_N(X) = sum_i A_N(X_i)")
    print("    [finite measurement only] binary N=%d: D=%d, sum D_i=%s, K_N=%d, W=%d, W_i=%s"
          % (N, D, Dp, K, W, Wp))
    # ternary: ln 2 = 2 sum_{n odd} 3^{-n}/n, four families
    two_over = lambda m: Fr(2, m)
    tern_a = lambda n: Fr(2, n) if n % 2 == 1 else Fr(0)
    tt = analyze(Series("ln2-ternary", 3, tern_a, two_over), N, indep=40)
    tpieces = []
    for i in range(4):
        a = (lambda i: (lambda n: Fr(2, n) if (n % 2 == 1 and ter_family(n) == i) else Fr(0)))(i)
        tpieces.append(analyze(Series("ter-fam-%d" % i, 3, a, two_over), N, indep=40))
    fam = [ter_family(n) for n in range(1, 3000)]
    check(set(f for f in fam if f is not None) == {0, 1, 2, 3}, "ternary partition: all four families nonempty below 3000")
    Dt, Dtp, Kt, Wt, Wtp = ledger(tt, tpieces, N, "ternary ln2 = U_1 + three families")
    # identity in base 3 for the whole value and for U_1 = 2/3 + 2 alpha(3,5)
    digit_identity(tt, "ln2 base 3", lambda m: Fr(2, m) if m % 2 == 1 else Fr(0))
    u1a = lambda m: Fr(2, m) if is_pow5(m) else Fr(0)
    u1 = analyze(Series("U1", 3, u1a, two_over), 120, indep=40)
    digit_identity(u1, "U_1 = 2/3 + 2 alpha(3,5)", u1a)
    print("    [finite measurement only] ternary N=%d: D=%d, K_N=%d, W=%d, W_i=%s" % (N, Dt, Kt, Wt, Wtp))


def section7b():
    print("== Section 7b: exact reflection for U_1 = 2/3 + 2 alpha(3,5) ==")
    two_over = lambda m: Fr(2, m)
    u1a = lambda m: Fr(2, m) if is_pow5(m) else Fr(0)
    N = 624
    u1 = analyze(Series("U1", 3, u1a, two_over), N, indep=60)
    r, c = u1['r'], u1['c']
    # between forcing times the rational state is tripled mod 1, and it has denominator exactly 5^(j-1)
    ok = all(r[n + 1] == (3 * r[n]) % 1 for n in range(1, N) if not is_pow5(n + 1))
    check(ok, "U_1: r_{n+1} = 3 r_n mod 1 away from forcing times n+1 = 5^j")
    ok = True
    for j in (2, 3, 4):
        lo_n, hi_n = 5 ** (j - 1), 5 ** j - 1
        ok = ok and r[lo_n].denominator == 5 ** (j - 1)
        h = 2 * 5 ** (j - 2)
        ok = ok and all(r[n] + r[n + h] == 1 for n in range(lo_n, hi_n + 1 - h) if r[n] != 0)
        ok = ok and sum(r[lo_n:hi_n + 1]) == Fr(hi_n - lo_n + 1, 2)
    check(ok, "U_1: denominator 5^(j-1); r_n + r_{n+h} = 1 with h = 2*5^(j-2); gap sums are exactly gap/2 (j = 2,3,4)")
    ok = all(sum(r[1:5 ** j]) == Fr(5 ** j - 5, 2) for j in (1, 2, 3, 4))
    check(ok, "U_1: M_{5^j - 1} = (5^j - 5)/2 exactly (j = 1..4)")
    check(all(c[n] == 0 for n in range(1, N + 1)), "U_1: no wraps at all (c_n = 0 for n <= 624; certified floors, independent of the tail bound)")
    ok = True
    for n in range(1, N + 1):
        j = 1
        while 5 ** j <= n:
            j += 1
        tl, th = u1['ser'].tail(n, 5 ** j - n + 8)
        first = Fr(2, 5 ** j) * Fr(1, 3 ** (5 ** j - n))        # first omitted term 2*3^{n-5^j}/5^j
        ok = ok and tl >= first and th < Fr(201, 100) * Fr(1, 3 ** (5 ** j - n)) * Fr(1, 5 ** j)             and th < Fr(67, 100) * Fr(1, 5 ** j) and th < Fr(1, 5 ** (j - 1))
    check(ok, "U_1: certified enclosure (8 places past the first omitted term): first term <= t_n < (201/100) 3^{n-5^j}/5^j <= (67/100)/5^j < 5^{-(j-1)} for every n <= 624")
    check(Fr(2) < Fr(201, 100) * (1 - Fr(1, 5 * 3 ** 20)),
          "U_1: 2/(1 - 3^-20/5) < 201/100, i.e. 2 < (201/100)(1 - 3^-20/5) (ratio bound of the geometric tail)")
    for j in (1, 2, 3, 4):
        Nj = 5 ** j - 1
        Dj = sum(u1['digs'][:Nj])
        Aj = sum(u1['ser'].a(m) for m in range(1, Nj + 1))
        check(Dj == 2 * sum(r[1:Nj + 1]) + Aj - 3 * r[Nj], "U_1 exact ternary digit sum D_N = 2 M_N + A_N - 3 r_N at N = 5^%d - 1" % j)
    # contrast: ln 2 has no such reflection inside one gap (Phase 44 obstruction), finite look
    one = lambda m: Fr(1, m)
    L2 = analyze(Series("ln2", 2, one, one), 200, indep=0)
    pairs = sum(1 for n in range(1, 120) for h in range(1, 60) if L2['r'][n] + L2['r'][n + h] == 1)
    check(pairs == 0, "ln 2: no exact reflection r_n + r_{n+h} = 1 for n<120, h<60 (finite certificate of the Phase 44 obstruction)")


def section6b(an):
    print("== Section 6b: balancedness of the prefix ==")
    digs = an['digs'][:300]
    found = None
    for ell in range(1, 13):
        sums = [sum(digs[i:i + ell]) for i in range(0, 300 - ell)]
        if max(sums) - min(sums) >= 2:
            found = (ell, min(sums), max(sums))
            break
    check(found == (2, 0, 2) and "".join(map(str, digs[:8])) == "10110001"
          and any(digs[i] == digs[i + 1] == 0 for i in range(299)) and any(digs[i] == digs[i + 1] == 1 for i in range(299)),
          "ln 2 prefix is not a balanced word: the length-2 factors 00 and 11 both occur (0 and 2 ones; first digits 10110001)")


# ---------------------------------------------------------------------------
# Section 8.  D^+ < 1  <=>  bounded mean run length (equivalence via transitions)
# ---------------------------------------------------------------------------
def section8(an):
    print("== Section 8: transitions and run lengths ==")
    digs = an['digs']
    N = 300
    # transition at n  <=>  u_n in [1/4,3/4)  <=>  d_{n+1} != d_{n+2}
    lo = an['lo']
    ok = True
    for n in range(0, N):
        un = lo * 2 ** n - flr(lo * 2 ** n)
        inside = Fr(1, 4) <= un < Fr(3, 4)
        ok = ok and (inside == (digs[n] != digs[n + 1]))
    check(ok, "u_n in [1/4,3/4) iff d_{n+1} != d_{n+2} (n<300)")
    T = sum(1 for n in range(N) if digs[n] != digs[n + 1])
    # runs up to position N+1: number of maximal runs = transitions + 1
    nruns = 1 + T
    check(nruns == len([1 for k in range(N + 1) if k == 0 or digs[k] != digs[k - 1]]),
          "R_{N+1} = 1 + T(N): runs in the first N+1 = 301 digits (counted by run starts) = 1 + transitions among shifts 0..N-1")
    print("    [finite measurement only] ln2: %d transitions among shifts 0..299, %d runs in the first 301 digits, mean run length %s"
          % (T, nruns, Fr(N + 1, nruns)))
    # (Z)-type lower bound for transitions on the actual prefix (finite measurement of the inequality)
    for k in (3, 5, 8):
        const_blocks = sum(1 for n in range(N) if len(set(digs[n:n + k])) == 1)
        Tk = sum(1 for n in range(N + k - 2) if digs[n] != digs[n + 1])
        check(N - const_blocks <= (k - 1) * Tk,
              "ln2 prefix: N - #const %d-blocks = %d <= (k-1) * T(N+k-2) = %d * %d" % (k, N - const_blocks, k - 1, Tk))


def main():
    audit_source()
    an, ac, two, cs = section1()
    section2(an, ac)
    section3()
    section4(an)
    section5()
    section6()
    section7()
    section7b()
    section6b(an)
    section8(an)
    print("ALL %d CHECKS PASSED" % len(CHECKS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
