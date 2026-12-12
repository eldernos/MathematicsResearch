#!/usr/bin/env python3
"""Phase 49 Wave 1 Lane C (Sonnet): referee of Appendix A (bounded-depth finiteness for
the Lambert spectrum) and an exact classification of the budget-one excluded set E^(1).

Exact integer / Fraction arithmetic only.  ZERO floats and no statement that `python -O` strips
(every check is an explicit `raise RuntimeError`), no timing or hash-order dependence, so the output is
byte-identical under `python` and `python -O` and the exit code is 0.  The only `/` operators
act on Fraction objects (or a Fraction and an int); integer arithmetic uses `//` and `%`.

PART 1 (Appendix A referee), sections A1-A6
  A1  the adaptive 1/5 identity  u' - 1/5 = 24 (5c-1) (u - 1/5)  for b=6, p=4, j=5c-1.
  A2  the interval J_k: radius 1/(240 M^k), M = 24 (5 (4k+2) - 1); 1/5 +- 1/240 lies in
      (1/6, 5/24) (no point of G = (1/24) Z); worst-case EXPANSION (each step multiplies the
      distance from 1/5 by 24(5c-1) <= M) with carries c_s = 4s+2.
  A3  carry timing, checked against an independent exact word recursion modulo 2^4096:
      c_r = t_{4r+3} - 1 does NOT depend on the multipliers m_{4r}, m_{4r+1}, m_{4r+2}, m_{4r+3}
      of block r (it depends only on m_1 .. m_{4r-1}); class and size bounds on c_r.
  A4  positivity horizon numbering: u_1..u_425 > 0 and u_426 = -9/80 < 0 on the R-B-Inf chain.
  A5  Section 3 constructions executed for every first-divergent-parameter type, with the true
      carries; each path is re-verified from the multiplier list alone.
  A6  comparison of the Phase 48 engine semantics with the Appendix A reading of E^(k).

PART 2 (effective classification of E^(1)), sections B1-B4
  B1  the level-1 theory (carry c_1 = 1): dead states, B <= 3744 bound, exhaustive enumeration.
  B2  structural constants of the reduction (F, F_low, arithmetic-progression length L, X0).
  B3  the finite candidate set and the exact evaluation of E^(1).
  B4  cross-checks: brute force, the Phase 48 engine (budget 1), the Phase 48 roster, Neon.

Evidence labels: `Paper proof` (an argument written in the note), `Finite certificate` (an exact
computation of this script), `Lean-supported` (inputs proved in NormalityChecker/
LambertDivisibilitySpectrum.lean).  Cross-model review is NOT independent human peer review.
No finite digit statistic is used anywhere.
"""

import importlib.util
import os
import sys
from fractions import Fraction
from math import ceil, floor, gcd

sys.dont_write_bytecode = True      # importing the Phase 48 modules must not write caches next to them

Fr = Fraction
ONE5 = Fr(1, 5)
HALF = Fr(1, 2)
FIVE8 = Fr(5, 8)


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def v2(n):
    return (n & -n).bit_length() - 1


def fstr(x):
    return "%d/%d" % (x.numerator, x.denominator)


def flist(xs):
    return "[" + ", ".join(fstr(x) for x in xs) + "]"


# ---------------------------------------------------------------------------------------
# sieve (composites) up to LIM
# ---------------------------------------------------------------------------------------

LIM = 12000
SPF = list(range(LIM + 1))
_i = 2
while _i * _i <= LIM:
    if SPF[_i] == _i:
        for _j in range(_i * _i, LIM + 1, _i):
            if SPF[_j] == _j:
                SPF[_j] = _i
    _i += 1
COMP = [False] * (LIM + 1)
for _n in range(4, LIM + 1):
    COMP[_n] = SPF[_n] != _n


def is_composite(n):
    if n <= LIM:
        return COMP[n]
    if n < 4:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return True
        d += 1
    return False


def in_G(u):
    """u in (1/24) Z  <=>  the reduced denominator of u divides 24."""
    return (24 * u).denominator == 1


# ---------------------------------------------------------------------------------------
# block map, carries (independent exact word recursion mod 2^PB)
# ---------------------------------------------------------------------------------------

PB = 4096
MASK = (1 << PB) - 1


def block_out(u, c, b, p, j):
    """u' = c - j (1 - p (b u - 1)): the block equation solved for the next residual."""
    return c - j * (1 - p * (b * u - 1))


def words(ms, K):
    """prefixWord(k) mod 2^PB for k = 1..K (Lean `prefixWord`); ms[i] = m_i for 1 <= i <= K-1."""
    w = [0] * (K + 1)
    w[1] = 1
    a = 2
    for k in range(1, K):
        mk = ms[k]
        g = 0
        i = 0
        while i < mk and i * a < PB:
            g += 1 << (i * a)
            i += 1
        w[k + 1] = (w[k] * g + 1) & MASK
        a *= mk
    return w


def carry_full(ms, r):
    """c_r = t_{4r+3} - 1 from the full word recursion (uses m_1 .. m_{4r+2})."""
    K = 4 * r + 3
    w = words(ms, K)
    z = (w[K] + 1) & MASK
    require(z != 0, "carry_full: valuation not resolved")
    return v2(z) - 1


def carry_causal(ms, r):
    """c_r from the prefix before block r only: m_1 .. m_{4r-1} (ruler shift w_{4r+3}+1 = w_{4r}+4)."""
    K = 4 * r
    w = words(ms, K)
    z = (w[K] + 4) & MASK
    require(z != 0, "carry_causal: valuation not resolved")
    return v2(z) - 1


class Lcg:
    def __init__(self, seed):
        self.x = seed % (1 << 64)

    def below(self, n):
        self.x = (self.x * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        return (self.x >> 33) % n


# ---------------------------------------------------------------------------------------
# A1, A2
# ---------------------------------------------------------------------------------------

def M_of(k):
    return 24 * (5 * (4 * k + 2) - 1)


def section_a1():
    n = 0
    for c in range(1, 81):
        j = 5 * c - 1
        require(block_out(ONE5, c, 6, 4, j) == ONE5, "A1 fixed point fails at c=%d" % c)
        for t in range(1, 98):
            u = Fr(t, 97)
            lhs = block_out(u, c, 6, 4, j) - ONE5
            rhs = 24 * (5 * c - 1) * (u - ONE5)
            require(lhs == rhs, "A1 identity fails (c=%d, u=%s)" % (c, fstr(u)))
            n += 1
    print("[A1] u'-1/5 = 24(5c-1)(u-1/5) for (b,p,j)=(6,4,5c-1): exact on %d (c,u) pairs, c<=80; "
          "1/5 is the fixed point for every c  [Finite certificate; identity is Paper proof]" % n)


def expansion_states(k, t):
    """worst-case expansion: carries c_s = 4s+2 (the upper bound), start at 1/5 + t * rho_k;
    after s steps the distance from 1/5 is M^s * |t| * rho_k <= 1/240 (s <= k)."""
    M = M_of(k)
    rho = Fr(1, 240 * M ** k)
    u = ONE5 + t * rho
    out = [u]
    for s in range(1, k + 1):
        c = 4 * s + 2
        u = block_out(u, c, 6, 4, 5 * c - 1)
        out.append(u)
    return out


def section_a2():
    lo = Fr(1, 6)
    hi = Fr(5, 24)
    require(ONE5 - Fr(1, 240) > lo and ONE5 + Fr(1, 240) < hi, "A2 neighbourhood not inside (1/6,5/24)")
    for g in range(0, 25):
        require(not (lo < Fr(g, 24) < hi), "A2 grid point inside (1/6,5/24)")
    for k in range(0, 425):
        M = M_of(k)
        rho = Fr(1, 240 * M ** k)
        require(rho * M ** k == Fr(1, 240), "A2 radius identity fails at k=%d" % k)
    t_hi = Fr(999999, 1000000)
    checked = 0
    for k in (0, 1, 2, 3, 5, 10, 50, 424):
        for t in (t_hi, -t_hi, Fr(0), Fr(1, 3)):
            states = expansion_states(k, t)
            for s, u in enumerate(states):
                require(lo < u < hi, "A2 expansion leaves (1/6,5/24) at k=%d" % k)
                require(not in_G(u), "A2 expansion state in G")
                require(abs(u - ONE5) <= (M_of(k) ** s) * abs(t) * Fr(1, 240 * M_of(k) ** k),
                        "A2 distance after %d steps exceeds M^s |t| rho at k=%d" % (s, k))
            checked += len(states)
    print("[A2] J_k = open radius 1/(240 M^k) about 1/5, M = 24(5(4k+2)-1): radius*M^k = 1/240 for all "
          "0<=k<=424; 1/5 +- 1/240 lies in (1/6,5/24) (no grid point of G); after s steps the distance "
          "is at most M^s * radius (s <= k), and the worst-case expansion "
          "(c_s=4s+2) stays in (1/6,5/24)\\G on %d states for k in {0,1,2,3,5,10,50,424}  "
          "[Finite certificate; Paper proof]" % checked)


# ---------------------------------------------------------------------------------------
# A3 carry timing
# ---------------------------------------------------------------------------------------

def section_a3():
    rng = Lcg(20260617)
    pick = [2, 2, 2, 2, 3, 4, 5, 6, 7, 9]
    rs = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 18, 22, 26, 30, 34, 38]
    n_base = 0
    n_var = 0
    max_c_2mod4 = 0
    max_ratio = Fr(0)
    for r in rs:
        for _ in range(3):
            K = 4 * r + 3
            ms = [0] + [pick[rng.below(len(pick))] for _ in range(K + 1)]
            c0 = carry_full(ms, r)
            cc = carry_causal(ms, r)
            require(c0 == cc, "A3 causal carry != full carry (r=%d)" % r)
            require(1 <= c0 <= 4 * r + 2, "A3 carry outside [1,4r+2] (r=%d, c=%d)" % (r, c0))
            if r % 2 == 1:
                require(c0 == 1, "A3 odd block carry != 1")
            elif r % 4 == 0:
                require(c0 == 2, "A3 block 0 mod 4 carry != 2")
            else:
                require(c0 >= 3, "A3 block 2 mod 4 carry < 3")
                if c0 > max_c_2mod4:
                    max_c_2mod4 = c0
            n_base += 1
            for _v in range(30):
                m2 = list(ms)
                for off in range(4):
                    m2[4 * r + off] = 2 + rng.below(12)
                require(carry_full(m2, r) == c0,
                        "A3 CARRY DEPENDS ON THE CURRENT BLOCK (r=%d)" % r)
                require(carry_causal(m2, r) == c0, "A3 causal carry changed")
                n_var += 1
    # genuine prefix dependence: the early multiplier m_1 changes later carries
    base = [0] + [2] * 200
    demo = []
    for r in (2, 6, 10, 14, 22, 26):
        row = []
        for m1 in (2, 3, 4, 5):
            m = list(base)
            m[1] = m1
            row.append(carry_full(m, r))
        demo.append((r, row))
    require(demo[0] == (2, [3, 4, 4, 4]) and demo[1] == (6, [6, 3, 3, 3]), "A3 m_1 dependence demo changed")
    print("[A3] carry timing: c_r = t_{4r+3}-1 computed two ways (full word recursion mod 2^4096 vs "
          "prefix-only ruler shift w_{4r}+4); %d random chains (r<=38, all classes mod 4) and %d "
          "re-draws of (m_{4r},m_{4r+1},m_{4r+2},m_{4r+3}) in [2,13]: c_r NEVER changes. "
          "Bounds 1<=c_r<=4r+2, c=1 (r odd), c=2 (4|r), c>=3 (r=2 mod 4; largest seen %d) hold." %
          (n_base, n_var, max_c_2mod4))
    print("[A3] prefix dependence is real but early: (r, c_r for m_1=2,3,4,5 on the all-2 chain) = %s  "
          "[Lean-supported: blockCarry_causal (hypothesis `forall i<4r`), trailingOnes_le; Finite certificate]"
          % demo)
    # the hypothesis of blockCarry_causal is sharp in index: c_{r+1} DOES see block r
    ms = [0, 2, 2, 2] + [2] * 80
    r = 5
    vals = set()
    for b0 in (2, 3, 4):
        for b3 in (2, 3, 5):
            m2 = list(ms)
            m2[4 * 1] = b0
            m2[4 * 1 + 3] = b3
            vals.add(carry_full(m2, 2))
    print("[A3] c_2 may depend on m_1..m_7 (indices < 8); on the family (m_4,m_7) in {2,3,4}x{2,3,5} "
          "(all-2 elsewhere) it takes the value set %s, so even the admissible dependence on block 1 "
          "is invisible here; the only logically required statement is that c_r ignores m_i for i >= 4r" %
          sorted(vals))


# ---------------------------------------------------------------------------------------
# A4 horizon
# ---------------------------------------------------------------------------------------

def section_a4():
    R = 426
    K = 4 * R + 3
    ms = [0, 5] + [2] * (K + 2)
    w = words(ms, K)
    cs = {}
    for r in range(1, R + 1):
        z = (w[4 * r + 3] + 1) & MASK
        require(z != 0, "A4 unresolved valuation")
        cs[r] = v2(z) - 1
        require(carry_causal(ms, r) == cs[r] if r <= 40 else True, "A4 causal/full mismatch")
    require(cs[426] == 12, "A4 c_426 != 12")
    u = ONE5
    states = {R + 1: u}
    for r in range(R, 0, -1):
        u = (10 - cs[r] + u) / 16          # all-2 block: u_r = 5/8 - (c_r - u_{r+1})/16
        states[r] = u
    require(states[426] == Fr(-9, 80), "A4 u_426 != -9/80")
    require(states[425] == Fr(711, 1280), "A4 u_425 != 711/1280")
    for r in range(1, 426):
        require(0 < states[r] < FIVE8, "A4 state u_%d not in (0,5/8)" % r)
    require(states[426] < 0, "A4 u_426 not negative")
    f = HALF + Fr(1, 20) - (2 - states[1]) / 40
    require(HALF < f < FIVE8, "A4 f outside (1/2,5/8)")
    print("[A4] horizon numbering on the R-B-Inf chain (m_1=5, m_2..m_1707=2, tail 1/5 at level 427): "
          "c_426 = 12, u_426 = -9/80 < 0, u_425 = 711/1280, and 0 < u_r < 5/8 for every 1 <= r <= 425. "
          "So positivity of u_1..u_425 (hence k+1 <= 425, i.e. k <= 424) is sharp for 'all chains'; "
          "the transition into u_426 is the first that can fail  [Finite certificate; the all-chain "
          "statement u_r>0 (r<=425) is the Phase 48 Paper proof, Lean-verified for r<=4]")


# ---------------------------------------------------------------------------------------
# A5 Section 3 constructions
# ---------------------------------------------------------------------------------------

def largest_even_below(x):
    n = ceil(x) - 1
    if n % 2 == 1:
        n -= 1
    return n


def land(base, step, rho):
    """integer j >= 2 with |base - j*step - 1/5| < rho  (arithmetic progression of mesh `step`)."""
    target = (base - ONE5) / step
    j0 = floor(target)
    for j in range(j0 - 3, j0 + 5):
        if j >= 2 and abs(base - j * step - ONE5) < rho:
            return j
    raise RuntimeError("land: the progression does not reach J_k")


def plan_chain(f, k, kind, spec):
    """Build the multiplier list m_1..m_{4k+3} following Appendix A Section 3 for the rational f."""
    M = M_of(k)
    rho = Fr(1, 240 * M ** k)
    g = f - HALF
    ms = [0]
    if kind == "p0":
        x = 1 / (2 * g)
        p0 = largest_even_below(x)
        require(p0 >= 4, "plan p0 too small")
        d = 1 - 2 * p0 * g
        require(0 < d <= 4 * g, "plan p0: d out of range")
        j = land(Fr(2), d, rho)
        ms += [2, p0 // 2, j]
    else:
        m1, m2 = spec["p0f"]
        d = 1 - 2 * m1 * m2 * g
        require(d > 0, "plan: first block not admissible")
        if kind == "j0":
            j = land(Fr(2), d, rho)
        else:
            j = spec["j0"]
        ms += [m1, m2, j]
    u = 2 - ms[3] * (1 - 2 * ms[1] * ms[2] * g)
    rdiv = spec.get("rdiv", 0)
    for r in range(1, k + 1):
        c = carry_causal(ms, r)
        if r < rdiv:
            b, p1, p2, j = spec["blocks"][r - 1]
        elif r == rdiv:
            if kind == "b":
                require(u > 0, "plan b: incoming residual not positive")
                b = floor(1 / u) + 1
                v = b * u - 1
                p = largest_even_below(1 / v)
                h = 1 - p * v
                j = land(Fr(c), h, rho)
                p1, p2 = 2, p // 2
            elif kind == "p+":
                b = spec["b"]
                v = b * u - 1
                require(v > 0, "plan p+: v not positive")
                p = largest_even_below(1 / v)
                h = 1 - p * v
                j = land(Fr(c), h, rho)
                p1, p2 = 2, p // 2
            elif kind == "p-":
                b = spec["b"]
                v = b * u - 1
                require(v < 0 and c >= 3, "plan p-: need v<0 and c>=3")
                j = c - 1
                av = -v
                p_est = Fr(4, 5) / ((c - 1) * av)
                base_p = 2 * (floor(p_est) // 2)
                p = None
                for cand in range(base_p - 8, base_p + 10, 2):
                    if cand >= 4 and abs(1 - (c - 1) * cand * av - ONE5) < rho:
                        p = cand
                        break
                require(p is not None, "plan p-: no even p reaches J_k")
                p1, p2 = 2, p // 2
            elif kind == "j":
                b = spec["b"]
                p1, p2 = spec["p"]
                h = 1 - p1 * p2 * (b * u - 1)
                require(h > 0, "plan j: h not positive")
                j = land(Fr(c), h, rho)
            else:
                raise RuntimeError("plan: unknown kind %s" % kind)
        else:
            b, p1, p2, j = 6, 2, 2, 5 * c - 1
        ms += [b, p1, p2, j]
        u = block_out(u, c, b, p1 * p2, j)
    return ms


def verify_chain(f, ms, k):
    """Re-verify a path from the multiplier list alone: true carries, ranges, G-avoidance, f identity."""
    require(len(ms) == 4 * k + 4, "verify: wrong chain length")
    for i in range(1, 4 * k + 4):
        require(ms[i] >= 2, "verify: multiplier < 2")
    g = f - HALF
    u = 2 - ms[3] * (1 - 2 * ms[1] * ms[2] * g)
    states = [u]
    carries = []
    for r in range(1, k + 1):
        c = carry_causal(ms, r)
        require(c == carry_full(ms, r), "verify: causal carry != full carry")
        require(1 <= c <= 4 * r + 2, "verify: carry out of range")
        carries.append(c)
        b, p1, p2, j = ms[4 * r], ms[4 * r + 1], ms[4 * r + 2], ms[4 * r + 3]
        u = block_out(u, c, b, p1 * p2, j)
        states.append(u)
    for s, u in enumerate(states, 1):
        require(0 < u < FIVE8, "verify: state u_%d not in (0,5/8)" % s)
        require(not in_G(u), "verify: state u_%d in G" % s)
    a3 = 2 * ms[1] * ms[2]
    a4 = a3 * ms[3]
    require(HALF + Fr(1, a3) - (2 - states[0]) / a4 == f, "verify: frequency identity fails")
    return states, carries


def section_a5():
    tests = []
    tests.append(("p0", "initial p_0 diverges (alpha=1/2)", {}, [0, 1, 2, 3, 4],
                  lambda N: HALF + Fr(3, 2 * N + 1)))
    tests.append(("j0", "initial j diverges (p_0=4, alpha=5/8)", {"p0f": (2, 2)}, [0, 1, 2, 3, 4],
                  lambda N: FIVE8 - Fr(1, N)))
    tests.append(("b", "later b diverges (u_1->0+)", {"p0f": (2, 2), "j0": 5, "rdiv": 1, "blocks": []},
                  [1, 2, 3, 4, 6], lambda N: Fr(23, 40) + Fr(1, N)))
    tests.append(("p+", "later p, v->0+ (b=3)", {"p0f": (2, 2), "j0": 5, "rdiv": 1, "blocks": [], "b": 3},
                  [1, 2, 3, 4], lambda N: Fr(7, 12) + Fr(1, N)))
    tests.append(("p-", "later p, v->0-, c_2=3 (b=2, j=c-1=2)",
                  {"p0f": (2, 2), "j0": 5, "rdiv": 2, "blocks": [(3, 2, 2, 2)], "b": 2},
                  [2, 3, 4], lambda N: Fr(1123, 1920) - Fr(1, N)))
    tests.append(("p-", "later p, v->0-, c_2=4 (b=2, j=c-1=3)",
                  {"p0f": (4, 2), "j0": 4, "rdiv": 2, "blocks": [(3, 2, 2, 2)], "b": 2},
                  [2, 3, 4], lambda N: Fr(1651, 3072) - Fr(1, N)))
    tests.append(("j", "later j diverges (b=3,p=4: h->0+)",
                  {"p0f": (2, 2), "j0": 5, "rdiv": 1, "blocks": [], "b": 3, "p": (2, 2)},
                  [1, 2, 3, 4], lambda N: Fr(281, 480) - Fr(1, N)))
    total = 0
    in_e1_checked = 0
    carry_pairs = set()
    for kind, label, spec, ks, fmaker in tests:
        count = 0
        for k in ks:
            M = M_of(k)
            N0 = 10 ** 6 * 240 * M ** k
            for tag in (0, 1, 7):
                N = N0 + tag
                f = fmaker(N)
                require(HALF < f < FIVE8, "A5 f outside I")
                ms = plan_chain(f, k, kind, spec)
                states, carries = verify_chain(f, ms, k)
                for r, c in enumerate(carries, 1):
                    carry_pairs.add((r, c))
                count += 1
                total += 1
                if kind != "p0" and k >= 1:
                    # a surviving path through u_{k+1} forces f outside E^(k) and hence outside E^(1)
                    require(not in_E1(f), "A5 constructed f lies in E^(1)")
                    in_e1_checked += 1
        print("[A5] %-2s %-44s k in %s: %d paths verified" % (kind, label, ks, count))
    # varying the divergent p never changes c_r (the carry of the block being steered)
    spec = tests[4][2]
    k = 3
    N = 10 ** 6 * 240 * M_of(k) ** k
    f = tests[4][4](N)
    ms = plan_chain(f, k, "p-", spec)
    c_r = carry_causal(ms, 2)
    n_alt = 0
    for p_alt in range(4, 61, 2):
        for j_alt in (2, 3, 4):
            m2 = list(ms)
            m2[4 * 2 + 1] = 2
            m2[4 * 2 + 2] = p_alt // 2
            m2[4 * 2 + 3] = j_alt
            require(carry_full(m2, 2) == c_r, "A5 c_2 changed with the steered p")
            n_alt += 1
    require(c_r == 3, "A5 steered carry c_2 should be 3 here")
    print("[A5] negative-v case: c_2 = %d is unchanged under %d alternative (p even in [4,60], j in {2,3,4}) "
          "at block 2 (the steered block): varying p does not alter the carry it is steered with" %
          (c_r, n_alt))
    print("[A5] %d surviving paths, every state in (0,5/8) minus G, carries used (r:c) %s; "
          "%d of them independently confirmed outside E^(1) by the exact level-1 criterion of B1  "
          "[Finite certificate for the Section 3 mechanism; the all-i statement is the Paper proof]" %
          (total, sorted(carry_pairs), in_e1_checked))


# ---------------------------------------------------------------------------------------
# PART 2: level-1 theory
# ---------------------------------------------------------------------------------------
# Gamma = {1/4} u [5/16,1/3] u [5/12,1/2]: the points of (0,5/8) with no admissible block at c = 1.

def in_gamma(u):
    return u == Fr(1, 4) or (Fr(5, 16) <= u <= Fr(1, 3)) or (Fr(5, 12) <= u <= HALF)


def zone_direct(u):
    """exists integer b >= 2 with 1 < b u < 5/4 (the u for which a level-1 block with c=1 exists)."""
    if not (0 < u < FIVE8):
        return False
    b = floor(1 / u) + 1
    if b < 2:
        return False
    return b * u < Fr(5, 4)


def zone_open(u):
    return 0 < u < FIVE8 and not in_gamma(u)


def zone_int(A, B):
    b0 = B // A + 1
    return 4 * (b0 * A - B) < B


def alive1(A, B):
    """u = A/B reduced, in the zone, B not | 24: exists (b,p,j') (c=1) with u_2 in (0,5/8) and den(u_2) not | 24."""
    Bp = B // gcd(B, 24)
    b = B // A + 1
    while True:
        z = b * A - B
        if 4 * z >= B:
            break
        pmin = B // (2 * z) + 1
        pmax = (B - 1) // z
        for p in range(max(4, pmin), pmax + 1):
            if not is_composite(p):
                continue
            H = B - p * z
            jlo = max(2, (3 * B) // (8 * H) + 1)
            jhi = (B - 1) // H
            if jlo > jhi:
                continue
            if (jlo * H) % Bp:
                return True
            if jhi >= jlo + 1 and ((jlo + 1) * H) % Bp:
                return True
        b += 1
    return False


BSTAR = 3744      # proven bound for a level-1 dead state (see dead_bound_constants)
BSCAN = 6160      # scan bound used by the exhaustive enumeration (strictly larger than BSTAR)


def case_stats(A, B, dead, st):
    """finite re-check of the case analysis that proves B <= BSTAR for dead states.

    u = A/B reduced, in the zone, B not | 24.  b0 = floor(B/A)+1, z0 = b0 A - B, g = gcd(B,24),
    B' = B/g.  Case I: 64 z0 < 5B (the p-window (11B/(16 z0), B/z0) has length > 4);
    Case IIa: otherwise and some composite p lies in the window; Case IIb: otherwise.
    """
    b0 = B // A + 1
    z0 = b0 * A - B
    g = gcd(B, 24)
    Bp = B // g
    require(1 <= z0 <= A and 4 * z0 < B, "case_stats: b0 not valid")
    if 64 * z0 < 5 * B:
        # two even p in the window: smallest even p with 16 z0 p > 11 B
        p = (11 * B) // (16 * z0) + 1
        if p % 2:
            p += 1
        require(p >= 4 and (p + 2) * z0 < B and 16 * z0 * p > 11 * B,
                "case_stats: Case I window lacks two even integers")
        st["I"] += 1
        if dead:
            require((2 * b0) % Bp == 0, "case_stats: dead in Case I but B' does not divide 2 b0")
            require(B <= 2 * g * (2 * g + 1), "case_stats: Case I bound violated")
        return
    require(b0 <= 13, "case_stats: Case II has b0 > 13")
    pmax = (B - 1) // z0
    require(pmax <= 12, "case_stats: Case II has p > 12")
    win = [p for p in range(4, pmax + 1) if is_composite(p) and 16 * z0 * p > 11 * B]
    if win:
        st["IIa"] += 1
        if dead:
            for p in win:
                require((p * b0) % Bp == 0, "case_stats: dead in IIa but B' does not divide p b0")
            require(B <= 24 * 12 * 13, "case_stats: IIa bound violated")
        return
    st["IIb"] += 1
    pe = pmax - (pmax % 2)            # largest even p with p z0 < B
    require(pe * z0 >= B - 2 * z0, "case_stats: IIb weak inequality p_e z0 >= B - 2 z0 fails")
    require(32 * z0 > 5 * B and pmax <= 6 and 6 * z0 >= B and pe == 4, "case_stats: IIb structure fails")
    H4 = B - 4 * z0
    require(16 * H4 >= 5 * B and 3 * H4 <= B and 16 * H4 > 3 * B and 2 * H4 < B,
            "case_stats: IIb child (b0,4,2) not admissible")
    if dead:
        require((192 * b0) % B == 0, "case_stats: dead in IIb but B does not divide 192 b0")
        require(B <= 192 * 13, "case_stats: IIb bound violated")


def enumerate_dead(Bmax, st=None):
    dead = []
    for B in range(2, Bmax + 1):
        if 24 % B == 0:
            continue
        for A in range(1, B):
            if 8 * A >= 5 * B:
                break
            if gcd(A, B) != 1:
                continue
            if not zone_int(A, B):
                continue
            isdead = not alive1(A, B)
            if isdead:
                dead.append(Fr(A, B))
            if st is not None:
                case_stats(A, B, isdead, st)
    return dead


G14 = [Fr(k, 24) for k in range(1, 15)]
DEAD = []
DEADSET = set()


def in_sigma(u):
    return (24 % u.denominator == 0) or in_gamma(u) or (u in DEADSET)


def in_E1(f, sig=None):
    """f in E^(1): every admissible first-block output u_1 = 2 - j d (d = 1 - p_0 (2f-1), p_0 < x composite)
    lies in Sigma = G u Gamma u DEAD_1."""
    if sig is None:
        sig = in_sigma
    x = 1 / (2 * f - 1)
    p0 = floor(x)
    while p0 >= 4:
        if p0 < x and is_composite(p0):
            d = 1 - Fr(p0) / x
            jmin = floor(Fr(11, 8) / d) + 1
            jmax = ceil(2 / d) - 1
            for j in range(jmin, jmax + 1):
                u = 2 - j * d
                if not (0 < u < FIVE8):
                    continue
                if not sig(u):
                    return False
        p0 -= 1
    return True


def sigma_ref(u):
    """reference membership test that does not use the stored DEAD list."""
    if 24 % u.denominator == 0 or in_gamma(u):
        return True
    return not alive1(u.numerator, u.denominator)


# ---------------------------------------------------------------------------------------
# w24 / neon imports
# ---------------------------------------------------------------------------------------

_W24 = None


def w24():
    global _W24
    if _W24 is None:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "phase48_w2_b_lambert_deep_sonnet.py")
        spec = importlib.util.spec_from_file_location("phase48_w2_b_lambert_deep_sonnet", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _W24 = mod
    return _W24


def section_a6():
    m = w24()
    # (1) children() enforces 0 < U' < 5/8 at every visited state; (2) is_good first, then den | 24,
    # then the budget; (3) a state at level D+1 is 'U' unless good or den | 24; (4) z = 0 and z < 0 with
    # c <= 2 admit no child in (0,5/8).  Check (4) and the level-1 equivalence on all reduced u with B <= 120.
    n = 0
    n_zone = 0
    n_dead = 0
    for B in range(2, 121):
        for A in range(1, B):
            if gcd(A, B) != 1 or 8 * A >= 5 * B:
                continue
            u = Fr(A, B)
            kids = m.children(A, B, 1, 0, 2)
            require((len(kids) > 0) == zone_direct(u),
                    "A6 children() nonempty != zone at %s" % fstr(u))
            require(zone_direct(u) == (zone_int(A, B)), "A6 zone_int != zone_direct at %s" % fstr(u))
            require(zone_direct(u) == (not in_gamma(u)), "A6 zone != complement of Gamma at %s" % fstr(u))
            for (_t, Cn, Bn, _Y, _a) in kids:
                child = Fr(Cn, Bn)
                require(0 < child < FIVE8, "A6 child out of (0,5/8)")
            n += 1
            if 24 % B == 0 or not kids:
                continue
            n_zone += 1
            eng_alive = m.is_good(A, B) or any(24 % Bn != 0 for (_t, Cn, Bn, _Y, _a) in kids)
            require(eng_alive == alive1(A, B), "A6 alive1 != engine at %s" % fstr(u))
            if not eng_alive:
                n_dead += 1
    # universal good states are fixed points of a c = 1 block (b, p, j) = ((B+q)/A, (B-1)/q, B-A) with
    # z = q, H = 1: the state is its own child, so it lies in neither Gamma nor DEAD_1 nor G (R-C finding 5)
    n_good = 0
    for B in range(5, 401):
        for A in range(1, B):
            if gcd(A, B) != 1 or 8 * A >= 5 * B or not m.is_good(A, B):
                continue
            u = Fr(A, B)
            ok = False
            for q in range(1, B):
                if (B - 1) % q or (B + q) % A:
                    continue
                b = (B + q) // A
                p = (B - 1) // q
                if b < 2 or p < 4 or not is_composite(p):
                    continue
                z = b * A - B
                H = B - p * z
                require(z == q and H == 1, "A6 good-state block has z != q or H != 1 at %s" % fstr(u))
                require(block_out(u, 1, b, p, B - A) == u, "A6 good state is not a c=1 fixed point at %s" % fstr(u))
                ok = True
                break
            require(ok, "A6 is_good without a fixed-point block at %s" % fstr(u))
            require(zone_open(u) and 24 % B != 0 and u not in DEADSET and not in_gamma(u),
                    "A6 good state lies in Gamma, DEAD_1 or G at %s" % fstr(u))
            n_good += 1
    require(n_good > 0, "A6 no good states found")
    print("[A6] universal good states (B <= 400, %d found) are exactly fixed points of a c=1 block "
          "(b,p,j) = ((B+q)/A, (B-1)/q, B-A) with z = q, H = 1: each is its own non-grid child, so it lies "
          "in none of G, Gamma, DEAD_1; hence Sigma = G u Gamma u DEAD_1 is exactly the set of level-1 "
          "states with engine status E  [Paper proof; Finite certificate]" % n_good)
    # the engine's carry (ruler law on the accumulated class Y) equals the independent word-recursion carry
    rng = Lcg(77031)
    pick = [2, 2, 2, 3, 4, 5, 6, 7]
    n_c = 0
    n_skip = 0
    classes = {}
    for r in range(1, 15):
        for _ in range(14):
            ms = [0] + [pick[rng.below(len(pick))] for _ in range(4 * r + 3)]
            ours = carry_causal(ms, r)
            if ours > 50:
                n_skip += 1
                continue
            a = 2
            Y = 0
            for i in range(1, 4 * r):
                a = a * ms[i]
                Y = m.add_Y(Y, a)
            theirs = m.c_of(r, Y)
            require(theirs == ours, "A6 engine c_of != word-recursion carry (r=%d)" % r)
            classes[r % 4] = max(classes.get(r % 4, 0), ours)
            n_c += 1
    require(n_c > 100, "A6 too few carry comparisons")
    print("[A6] engine carry c_of(r, Y) (Y accumulated from the multipliers m_1..m_{4r-1} exactly as "
          "children()/initial_children() do) equals the independent word-recursion carry on %d random "
          "chains, r <= 14 (%d skipped: carry above the engine's 2^64 resolution); largest carry seen by "
          "r mod 4: %s  [Finite certificate]" % (n_c, n_skip, sorted(classes.items())))
    # engine status on level-1 states with D=1 equals this script's criterion (engine classify below in B4)
    print("[A6] Phase 48 engine semantics vs Appendix A: on all %d reduced u in (0,5/8) with B<=120 "
          "(%d in the zone with B not | 24, %d level-1 dead): children() nonempty <=> some b has 1<bu<5/4 "
          "<=> u outside Gamma={1/4} u [5/16,1/3] u [5/12,1/2]; every child lies in (0,5/8); the engine's "
          "alive/dead status equals alive1 (is_good, then den|24, then budget, nothing else prunes)  "
          "[Finite certificate]" % (n, n_zone, n_dead))


# ---------------------------------------------------------------------------------------
# B1 dead states
# ---------------------------------------------------------------------------------------

def check_lemma1():
    """Lemma 1: child (b,p) with H < 5B/16 has two consecutive j'; all its u_2 in G  <=>  B' | p b."""
    n = 0
    for B in range(5, 301):
        if 24 % B == 0:
            continue
        Bp = B // gcd(B, 24)
        for A in range(1, B):
            if 8 * A >= 5 * B or gcd(A, B) != 1 or not zone_int(A, B):
                continue
            b = B // A + 1
            while True:
                z = b * A - B
                if 4 * z >= B:
                    break
                for p in range(4, (B - 1) // z + 1):
                    if not is_composite(p):
                        continue
                    H = B - p * z
                    if 16 * H >= 5 * B or 2 * H >= B:
                        continue
                    jlo = max(2, (3 * B) // (8 * H) + 1)
                    jhi = (B - 1) // H
                    require(jhi >= jlo + 1, "Lemma 1: fewer than two consecutive j'")
                    all_g = all((j * H) % Bp == 0 for j in range(jlo, jhi + 1))
                    require(all_g == ((p * b) % Bp == 0), "Lemma 1 equivalence fails")
                    n += 1
                b += 1
    return n


def dead_bound_constants():
    """the three case bounds of the Paper proof that a level-1 dead state has B <= BSTAR."""
    case1 = 0
    for g in (1, 2, 3, 4, 6, 8, 12, 24):
        case1 = max(case1, 2 * g * (2 * g + 1), 4 * g * g)      # Case I:  B <= 2g(2g+1)  (g | 24)
    case2a = 24 * 12 * 13                                        # Case IIa: B <= 24 p b0, p<=12, b0<=13
    case2b = 192 * 13                                            # Case IIb: B | 192 b0, b0 <= 13
    return case1, case2a, case2b, max(case1, case2a, case2b)


def section_b1():
    global DEAD, DEADSET
    n_l1 = check_lemma1()
    c1, c2a, c2b, bstar = dead_bound_constants()
    require(bstar == BSTAR, "B1 bound constant changed")
    st = {"I": 0, "IIa": 0, "IIb": 0}
    allfound = enumerate_dead(BSCAN, st)
    DEAD = [u for u in allfound if u.denominator <= BSTAR]
    DEADSET = set(DEAD)
    require(len(DEAD) == len(allfound), "B1 dead state beyond the proven bound")
    require(len(DEAD) == 55, "B1 expected 55 dead states, got %d" % len(DEAD))
    mb = max(u.denominator for u in DEAD)
    require(mb == 576, "B1 largest dead denominator changed")
    for u in DEAD:
        require(zone_open(u) and 24 % u.denominator != 0, "B1 dead state not in zone or in G")
    print("[B1] level-1 (c_1 = 1) dead states DEAD_1 = reduced u in the zone, den not | 24, every child in G.")
    print("[B1] Lemma 1 (two consecutive j' => dead iff B' | p b, B' = B/gcd(B,24)) checked on %d (u,b,p); "
          "Paper proof bound: dead => B <= max(Case I %d, Case IIa %d, Case IIb %d) = %d" %
          (n_l1, c1, c2a, c2b, bstar))
    print("[B1] case analysis re-checked on every zone state with B <= %d: Case I %d, Case IIa %d, Case IIb %d "
          "states; all structural claims and dead-state divisibility consequences hold" %
          (BSCAN, st["I"], st["IIa"], st["IIb"]))
    print("[B1] exhaustive enumeration B <= %d (proven cutoff %d): |DEAD_1| = %d, largest denominator %d, "
          "none with %d < B <= %d  [Paper proof (bound) + Finite certificate (list)]" %
          (BSCAN, BSTAR, len(DEAD), mb, BSTAR, BSCAN))
    print("[B1] DEAD_1 = %s" % flist(DEAD))


# ---------------------------------------------------------------------------------------
# B2 / B3 structural reduction and the exact set
# ---------------------------------------------------------------------------------------

def structure():
    F = sorted(set(g for g in G14 if zone_open(g)) | set(DEAD))
    Flow = [u for u in F if u < Fr(1, 4)]
    S = set(Flow)
    L = 1
    for i, u in enumerate(Flow):
        for v in Flow[i + 1:]:
            d = v - u
            n = 2
            w = v + d
            while w in S:
                n += 1
                w += d
            if n > L:
                L = n
    X0 = 8 * (L + 1)
    return F, Flow, L, X0


def candidate_set(F, Flow, X0):
    cands = set()
    dF = sorted(set(v - u for u in Flow for v in Flow if v > u and v - u < Fr(1, 8)))
    c1 = set()
    for p0 in range(4, X0):
        if not is_composite(p0):
            continue
        for d in dF:
            f = HALF + (1 - d) / (2 * p0)
            if HALF < f < FIVE8:
                c1.add(f)
    cvals = set(F) | {Fr(1, 4), Fr(5, 16), Fr(1, 3), Fr(5, 12), HALF, FIVE8, Fr(0)}
    c2 = set()
    for p0 in range(4, 16):
        if not is_composite(p0):
            continue
        for j in range(2, 16):
            for c in cvals:
                f = HALF + (c + j - 2) / (2 * j * p0)
                if HALF < f < FIVE8:
                    c2.add(f)
        for f in (HALF + Fr(1, 2 * p0), HALF + Fr(7, 16 * p0)):
            if HALF < f < FIVE8:
                c2.add(f)
    cands = c1 | c2
    return c1, c2, cands, dF


def piece_check(F, c2):
    """the 'no open piece without a zone output' consistency check on x <= 16 (K has no interior).

    Two point sets are distinguished (R-C review, finding 3):
      zone cut points  -- x = p0, d = 1/8 and the preimages of the zone endpoints {0, 1/4, 5/16, 1/3,
                          5/12, 1/2, 5/8}: these partition [17/32, 5/8] into open pieces on which the
                          zone class of every output is constant;
      F preimages      -- the points where an output equals a point of the finite set F: they can fall
                          INSIDE an open piece and are added to the candidate set C2, not to the partition.
    """
    comps = [p for p in range(4, 16) if is_composite(p)]
    crit = [Fr(0), Fr(1, 4), Fr(5, 16), Fr(1, 3), Fr(5, 12), HALF, FIVE8]
    bps = set([Fr(17, 32), FIVE8])
    for p0 in comps:
        bps.add(HALF + Fr(1, 2 * p0))
        bps.add(HALF + Fr(7, 16 * p0))
        for j in range(2, 16):
            for c in crit:
                bps.add(HALF + (c + j - 2) / (2 * j * p0))
    pts = sorted(f for f in bps if Fr(17, 32) <= f <= FIVE8)
    n_checked = 0
    n_outside = 0
    for a, b in zip(pts, pts[1:]):
        m = (a + b) / 2
        x = 1 / (2 * m - 1)
        bad = False
        for p0 in comps:
            if p0 < x and (1 - Fr(p0) / x) < Fr(1, 8):
                bad = True
        if bad:
            n_outside += 1
            continue
        found = False
        for p0 in comps:
            if p0 >= x:
                continue
            d = 1 - Fr(p0) / x
            for j in range(2, 16):
                u = 2 - j * d
                if zone_open(u):
                    found = True
        require(found, "piece check: open piece without a zone output near %s" % fstr(m))
        n_checked += 1
    pre = set()
    for p0 in comps:
        for j in range(2, 16):
            for c in F:
                f = HALF + (c + j - 2) / (2 * j * p0)
                if Fr(17, 32) <= f <= FIVE8:
                    pre.add(f)
    union = set(pts) | pre
    for f in union:
        if f < FIVE8:
            require(f in c2, "piece check: cut point or F preimage %s missing from C2" % fstr(f))
    return len(pts), n_checked, n_outside, len(pre), len(union)


def build_roster95():
    m = w24()
    rs = set()
    for s in m.EXPECTED_LE200 + m.WAVE1_LARGE + m.NEW_EXCLUSIONS:
        a, b = m.parse(s)
        rs.add(Fr(a, b))
    for m3, lst in ((6, m.WINDOW_DEAD_6), (7, m.WINDOW_DEAD_7)):
        for s in lst:
            a, b = m.parse(s)
            rs.add(m.window_f(m3, Fr(a, b)))
    return rs


def section_b2_b3(full):
    F, Flow, L, X0 = structure()
    require(len(F) == 64 and len(Flow) == 28, "B2 sizes changed")
    require(L == 8 and X0 == 72, "B2 AP length / X0 changed")
    c1, c2, cands, dF = candidate_set(F, Flow, X0)
    np_, nchk, nout, npre, nunion = piece_check(F, c2)
    E1 = sorted(f for f in cands if HALF < f < FIVE8 and in_E1(f))
    qmax_cand = max(f.denominator for f in cands if HALF < f < FIVE8)
    xmax = max(1 / (2 * f - 1) for f in E1)
    print("[B2] F = (G u DEAD_1) inside the zone: |F| = %d; F_low = F cap (0,1/4): |F_low| = %d; longest "
          "arithmetic progression inside F_low: L = %d  =>  Paper proof: every f in E^(1) has x = 1/(2f-1) <= "
          "X0 = 8(L+1) = %d (f >= 1/2 + 1/%d)" % (len(F), len(Flow), L, X0, 2 * X0))
    print("[B3] candidate set: C1 (a composite p_0 < x with d < 1/8; d in the %d differences of F_low) has %d "
          "members, C2 (x <= 16, bounded outputs, u in F or a Gamma end) has %d, union %d, all with q <= "
          "Q_1 = %d  [Paper proof of completeness; Finite certificate of the list]" %
          (len(dF), len(c1), len(c2), len(cands), qmax_cand))
    print("[B3] piece check on x<=16: %d zone cut points in [17/32, 5/8] (x = p_0, d = 1/8, preimages of the zone "
          "endpoints) give %d open pieces: %d inside R_ii each contain a zone output, %d outside R_ii "
          "(some composite p_0<x has d<1/8)  [Finite certificate]" % (np_, np_ - 1, nchk, nout))
    print("[B3] adding the preimages of the finite set F (%d points in [17/32, 5/8]) gives %d distinct "
          "points in the closed interval; every one below 5/8 is a member of C2 (the endpoint 5/8 is external)  "
          "[Finite certificate]" % (npre, nunion))
    print("[B3] E^(1) = %d rationals (exact, all denominators); largest denominator %d; max x = %s" %
          (len(E1), max(f.denominator for f in E1), fstr(xmax)))
    print("[B3] E^(1) = %s" % flist(E1))
    return E1, cands


def section_b4(E1, full):
    m = w24()
    E1set = set(E1)
    # (1) brute force over every reduced f with q <= QBF (uses the stored DEAD_1)
    qbf = 10000 if full else 3000
    bf = []
    for q in range(2, qbf + 1):
        for P in range(q // 2 + 1, (5 * q + 7) // 8 + 1):
            if gcd(P, q) != 1 or 2 * P <= q or 8 * P >= 5 * q:
                continue
            if in_E1(Fr(P, q)):
                bf.append(Fr(P, q))
    cand_le = [f for f in E1 if f.denominator <= qbf]
    require(sorted(bf) == sorted(cand_le), "B4 brute force != candidate-derived E^(1) for q<=%d" % qbf)
    print("[B4] brute force over ALL reduced f with q <= %d (%d members) equals the candidate-derived set "
          "restricted to q <= %d  [Finite certificate]" % (qbf, len(bf), qbf))
    if full:
        def smooth(n):
            for p in (2, 3, 5, 7, 11, 13):
                while n % p == 0:
                    n //= p
            return n == 1
        extra = []
        for q in range(qbf + 1, 140001):
            if not smooth(q):
                continue
            for P in range(q // 2 + 1, (5 * q + 7) // 8 + 1):
                if gcd(P, q) != 1 or 2 * P <= q or 8 * P >= 5 * q:
                    continue
                if in_E1(Fr(P, q)):
                    extra.append(Fr(P, q))
        cand_ex = [f for f in E1 if qbf < f.denominator <= 140000]
        require(sorted(extra) == sorted(cand_ex), "B4 13-smooth sweep != candidate-derived set")
        print("[B4] (--full) 13-smooth q in (%d, 140000] (restricted sweep, NOT all q): %d members, equal to "
              "the candidate-derived set restricted to that range  [Finite certificate]" % (qbf, len(extra)))
    # (2) independent reference membership (alive1, no stored list) for q <= 500
    ref = []
    for q in range(2, 501):
        for P in range(q // 2 + 1, (5 * q + 7) // 8 + 1):
            if gcd(P, q) != 1 or 2 * P <= q or 8 * P >= 5 * q:
                continue
            if in_E1(Fr(P, q), sig=sigma_ref):
                ref.append(Fr(P, q))
    require(sorted(ref) == sorted(f for f in E1 if f.denominator <= 500), "B4 reference sigma disagrees")
    print("[B4] reference run with alive1 in place of the stored list (all q <= 500, %d members): identical  "
          "[Finite certificate]" % len(ref))
    # (3) the Phase 48 engine at budget 1 on q <= 300, and on all members of E1
    inc, exc, und = m.partition(1, 2, 300)
    exc_f = sorted(Fr(P, q) for (P, q) in exc)
    require(exc_f == sorted(f for f in E1 if f.denominator <= 300), "B4 Phase 48 engine (budget 1) disagrees (q<=300)")
    print("[B4] Phase 48 engine, budget 1, all q <= 300: Included %d / Excluded %d / Undecided(alive) %d; the %d "
          "Excluded are exactly E^(1) cap {q<=300}  [Finite certificate; second implementation]" %
          (inc, len(exc), len(und), len(exc)))
    eng1 = 0
    eng0 = []
    for f in E1:
        P, q = f.numerator, f.denominator
        require(m.Engine(1).classify(P, q) == "E", "B4 engine budget 1 does not exclude %s" % fstr(f))
        eng1 += 1
        if m.Engine(0).classify(P, q) == "E":
            eng0.append(f)
    require(len(eng0) == 12, "B4 expected 12 budget-0 members, got %d" % len(eng0))
    print("[B4] Phase 48 engine certifies all %d members of E^(1) at budget 1; exactly %d (the first-block "
          "barrier E^(0)) already at budget 0, %d genuinely need budget 1  [Finite certificate]" %
          (eng1, len(eng0), eng1 - len(eng0)))
    # (4) roster comparison
    roster = build_roster95()
    require(len(roster) == 95, "B4 Phase 48 roster size %d != 95" % len(roster))
    rost1 = sorted(f for f in roster if m.Engine(1).classify(f.numerator, f.denominator) == "E")
    new = sorted(set(E1) - roster)
    require(sorted(set(rost1) | set(new)) == E1, "B4 E^(1) != (roster budget<=1) u new")
    require(len(rost1) == 67 and len(new) == 4, "B4 roster/new counts changed: %d %d" % (len(rost1), len(new)))
    print("[B4] Phase 48 roster (95): %d have budget <= 1 and all lie in E^(1); E^(1) contains %d rationals "
          "NOT in the roster: %s" % (len(rost1), len(new), flist(new)))
    for f in new:
        require(m.Engine(2).classify(f.numerator, f.denominator) == "E", "B4 new exclusion not stable at D=2")
    # grid-free termination of the four new exclusions (independent corroboration reported by R-C):
    # every initial block has p_0 = 4 with the single split (2, 2), so m_1 = 2 and c_1 = 1, c_2 = 3, c_3 = 1;
    # expand levels 1..3 with the Phase 48 `children` and NO grid (den | 24) pruning and no is_good test
    rng = Lcg(5150)
    n_c2 = 0
    for m2 in range(2, 8):
        for m3 in range(2, 8):
            for _ in range(12):
                ms = [0, 2, m2, m3] + [2 + rng.below(3) for _ in range(10)]
                require(carry_causal(ms, 2) == 3, "B4 c_2 != 3 although m_1 = 2")
                require(carry_causal(ms, 1) == 1 and carry_causal(ms, 3) == 1, "B4 c_1, c_3 != 1")
                n_c2 += 1
    for f in new:
        ic = m.initial_children(f.numerator, f.denominator)
        require(all(t[0][0] == 2 and t[0][1] == 2 for t in ic) and len(ic) > 0,
                "B4 new exclusion has an initial split other than (2,2)")
        cur = set(Fr(t[1], t[2]) for t in ic)
        trail = []
        for c in (1, 3, 1):
            nxt = set()
            for u in cur:
                for kid in m.children(u.numerator, u.denominator, c, 0, 2):
                    nxt.add(Fr(kid[1], kid[2]))
            trail.append(sorted(nxt))
            cur = nxt
        require(len(cur) == 0, "B4 grid-free frontier of %s is not empty at U_16" % fstr(f))
        print("[B4] grid-free tree of %s (initial (2,2); c = 1,3,1; no grid pruning): u2 in %s; u3 in %s; "
              "u4 = U_16: empty" % (fstr(f), flist(trail[0]), flist(trail[1])))
    print("[B4] c_2 = 3 and c_1 = c_3 = 1 verified on %d chains with m_1 = 2 (all m_2, m_3 in [2,7]); each of the "
          "four new exclusions dies by U_16 without any use of the den|24 leaf rule, using only positivity at "
          "levels 1..4 (kernel-verified)  [Finite certificate; replay credited to the R-C review, rerun here "
          "with the Phase 48 children()]" % n_c2)
    others = sorted(roster - set(E1))
    require(len(others) == 28, "B4 expected 28 roster members outside E^(1)")
    n_b2 = sum(1 for f in others if m.Engine(2).classify(f.numerator, f.denominator) == "E")
    n_b3 = sum(1 for f in others if m.Engine(3).classify(f.numerator, f.denominator) == "E")
    require(n_b3 == 28, "B4 a roster member outside E^(1) is not excluded at budget 3")
    print("[B4] the %d roster members outside E^(1) have budget >= 2 (E^(1) is exact); the Phase 48 engine "
          "certifies %d of them at budget 2 and all %d at budget 3; largest denominator %d  "
          "[Finite certificate]" % (len(others), n_b2, n_b3, max(f.denominator for f in others)))
    # (5) independent Neon classifier
    neon = m.neon_module()
    ne = 0
    nu = 0
    for f in E1:
        res = neon.classify_rational_sound(f, max_depth=3)
        require(res[0] != "INCLUDED", "B4 Neon classifies %s as INCLUDED" % fstr(f))
        if res[0] == "EXCLUDED":
            ne += 1
        else:
            nu += 1
    for f in new:
        res = neon.classify_rational_sound(f, max_depth=3)
        require(res[0] == "EXCLUDED", "B4 Neon does not exclude new member %s" % fstr(f))
    print("[B4] independent Neon classifier (depth <= 3): never INCLUDED on E^(1); EXCLUDED for %d of %d "
          "(%d need more depth than Neon allows); EXCLUDED for all %d new members  [Finite certificate; "
          "second implementation]" % (ne, len(E1), nu, len(new)))
    # (6) budget-profile and denominator structure
    odd_parts = {}
    for f in E1:
        q = f.denominator
        while q % 2 == 0:
            q //= 2
        odd_parts[q] = odd_parts.get(q, 0) + 1
    print("[B4] odd parts of the denominators of E^(1) (odd part -> count): %s" % sorted(odd_parts.items()))
    return new


# ---------------------------------------------------------------------------------------

def main():
    full = "--full" in sys.argv[1:]
    section_a1()
    section_a2()
    section_a3()
    section_a4()
    section_b1()           # sets DEAD / DEADSET (needed by in_E1 used inside A5)
    section_a5()
    section_a6()
    E1, cands = section_b2_b3(full)
    new = section_b4(E1, full)
    print("[SCOPE] A1-A6: Finite certificates for the exact identities, carry causality, horizon numbering "
          "and Section 3 mechanism; the proof of Appendix A (all i, all singular types) is Paper proof; "
          "inputs: Lean-supported for k<=3, Phase 48 paper-proof horizon for 4<=k<=424.  B1-B4: the "
          "reduction E^(1) subset (explicit finite set) is Paper proof, the 55 dead states and the 71 "
          "members of E^(1) are Finite certificates of the Phase 48 engine semantics (exclusion at budget 1 "
          "= every admissible 2-path meets G or has no child).  Cross-model review is not independent "
          "human peer review; no finite digit statistic is used.")
    print("ALL PHASE 49 LANE C CHECKS PASSED (exact int/Fraction only, zero floats, explicit raise checks).")


if __name__ == "__main__":
    main()
