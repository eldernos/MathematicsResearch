"""Exact replay for the four ternary shallow-excursion arguments."""

import ast
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm
from pathlib import Path
import sys


def require(condition, label):
    if not condition:
        raise ValueError(label)


@dataclass(frozen=True)
class Q:
    """a + b sqrt(d), with d a fixed positive nonsquare."""

    d: int
    a: F = F(0)
    b: F = F(0)

    def coerce(self, value):
        if isinstance(value, Q):
            require(value.d == self.d, "mixed quadratic fields")
            return value
        return Q(self.d, F(value))

    def __add__(self, other):
        other = self.coerce(other)
        return Q(self.d, self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Q(self.d, -self.a, -self.b)

    def __sub__(self, other):
        return self + -self.coerce(other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        other = self.coerce(other)
        return Q(self.d, self.a * other.a + self.d * self.b * other.b,
                 self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def floor(self):
        denominator = lcm(self.a.denominator, self.b.denominator)
        a = self.a.numerator * (denominator // self.a.denominator)
        b = self.b.numerator * (denominator // self.b.denominator)
        radical = isqrt(self.d * b * b)
        if b < 0:
            radical = -radical - 1
        return (a + radical) // denominator

    def __lt__(self, other):
        return (self - other).floor() < 0

    def __gt__(self, other):
        return (other - self).floor() < 0

    def signed_remainder(self):
        return self - (self + F(1, 2)).floor()


@dataclass(frozen=True)
class Root:
    name: str
    b: int
    c: int
    d: int
    upper: F
    witness: int

    @property
    def lam(self):
        return Q(self.d, F(0), F(1))

    @property
    def x(self):
        return (self.lam - self.b) * F(1, 2)

    def norm(self, q, p):
        return -(p * p + self.b * q * p + self.c * q * q)


ROOTS = (
    Root("phi", -1, -1, 5, F(9, 4), 1),
    Root("sqrt5", 0, -5, 20, F(9, 2), 8),
    Root("sqrt2", 0, -2, 8, F(3), 7),
    Root("sqrt8", 0, -8, 32, F(6), 10),
)


def bounded(value, threshold):
    remainder = value.signed_remainder()
    return -threshold < remainder < threshold


def digit(p, n):
    return p[n + 1] - 3 * p[n]


def floors_of(y, through):
    return [(3 ** n * y).floor() for n in range(through + 1)]


def data(p, m, n):
    A = 3 ** (2 * m - n)
    B = 3 ** (n - m)
    w = p[n] - B * p[m]
    return A, B, w, p[m] * p[m] % A


def exact_residual(root, y, p, m, n):
    A, _, w, r = data(p, m, n)
    u = 3 ** m * y - p[m]
    v = 3 ** n * y - p[n]
    return root.lam * (w + v) + (r - u * u) * F(1, A)


def rounded_residual(root, p, m, n, K):
    A, _, w, r = data(p, m, n)
    scale = 3 ** K
    a = F(p[m + K] % scale, scale)
    z = F(p[n + K] % scale, scale)
    return root.lam * (w + z) + F(r - a * a, A)


def parameters(root, H):
    K = 1
    while (2 * root.upper + 2) * (3 ** H + 1) >= 3 ** K or 32 * root.upper >= 3 ** K:
        K += 1
    return K, F(2 * root.upper + 2, 3 ** K)


def check_pair(root, y, p, m, n, K):
    A, B, w, _ = data(p, m, n)
    u = 3 ** m * y - p[m]
    v = 3 ** n * y - p[n]
    e = y - root.x
    R = exact_residual(root, y, p, m, n)
    approximate = rounded_residual(root, p, m, n, K)
    Qn = 3 ** n
    require(0 <= w < B and B * u == w + v, "two-cut floors")
    threshold = F(root.upper, 3 ** K)
    require(-threshold < approximate - R < threshold,
            "one-sided rounding error")
    expected = Qn * (root.b * e - e * e) + 2 * e * B * p[m]
    integer = -root.c * Qn - root.b * B * p[m] - p[m] * p[m] // A
    require(R - expected == Q(root.d, F(integer)), "off-root residual identity")
    if e == Q(root.d):
        q = 3 ** m
        Fm, Fn = root.norm(q, p[m]), root.norm(Qn, p[n])
        require(Fn == B * B * Fm - B * (2 * p[m] + root.b * q) * w - w * w,
                "defect transport")
        target = root.lam * v - u * u * F(1, A)
        require(F(Fm, A) - root.lam * w == target, "signed near-doubling band")
        require(target == F(Fn, Qn) + v * v * F(1, Qn) - u * u * F(1, A),
                "terminal norm correction")
        require(bounded(approximate, threshold), "genuine rounded test")
        if root.name == "phi" and m >= 4:
            if F(1, 6) < F(Fm, q) < F(5, 24) and F(1, 6) < F(Fn, Qn) < F(5, 24):
                phase = root.lam * w + F(p[m] * p[m] % A, A)
                phase -= phase.floor()
                require(F(19, 24) < phase < F(5, 6) + F(1, 100 * A), "Phase 61 arc")
                if n == 2 * m:
                    require(Fm == (root.lam * w).floor() + 1, "Phase 61 rounding")
                return 1
    return 0


def check_shared_endpoint(root, y, p, m, K):
    n = 2 * m
    R = exact_residual(root, y, p, m, n)
    S = exact_residual(root, y, p, m + 1, n)
    j = digit(p, m)
    delta = 2 * (y - root.x) * 3 ** (m - 1) * j
    require((S - R - delta).signed_remainder() == Q(root.d), "shared endpoint")
    a = rounded_residual(root, p, m, n, K)
    b = rounded_residual(root, p, m + 1, n, K)
    require(-F(2, 3 ** K) < (b - a) - (S - R) < F(2, 3 ** K), "endpoint cancellation")


def check_cuts(root, y, p, count):
    x = root.x
    require(root.d == root.b * root.b - 4 * root.c, "base discriminant")
    require(x * x + root.b * x + root.c == Q(root.d), "base polynomial")
    require(2 < root.lam < root.upper, "radical bound")
    require(root.d % 3 == 2, "inert prime")
    require(root.upper <= 6, "common radical bound")
    primitive = 0
    for n in range(count + 1):
        q = 3 ** n
        P = p[n]
        u = q * y - P
        b = 2 * P + root.b * q
        c = -root.norm(q, P)
        require(P == (isqrt(root.d * q * q) - root.b * q) // 2, "independent floor")
        require(0 < u < 1 and u * u + b * u + c == Q(root.d), "shifted root")
        require(b * b - 4 * c == root.d * q * q, "shifted discriminant")
        rem = b * b - 4 * c
        allowed = (2, 3, 5) if root.d in (5, 20) else (2, 3)
        for prime in allowed:
            while rem % prime == 0:
                rem //= prime
        require(rem == 1, "discriminant support")
        Fm = root.norm(q, P)
        Gm = -root.norm(q, P + 1)
        require(u * (root.lam * q - u) == Q(root.d, F(Fm)), "lower signed norm")
        require((1 - u) * (root.lam * q + 1 - u) == Q(root.d, F(Gm)), "upper signed norm")
        if n and P % 3 == 2:
            primitive += 1
            require(gcd(P, q) == 1 and Fm % 3 == 2 and b % 3 != 0, "primitive at 3")
            z = b + root.lam * q
            conjugate = b - root.lam * q
            require(z * conjugate == Q(root.d, F(-4 * Fm)), "completed norm")
            require(z - conjugate == 2 * root.lam * q, "unit numerator")
            if root.name == "phi":
                v2 = 0
            elif root.name == "sqrt5":
                v2 = 2 if P % 2 else 0
            elif root.name == "sqrt2":
                v2 = 0 if P % 2 else 1
            else:
                v2 = 0 if P % 2 else (2 if P % 4 else 3)
            require(Fm % (2 ** (v2 + 1)) == 2 ** v2, "valuation at 2")
            if root.d in (5, 20):
                ramified = b % 5 == 0
                require((Fm % 5 == 0) == ramified and Fm % 25 != 0, "valuation at 5")
            else:
                require(Fm % 5 != 0, "inert 5")
    return primitive


def check_prefixes(root, p, count):
    digits = [digit(p, n) for n in range(count)]
    closed = terminal = positive_length = windows = 0
    for M in range(count):
        stop = M
        while stop < count and digits[stop] != 1:
            stop += 1
        for N in range(M, stop + 1):
            windows += 1
            cursor = M
            while cursor < N and digits[cursor] == 0:
                cursor += 1
            initial = cursor - M
            require(initial <= M + 1, "initial left run")
            pieces = previous = 0
            length = initial
            while cursor < N:
                require(digits[cursor] == 2, "right visit")
                e = cursor + 1
                cursor = e
                while cursor < N and digits[cursor] == 0:
                    cursor += 1
                k = cursor - e
                q = 3 ** e
                p0 = p[M]
                local = 3 ** (e - M)
                v = p[e] - local * p0
                b = 2 * p0 + root.b * 3 ** M
                c = -root.norm(3 ** M, p0)
                Fe = root.norm(q, p[e])
                require(v % 3 == 2 and gcd(v, local) == 1, "local primitive numerator")
                require(v * v + b * local * v + c * local * local == -Fe, "unshifted norm")
                require(2 * v + b * local == 2 * p[e] + root.b * q, "unshifted square")
                require(b * b * local * local - 4 * c * local * local == root.d * q * q,
                        "absolute exponent")
                require(root.norm(3 ** cursor, p[cursor]) == 3 ** (2 * k) * Fe, "zero transport")
                high = F(1, 3 ** k)
                require(F(Fe, q) < root.lam * high - F(high * high, q), "truncated upper band")
                require(k <= e + 1, "length of zero run")
                if cursor < N:
                    low = F(2, 3 ** (k + 1))
                    require(root.lam * low - F(low * low, q) < F(Fe, q), "complete lower band")
                    closed += 1
                else:
                    terminal += 1
                if pieces:
                    require(e <= 2 * previous + 2, "interpiece position")
                previous = e
                pieces += 1
                length += 1 + k
                positive_length += k > 0
            require(N - M == length and N + 3 <= 2 ** (pieces + 1) * (M + 2), "piece count")
            run_start = M
            runs = 0
            while run_start < N:
                run_end = run_start + 1
                while run_end < N and digits[run_end] == digits[run_start]:
                    run_end += 1
                if digits[run_start] == 2:
                    Gi = -root.norm(3 ** run_start, p[run_start] + 1)
                    Gj = -root.norm(3 ** run_end, p[run_end] + 1)
                    require(Gj == 3 ** (2 * (run_end - run_start)) * Gi, "two transport")
                require(run_end <= 2 * run_start + 1, "run bound")
                runs += 1
                run_start = run_end
            switches = sum(digits[i:i + 2] == [2, 0] for i in range(M, N - 1))
            require(N + 1 <= 2 ** runs * (M + 1) and runs <= 2 * switches + 2, "switch count")
    return windows, closed, terminal, positive_length


def shifted_controls(root):
    K, _ = parameters(root, 3)
    total = integral = 0
    for h, a in product(range(4), range(-5, 6)):
        e = F(a, 4 * 3 ** h)
        y = root.x + e
        p = floors_of(y, 38)
        for m in range(max(2, h + 1), 15):
            for n in (2 * m - 1, 2 * m):
                check_pair(root, y, p, m, n, K)
                R = exact_residual(root, y, p, m, n)
                rem = R.signed_remainder()
                require(rem.b == 0 and 16 % rem.a.denominator == 0, "dyadic residual")
                require((rem.a == 0) == (a % 4 == 0), "quarter translations")
                integral += rem.a == 0
                total += 1
            check_shared_endpoint(root, y, p, m, K)
    return total, integral


def stamp_controls():
    total = propagated = 0
    for H in range(1, 5):
        K, eta = parameters(ROOTS[-1], H)
        require(24 < 3 ** K and eta * (3 ** H + 1) < 1, "look-ahead threshold")
        for a in range(-128, 129):
            for gaps in product(range(1, H + 1), repeat=3):
                remainder = F(a, 257)
                start = remainder
                total += 1
                if abs(remainder) >= eta:
                    continue
                for gap in gaps:
                    scaled = 3 ** gap * remainder
                    new = scaled - ((scaled + F(1, 2)) // 1)
                    if abs(new) >= eta:
                        break
                    require(new == scaled, "no wrap between marked cuts")
                    remainder = new
                else:
                    require(abs(start) < F(eta, 3 ** sum(gaps)), "finite marked-cut bound")
                    propagated += 1
    for previous, gap, following in product(range(1, 18), repeat=3):
        K = max(5, 3 + max(previous, gap))
        next_K = max(5, 3 + max(gap, following))
        require(3 ** gap * F(14, 3 ** K) + F(14, 3 ** next_K) < 1, "variable look-ahead")
    return total, propagated


def adversarial_control(root, p):
    M = root.witness
    K, eta = parameters(root, 2)
    N = 2 * (M + 4) + K
    require(digit(p, M) == 2 and digit(p, M + 1) == 1, "genuine 21 witness")
    u = 3 ** (M + 1) * root.x - p[M + 1]
    gap = F(eta, 4 * 3 ** (M + 3))
    require(gap < (u - F(1, 3)) * F(1, 3 ** (M + 1)), "lower distance from middle")
    require(gap < (F(2, 3) - u) * F(1, 3 ** (M + 1)), "upper distance from middle")
    width = N - (M + 1)
    tested = first = 0
    for choices in product((0, 2), repeat=(width + 1) // 2):
        tail = tuple(d for choice in choices for d in (choice, 2))[:width]
        candidate = p[:M + 2]
        for d in tail:
            candidate.append(3 * candidate[-1] + d)
        require(len(candidate) == N + 1 and all(a + b > 0 for a, b in zip(tail, tail[1:])),
                "adversarial trits")
        rejected = []
        for m in range(M, M + 5):
            if digit(candidate, m) == 2:
                for earlier in (m, m + 1):
                    test = rounded_residual(root, candidate, earlier, 2 * m, K)
                    if not bounded(test, F(root.upper, 3 ** K)):
                        rejected.append(m)
        require(rejected, "shallow adversary escaped")
        first += rejected[0] == M
        tested += 1
    return N, tested, first


def audit_source():
    source = Path(__file__).read_bytes()
    require(b"\r" not in source, "script line endings")
    for node in ast.walk(ast.parse(source)):
        require(not isinstance(node, (ast.Assert, ast.Div)), "assertion or implicit division")
        if isinstance(node, ast.Constant):
            require(not isinstance(node.value, (float, complex)), "inexact literal")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            require(node.func.id not in {"float", "complex", "eval", "exec"}, "forbidden call")


def main():
    audit_source()
    lines = []
    for root in ROOTS:
        p = floors_of(root.x, 526)
        primitive = check_cuts(root, root.x, p, 512)
        pieces = check_prefixes(root, p, 512)
        K, _ = parameters(root, 2)
        pairs = positive = 0
        for m in range(1, 257):
            endpoints = set(range(m + 1, min(2 * m, m + 4) + 1))
            endpoints.update(n for n in range(2 * m - 3, 2 * m + 1) if n > m)
            for n in sorted(endpoints):
                positive += check_pair(root, root.x, p, m, n, K)
                pairs += 1
            check_shared_endpoint(root, root.x, p, m, K)
        if root.name == "phi":
            for m in (5850, 10452, 12611):
                large = floors_of(root.x, 0) + [0] * (2 * m + K)
                for cut in (m, m + K, 2 * m, 2 * m + K):
                    large[cut] = (3 ** cut * root.x).floor()
                require(check_pair(root, root.x, large, m, 2 * m, K) == 1, "positive witness")
                positive += 1
                pairs += 1
        translated = shifted_controls(root)
        N, adversaries, first = adversarial_control(root, p)
        data_line = "/".join(map(str, pieces))
        lines.append(f"{root.name} cuts=513 primitive={primitive} windows/closed/terminal/positive={data_line} "
                     f"pairs={pairs} phase61={positive} translations={translated[1]}/{translated[0]} "
                     f"witness={root.witness}:{N} K={K} rejected={adversaries} first={first}")
    stamp = stamp_controls()
    lines.append(f"marked-cut controls={stamp[0]} propagated={stamp[1]}")
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
