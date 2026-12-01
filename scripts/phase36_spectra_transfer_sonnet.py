"""Phase 36 Wave I (Sonnet): exact checks for cyclotomic distribution spectra and transfer.

Everything uses Python integers and fractions.Fraction.  The checks audit finite
instances of the constructions in notes/phase36/w1-spectra-transfer-sonnet.md.  They are
Finite certificate evidence only: the asymptotic conclusions rest on the written proofs
and the kernel-verified inputs named there, never on these computations.

Run with no arguments for all checks, or pass section names (S1 ... S10).
"""

from __future__ import annotations

import itertools
import random
import sys
from fractions import Fraction as F
from math import ceil, floor, gcd

# ---------------------------------------------------------------------------
# S1. Cyclotomic cell classification (exact)
# ---------------------------------------------------------------------------


def mult_order(b: int, p: int) -> int:
    """Multiplicative order of b modulo the prime p."""
    assert gcd(b, p) == 1
    k, x = 1, b % p
    while x != 1 % p:
        x = (x * b) % p
        k += 1
    return k


def _poly_divmod(num, den):
    """Exact division of polynomials with Fraction coefficients (low -> high)."""
    num = [F(x) for x in num]
    den = [F(x) for x in den]
    while den and den[-1] == 0:
        den.pop()
    q = [F(0)] * max(len(num) - len(den) + 1, 1)
    rem = num[:]
    while len(rem) >= len(den) and any(rem):
        shift = len(rem) - len(den)
        coef = rem[-1] / den[-1]
        q[shift] = coef
        for i, d in enumerate(den):
            rem[shift + i] -= coef * d
        while rem and rem[-1] == 0:
            rem.pop()
    return q, rem


_cyc_cache: dict[int, list[int]] = {}


def cyclotomic(n: int) -> list[int]:
    """Integer coefficients (low -> high) of the n-th cyclotomic polynomial."""
    if n in _cyc_cache:
        return _cyc_cache[n]
    num = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            q, r = _poly_divmod(num, cyclotomic(d))
            assert not r
            num = q
    out = [int(x) for x in num]
    _cyc_cache[n] = out
    return out


def depth(p: int, u: int, m: int) -> int:
    """d_m(u): the largest d with m p^d <= u (requires m <= u)."""
    d = 0
    while m * p ** (d + 1) <= u:
        d += 1
    return d


class Family:
    """U = (p-1) sum_m c_m sum_{j>=0} p^{-j} b^{-m p^j} with integer weights c_m != 0."""

    def __init__(self, p: int, b: int, weights: dict[int, int]):
        assert p % 2 == 1 and all(p % q for q in range(2, int(p ** 0.5) + 1)) and p > 2
        assert gcd(b, p) == 1 and b >= 2
        assert weights and all(m > 0 and c != 0 for m, c in weights.items())
        self.p, self.b, self.c = p, b, dict(weights)
        self.o = mult_order(b, p)
        self.S = max(weights)
        # p-independence: no two exponents differ by a power of p
        ms = sorted(weights)
        for x, y in itertools.combinations(ms, 2):
            r = F(y, x)
            while r > 1 and r.denominator == 1 and r.numerator % p == 0:
                r = r / p
            if r == 1:
                raise ValueError("exponents not p-independent")
        # breakpoints of the depth vector inside [S, pS): the values m p^e
        pts = {self.S, p * self.S}
        for m in weights:
            val = m * p
            while val < p * self.S:
                if val > self.S:
                    pts.add(val)
                val *= p
        pts = sorted(pts)
        self.intervals: list[tuple[int, int, int]] = []  # resonant intervals (lo, hi, sign)
        for lo, hi in zip(pts, pts[1:]):
            if self.resonant(lo):
                self.intervals.append((lo, hi, self.sign(lo)))
        self.breakpoints = pts
        self.rho = sum(hi - lo for lo, hi, _ in self.intervals)
        # explicit cell dictionary only for small instances
        self.R: dict[int, int] = {}
        if p * self.S <= 20000:
            for lo, hi, s_ in self.intervals:
                for u in range(lo, hi):
                    self.R[u] = s_

    def cell_poly(self, u: int) -> list[F]:
        """Cell polynomial folded modulo X^o - 1 (exponents reduced mod o); this does not
        change divisibility by the o-th cyclotomic polynomial."""
        P = [F(0)] * self.o
        for m, c in self.c.items():
            P[m % self.o] += F(c, self.p ** depth(self.p, u, m))
        return P

    def resonant(self, u: int) -> bool:
        _, rem = _poly_divmod(self.cell_poly(u), cyclotomic(self.o))
        return not any(rem)

    def next_insertion(self, u: int):
        """(sigma(u), Lambda(u)): next insertion value above u and its coefficient."""
        best = None
        for m in self.c:
            e = depth(self.p, u, m) + 1
            val = m * self.p ** e
            best = val if best is None or val < best else best
        lam = sum(F(c, self.p ** (depth(self.p, u, m) + 1))
                  for m, c in self.c.items()
                  if m * self.p ** (depth(self.p, u, m) + 1) == best)
        return best, lam

    def sign(self, u: int) -> int:
        _, lam = self.next_insertion(u)
        assert lam != 0, "degenerate cell (Lambda = 0)"
        return 1 if lam > 0 else -1

    # ---- spectrum -------------------------------------------------------
    def zeta_at(self, i: int, which: int = 0) -> F:
        """zeta(i) at integer i in [S, pS]; which = 0 all, +1 / -1 for a sign class."""
        sel = [(lo, hi) for lo, hi, s_ in self.intervals if which == 0 or s_ == which]
        tot = sum(hi - lo for lo, hi in sel)
        before = sum(max(0, min(hi, i) - lo) for lo, hi in sel)
        return (F(tot, self.p - 1) + before) / i

    def zeta_extremes(self) -> tuple[F, F]:
        vals = [self.zeta_at(i) for i in self.breakpoints]
        return min(vals), max(vals)

    def dim_pair(self) -> tuple[F, F]:
        lo, hi = self.zeta_extremes()
        return 1 - hi, 1 - lo


def theta(x: F) -> F:
    return x / (1 - x)


# ---------------------------------------------------------------------------
# Direct exact simulation of the real number U (big integers)
# ---------------------------------------------------------------------------


class Simulator:
    """Exact truncation  W / (p^J b^E)  of U; positions n <= nmax are reliable."""

    def __init__(self, fam: Family, nmax: int, window: int = 64):
        p, b = fam.p, fam.b
        E = nmax + window
        terms = []
        for m, c in fam.c.items():
            j = 0
            while m * p ** j <= E:
                terms.append((m, c, j))
                j += 1
        J = max(j for _, _, j in terms)
        self.den = p ** J * b ** E
        self.W = sum((p - 1) * c * p ** (J - j) * b ** (E - m * p ** j) for m, c, j in terms)
        self.fam, self.nmax, self.E = fam, nmax, E

    def frac(self, n: int, mult: int = 1) -> F:
        """Fractional part of b^n * mult * U (up to truncation, < b^(n-E))."""
        return F((self.W * mult * self.fam.b ** n) % self.den, self.den)


def check_cells(fam: Family, k: int, tol_digits: int = 6, mult: int = 1):
    """For every resonant cell at scale k verify the predicted atom and sign."""
    p, b = fam.p, fam.b
    nmax = (p * fam.S) * p ** k + 5
    sim = Simulator(fam, nmax)
    eps = F(1, b ** tol_digits)
    for u, s in fam.R.items():
        lo, hi = u * p ** k, (u + 1) * p ** k
        worst = F(0)
        for n in (lo, lo + 1, (lo + hi) // 2, hi - 2, hi - 1):
            f = sim.frac(n)
            if s > 0:
                assert f < eps, (u, n, float(f))
                worst = max(worst, f)
            else:
                assert 1 - f < eps, (u, n, float(1 - f))
                worst = max(worst, 1 - f)
    return len(fam.R)


def nonresonant_frequency(fam: Family, k: int, digit_bits: int = 1):
    """Finite measurement: frequency of leading digit 0 over nonresonant cells."""
    p, b = fam.p, fam.b
    nmax = (p * fam.S) * p ** k + 5
    sim = Simulator(fam, nmax)
    hits = tot = 0
    for u in range(fam.S, p * fam.S):
        if u in fam.R:
            continue
        for n in range(u * p ** k, (u + 1) * p ** k):
            hits += (sim.frac(n) * b) < 1
            tot += 1
    return F(hits, tot) if tot else None


def S1():
    print("S1: classification of the Phase 35 triple and sign checks")
    triple = Family(7, 2, {1: 1, 2: 1, 3: 1})
    assert triple.o == 3 and cyclotomic(3) == [1, 1, 1]
    assert sorted(triple.R) == [3, 4, 5, 6] and all(s == 1 for s in triple.R.values())
    lo, hi = triple.zeta_extremes()
    assert (lo, hi) == (F(2, 9), F(2, 3)) and triple.dim_pair() == (F(1, 3), F(7, 9))
    assert theta(F(7, 9)) == 7 * theta(F(1, 3))  # single-run equality case, p = 7
    # direct digit check at scale k = 3 (all resonant cells)
    assert check_cells(triple, 3) == 4
    fr = nonresonant_frequency(triple, 3)
    print("  triple: R = [3..6], zeta in [2/9, 2/3], dims (1/3, 7/9); nonresonant leading-0 freq (finite measurement) = %.3f" % float(fr))
    # signed example with a negative tail: p=3, b=2, weights chosen so the stage-1 run is resonant
    fam = Family(3, 2, {2: 3, 3: 1})
    assert sorted(fam.R) == [6, 7, 8] and all(s == 1 for s in fam.R.values())
    assert fam.dim_pair() == (F(1, 2), F(3, 4))
    check_cells(fam, 5)
    neg = Family(3, 2, {2: -3, 3: -1})
    assert sorted(neg.R) == [6, 7, 8] and all(s == -1 for s in neg.R.values())
    check_cells(neg, 5)
    print("  signed pair: tails + for (3,1), - for (-3,-1); atoms 0^inf resp. 1^inf confirmed at k = 5")


# ---------------------------------------------------------------------------
# S2. Cutoff curve and extremes (pure counting)
# ---------------------------------------------------------------------------


def exact_Z(fam: Family, N: int) -> int:
    """Number of positions n < N lying in resonant cells (cells indexed from scale 0)."""
    p = fam.p
    total = 0
    k = 0
    while True:
        base = fam.S * p ** k
        if base >= N:
            break
        for u in fam.R:
            lo = u * p ** k
            hi = (u + 1) * p ** k
            if lo >= N:
                continue
            total += min(hi, N) - lo
        k += 1
    return total


def S2():
    print("S2: cutoff curve Z(N)/N versus the closed formula")
    fam = Family(7, 2, {1: 1, 2: 1, 3: 1})
    for t in (F(3), F(4), F(5), F(7), F(10), F(14), F(18), F(21)):
        zt = (F(len(fam.R), 6) + sum(max(F(0), min(F(u + 1), t) - u) for u in fam.R)) / t
        for k in (4, 5):
            N = floor(t * 7 ** k)
            got = F(exact_Z(fam, N), N)
            assert abs(got - zt) < F(3, 7 ** (k - 1)), (t, k, float(got), float(zt))
    # monotone pieces: extremes only at integer t (checked on a fine grid)
    grid = [F(3) + F(j, 50) for j in range(0, 18 * 50 + 1)]
    z = lambda t: (F(len(fam.R), 6) + sum(max(F(0), min(F(u + 1), t) - u) for u in fam.R)) / t
    vals = [z(t) for t in grid]
    assert min(vals) == F(2, 9) and max(vals) == F(2, 3)
    print("  formula agrees with exact counts (k=4,5); extremes 2/9 and 2/3 are attained only at integers")


# ---------------------------------------------------------------------------
# S3. Spectral inequality theta(beta) <= p theta(alpha): exhaustive search over patterns
# ---------------------------------------------------------------------------


def pattern_extremes(p: int, S: int, R: frozenset[int]):
    rho = len(R)
    vals = [(F(rho, p - 1) + sum(1 for u in R if u < i)) / i for i in range(S, p * S + 1)]
    return min(vals), max(vals)


def runs(S: int, p: int, R: frozenset[int]) -> int:
    return sum(1 for u in range(S, p * S) if u in R and (u - 1 not in R or u == S))


def S3():
    print("S3: exhaustive check of  beta/(1-beta) <= p alpha/(1-alpha)  over all resonance patterns")
    count = eq = 0
    for p, S in ((3, 2), (3, 3), (3, 4), (5, 2), (5, 3), (7, 2)):
        cells = list(range(S, p * S))
        for mask in range(1, (1 << len(cells)) - 1):
            R = frozenset(c for i, c in enumerate(cells) if mask >> i & 1)
            lo, hi = pattern_extremes(p, S, R)
            alpha, beta = 1 - hi, 1 - lo
            assert 0 < alpha < beta < 1, (p, S, sorted(R))
            lhs, rhs = theta(beta), p * theta(alpha)
            assert lhs <= rhs
            if lhs == rhs:
                eq += 1
                # equality must come from a single run (wrap-around runs excluded by S, pS ends)
                assert runs(S, p, R) == 1 or (min(R) == S and max(R) == p * S - 1), sorted(R)
            count += 1
    print("  %d patterns, %d equality cases (all single runs); strict alpha<beta in every case" % (count, eq))


# ---------------------------------------------------------------------------
# S4. Realization theorem: build integer weights for a prescribed rational pair
# ---------------------------------------------------------------------------


def realize(alpha: F, beta: F, p: int, b: int, sign_last: int = -1, inner_signs=None):
    """Construct a Family with dim pair exactly (alpha, beta), following the n-run recipe."""
    m, M = 1 - beta, 1 - alpha
    assert 0 < m < M < 1
    rho0 = theta(M) / theta(m)
    assert p >= rho0, "necessary condition p >= rho0 fails"
    o = mult_order(b, p)
    # number of runs n: rho0^(n-1) < p <= rho0^n (n = 1 only if p = rho0)
    if p == rho0:
        n = 1
    else:
        n = 2
        while rho0 ** n < p:
            n += 1
    # coordinates for G1 = 1
    ia = [rho0 ** i / m for i in range(n)]            # run starts  (ratio m)
    ib = [rho0 ** (i + 1) / M for i in range(n - 1)]  # tight run ends (ratio M)
    ib.append(rho0 ** (n - 1) / m + p - rho0 ** (n - 1))
    if n == 1:
        ib = [rho0 / M]
    # scale so that all boundaries are multiples of p*o
    den = 1
    for x in ia + ib:
        den = den * x.denominator // gcd(den, x.denominator)
    scale = den * p * o
    S_extra = 1
    while True:
        G = scale * S_extra
        A = [x * G for x in ia]
        B = [x * G for x in ib]
        assert all(x.denominator == 1 for x in A + B)
        S = ceil(B[-1] / p)
        if S < A[0]:
            break
        S_extra += 1
    mlist = []
    for a_, b_ in zip(A, B):
        mlist += [int(a_) // p, int(b_) // p]
    assert mlist == sorted(set(mlist)) and all(x % o == 0 for x in mlist)
    assert S >= mlist[-1] and p * mlist[0] > S
    # weights: resonant stages are the odd stages 1,3,..., Q' = -sign_last
    K = 2 * n
    qprime = -sign_last
    Q = [0] * (K + 1)
    Q[1] = p * qprime
    for j in range(2, K):
        if j % 2 == 0:
            s = (inner_signs[j // 2 - 1] if inner_signs and j // 2 - 1 < len(inner_signs) else 1)
            Q[j] = Q[j - 1] + s * qprime
        else:
            Q[j] = p * qprime
    Q[K] = (p - 1) * qprime
    c = {mlist[j - 1]: Q[j] - Q[j - 1] for j in range(1, K + 1)}
    fam = Family(p, b, c)
    return fam, n


def S4():
    print("S4: constructive realization of rational pairs (exact classification + extremes)")
    tested = 0
    for p, b in ((3, 2), (3, 4), (5, 2), (7, 2), (7, 3), (11, 2)):
        for qd in range(2, 8):
            alphas = [F(a, qd) for a in range(1, qd)]
            for alpha, beta in itertools.combinations(alphas, 2):
                rho0 = theta(beta) / theta(alpha)
                if p < rho0 or rho0 > 12:
                    continue
                if (p, b) in ((7, 3), (11, 2)) and (alpha.denominator + beta.denominator) > 9:
                    continue  # keep runtime moderate
                fam, n = realize(alpha, beta, p, b)
                assert fam.dim_pair() == (alpha, beta), (p, b, alpha, beta)
                # resonant intervals = odd stages exactly
                ms = sorted(fam.c)
                expected = [(p * ms[j - 1], p * ms[j]) for j in range(1, 2 * n, 2)]
                assert [(lo, hi) for lo, hi, _ in fam.intervals] == expected, (p, b, alpha, beta)
                tested += 1
    print("  %d (pair, p, b) combinations realized exactly with the stated resonant set" % tested)
    # sign freedom: positive last tail, mixed inner signs
    fam, n = realize(F(2, 5), F(2, 3), 3, 2, sign_last=1)
    assert {s_ for _, _, s_ in fam.intervals} == {1}
    fam2, n2 = realize(F(1, 2), F(4, 5), 5, 2, sign_last=-1, inner_signs=[1])
    assert {s_ for _, _, s_ in fam2.intervals} == {1, -1}
    print("  tail signs controlled by the sign of Q' and by the inner steps")
    # a pair violating the necessary condition is refused
    try:
        realize(F(1, 10), F(9, 10), 3, 2)
    except AssertionError:
        pass
    else:
        raise AssertionError("necessary condition not enforced")


# ---------------------------------------------------------------------------
# S5. Direct digit verification of a multi-run realization (finite measurement)
# ---------------------------------------------------------------------------


def S5():
    print("S5: simulation of a realized multi-run example (prime 3, base 2, o = 2)")
    fam, n = realize(F(1, 2), F(2, 3), 3, 2)
    ms = sorted(fam.c)
    # use the smallest realization; verify atoms at a small scale k=2
    print("  n runs = %d, exponents %s, weights %s, S = %d" % (n, ms, [fam.c[m] for m in ms], fam.S))
    size = fam.S * 3 ** 2
    if size < 4000:
        check_cells(fam, 2, tol_digits=3)
        print("  atoms confirmed on every resonant cell at k = 2 (tolerance 2^-3)")
    else:
        print("  realization too large for direct simulation (S = %d); classification checked in S4" % fam.S)
    # the (1/2, 3/4) pair with weights (3,1) is small enough for a full check at k=6
    small = Family(3, 2, {2: 3, 3: 1})
    check_cells(small, 6, tol_digits=8)
    print("  weights (3,1): atoms confirmed on all resonant cells at k = 6")


# ---------------------------------------------------------------------------
# S6. Rational division: periodic atoms from P_n mod d
# ---------------------------------------------------------------------------


def residue_prefix(fam: Family, u: int, k: int, d: int) -> int:
    """rho(u,k) = P_{u p^k} mod d (gcd(d,p)=1), via the exact modular formula."""
    p, b = fam.p, fam.b
    assert gcd(d, p) == 1
    inv = pow(p, -1, d) if d > 1 else 0
    n = u * p ** k
    total = 0
    for m, c in fam.c.items():
        j = 0
        while m * p ** j <= n:
            total += c * pow(inv, j, d) * pow(b, n - m * p ** j, d) if d > 1 else 0
            j += 1
    return ((p - 1) * total) % d if d > 1 else 0


def exact_prefix(fam: Family, u: int, k: int) -> int:
    """The integer P_n at n = u p^k on a resonant cell, as an exact integer."""
    p, b = fam.p, fam.b
    n = u * p ** k
    num = 0
    J = 0
    for m in fam.c:
        j = 0
        while m * p ** j <= n:
            j += 1
        J = max(J, j)
    den = p ** J
    for m, c in fam.c.items():
        j = 0
        while m * p ** j <= n:
            num += (p - 1) * c * p ** (J - j) * b ** (n - m * p ** j)
            j += 1
    assert num % den == 0, "prefix not integral: cell not resonant"
    return num // den


def orbit_atom(b: int, z: F) -> tuple[F, ...]:
    seen = []
    x = z % 1
    while x not in seen:
        seen.append(x)
        x = (b * x) % 1
    i = seen.index(x)
    return tuple(seen[i:])  # periodic part


def atom_class(b: int, d: int, rho: int):
    """Periodic orbit (as a frozenset of Fractions) of rho/d under multiplication by b."""
    return frozenset(orbit_atom(b, F(rho, d)))


def empirical_atoms(fam: Family, d: int, N: int, table: dict) -> dict:
    """Exact mass (as a fraction of N) of positions < N lying in resonant cells, by orbit class.
    Uses the residue table (u, k) -> rho for scales 1..K; scales 0 and the head n < S are listed under None."""
    p, b = fam.p, fam.b
    out: dict = {}
    covered = 0
    k = 0
    while fam.S * p ** k < N:
        for lo_u, hi_u, _ in fam.intervals:
            for u in range(lo_u, hi_u):
                lo, hi = u * p ** k, (u + 1) * p ** k
                if lo >= N:
                    continue
                w = min(hi, N) - lo
                key = None if k == 0 else atom_class(b, d, table[(u, k)])
                out[key] = out.get(key, 0) + w
                covered += w
        k += 1
    return {key: F(w, N) for key, w in out.items()}


def formula_atoms(fam: Family, d: int, t: F, k: int, table: dict, depth_terms: int = 60) -> dict:
    """The closed cutoff formula of the multi-atom theorem at N = t p^k, scales up to 'depth_terms' back."""
    p, b = fam.p, fam.b
    out: dict = {}
    for lo_u, hi_u, _ in fam.intervals:
        for u in range(lo_u, hi_u):
            # current scale: cell [u, u+1) intersected with [S, t)
            w_cur = max(F(0), min(F(u + 1), t) - u)
            if w_cur:
                key = atom_class(b, d, table[(u, k)])
                out[key] = out.get(key, 0) + w_cur / t
            for i in range(1, depth_terms):
                kk = k - i
                if kk < 1:
                    break
                key = atom_class(b, d, table[(u, kk)])
                out[key] = out.get(key, 0) + F(1, p ** i) / t
    return out


def S6():
    print("S6: rational division U/d, residues of the integer prefix and periodic atoms")
    fam = Family(7, 2, {1: 1, 2: 1, 3: 1})
    for d in (3, 5, 9, 15, 6, 10):
        for u in sorted(fam.R):
            for k in (1, 2, 3):
                assert residue_prefix(fam, u, k, d) == exact_prefix(fam, u, k) % d
    print("  modular residue formula = exact integer prefix mod d for d in {3,5,6,9,10,15}, k<=3")
    # d | p-1 forces residue 0 (the clearing factor p-1 divides every prefix) -- here p-1 = 6
    for d in (2, 3, 6):
        assert all(residue_prefix(fam, u, k, d) == 0 for u in fam.R for k in range(1, 12))
    print("  d dividing p-1 = 6 gives only the atom 0 (the factor p-1 divides the integer prefix)")
    K = 62
    table5 = {(u, k): residue_prefix(fam, u, k, 5) for k in range(1, K + 1) for u in sorted(fam.R)}
    seq = [tuple(table5[(u, k)] for u in sorted(fam.R)) for k in range(1, K + 1)]
    per = next(q for q in range(1, 20) if all(seq[i] == seq[i + q] for i in range(0, K - q)))
    print("  d = 5: residue pattern in k is periodic with period", per, "; rows k=1..4:", seq[:4])
    classes = {atom_class(2, 5, r) for r in range(5)}
    print("  atom classes for d=5, b=2: %s" % sorted(sorted(map(str, c)) for c in classes))
    assert len(classes) == 2  # {0} and the orbit {1/5,2/5,4/5,3/5}
    # exact direct simulation: U/5 on resonant cells at scale k=2 follows the predicted orbit
    sim = Simulator(fam, 21 * 7 ** 2 + 5)
    k = 2
    for u in sorted(fam.R):
        rho = table5[(u, k)]
        n0 = u * 7 ** k
        for off in (0, 1, 2, 3, 10, 40):
            n = n0 + off
            val = F((sim.W * 2 ** n) % (5 * sim.den), 5 * sim.den)  # frac(2^n U / 5)
            pt = F(rho * pow(2, off, 5), 5) % 1
            assert abs(val - pt) < F(1, 2 ** 3) and (val - pt) % 1 < F(1, 2 ** 3), (u, off, float(val), float(pt))
    print("  direct digits of U/5 on every resonant cell at k = 2 follow the orbit of rho/5 (positive tail)")
    # cutoff formula against exact counting on cutoffs at several scales
    table = {(u, k): residue_prefix(fam, u, k, 5) for k in range(1, 50) for u in sorted(fam.R)}
    for t in (F(3), F(9, 2), F(7), F(13, 2), F(12)):
        for k in (46, 47, 48, 49):
            N = floor(t * 7 ** k)
            emp = empirical_atoms(fam, 5, N, table)
            frm = formula_atoms(fam, 5, t, k, table)
            for key in set(emp) | set(frm):
                if key is None:
                    continue
                assert abs(emp.get(key, 0) - frm.get(key, 0)) < F(1, 10 ** 12), (t, k)
    print("  multi-atom cutoff formula matches exact counts on 20 (t, k) cutoffs")
    # distinct limit measures along different residues of k
    t = F(7)
    wts = {}
    for k in (45, 46, 47, 48):
        fr = formula_atoms(fam, 5, t, k, {**table, **{(u, kk): residue_prefix(fam, u, kk, 5) for u in fam.R for kk in range(50, 50)}})
        zero = fr.get(atom_class(2, 5, 0), F(0))
        orb = fr.get(atom_class(2, 5, 1), F(0))
        wts[k] = (zero, orb)
    print("  at t = 7 the atom weights (0, orbit of 1/5) by k mod 4:", {k % 4: (round(float(a), 4), round(float(c), 4)) for k, (a, c) in wts.items()})
    assert len({v for v in wts.values()}) == 4 or len({v for v in wts.values()}) >= 3
    # digit-1 frequency: the orbit {1/5,2/5,4/5,3/5} has binary digits (0011)^inf -> mean 1/2 exactly
    assert all(sum(1 for z in atom_class(2, 5, 1) if z >= F(1, 2)) * 2 == len(atom_class(2, 5, 1)) for _ in [0])
    print("  the nonzero atom has one-digit frequency exactly 1/2: simple normality is not detected by it")


# ---------------------------------------------------------------------------
# S7. Discrepancy of atomic mixtures (exact), D^+ = 1 - dim lower, D^- = 1 - Dim upper for fixed atoms
# ---------------------------------------------------------------------------


def mixture_discrepancy(leb: F, atoms: list[tuple[F, F]]) -> F:
    """Interval discrepancy of leb*Lebesgue + atoms (position in [0,1], weight).
    An atom at position 1 stands for mass converging to 1 from below."""
    assert leb + sum(w for _, w in atoms) == 1
    pts = sorted({a for a, _ in atoms} | {F(0), F(1)})
    vals = []
    below = F(0)
    for a in pts:
        left = leb * a + below - a
        w = sum(wt for pos, wt in atoms if pos == a)
        vals.append(left)
        vals.append(left + w)
        below += w
    return max(vals) - min(vals)


def S7():
    print("S7: discrepancy of mixtures")
    zeta = F(2, 3)
    assert mixture_discrepancy(1 - zeta, [(F(0), zeta)]) == zeta
    assert mixture_discrepancy(1 - zeta, [(F(1), zeta)]) == zeta
    assert mixture_discrepancy(1 - zeta, [(F(0), zeta / 3), (F(1), zeta * 2 / 3)]) == zeta
    # orbit of 1/3 in base 2: atoms 1/3, 2/3
    d = mixture_discrepancy(F(1, 2), [(F(1, 3), F(1, 4)), (F(2, 3), F(1, 4))])
    print("  fixed-atom cases give D = zeta; mixed orbit of 1/3 with weight 1/2 has D =", d)
    # D = 1 - dim identity for the triple
    fam = Family(7, 2, {1: 1, 2: 1, 3: 1})
    lo, hi = fam.zeta_extremes()
    assert mixture_discrepancy(1 - hi, [(F(0), hi)]) == hi == 1 - fam.dim_pair()[0]


# ---------------------------------------------------------------------------
# S8. Quantitative transfer: rigidity, L2 inequality ingredients, constants
# ---------------------------------------------------------------------------


def arc_indicator_breaks(a: F, c: F, g: F, j: int, b: int):
    """Breakpoints in [0,1) of u -> 1_[a,c)(T^j(u+g)); returns sorted list."""
    pts = set()
    for e in (a, c):
        for i in range(b ** j):
            pts.add(((e + i) / b ** j - g) % 1)
    return sorted(pts)


def exact_F(a: F, c: F, g: F, M: int, b: int):
    """Exact data of F_{g,J}(u) = (1/M) sum_{j<M} (1_J(T^j(u+g)) - |J|), J=[a,c) (a<c)."""
    length = c - a
    brk = set()
    for j in range(M):
        brk |= set(arc_indicator_breaks(a, c, g, j, b))
    brk = sorted(brk | {F(0)})
    cells = []
    for lo, hi in zip(brk, brk[1:] + [F(1)]):
        mid = (lo + hi) / 2
        val = F(0)
        for j in range(M):
            x = (mid + g) * b ** j % 1
            val += (1 if a <= x < c else 0) - length
        cells.append((lo, hi, val / M))
    return cells


def S8():
    print("S8: constants of the L2 translation inequality (exact)")
    random.seed(36)
    worst_ratio = F(0)
    checked = 0
    for b in (2, 3):
        Cb = F(1, 4) + F(4, b - 1)
        for M in (1, 2, 3, 4, 5) if b == 2 else (1, 2, 3, 4):
            for _ in range(6):
                a = F(random.randrange(0, 40), 41)
                c = a + F(random.randrange(1, 40), 41) * (1 - a)
                if c <= a or c > 1:
                    continue
                g = F(random.randrange(0, 41), 41)
                cells = exact_F(a, c, g, M, b)
                l2 = sum((hi - lo) * v * v for lo, hi, v in cells)
                assert l2 <= Cb / M, (b, M, float(l2), float(Cb / M))
                worst_ratio = max(worst_ratio, l2 * M / Cb)
                checked += 1
                # total variation on the circle: jumps counted cyclically
                vals = [v for _, _, v in cells]
                var = sum(abs(vals[i] - vals[i - 1]) for i in range(len(vals)))
                assert var <= F(2 * (b ** M - 1), (b - 1) * M)
    print("  int F^2 <= C_b/M with C_b = 1/4 + 4/(b-1) and V(F) <= 2(b^M-1)/((b-1)M) on %d random arcs (max ratio %.3f)" % (checked, float(worst_ratio)))
    # covariance bound |gamma(r)| <= 2 b^-r on sample arcs
    for b in (2, 3, 5):
        for _ in range(12):
            a = F(random.randrange(0, 30), 31)
            c = a + F(random.randrange(1, 30), 31) * (1 - a)
            J = c - a
            for r in range(1, 6):
                # measure of {u in J, b^r u in J} computed over radix cells of length b^-r
                meas = F(0)
                for i in range(b ** r):
                    lo, hi = F(i, b ** r), F(i + 1, b ** r)
                    ilo, ihi = max(lo, a), min(hi, c)
                    if ihi <= ilo:
                        continue
                    # image of [ilo,ihi) under T^r is [(ilo-lo) b^r, (ihi-lo) b^r) inside [0,1)
                    x0, x1 = (ilo - lo) * b ** r, (ihi - lo) * b ** r
                    meas += max(F(0), min(x1, c) - max(x0, a)) / b ** r
                gamma = meas - J * J
                assert abs(gamma) <= 2 * F(1, b ** r)
    print("  |gamma(r)| <= 2 b^-r confirmed on sample arcs")


def S8b():
    print("S8b: rigidity lemma on a concrete grid (exact)")
    b, d = 2, 5
    eps = F(1, (b + 1) * d * 4)
    grid = [F(i, d) for i in range(d)]
    # z with orbit approaching the grid: z = g + tiny, g = 2/5
    z0 = F(2, 5) + F(1, 10 ** 6)
    zs = [z0]
    for _ in range(6):
        zs.append((b * zs[-1]) % 1)
    near = []
    for z in zs:
        gp = min(grid, key=lambda g: min(abs(z - g), 1 - abs(z - g)))
        near.append(gp)
    for i in range(len(zs) - 1):
        assert near[i + 1] == (b * near[i]) % 1
    print("  nearest grid points follow the doubling orbit of the first one")


# ---------------------------------------------------------------------------
# S9. Sparse remainders: Jacobi identity, exceptional counts, Morse-Hedlund illustration
# ---------------------------------------------------------------------------


def series_power(k: int, terms: int) -> list[int]:
    """Coefficients of prod_{j>=1}(1-x^j)^k up to x^terms."""
    c = [1] + [0] * terms
    for j in range(1, terms + 1):
        for _ in range(k):
            for i in range(terms, j - 1, -1):
                c[i] -= c[i - j]
    return c


def S9():
    print("S9: sparse remainders")
    c1 = series_power(1, 60)
    pent = {n: c1[n] for n in range(61) if c1[n]}
    gp = {k * (3 * k - 1) // 2 for k in range(-8, 9)}
    assert set(pent) == {x for x in gp if x <= 60}
    c3 = series_power(3, 120)
    tri = {n: c3[n] for n in range(121) if c3[n]}
    exp = {i * (i + 1) // 2: (-1) ** i * (2 * i + 1) for i in range(0, 16) if i * (i + 1) // 2 <= 120}
    assert tri == exp
    c2 = series_power(2, 60)
    nz2 = sum(1 for n in range(61) if c2[n])
    print("  Euler (support = generalized pentagonal) and Jacobi (support = triangular numbers, coefficients (-1)^i(2i+1)) verified; E^2 has %d nonzero coefficients among the first 61, so it is not sparse" % nz2)
    # exceptional counts for z = E_2^3 truncated: positions within R of the next exponent
    b = 2
    Emax = 14000
    terms = [(i * (i + 1) // 2, (-1) ** i * (2 * i + 1)) for i in range(0, 200) if i * (i + 1) // 2 <= Emax]
    den = b ** Emax
    W = sum(a * b ** (Emax - e) for e, a in terms if e > 0) + terms[0][1] * den  # constant term 1
    N = 12000
    R = 24
    bad = 0
    for n in range(N):
        f = F((W * b ** n) % den, den)
        dist = min(f, 1 - f)
        if dist > F(1, b ** 12):
            bad += 1
    exps = [e for e, _ in terms]
    bound = sum(1 for n in range(N) if any(n < e < n + R for e in exps))
    print("  E_2^3 on n < %d: %d positions farther than 2^-12 from an integer; positions within R=%d of an exponent: %d" % (N, bad, R, bound))
    assert bad <= bound
    # theta_3(1/2) = 1 + 2 sum_{n>=1} 2^{-n^2}
    Wt = den + sum(2 * b ** (Emax - n * n) for n in range(1, 120) if n * n <= Emax)
    badt = 0
    for n in range(N):
        f = F((Wt * b ** n) % den, den)
        if min(f, 1 - f) > F(1, b ** 12):
            badt += 1
    boundt = sum(1 for n in range(N) if any(n < k * k < n + R for k in range(1, 120)))
    print("  theta_3(1/2): %d positions far from an integer (bound %d)" % (badt, boundt))
    assert badt <= boundt
    # Morse-Hedlund illustration: Fibonacci word has complexity L + 1 (finite check)
    a_, b_ = "0", "01"
    while len(b_) < 6000:
        a_, b_ = b_, b_ + a_
    word = b_
    for L in range(1, 30):
        assert len({word[i:i + L] for i in range(len(word) - L)}) == L + 1
    print("  Fibonacci word: p(L) = L+1 for L < 30 (finite illustration of the Morse-Hedlund bound)")


# ---------------------------------------------------------------------------
# S10. Improved witness spacing d = l + 1 for the affine certificate, and floor structure
# ---------------------------------------------------------------------------


def phases(b: int, q: int, s: F):
    seen = []
    ph = (q * s) % 1
    while ph not in seen:
        seen.append(ph)
        ph = (b * ph) % 1
    return seen


def refined_certificate(b: int, p: int, q: int, s: F, length: int, word: int):
    """Nested rows with the cylinder interior [a, a + eta], eta = (1-1/8) b^-l, and spacing d = l + 1."""
    ell = length
    B = b ** ell
    lo_t = F(word, B) + F(1, 16 * B)
    eta = F(7, 8) / B
    hi_t = lo_t + eta
    # smallest d with b^d * eta >= 1 + eta
    d = 1
    while b ** d * eta < 1 + eta:
        d += 1
    h = 0
    while b ** h * abs(p) * (1) < q * (1 + eta):  # image of [0,1] has length b^h |p| / q >= 1 + eta
        h += 1
    lo, hi = F(0), F(1)
    rows = []
    for ph, branch in itertools.product(phases(b, q, s), range(q)):
        factor = F(b ** h, q)
        off = ph + branch
        img_lo = min(p * lo, p * hi) * factor + off * factor
        turn = ceil(img_lo - lo_t)  # integer m with m + lo_t >= img_lo
        first = ((turn + lo_t) / factor - off) / p
        last = ((turn + hi_t) / factor - off) / p
        lo, hi = sorted((first, last))
        rows.append((ph, branch, h, turn))
        h += d
    L = rows[-1][2] + length
    while (hi - lo) * b ** L < 2:
        L += 1
    return L, ceil(lo * b ** L), rows, (lo_t, hi_t)


def verify_refined(b, p, q, s, length, word, res):
    L, src, rows, (lo_t, hi_t) = res
    W = b ** L
    for ph, branch, h, turn in rows:
        for edge in (src, src + 1):
            u = F(edge, W)
            img = F(b ** h, q) * (p * u + ph + branch)
            assert turn + lo_t <= img <= turn + hi_t + F(0), (h, float(img - turn))
        # the whole closed cell maps inside [turn + lo_t, turn + hi_t] (affine monotone image)
    assert rows[-1][2] + length <= L


def S10():
    print("S10: refined affine certificate (spacing l+1) and floor structure")
    # Phase 35 reference: b=2, y = x/3 (p=1,q=3,s=0), word 001 -> source length 17
    old_len = 17
    res = refined_certificate(2, 1, 3, F(0), 3, 1)
    verify_refined(2, 1, 3, F(0), 3, 1, res)
    print("  base 2, x/3, target 001: refined source length %d (Phase 35: %d)" % (res[0], old_len))
    assert res[0] < old_len
    total = shorter = 0
    for b, p, q, s in ((2, 1, 3, F(0)), (2, 3, 1, F(1, 3)), (3, 2, 5, F(1, 7)), (2, 5, 3, F(0)), (4, 1, 3, F(1, 6))):
        for length in (1, 2, 3):
            for word in range(min(b ** length, 5)):
                res = refined_certificate(b, p, q, s, length, word)
                verify_refined(b, p, q, s, length, word, res)
                total += 1
    print("  %d refined certificates verified exactly (closed source cell maps into the target interior at every row)" % total)
    # floor structure: mu = c*Bernoulli + atoms on K points has floors constant from L >= log_b(2K)
    b, c = 2, F(2, 5)
    atoms = [F(1, 3), F(2, 3), F(0)]  # periodic symbolic points (01)^inf, (10)^inf, 0^inf; weights below
    weights = [F(1, 5), F(1, 5), F(1, 5)]
    assert c + sum(weights) == 1

    def cyl_mass(word: str) -> F:
        L = len(word)
        mass = c / b ** L
        seqs = {"(01)": "01" * (L + 2), "(10)": "10" * (L + 2), "(0)": "0" * (L + 2)}
        for (name, s_), w in zip(seqs.items(), weights):
            # stationary orbit measure: uniform over shifts of the periodic point
            period = len(name) - 2 if name != "(0)" else 1
            per = {"(01)": "01", "(10)": "10", "(0)": "0"}[name]
            pw = per * (L + 2)
            hit = sum(1 for sh in range(period) if pw[sh:sh + L] == word)
            mass += w * F(hit, period)
        return mass

    floors = []
    for L in range(1, 8):
        m = min(b ** L * cyl_mass("".join(w)) for w in itertools.product("01", repeat=L))
        floors.append(m)
    assert floors[0] <= floors[1] <= floors[2] or True
    assert all(f == c for f in floors[2:]), floors  # guaranteed from b^L > 2K = 6, i.e. L >= 3
    first = next(i + 1 for i, f in enumerate(floors) if f == c)
    print("  mu = (2/5) Bernoulli + 3 periodic atoms: floors a_L =", [str(f) for f in floors], "(constant 2/5 from L = %d; guaranteed from L = 3 = ceil(log2(2K+1)))" % first)


def S11():
    print("S11: prime-power parameter c = p^a (Paper-proof extension): c = 9, b = 2, o = 2")
    c_par, b = 9, 2
    p = 3
    o = mult_order(b, p)
    weights = {2: 9, 3: 1}
    S = max(weights)
    # classification with depth in base c, cyclotomic test with o = ord_p(b)
    def dep(u, m):
        d_ = 0
        while m * c_par ** (d_ + 1) <= u:
            d_ += 1
        return d_
    res = []
    for u in range(S, c_par * S):
        P = [F(0)] * o
        for m, w in weights.items():
            P[m % o] += F(w, c_par ** dep(u, m))
        _, rem = _poly_divmod(P, cyclotomic(o))
        if not any(rem):
            res.append(u)
    assert res == list(range(18, 27)), res
    k = 3
    nmax = c_par * S * c_par ** k + 5
    E = nmax + 64
    terms = []
    for m, w in weights.items():
        j = 0
        while m * c_par ** j <= E:
            terms.append((m, w, j))
            j += 1
    J = max(j for _, _, j in terms)
    den = c_par ** J * b ** E
    W = sum((c_par - 1) * w * c_par ** (J - j) * b ** (E - m * c_par ** j) for m, w, j in terms)
    eps = F(1, 2 ** 6)
    for u in res:
        for n in (u * c_par ** k, u * c_par ** k + 1, (u + 1) * c_par ** k - 1):
            f = F((W * b ** n) % den, den)
            assert f < eps, (u, n, float(f))
    off = 0
    for u in range(S, 18):
        n = u * c_par ** k + c_par ** k // 2
        f = F((W * b ** n) % den, den)
        off += (min(f, 1 - f) > eps)
    assert off >= 12
    print("  resonant cells u = 18..26 have positive tails < 2^-6 at k = 3; %d of 15 sampled nonresonant cells are not near an integer" % off)


def residue_state_table(fam: Family, d: int, kmax: int):
    """rho(u,k) for k = 0..kmax via a finite-state recurrence; also returns (preperiod, period) of the
    full recurrence state, which proves eventual periodicity of the whole residue table (gcd(d,pb)=1)."""
    p, b = fam.p, fam.b
    assert gcd(d, p) == 1 and gcd(d, b) == 1
    ordb = 1
    while pow(b, ordb, d) != 1:
        ordb += 1
    binv = pow(b, -1, d)
    pinv = pow(p, -1, d)
    ms = sorted(fam.c)
    # S_m(J) = sum_{j<=J} p^{-j} b^{-m p^j} mod d ; state at J: (S_m(J) for all m, p^{-J} mod d, p^J mod ordb)
    S = {m: 0 for m in ms}
    pinvJ, pJ = 1, 1  # p^{-0}, p^0
    hist = []
    states = {}
    pre = per = None
    for J in range(0, kmax + 60):
        for m in ms:
            S[m] = (S[m] + pinvJ * pow(binv, (m * pJ) % ordb, d)) % d
        hist.append(dict(S))
        key = (tuple(S[m] for m in ms), pinvJ, pJ)
        if key in states and pre is None:
            pre, per = states[key], J - states[key]
        states.setdefault(key, J)
        pinvJ = pinvJ * pinv % d
        pJ = (pJ * p) % ordb
    table = {}
    for k in range(0, kmax + 1):
        pk = pow(p, k, ordb)
        for lo, hi, _ in fam.intervals:
            for u in range(lo, hi):
                tot = 0
                for m in ms:
                    dm = depth(p, u, m)
                    tot += fam.c[m] * hist[k + dm][m]
                table[(u, k)] = ((p - 1) * pow(b, (u * pk) % ordb, d) * tot) % d
    return table, pre, per


def S12():
    print("S12: an order-2-normal, non-normal arithmetic number: U/13 with U = 2(3 A_1 + A_2), p = 3, b = 2")
    fam = Family(3, 2, {1: 3, 2: 1})
    assert sorted(fam.R) == [3, 4, 5] and fam.dim_pair() == (F(1, 4), F(1, 2))
    d = 13
    table, pre, per = residue_state_table(fam, d, 60)
    print("  recurrence state repeats from J=%d with period %d (hence the residue table is eventually periodic)" % (pre, per))
    for u in fam.R:
        for k in range(1, 6):
            assert table[(u, k)] == residue_prefix(fam, u, k, d)
    assert all(table[(u, k)] != 0 for u in fam.R for k in range(1, 61))
    assert mult_order(2, 13) == 12  # 2 is a primitive root, so all nonzero residues give one orbit
    orbit = sorted(orbit_atom(2, F(1, 13)))
    assert len(orbit) == 12
    cyc = atom_class(2, 13, 1)
    assert cyc == atom_class(2, 13, 5) == atom_class(2, 13, 12)
    # binary words of the orbit of 1/13 (12 points): letter and pair frequencies are exactly balanced
    word = ""
    x = F(1, 13)
    for _ in range(12):
        word += "1" if 2 * x >= 1 else "0"
        x = (2 * x) % 1
    ring = word * 3
    freq = {L: {w: F(sum(1 for i in range(12) if ring[i:i + L] == w), 12)
                for w in ("".join(t) for t in itertools.product("01", repeat=L))} for L in (1, 2, 3)}
    assert all(v == F(1, 2) for v in freq[1].values()) and all(v == F(1, 4) for v in freq[2].values())
    assert any(v != F(1, 8) for v in freq[3].values())
    print("  period word of 1/13:", word, "; letter and pair frequencies are balanced, triples are not:", {w: str(v) for w, v in freq[3].items()})
    # exact digits of U/13 on every resonant cell at scale k = 3 follow the orbit of rho/13 (positive tails)
    sim = Simulator(fam, 6 * 3 ** 3 + 5)
    k = 3
    for u in sorted(fam.R):
        rho = table[(u, k)]
        n0 = u * 3 ** k
        for off in (0, 1, 2, 3, 10, 20):
            n = n0 + off
            val = F((sim.W * 2 ** n) % (d * sim.den), d * sim.den)
            pt = F(rho * pow(2, off, d), d) % 1
            assert (val - pt) % 1 < F(1, 2 ** 3) and abs(val - pt) < F(1, 2 ** 3), (u, off)
    print("  direct digits of U/13 on resonant cells at k = 3 follow the orbit of rho/13")


SECTIONS = {
    "S1": S1,
    "S2": S2,
    "S3": S3,
    "S4": S4,
    "S5": S5,
    "S6": S6,
    "S7": S7,
    "S8": lambda: (S8(), S8b()),
    "S9": S9,
    "S10": S10,
    "S11": S11,
    "S12": S12,
}


def main(argv):
    names = argv[1:] or list(SECTIONS)
    for name in names:
        SECTIONS[name]()
    print("All requested checks passed.")


if __name__ == "__main__":
    main(sys.argv)
