"""Phase 47 Wave 1 Lane D — Exact arithmetic verifier (zero floats, zero asserts).

Verifies:
  S1: Exact rational enclosures for GF-365 constants (rho, sigma) and
      factorial-series grid-concentration bounds for z = sum_{j>=2} 6^{-j!}.
  S2: Exact finite-model checks for Part 1 (Perron-Frobenius floor jump without
      cyclic closure, singular cyclic orbits splitting across residue classes
      mod t, non-periodic subset counterexample, and cleared-window rational
      checks for y = alpha_{3,5}/7 + sum_{j>=2} 6^{-j!}).
  S3: Exact big-integer verification of the 2-adic ruler law
      t_k = v_2(w_k + 1) = v_2(k + 1 + Omega(m)), Omega(m) = 4 (mod 16), and
      strict lookahead causality 2^{8s-4} >= 8s + 4.
  S4: Exact rational verification of the two-block covering inequalities for
      c = 1, c = 2, and all c >= 3, plus the sharp U_8 > 7/(10 m_8) lower bound.
  S5: Constructive exact-field realizations of golden-ratio inverse (sqrt(5)-1)/2
      and 1/sqrt(3), exact rational fixed-point realizations (3/5, 11/20, 29/50,
      41/80, 61/112), and exhaustive exclusion certificates for 9/16, 7/12, 19/32.
  S6: Part 2 negative controls (boundary witness for 7/12 and negative tail block
      at large c_r).
"""

from fractions import Fraction
import math
import sys


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"CHECK FAILED: {msg}")


def v2(n):
    require(n > 0, f"v2 requires positive integer, got {n}")
    c = 0
    while (n & 1) == 0:
        n >>= 1
        c += 1
    return c


def factor_composite(p):
    if p < 4:
        return None
    for d in range(2, math.isqrt(p) + 1):
        if p % d == 0:
            return (d, p // d)
    return None


def is_composite(n):
    return factor_composite(n) is not None


class Quad:
    """Exact arithmetic in Q(sqrt(D)) for nonsquare integer D > 1."""

    def __init__(self, a, b, D):
        self.a = Fraction(a)
        self.b = Fraction(b)
        self.D = D

    def __add__(self, other):
        if isinstance(other, (int, Fraction)):
            return Quad(self.a + other, self.b, self.D)
        require(self.D == other.D, "Quad field mismatch")
        return Quad(self.a + other.a, self.b + other.b, self.D)

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        if isinstance(other, (int, Fraction)):
            return Quad(self.a - other, self.b, self.D)
        require(self.D == other.D, "Quad field mismatch")
        return Quad(self.a - other.a, self.b - other.b, self.D)

    def __rsub__(self, other):
        if isinstance(other, (int, Fraction)):
            return Quad(other - self.a, -self.b, self.D)
        require(self.D == other.D, "Quad field mismatch")
        return Quad(other.a - self.a, other.b - self.b, self.D)

    def __mul__(self, other):
        if isinstance(other, (int, Fraction)):
            return Quad(self.a * other, self.b * other, self.D)
        require(self.D == other.D, "Quad field mismatch")
        return Quad(
            self.a * other.a + self.b * other.b * self.D,
            self.a * other.b + self.b * other.a,
            self.D,
        )

    def __rmul__(self, other):
        return self.__mul__(other)

    def __truediv__(self, other):
        require(isinstance(other, (int, Fraction)), "Quad div supports rational only")
        return Quad(self.a / other, self.b / other, self.D)

    def gt_rat(self, r):
        x = self.a - Fraction(r)
        y = self.b
        if y == 0:
            return x > 0
        if x >= 0 and y > 0:
            return True
        if x <= 0 and y < 0:
            return False
        if y > 0:
            return y * y * self.D > x * x
        return x * x > y * y * self.D

    def lt_rat(self, r):
        return ((-1) * self).gt_rat(-Fraction(r))

    def inv_floor_int(self):
        """Largest integer strictly below 1/self (equals floor(1/self) for irrational self > 0)."""
        require(self.gt_rat(0), "inv_floor_int requires positive Quad")
        require(self.b != 0, "inv_floor_int requires irrational Quad (nonzero sqrt(D) part)")
        lo, hi = 0, 1
        while (hi * self).lt_rat(1):
            hi *= 2
        while lo + 1 < hi:
            mid = (lo + hi) // 2
            if (mid * self).lt_rat(1):
                lo = mid
            else:
                hi = mid
        return lo


def section_s1():
    """GF-365 rational bounds and factorial-series grid concentration."""
    # Exact integer-power certification of rho = 1 - (5/4) log_6(2):
    #   rho > p/q <=> (5/4) log_6(2) < 1 - p/q <=> 2^{5q} < 6^{4(q - p)}
    #   rho < p/q <=> 2^{5q} > 6^{4(q - p)}
    require(2**5 < 6**2, "2^5 < 6^2 => rho > 1/2")
    # Certify 516/1000 < rho < 517/1000:
    #   4*(1000 - 516) = 1936, 4*(1000 - 517) = 1932; 5*1000 = 5000
    require(2**5000 < 6**1936, "rho > 516/1000")
    require(2**5000 > 6**1932, "rho < 517/1000")

    # Exact integer-power certification of sigma = 1 - (1/4) log_3(2):
    #   sigma > p/q <=> 2^q < 3^{4(q - p)}
    require(2**3 < 3**2, "2^3 < 3^2 => sigma > 5/6")
    # Certify 842/1000 < sigma < 843/1000:
    #   4*(1000 - 842) = 632, 4*(1000 - 843) = 628
    require(2**1000 < 3**632, "sigma > 842/1000")
    require(2**1000 > 3**628, "sigma < 843/1000")

    # Factorial growth j! >= 2^{j-1} for j >= 1, and j! >= 2^j for j >= 4
    fact = 1
    for j in range(1, 31):
        fact *= j
        require(fact >= (1 << (j - 1)), f"{j}! >= 2^{j-1}")
        if j >= 4:
            require(fact >= (1 << j), f"{j}! >= 2^{j}")

    # Exact tail check for z = sum_{j>=2} 6^{-j!} on shifts n in [0, 120]
    # Factorials <= 720: 2, 6, 24, 120, 720
    facts = [math.factorial(j) for j in range(2, 8)]  # 2, 6, 24, 120, 720, 5040
    for R in [1, 2, 4, 6, 10]:
        for n in range(0, 121):
            hits = [e for e in facts if n < e <= n + R]
            if not hits:
                # Next factorial e_next > n + R
                e_next = min(e for e in facts if e > n)
                require(e_next >= n + R + 1, "e_next bound")
                # Exact upper bound on {6^n z}:
                # sum_{e >= e_next} 6^{n - e} <= 6^{n - e_next} * sum_{m>=0} 6^{-m}
                # = (6/5) * 6^{n - e_next} <= (6/5) * 6^{-(R+1)} = 1 / (5 * 6^R)
                upper = Fraction(6, 5) * Fraction(1, 6 ** (e_next - n))
                bound = Fraction(1, 5 * (6**R))
                require(upper <= bound < Fraction(1, 6**R), f"tail bound n={n},R={R}")

    # Exact exceptional shift counts B_N(z, 6^{-R}) <= R * E(N + R)
    for N in [100, 1000, 10000, 100000]:
        for R in [1, 3, 6, 10]:
            f_list = []
            j = 2
            while math.factorial(j) <= N + R:
                f_list.append(math.factorial(j))
                j += 1
            bad_set = set()
            for e in f_list:
                for n in range(max(0, e - R), min(N, e)):
                    bad_set.add(n)
            require(len(bad_set) <= R * len(f_list), f"B_N bound N={N},R={R}")
            require(len(f_list) <= N.bit_length() + 1, f"E(N+R) log bound N={N}")

    return "S1 PASS: rho in (516/1000, 517/1000), sigma in (842/1000, 843/1000), factorial concentration verified"


def section_s2():
    """Part 1 finite models, negative controls, and cleared-window checks."""
    # Negative Control 2: Perron-Frobenius one-step floor jump without cyclic closure
    # f_0(x) = 2 on [0, 1/2), 0 on [1/2, 1).
    # Sample exact piecewise-constant value on each interval [j/36, (j+1)/36):
    def f0_bin(num, den):
        # value of f_0 on [num/den, (num+1)/den), assuming 2 | den
        return Fraction(2) if 2 * num < den else Fraction(0)

    pf_vals = []
    for j in range(6):
        # (P_{T_6} f_0)(v) for v in [j/6, (j+1)/6) is (1/6) sum_{k=0}^5 f_0((v+k)/6)
        # where (v+k)/6 lies in [(6k+j)/36, (6k+j+1)/36)
        val = sum(f0_bin(6 * k + j, 36) for k in range(6)) / 6
        pf_vals.append(val)
    require(all(v == Fraction(1) for v in pf_vals), "P_{T_6} f_0 == 1 everywhere")
    # Average density (f_0 + P_{T_6} f_0)/2 has values 3/2 on [0,1/2) and 1/2 on [1/2,1)
    avg_vals = [(f0_bin(j, 6) + pf_vals[j]) / 2 for j in range(6)]
    require(min(avg_vals) == Fraction(1, 2), "average floor is 1/2")
    require(min(f0_bin(j, 6) for j in range(6)) == Fraction(0), "f_0 floor is 0")
    # Second pushforward P_{T_6}(1) == 1 != f_0
    require(Fraction(1) != f0_bin(0, 6), "cyclic closure fails for f_0")

    # Negative Control 3a: 1/7 = 0.050505..._6 (period 2 cyclic singular orbit)
    x0 = Fraction(1, 7)
    x1 = (6 * x0) % 1
    x2 = (6 * x1) % 1
    require(x1 == Fraction(6, 7) and x2 == x0, "1/7 has period 2 under T_6")
    d0 = int(6 * x0)
    d1 = int(6 * x1)
    require((d0, d1) == (0, 5), "1/7 base-6 digits are 0, 5")
    rho_test = Fraction(1, 2)
    # Full measure mu = rho*lambda + (1-rho)*(delta_{1/7} + delta_{6/7})/2
    full_d0 = rho_test / 6 + (1 - rho_test) / 2
    full_d5 = rho_test / 6 + (1 - rho_test) / 2
    even_d5 = rho_test / 6
    odd_d0 = rho_test / 6
    require(full_d0 == Fraction(1, 3) and full_d5 == Fraction(1, 3), "full digit 0,5 freq")
    require(even_d5 == Fraction(1, 12) and odd_d0 == Fraction(1, 12), "residue class drops to floor")

    # Negative Control 3b: 0.012345012345..._6 = 373/9331 (simply normal overall, constant mod 6!)
    num_012345 = sum(d * (6 ** (5 - d)) for d in range(6))
    z6 = Fraction(num_012345, 6**6 - 1)
    require(z6 == Fraction(373, 9331), "0.012345_6 == 373/9331")
    cur = z6
    digits = []
    for _ in range(6):
        dg = int(6 * cur)
        digits.append(dg)
        cur = 6 * cur - dg
    require(digits == [0, 1, 2, 3, 4, 5] and cur == z6, "exact 6-cycle digits 0..5")
    # For mu = rho*lambda + (1-rho)*mu_per, every digit has full frequency 1/6!
    for d in range(6):
        full_freq = rho_test / 6 + (1 - rho_test) * Fraction(1, 6)
        require(full_freq == Fraction(1, 6), f"simply normal full freq digit {d}")
        # On residue class a = 0, digit 0 has freq rho/6 + (1-rho), others have rho/6
        cls0_d = rho_test / 6 + (1 - rho_test if d == 0 else Fraction(0))
        if d == 0:
            require(cls0_d == Fraction(7, 12), "class 0 digit 0 boosted")
        else:
            require(cls0_d == Fraction(1, 12), f"class 0 digit {d} drops to floor")

    # Negative Control 1: Non-periodic subset S = union_{k>=0} [2^{2k+1}, 2^{2k+2})
    for K in [4, 6, 8]:
        N_even = 1 << (2 * K + 2)
        N_odd = 1 << (2 * K + 1)
        normal_even = sum(1 << (2 * k) for k in range(K + 1))  # [2^{2k}, 2^{2k+1})
        normal_odd = sum(1 << (2 * k) for k in range(K + 1))
        # Exact geometric sums: (4^{K+1} - 1)/3
        require(normal_even == (4 ** (K + 1) - 1) // 3, "exact normal count at 2^{2K+2}")
        require(Fraction(normal_even, N_even) < Fraction(1, 3), "approaches 1/3 from below")
        require(Fraction(normal_even, N_even) > Fraction(1, 3) - Fraction(1, N_even), "within 1/N of 1/3")
        require(Fraction(normal_odd, N_odd) > Fraction(2, 3) - Fraction(1, N_odd), "approaches 2/3")

    # Concrete cleared-window rational check for y = alpha_{3,5}/7 + sum_{j>=2} 6^{-j!} at k = 2:
    # P_2(alpha_{3,5}) = 1/(5*3^5) + 1/(25*3^25)
    P2 = Fraction(1, 5 * (3**5)) + Fraction(1, 25 * (3**25))
    # For n in [25, 78], 6^n * P2 has denominator dividing 25 (since 3^25 | 6^25)!
    # And 6^n * (P2 / 7) has denominator dividing 175 = 7 * 25!
    # Also check exact relation 7 * {6^n (P2/7)} == {6^n P2} (mod 1) on every shift n in [25, 78]
    # and check factorial exponents {2, 6, 24, 120} completely miss [25, 78]!
    facts_near = [math.factorial(j) for j in range(2, 7)]  # 2, 6, 24, 120, 720
    require(all(not (25 <= e <= 78) for e in facts_near), "no factorial in k=2 cleared window [25,78]")
    for n in range(25, 79):
        u_alpha = (P2 * (6**n)) % 1
        u_div7 = ((P2 / 7) * (6**n)) % 1
        require(u_alpha.denominator == 25, f"cleared denominator 25 at n={n}")
        require(u_div7.denominator == 175, f"scaled denominator 175 at n={n}")
        require((7 * u_div7) % 1 == u_alpha, f"7*u_div7 == u_alpha mod 1 at n={n}")

    return "S2 PASS: Perron-Frobenius jump, singular mod-t splits, non-periodic control, and k=2 cleared window [25,78] verified"


def section_s3():
    """Exact big-integer verification of the 2-adic ruler law and causality."""
    # Exact big-integer w_k check for k = 1..5 across diverse prefixes (m1, m2, m3, m4)
    prefixes = [
        (m1, m2, m3, m4)
        for m1 in (2, 3, 4)
        for m2 in (2, 3)
        for m3 in (2, 3, 5)
        for m4 in (2, 3)
    ]
    checked_big = 0
    for ms in prefixes[:25]:
        a = 2
        w = 1
        omega_exact = 0
        for k, m in enumerate(ms, 1):
            # Verify 0 < w + 1 < 2^a
            require(0 < w + 1 < (1 << a), f"range 0 < w_k+1 < 2^a_k at k={k}, ms={ms}")
            # Verify exact identity w_k == k + omega_exact
            require(w == k + omega_exact, f"telescoping w_k = k + omega at k={k}")
            # Verify binary trailing 1-run length equals v2(w + 1)
            bits = bin(w)[2:]
            trailing_ones = len(bits) - len(bits.rstrip("1"))
            t_k = v2(w + 1)
            require(trailing_ones == t_k, f"trailing 1s == v2(w+1) at k={k}")
            # Update omega_exact and w
            geom_tail = sum(1 << (i * a) for i in range(1, m))
            omega_exact += w * geom_tail
            w = w * (1 + geom_tail) + 1
            a *= m
        # Check k = 5 as well
        require(0 < w + 1 < (1 << a), "k=5 range")
        require(w == 5 + omega_exact, "k=5 telescoping")
        require(omega_exact % 16 == 4, f"Omega == 4 mod 16 for ms={ms}")
        checked_big += 1

    # Modular check mod 2^128 up to k = 30 across 40 chains
    cap = 1 << 128
    test_chains = [
        [2] * 30,
        [3] * 30,
        [4] * 30,
        [5] * 30,
        [2, 3] * 15,
        [3, 2] * 15,
        [2, 2, 3, 5] * 7 + [2, 2],
        [3, 4, 2, 7] * 7 + [2, 2],
    ]
    for m1 in range(2, 10):
        for m2 in range(2, 6):
            test_chains.append([m1, m2] + [2 + ((k * m1 + m2) % 5) for k in range(28)])

    for ms in test_chains:
        a = 2
        w = 1
        ts = []
        for k, m in enumerate(ms, 1):
            t_k = v2(w + 1)
            ts.append(t_k)
            s = 0
            for i in range(m):
                if i * a >= 128:
                    break
                s += 1 << (i * a)
            w = (w * s + 1) % cap
            a *= m
        omega_mod = (w - (len(ms) + 1)) % cap
        require(omega_mod % 16 == 4, "Omega == 4 mod 16 mod 2^128")
        # Verify universal first 10 values and t_11 dichotomy
        require(ts[:10] == [1, 0, 3, 0, 1, 0, 2, 0, 1, 0], f"first 10 t_k mismatch: {ts[:10]}")
        if ms[0] == 2:
            require(ts[10] == 4, f"t_11 == 4 when m_1 = 2, got {ts[10]}")
        else:
            require(ts[10] == 5, f"t_11 == 5 when m_1 >= 3, got {ts[10]}")
        # Verify exact ruler formula t_k == v2(k + 1 + Omega) for all k = 1..30
        for k in range(1, 31):
            require(ts[k - 1] == v2(k + 1 + omega_mod), f"ruler law failed at k={k}")
            if k % 2 == 0:
                require(ts[k - 1] == 0, "even k => t_k = 0")
            elif k % 4 == 1:
                require(ts[k - 1] == 1, "k=1 mod 4 => t_k = 1")
            elif k % 8 == 7:
                require(ts[k - 1] == 2, "k=7 mod 8 => t_k = 2")
            elif k % 16 == 3:
                require(ts[k - 1] == 3, "k=3 mod 16 => t_k = 3")
            else:
                require(ts[k - 1] >= 4, "k=11 mod 16 => t_k >= 4")

    # Verify strict causality inequality 2^{8s-4} >= 8s + 4 for s = 1..20
    for s in range(1, 21):
        require((1 << (8 * s - 4)) >= 8 * s + 4, f"causality 2^(8s-4) >= 8s+4 at s={s}")

    return f"S3 PASS: {checked_big} exact big-integer chains and {len(test_chains)} length-30 modular chains verified"


def section_s4():
    """Exact rational verification of two-block covering inequalities and U_8 lower bound."""
    # 1. Exact U_8 lower bound budget:
    #    1 - 1/4 - 1/128 - 1/1024 - sum_{j>=0} (22 + 4j) / 2^{15 + 4j}
    r = Fraction(1, 16)
    s0 = Fraction(1, 1) / (1 - r)       # 16/15
    s1 = r / ((1 - r) ** 2)             # 16/225
    tail23 = (22 * s0 + 4 * s1) / (1 << 15)
    u8_coeff = 1 - Fraction(1, 4) - Fraction(1, 128) - Fraction(1, 1024) - tail23
    require(u8_coeff == Fraction(10663, 14400), f"unexpected u8_coeff {u8_coeff}")
    require(u8_coeff > Fraction(7, 10), "u8_coeff > 7/10")

    # 2. Exact covering inequalities for T_1, T_2, and T_c (c >= 3):
    #    c = 1: for m3 >= 3, 11(m3+1) <= 16 m3 and 17(m3+1) <= 24 m3
    for m3 in range(3, 50):
        require(11 * (m3 + 1) <= 16 * m3, f"c=1 overlap 5/16 at m3={m3}")
        require(17 * (m3 + 1) <= 24 * m3, f"c=1 overlap 7/24 at m3={m3}")
        require(Fraction(m3, m3 + 1) >= Fraction(3, 4), f"1 - m3*d < 1/4 at m3={m3}")

    #    c = 2: for m3 >= 6, 27(m3+1) <= 32 m3 and 2/(m3+1) <= 2/7 < 5/16
    for m3 in range(6, 50):
        require(27 * (m3 + 1) <= 32 * m3, f"c=2 overlap 5/16 at m3={m3}")
        require(Fraction(2, m3 + 1) <= Fraction(2, 7) < Fraction(5, 16), f"c=2 tail at m3={m3}")

    #    Consecutive composite ratios:
    comps = [n for n in range(4, 200) if is_composite(n)]
    for i in range(len(comps) - 1):
        p1, p2 = comps[i], comps[i + 1]
        require(Fraction(p2, p1) <= Fraction(3, 2), f"composite ratio <= 3/2 at {p1}->{p2}")
        if p1 >= 6:
            require(Fraction(p2, p1) <= Fraction(4, 3), f"composite ratio <= 4/3 at {p1}->{p2}")

    #    Universal cushions for c >= 3:
    #    Positive cushion M_+(c) = floor(16c/5) >= 9, negative cushion Q(c) = floor(16(c-2)/5) >= 3
    for c in range(3, 51):
        M_pos = (16 * c) // 5
        require(M_pos >= 9, f"M_pos >= 9 at c={c}")
        require(Fraction(c, M_pos) >= Fraction(5, 16), f"1 - c/M_pos <= 11/16 at c={c}")
        require(1 - Fraction(c - Fraction(5, 16), M_pos) >= 1 - Fraction(c, M_pos + 1), f"pos overlap c={c}")
        Q_neg = (16 * (c - 2)) // 5
        require(Q_neg >= 3, f"Q_neg >= 3 at c={c}")
        require(Fraction(c - 2, 4 * Q_neg) >= Fraction(5, 64), f"neg cushion reaches -5/64 at c={c}")
        require(
            -Fraction(c - 2 - Fraction(5, 16), 4 * Q_neg) >= -Fraction(c - 2, 4 * (Q_neg + 1)),
            f"neg overlap c={c}",
        )

    #    Five overlapping intervals covering (0, 1/4) \ {1/6} from U_univ = (-5/64, 0) U (0, 1/6) U (11/64, 1/4):
    require(Fraction(59, 320) < Fraction(7, 36), "m0=5 neg overlaps m0=6 pos")
    require(Fraction(25, 128) < Fraction(1, 5) < Fraction(5, 24), "m0=6 p=4 strictly covers 1/5")
    require(Fraction(59, 256) < Fraction(7, 30), "m0=4 neg overlaps m0=5 pos")
    # Check full union of closed intervals covers [0, 1/4]
    segs = [
        (Fraction(0), Fraction(7, 36)),      # m0 >= 6 on (0, 1/6)
        (Fraction(59, 320), Fraction(1, 5)), # m0 = 5 on (-5/64, 0)
        (Fraction(25, 128), Fraction(5, 24)),# m0 = 6 on (11/64, 1/4)
        (Fraction(1, 5), Fraction(7, 30)),   # m0 = 5 on (0, 1/6)
        (Fraction(59, 256), Fraction(1, 4)), # m0 = 4 on (-5/64, 0)
    ]
    segs.sort()
    cur_hi = Fraction(0)
    for lo, hi in segs:
        require(lo <= cur_hi, f"gap before ({lo}, {hi})")
        if hi > cur_hi:
            cur_hi = hi
    require(cur_hi == Fraction(1, 4), "exact coverage of [0, 1/4]")

    return "S4 PASS: U_8 > 10663/14400 / m_8 > 7/(10 m_8), and all two-block covering inequalities verified"


def invert_T1(x):
    if x.gt_rat(Fraction(1, 4)):
        m0 = 4
    else:
        m0 = x.inv_floor_int() + 1
    u = m0 * x - 1
    require(u.gt_rat(0) and u.lt_rat(Fraction(1, 4)), "T1 u in (0, 1/4)")
    p = u.inv_floor_int()
    while not is_composite(p):
        p -= 1
    m1, m2 = factor_composite(p)
    v = p * u
    require(v.gt_rat(Fraction(2, 3)) and v.lt_rat(1), "T1 v in (2/3, 1)")
    d = 1 - v
    m3 = d.inv_floor_int()
    require(m3 >= 3, "T1 m3 >= 3")
    y = 1 - m3 * d
    require(y.gt_rat(0) and y.lt_rat(Fraction(1, 4)), "T1 y in (0, 1/4)")
    return (m0, m1, m2, m3), y


def invert_T2(x):
    if x.gt_rat(Fraction(1, 4)):
        m0 = 4
    else:
        m0 = x.inv_floor_int() + 1
    u = m0 * x - 1
    require(u.gt_rat(0) and u.lt_rat(Fraction(1, 4)), "T2 u in (0, 1/4)")
    p = u.inv_floor_int()
    while not is_composite(p):
        p -= 1
    m1, m2 = factor_composite(p)
    v = p * u
    require(v.gt_rat(Fraction(2, 3)) and v.lt_rat(1), "T2 v in (2/3, 1)")
    d = 1 - v
    m3 = (d / 2).inv_floor_int()
    require(m3 >= 6, "T2 m3 >= 6")
    y = 2 - m3 * d
    require(y.gt_rat(0) and y.lt_rat(Fraction(5, 16)), "T2 y in (0, 5/16)")
    return (m0, m1, m2, m3), y


def invert_Tc(y, c):
    require(c >= 3, "invert_Tc requires c >= 3")
    require(y.gt_rat(0) and y.lt_rat(Fraction(1, 4)), "invert_Tc y in (0, 1/4)")
    if y.gt_rat(Fraction(59, 256)):
        m0 = 4
    elif y.gt_rat(Fraction(1, 5)):
        m0 = 5
    elif y.gt_rat(Fraction(25, 128)):
        m0 = 6
    elif y.gt_rat(Fraction(59, 320)):
        m0 = 5
    elif y.gt_rat(Fraction(1, 6)):
        m0 = 6
    else:
        m0 = y.inv_floor_int() + 1
    u = m0 * y - 1
    if u.lt_rat(0):
        require(u.gt_rat(Fraction(-5, 64)), "Tc neg u in (-5/64, 0)")
        neg4u = (-4) * u
        q = (neg4u / (c - 2)).inv_floor_int()
        require(q >= 3, "Tc neg q >= 3")
        z = (c - 2) - q * neg4u
        require(z.gt_rat(0) and z.lt_rat(Fraction(5, 16)), "Tc neg z in (0, 5/16)")
        return (m0, 2, q, 2), z
    elif u.gt_rat(Fraction(11, 64)):
        require(u.lt_rat(Fraction(1, 4)), "Tc p=4 u in (11/64, 1/4)")
        d = 1 - 4 * u
        m3 = (d / c).inv_floor_int()
        require(m3 >= 9, "Tc p=4 m3 >= 9")
        z = c - m3 * d
        require(z.gt_rat(0) and z.lt_rat(Fraction(5, 16)), "Tc p=4 z in (0, 5/16)")
        return (m0, 2, 2, m3), z
    else:
        require(u.gt_rat(0) and u.lt_rat(Fraction(1, 6)), "Tc pos u in (0, 1/6)")
        p = u.inv_floor_int()
        while not is_composite(p):
            p -= 1
        require(p >= 6, "Tc pos p >= 6")
        m1, m2 = factor_composite(p)
        d = 1 - p * u
        m3 = (d / c).inv_floor_int()
        require(m3 >= 12, "Tc pos m3 >= 12")
        z = c - m3 * d
        require(z.gt_rat(0) and z.lt_rat(Fraction(5, 16)), "Tc pos z in (0, 5/16)")
        return (m0, m1, m2, m3), z


def solve_quad_target(name, g_quad, num_pairs=4):
    require(g_quad.gt_rat(0) and g_quad.lt_rat(Fraction(1, 8)), f"{name}: g in (0, 1/8)")
    p0 = (2 * g_quad).inv_floor_int()
    while not is_composite(p0):
        p0 -= 1
    m1, m2 = factor_composite(p0)
    a3 = 2 * p0
    d0 = 1 - a3 * g_quad
    require(d0.gt_rat(0) and d0.lt_rat(Fraction(1, 3)), f"{name}: d0 in (0, 1/3)")
    m3 = (d0 / 2).inv_floor_int()
    require(m3 >= 6, f"{name}: m3 >= 6")
    u = 2 - m3 * d0
    require(u.gt_rat(0) and u.lt_rat(Fraction(5, 16)), f"{name}: u1 in (0, 5/16)")

    cap = 1 << 512
    a = 2
    w = 1
    ms = []
    ts = []

    def advance(mv):
        nonlocal a, w
        require(mv >= 2, f"multiplier >= 2, got {mv}")
        ts.append(v2(w + 1))
        ms.append(mv)
        s = 0
        for i in range(mv):
            if i * a >= 512:
                break
            s += 1 << (i * a)
        w = (w * s + 1) % cap
        a *= mv

    for mv in (m1, m2, m3):
        advance(mv)

    for s in range(1, num_pairs + 1):
        k_cur = len(ms) + 1  # = 8s - 4
        omega_mod = (w - k_cur) % cap
        c_even = v2((8 * s + 3) + 1 + omega_mod) - 1
        require(c_even >= 2, "c_even >= 2")
        blk1, y = invert_T1(u)
        if c_even == 2:
            blk2, u = invert_T2(y)
        else:
            blk2, u = invert_Tc(y, c_even)
        for mv in list(blk1) + list(blk2):
            advance(mv)

    # Independent telescoping check
    a_chk = 2
    partial = Fraction(1, 2)
    for k, mv in enumerate(ms, 1):
        a_chk *= mv
        partial += Fraction(1 - ts[k - 1], a_chk)
    reconstructed = u / a_chk + partial
    diff = reconstructed - (g_quad + Fraction(1, 2))
    require(diff.a == 0 and diff.b == 0, f"{name}: exact telescoping identity")
    require(u.gt_rat(0) and u.lt_rat(Fraction(5, 16)), f"{name}: remainder u in (0, 5/16)")
    require(a_chk > 10**100, f"{name}: a_final > 10^100 (got {len(str(a_chk))} digits)")
    return ms, a_chk


def section_s5():
    """Irrational realizations, exact rational fixed-point family, and excluded rationals."""
    # 1. Exact quadratic irrationals: (sqrt(5)-1)/2 and 1/sqrt(3)
    ms_phi, a_phi = solve_quad_target("phi_inv", Quad(-1, Fraction(1, 2), 5), num_pairs=4)
    ms_sq3, a_sq3 = solve_quad_target("inv_sqrt3", Quad(Fraction(-1, 2), Fraction(1, 3), 3), num_pairs=4)

    # 2. Exact rational fixed-point family:
    #    f = 1/2 + 1/(2 p0) - (2p + 1) / (2 p0 m3 (p + 1))
    rational_cases = [
        (2, 2, 9, 2, 2, Fraction(3, 5)),
        (2, 2, 3, 2, 2, Fraction(11, 20)),
        (2, 2, 5, 2, 2, Fraction(29, 50)),
        (2, 2, 2, 2, 2, Fraction(41, 80)),
        (2, 3, 4, 2, 3, Fraction(61, 112)),
        (2, 2, 7, 2, 4, Fraction(149, 252)),
    ]

    for m1, m2, m3, d1, d2, expected in rational_cases:
        p = d1 * d2
        cap = 1 << 512
        a = 2
        w = 1
        ms = []
        ts = []

        def step(mv):
            nonlocal a, w
            require(mv >= 2, f"rational chain mv >= 2, got {mv}")
            ts.append(v2(w + 1))
            ms.append(mv)
            s = 0
            for i in range(mv):
                if i * a >= 512:
                    break
                s += 1 << (i * a)
            w = (w * s + 1) % cap
            a *= mv

        for mv in (m1, m2, m3):
            step(mv)
        for r in range(1, 9):
            k_cur = len(ms) + 1
            omega_mod = (w - k_cur) % cap
            c_r = v2((4 * r + 3) + 1 + omega_mod) - 1
            for mv in (p + 2, d1, d2, (p + 1) * c_r - 1):
                step(mv)
        a_chk = 2
        partial = Fraction(1, 2)
        for k, mv in enumerate(ms, 1):
            a_chk *= mv
            partial += Fraction(1 - ts[k - 1], a_chk)
        exact_sum = partial + Fraction(1, (p + 1) * a_chk)
        require(exact_sum == expected, f"rational chain {expected} mismatch: {exact_sum}")

    # 3. Exhaustive exclusion certificate for 9/16, 7/12, 19/32 (and check all q <= 120)
    allowed_u4 = [
        (Fraction(0), Fraction(1, 4)),
        (Fraction(1, 4), Fraction(5, 16)),
        (Fraction(1, 3), Fraction(5, 12)),
        (Fraction(1, 2), Fraction(5, 8)),
    ]

    def has_u4_hit(g):
        max_p0 = int(Fraction(1, 2 * g)) + 2
        for p0 in range(4, max_p0 + 1):
            if not is_composite(p0):
                continue
            a3 = 2 * p0
            if Fraction(1, a3) <= g:
                continue
            d = 1 - a3 * g
            m3_min = max(2, int(Fraction(11, 8) / d))
            m3_max = int(Fraction(2, 1) / d) + 1
            for m3 in range(m3_min, m3_max + 1):
                u4 = 2 - m3 * d
                if any(lo < u4 < hi for lo, hi in allowed_u4):
                    return True
        return False

    excluded = []
    for q in range(2, 121):
        for num in range(q // 2 + 1, (5 * q + 7) // 8):
            f = Fraction(num, q)
            if f.denominator != q:
                continue
            if Fraction(1, 2) < f < Fraction(5, 8) and not has_u4_hit(f - Fraction(1, 2)):
                excluded.append(f)
    require(
        sorted(excluded) == [Fraction(9, 16), Fraction(7, 12), Fraction(19, 32)],
        f"unexpected excluded set for reduced f denominator <= 120: {excluded}",
    )

    return (
        f"S5 PASS: phi_inv ({len(str(a_phi))}d), 1/sqrt(3) ({len(str(a_sq3))}d), "
        f"{len(rational_cases)} exact rational chains, and exact exclusions {{9/16, 7/12, 19/32}} verified"
    )


def section_s6():
    """Part 2 negative controls."""
    # Control 1: If U_4 = 1/3 were allowed, a3 = 8, m3 = 5 would give f = 7/12
    g_boundary = Fraction(1, 8) - Fraction(2 - Fraction(1, 3), 40)
    require(Fraction(1, 2) + g_boundary == Fraction(7, 12), "U_4 = 1/3 hits 7/12")

    # Control 2: Later block U_{4r} CAN be strictly negative when c_r >= 11!
    # For c_r = 11 and m_{4r} = m_{4r+1} = m_{4r+2} = m_{4r+3} = 2:
    #   U_{4r} = 1/2 + 1/8 - (11 - U_{4r+4})/16 < 5/8 - (11 - 5/8)/16 = -3/128 < 0!
    upper_neg_block = Fraction(1, 2) + Fraction(1, 8) - (11 - Fraction(5, 8)) / 16
    require(upper_neg_block == Fraction(-3, 128) < 0, "U_{4r} < 0 when c_r = 11 and all m = 2")

    # Also verify that c_r >= 11 actually occurs on the all-2 chain!
    # For all-2 chain, find first r >= 1 with t_{4r+3} >= 12 (i.e. c_r >= 11):
    # We need 4r + 4 + Omega(all-2) == 0 (mod 4096) => 4r + 4 == -Omega (mod 4096).
    cap = 1 << 32
    a, w = 2, 1
    for k in range(1, 20):
        s = 1 + (1 << a) if a < 32 else 1
        w = (w * s + 1) % cap
        a *= 2
    omega_mod = (w - 20) % cap
    # Find least r >= 1 with (4r + 4 + omega_mod) % 4096 == 0
    r_neg = next(r for r in range(1, 2000) if (4 * r + 4 + omega_mod) % 4096 == 0)
    c_r_neg = v2(4 * r_neg + 4 + omega_mod) - 1
    require(c_r_neg >= 11, f"found c_r = {c_r_neg} >= 11 at r = {r_neg}")

    return f"S6 PASS: boundary witness U_4=1/3 -> 7/12 and negative block U_{{4*{r_neg}}} < 0 (c_r={c_r_neg}) verified"


def main():
    results = [
        section_s1(),
        section_s2(),
        section_s3(),
        section_s4(),
        section_s5(),
        section_s6(),
    ]
    for line in results:
        print(line)
    print("ALL PHASE 47 LANE D CHECKS PASSED (exact int/Fraction only, zero floats, zero asserts).")


if __name__ == "__main__":
    main()
