"""Phase 65 Q2. Exact finite checks for two separate ternary expansions."""

import ast
import sys
from collections import Counter
from itertools import product
from math import isqrt
from pathlib import Path


checks = Counter()
LIMIT = 4096
DEPTH = 384
ROWS = (
    ("sqrt2", 0, 2, 9, 27835, 282, 284, (1387, 1361, 1348), (2043, 2044, 1, 10, 2045)),
    ("phi", -1, 1, 8, 10615, 223, 224, (1398, 1330, 1368), (2046, 2042, 5, 9, 2888)),
)


def require(ok, tag):
    if not ok:
        raise ArithmeticError(tag)
    checks[tag] += 1


def screen(source):
    denied = {"float", "complex", "eval", "exec", "compile", "__import__", "getattr"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            raise ValueError("syntax")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in denied:
            raise ValueError("literal")
        if isinstance(node, ast.Name) and node.id in denied:
            raise ValueError("name")
        if isinstance(node, ast.Attribute) and node.attr in denied:
            raise ValueError("attribute")
        if isinstance(node, ast.ImportFrom) and any(a.name in denied for a in node.names):
            raise ValueError("import")


def reject(exc, func, *args):
    try:
        func(*args)
    except exc:
        require(True, "negative")
        return
    raise ArithmeticError("negative fixture accepted")


def norm(c, A, p, q):
    return A * q * q - c * p * q - p * p


def step(B, f, d):
    return 9 * f - 3 * B * d - d * d


def trit(B, f):
    require(0 < f <= B, "bracket")
    low, high = 3 * B + 1, 6 * B + 4
    require(9 * f not in (low, high), "walls")
    return int(9 * f > low) + int(9 * f > high)


def true_edge(B, f, d, g):
    require(d == trit(B, f) and g == step(B, f, d), "exact edge")


def good(n, zeros, twos):
    return 600 * min(zeros, twos) > (
        600 * (isqrt(32 * n // 25) + 1) + isqrt(isqrt(n)) + 1
    )


def fixtures():
    source = Path(__file__).read_bytes()
    require(b"\r" not in source and not source.startswith(b"\xef\xbb\xbf"), "LF source")
    screen(source.decode("utf-8"))
    for case in ("2.0", "4e-2", "1j", "float(1)", "complex(0)", "a / b", "a /= b",
                 "assert a", "eval(s)", "exec(s)", "compile(s,t,u)", "b.float(1)",
                 "from builtins import complex as f", "getattr(a,b)", "__import__(s)"):
        reject(ValueError, screen, case)
    reject(ArithmeticError, require, False, "forced")
    reject(ArithmeticError, trit, 5, 0)
    reject(ArithmeticError, trit, 5, 6)
    reject(ArithmeticError, true_edge, 2, 1, 0, 9)
    reject(ArithmeticError, true_edge, 2, 1, 1, 3)
    for B in range(1, 181):
        for f in range(1, B + 1):
            options = [d for d in range(3) if 0 < step(B, f, d) <= 3 * B + 2 * d]
            require(options == [trit(B, f)], "unique")
            require((options == [1]) == (3 * B + 1 < 9 * f < 6 * B + 4), "iff")
    # The safe thresholds differ from a third of a by less than 2/1000.
    require(2000 < 3**8 and 2840 + 12 < 3000 and 2230 > 2004, "overlap")
    require(3**5 * 5 > 900 and 3**4 * 4 > 500 - 228, "repeat cap")
    require(2 * 2240 + 6 < 3 * 1496 and 3 * 228 > 496, "phi band")
    require(2 * 2840 + 6 < 3 * 1900 and 3 * 818 > 1900, "sqrt band")


def trial(row, tight):
    name, c, A, m, p, low, high, _, old = row
    D, q = c * c + 4 * A, 3**m
    pred = norm(c, A, p, q)
    require(p % 3 == 1 and 100 * (2 * p + c * q) > low * q
            and 100 * (2 * p + c * q + 2) < high * q, "anchor")
    counts, jumps = Counter(), Counter()
    first = large = leave = prev = None
    run = longest = error = 0
    history, tail, defects = [], [], []
    for i in range(m, LIMIT + 1):
        B, formal = 2 * p + c * q, norm(c, A, p, q)
        require(B * B + 4 * formal == D * q * q and B + 1 < 3 * q, "formal")
        require(0 < pred <= B and (pred - formal) % (3 * q) == 0, "prediction")
        if not 0 < formal <= B:
            leave = i if leave is None else leave
        require(leave is None or not 0 < formal <= B, "permanent exit")
        if i == LIMIT:
            break
        choices = {}
        if i == m:
            require(pred == formal and trit(B, formal) == 2, "initial")
            choices[2] = pred
        elif tight:
            require(200 * min(pred, B + 1 - pred) >= q, "buffer")
            for h in (0, -1, 1):
                f = pred + h * q
                if 0 < f <= B:
                    d = trit(B, f)
                    s = step(B, f, d)
                    if d != 1 and 200 * min(s, 3 * B + 2 * d + 1 - s) >= 3 * q:
                        require(d not in choices, "one label per digit")
                        choices[d] = f
        else:
            r, g = formal % q, (B + 1 - formal) % q
            require(0 < min(r, g) and r == -p * p % q and g == (p + 1)**2 % q, "residues")
            for d, f in ((0, r), (2, B + 1 - g)):
                if trit(B, f) == d:
                    choices[d] = f
        require(bool(choices), "extension")
        d = 2 if i == m else (2 - prev if 2 - prev in choices else prev)
        f = choices[d]
        require(trit(B, f) == d and d != 1 and 0 < step(B, f, d) <= 3 * B + 2 * d,
                "outer")
        require((B * B + 4 * f - D * q * q) % (4 * q) == 0, "reduced")
        h, rem = divmod(f - pred, q)
        require(rem == 0 and abs(h) <= (1 if tight else 2), "jump bound")
        require(((f - pred) % (3 * q) == 0) == (h == 0), "extra trit")
        if tight:
            require(((f - pred) % 2 == 0) == (h == 0), "extra parity")
        if i != m:
            jumps[h] += 1
        if h and first is None:
            first = i
            require(pred == formal and (f - formal) % (3 * q) != 0, "first failure")
        if abs(h) == 2 and large is None:
            large = i
        error = 3 * error + h
        require(f - formal == q * error, "absolute defect")
        if i <= m + 96:
            tail.append(d)
            defects.append(error)
            for p0, B0, f0, q0, K0 in history:
                H = q // q0
                v = p - H * p0
                gap = f - (H * H * f0 - H * B0 * v - v * v)
                require(gap == q * (error - H * K0) and
                        abs(gap) <= q * (H - 1) // (2 if tight else 1), "trial transport")
            history.append((p, B, f, q, error))
        run = run + 1 if d == prev else 1
        longest = max(run, longest)
        require(run <= (10 if tight else 6), "run")
        counts[d] += 1
        require(min(counts[0], counts[2]) >= (i + 1 - m) // (11 if tight else 7), "blocks")
        if i + 1 >= 256:
            require(good(i + 1, counts[0], counts[2]), "trial common")
        pred, prev = step(B, f, d), d
        p, q = 3 * p + d, 3 * q
    result = counts[0], counts[2], longest, first, sum(jumps.values()) - jumps[0]
    require(leave is not None and first is not None, "off root")
    if tight:
        require(large is None and first == (14 if c == 0 else 9), "tight separation")
    else:
        require(result == old and large is not None, "BA-297 replay")
    lost = trial_wall(row, tail, defects, first, tight)
    print(name, "unit" if tight else "BA-297", result, "first-double,exit,wall", large, leave, lost,
          "jumps[-2..2]", tuple(jumps[h] for h in range(-2, 3)))


def trial_wall(row, tail, defects, first, tight=False):
    _, c, A, m, p = row[:5]
    nearest = []
    for i in range(m):
        h = 3**(m - i)
        nearest.append((2 * p + 1 + h) // (2 * h))
    for d in tail:
        nearest.append(p + d // 2)
        p = 3 * p + d
    w, u, lost = [], 0, None
    for i, a in enumerate(nearest):
        w.append(a - 3 * nearest[i - 1] if i else a)
        if i:
            require(abs(w[i]) <= 1, "balanced trial digit")
        u = (3 * u if i else A) - c * w[i] - sum(w[j] * w[i - j] for j in range(i + 1))
        bound = sum(map(abs, w)) + 2
        if i >= m:
            projected = u + defects[i - m]
            require(abs(projected) <= bound, "projected wall")
            require((u - A + c * a + nearest[i // 2]) % 2 == 0, "formal parity")
            if i == first:
                require((projected - u) % 4 != 0, "projected rejection")
                if tight:
                    require((projected - u) % 2 != 0, "projected parity rejection")
        if lost is None and abs(u) > bound:
            require(i >= m, "trial wall rejection")
            lost = i
    require(lost is not None, "wall loss")
    return lost


def literal(row):
    name, c, A, _, _, _, _, known, _ = row
    D = c * c + 4 * A
    P, B, F, nearest, digits, w, t = [], [], [], [], [0], [], []
    counts = Counter()
    q, last_bad, lifts, support = 1, 0, 0, 0
    for i in range(LIMIT + 1):
        root = isqrt(D * q * q)
        p = (root - c * q) // 2
        b, f = 2 * p + c * q, norm(c, A, p, q)
        a = (root - c * q + 1) // 2
        require(b * b + 4 * f == D * q * q and 0 < f <= b, "true square")
        require(a == p + int(4 * f > 2 * b + 1)
                and norm(c, A, a, q) == f - (a - p) * (b + 1), "nearest")
        if i:
            d = p - 3 * P[-1]
            digits.append(d)
            true_edge(B[-1], F[-1], d, f)
            require(b == 3 * B[-1] + 2 * d, "B edge")
            wall = 3 * B[-1] + 1 < 9 * F[-1] < 6 * B[-1] + 4
            require(d != 1 or wall, "forward")
            require(not wall or d == 1, "reverse")
            require((f % 9 == 0) == (d == 0) and (d == 0 or f % 3 == 2), "three")
            g = b + 1 - f
            if i >= 2:
                require((f % 9 == 0 and f % 27 != 0) == (d == 0 and digits[i-1] != 0),
                        "lower lift")
                require((g % 9 == 0 and g % 27 != 0) == (d == 2 and digits[i-1] != 2),
                        "upper lift")
                lifts += int(f * g % 27 != 0)
                support += abs(w[i - 1])
                require(support <= 2 * lifts + 1, "lift count")
            if c:
                require(f % 2 == 1 and (f % 5 == 0) == (b % 5 == 0) and f % 25, "five")
            else:
                require(f % 4 == 2 - p % 2 and f % 5, "two")
            counts[d] += 1
            if not good(i, counts[0], counts[2]):
                last_bad = i
        w.append(a - 3 * nearest[-1] if i else a)
        t.append(a % 2)
        require(i == 0 or abs(w[i]) <= 1, "balanced")
        P.append(p)
        B.append(b)
        F.append(f)
        nearest.append(a)
        q *= 3
    require(tuple(counts[j] for j in range(3)) == known and last_bad < 128, "literal counts")
    for i in range(1, LIMIT):
        if 1 not in digits[i:i + 2]:
            require(2 * w[i] == digits[i + 1] - digits[i], "switch")
    for j in range(1, DEPTH + 1):
        H = 1
        for i in range(j - 1, -1, -1):
            H *= 3
            v = P[j] - H * P[i]
            require(B[j] == H * B[i] + 2 * v and
                    F[j] == H * H * F[i] - H * B[i] * v - v * v, "transport")
    print(name, "true", known, "last-bad,W4096,lifts", last_bad, sum(map(abs, w)), lifts)
    carry(row, w, t, nearest, digits)


def partial(values):
    result = [0]
    for v in values:
        result.append(result[-1] + v)
    return result


def carry(row, w, t, nearest, digits):
    name, c, A = row[:3]
    U, D, weights = [], [], []
    q = 1
    for k in range(DEPTH + 1):
        raw = [w[i] * w[k - i] for i in range(k + 1)]
        D.append(sum(map(abs, raw)))
        weights.append(abs(w[k]))
        u = (3 * U[-1] if k else A) - c * w[k] - sum(raw)
        U.append(u)
        # Independent old square, using the signed suffix after each split.
        old = sum(w[i] * (nearest[k] - 3**i * nearest[k - i]) * 3**(k - i)
                  for i in range(1, k + 1))
        require(q * u == norm(c, A, nearest[k], q) + old, "carry norm")
        require(abs(u) <= sum(weights) + 2, "carry wall")
        require((u - A + c * t[k] + t[k // 2]) % 2 == 0, "parity")
        if c == 0:
            split(k, u, t)
        else:
            require((u % 2 == 1) == (t[k] == t[k // 2]), "phi parity")
            l = k // 2
            if 1 not in (digits[k + 1], digits[l + 1]):
                left = nearest[k] - digits[k + 1] // 2
                right = nearest[l] - digits[l + 1] // 2
                equal = digits[k + 1] == digits[l + 1]
                require((u % 2 == 1) == (equal == (left % 2 == right % 2)), "phi lift")
        q *= 3
    mass, variation, pairs = partial(map(abs, U)), partial(weights), partial(D)
    zeros, late = partial(int(u == 0) for u in U), 0
    triple_layers = [0] + [
        sum(weights[i] * (D[2 * (k - i) + 1] + D[2 * (k - i) + 2])
            for i in range(k // 2 + 1, k + 1))
        for k in range(1, DEPTH)
    ]
    triple_sum = partial(triple_layers)
    ones = partial(int(d == 1) for d in digits)
    for b in range(1, DEPTH + 1):
        W = variation[b + 1]
        for a in range(b):
            h = mass[b] - mass[a]
            r = pairs[b + 1] - pairs[a + 1]
            require(2 * h <= r + abs(c) * (variation[b + 1] - variation[a + 1])
                    + abs(U[b]) - abs(U[a]), "interval")
            if a >= 128:
                late += 1
            if c == 0:
                triples = triple_sum[b] - triple_sum[a]
                require(4 * (b - a) <= triples + 2 * r + (W + 2)**2, "interval triples")
            elif ones[b + 1] == ones[a // 2 + 1]:
                equal = sum(digits[k + 1] == digits[k // 2 + 1] for k in range(a, b))
                require(equal <= h and 2 * equal <= r + 2 * W + 2, "phi outer interval")
                require(3 * min(digits[:b + 1].count(0) - 1, digits[:b + 1].count(2))
                        >= b - a - equal, "phi complement")
        if c == 0:
            triples = triple_sum[b]
            require(3 * triples <= 2 * W**3 + W, "symmetry")
            require(12 * b <= 2 * W**3 + W + 6 * W**2 + 3 * (W + 2)**2, "cube")
            if b % 2 == 0:
                m = b // 2
                total = sum(weights[i] * (pairs[2 * (m - i) + 1] - pairs[1])
                            for i in range(m))
                require(8 * m <= total + 2 * (W**2 + W + 2) + W * (W + 2),
                        "full convolution")
        else:
            require(2 * (b - zeros[b]) <= W**2 + 2 * W + 2, "phi support")
    print(name, "through", DEPTH, "signed-mass,zeros,late-intervals",
          mass[DEPTH], zeros[DEPTH], late)


def split(k, u, t):
    s = sum((t[i] - t[i - 1]) * t[k - i] for i in range(k // 2 + 1, k + 1))
    require((u - 2 + 2 * s + (-1)**k * t[k // 2]) % 4 == 0, "half split")
    require(u != 0 or (s % 2 == 1 and not t[k // 2]), "witness")


def symbolic_split():
    # Verify the signed formal identity even for words far from a root.
    for tail in product((-1, 0, 1), repeat=8):
        w = (1,) + tail
        t, u, a = [], 0, 0
        for k, digit in enumerate(w):
            a = 3 * a + digit
            t.append(a % 2)
            u = (3 * u if k else 2) - sum(w[i] * w[k - i] for i in range(k + 1))
            split(k, u, t)


def synthetic_phi_outer():
    # Exercise Eq. (14) on synthetic outer-only (0/2) phi-type sequences (R1-Q2 M2).
    # First sequence: sharpness witness x_1=0, x_{k+1}=2-x_{k//2+1} (E=0, outer proportions -> 1/3, 2/3).
    seq1 = [0]
    for k in range(1, 128):
        seq1.append(2 - seq1[k // 2])
    # Second sequence: alternating 0, 2, 0, 2, ...
    seq2 = [2 * (k % 2) for k in range(128)]
    for seq in (seq1, seq2):
        # Anchor at M=0 with integer part 1, outer digits seq[0..127]; verify (14) complement bound
        # and balanced parity identity on all intervals [a, b) with 0 <= a < b <= 64.
        n = 64
        p = [1]
        for d in seq[:n]:
            p.append(3 * p[-1] + d)
        near = [p[i] + seq[i] // 2 for i in range(n)]
        w = [near[0]] + [near[i] - 3 * near[i - 1] for i in range(1, n)]
        for i in range(1, n):
            require(abs(w[i]) <= 1, "synthetic balanced digit")
        U = [0] * n
        for k in range(n):
            U[k] = (3 * U[k - 1] if k else 1) + w[k] - sum(w[i] * w[k - i] for i in range(k + 1))
        for k in range(n):
            agree = int(seq[k] == seq[k // 2])
            require((U[k] % 2) == agree, "synthetic phi parity")
        for b in range(2, n):
            c0 = seq[:b].count(0)
            c2 = seq[:b].count(2)
            for a in range(b):
                eq = sum(int(seq[k] == seq[k // 2]) for k in range(a, b))
                require(3 * min(c0, c2) >= (b - a) - eq, "synthetic phi complement")
    require(checks["synthetic phi complement"] > 0 and checks["synthetic phi parity"] > 0, "M2 nonzero")


def main():
    fixtures()
    for row in ROWS:
        trial(row, False)
    for row in ROWS:
        trial(row, True)
    symbolic_split()
    synthetic_phi_outer()
    for row in ROWS:
        literal(row)
    print("checks", sum(checks.values()), "negative", checks["negative"],
          "intervals", checks["interval"], "triples", checks["interval triples"],
          "splits", checks["half split"], "transports", checks["transport"])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="ascii", newline="\n")
    main()
