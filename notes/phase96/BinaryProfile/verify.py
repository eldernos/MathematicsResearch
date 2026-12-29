"""Exact model checks for the binary profile note. No project imports."""

import ast
import sys
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path


def check(ok, label):
    if not ok:
        raise ValueError(label)


def audit(data):
    check(b"\r" not in data, "line endings")
    for node in ast.walk(ast.parse(data)):
        check(not isinstance(node, (ast.Assert, ast.Div)), "syntax")
        if isinstance(node, ast.Constant):
            check(type(node.value) in (str, int, bool, bytes, type(None)), "literal")
        if isinstance(node, (ast.Name, ast.Attribute)):
            name = node.id if isinstance(node, ast.Name) else node.attr
            check(name not in ("float", "complex"), "constructor")


def orbit(a, d):
    check(0 < a < d and d % 2 and gcd(a, d) == 1, "cut")
    xs = [a]
    while (x := 2 * xs[-1] % d) != a:
        xs.append(x)
    return xs


def word(j, q, v):
    # A cell midpoint under translation by v, independently of transport.
    y = 2 * j + 1
    result = 0
    for _ in range(q):
        bit = y < 2 * (2 * v - q) or 4 * (2 * v - q) < y < 2 * v
        result = 2 * result + int(bit)
        y = (y + 2 * v) % (2 * q)
    return result


def lift(re, rb, E, B, g, approx):
    ell = gcd(B, E // g)
    step = B * E // ell
    check(step == lcm(E, B * g), "modulus")
    common = g * ell
    check((rb - re) % common == 0, "incompatible")
    k = (rb - re) // common * pow(E // common, -1, B // ell)
    return approx - (approx - re - E * k) % step


def model(a, d, left, right, mutation=""):
    xs = orbit(a, d)
    p = len(xs)
    q = 2 * d // gcd(a + d, 2 * d)
    v = q * (a + d) // (2 * d)
    n = pow(v, -1, q)
    B, E = 2**p - 1, 2**q - 1
    f, K = 5 * q // d, 10 * B
    ordered = sorted(xs)
    weights = {x: 2**(p-i) for i, x in enumerate(xs)}
    if mutation == "weight":
        weights[a] += 1
    check(sum(weights.values()) == 2 * B, "weight")

    def piece(rank):
        low = ordered[:rank]
        T = sum(weights[x] * (x - d * int(x not in low)) for x in xs)
        U = sum(weights[x] * x for x in low)
        check((T - p * a) % d == 0, "tilt")
        y = F(q * (5 * T - B * (3 * d - 7 * a)), 10 * d * B)
        check(0 < y < F(q * a, d) and y.denominator > 1, "row")
        j, rem = divmod(int(y * K), K)
        check(K * y == K * j + rem and (n * rem - 10 * p) % d == 0, "offset")
        N = word(j, q, v)
        placed = (low[-1] if low else 0) * E < d * N < (ordered + [d])[rank] * E
        return T, U, j, rem, N, placed

    Tr, Ur, j, b, Nr, pr = piece(left)
    Ts, Us, end, c, Ns, ps = piece(right)
    D = end - j
    check(D > 0, "cells")
    inside = ordered[left:right]
    C = sum(weights[x] for x in inside)
    check(Ts - Tr == d * C and (Us - Ur - a * len(inside)) % d == 0, "visits")
    dr, ds = p * Nr - left * E, p * Ns - right * E
    if pr and ps and len(inside) == 1:
        x = inside[0]
        rho = p * x - d * left + int(mutation == "rank")
        check(d * dr == rho * E - p * (x * E - d * Nr), "rank")
        check(d * ds == (rho - d) * E + p * (d * Ns - x * E), "right rank")

    # Direct cell integration and an independent kink expansion.
    words = [word(i, q, v) for i in range(j, end + 1)]
    integral = K * sum(words[:-1]) - b * Nr + c * Ns
    exact = F(f * E * (Us - Ur) - integral, f)
    check(exact.denominator == 1, "integer")
    exact = int(exact)
    h = gcd(p, q)
    g = 2**h - 1
    ell = gcd(B, E // g)
    cutoff = d.bit_length() + ell.bit_length() + 2
    approx = total = E * (Us - Ur) - d * C * Nr
    times = []
    for i in range(j + 1, end + 1):
        m = (-n * i) % q
        e = q - m - 5
        check(e >= 0 and words[i-j] - words[i-j-1] == 5 * 2**e, "seam")
        times.append(m)
        term = (5 * Ts - B * (3*d - 7*a + 10*d*i//q)) * 2**e
        check(term > 0, "positive")
        total -= term
        if m < cutoff:
            approx -= term
    check(exact == total, "integral")
    if len(inside) == 1:
        Y0 = C * (E * inside[0] - d * Ns)
        V = gcd(B, Ns - Nr)
        check(exact % B == (Y0 - Tr * (Ns - Nr)) % B, "linear")
        linear = Y0 % V == 0 and (
            Tr - Y0 // V * pow((Ns - Nr) // V, -1, B // V)
        ) % (B // V) == 0
        check(linear == (exact % B == 0), "reduced linear")
    X = pow(2, n, E)
    A = pow(X, D, E) * (K - c + c * X) - (K - b + b * X)
    re = -5 * pow(X, j + 1, E) * A * pow(32*f*(X-1)**2, -1, E) % E
    J = sum(2**((n*i-5) % h) * i for i in range(j + 1, end + 1))
    rb = (E*(Us-Ur) - Ts*Ns + Tr*Nr +
          B*((3*d-7*a)*((Ns-Nr)//5) + (10*d//q)*J)) % (B*g)
    check((re + int(mutation == "endpoint")) % E == exact % E, "endpoint")
    check((rb + int(mutation == "sweep")) % (B*g) == exact % (B*g), "sweep")
    check(0 <= 4 * ell * (approx - exact) < B * E, "tail")
    check(lift(re, rb, E, B, g, approx) == exact, "lift")
    check((exact - a * (len(inside)*E - p*(Ns-Nr))) % d == 0, "count")
    L = max(times) + 5
    W = sum(2**(max(times)-m) for m in times) + int(mutation == "span")
    check(Ns - Nr == 5 * W * 2**(q-L) and W % 2, "span")
    if d in (25, 121, 169):
        r = {25: 5, 121: 11, 169: 13}[d]
        index = (r - 1) * r // p
        s = 2**(q // d) + int(mutation == "parity")
        check(pow(2, q, r) == s % r, "parity")
        if len(inside) % r == 0:
            k = len(inside) // r
            raw = index * k * (s - 1) * 2**L + s * 5 * W
            count = len(inside) * E - p * (Ns - Nr)
            check((raw - index * 2**L * (count // r)) % r == 0, "reduction")
            odd = raw - (s - 1) * r * 5 * W
            error = F(count, E)
            check(odd % 2 and odd == F((s - 1) * index * 2**L, r) * error
                  + 5 * W + F((s - 1) * (r - 1) * 5 * W, E), "odd difference")
    check(exact % 2**min(q-L, p-max(xs.index(x) for x in inside)) == 0, "carry")
    H = gcd(D, h)
    check((exact + (Ts-Tr)*Nr) % (2**H - 1) == 0, "fold")
    return (p, q, D, int(pr and ps), int(dr * ds < 0),
            (exact > 0) - (exact < 0), int(approx != exact))


def thirds(change=False):
    d = 81
    for a in (25, 26):
        xs = orbit(a, d)
        H = len(xs) // 2
        G = 2**H - 1
        check(H == 27 and all(x+y == d for x, y in zip(xs, xs[H:])), "pair")
        masks = []
        for z in (F(7, 13), F(4, 7)):
            T = sum(2**(2*H-i)*(x-d*int(x > d*z)) for i, x in enumerate(xs))
            R = sum(2**(-i % H) for i, x in enumerate(xs[:H]) if d*(1-z) < x < d*z)
            check((T - d*R) % G == 0, "thirds")
            masks.append(R)
        lo, hi = masks
        if change:
            hi = lo
        check(all((hi*2**m-lo) % G for m in range(H)), "rotation")


def scales():
    low, high = 640229913544984, 640229913545000
    for k in range(1, 20):
        a = (2**k - 1) * (low - 1)
        b = (2**k - 1) * (high + 1)
        check(a // 2**50 == b // 2**50 and
              min(a % 2**50, 2**50 - b % 2**50) > (2**k+1)*2**18, "spacing")
    # Start the run in the ninth sweep period.
    for a, d in ((17, 53), (15, 47), (35, 109)):
        xs = orbit(a, d)
        p = len(xs)
        z = F(640229913544990, 2**50)
        i = xs.index(min(xs))
        length = 0
        while 2**(length+1)*min(xs) < d:
            length += 1
        check(length > 0, "run")
        def partial(m):
            return m*z - sum(xs[k % p] < d*z for k in range(m))
        start = 8*p + i
        check(partial(start) - partial(start+length) == length*(1-z), "prefix")


def reject(label, action):
    try:
        action()
    except ValueError as error:
        check(str(error) == label, "wrong rejection")
        return
    raise ValueError("accepted mutation")


def main():
    audit(Path(__file__).read_bytes())
    thirds()
    scales()
    rows = ["d=81 both parities: 54 folded shifts rejected",
            "spacing 1..19 and three prefix differences checked",
            "a d left right | P Q D placed opposite sign omitted"]
    for args in ((17, 53, 29, 30), (15, 47, 9, 10), (35, 109, 20, 21),
                 (35, 109, 19, 21), (54, 169, 85, 89), (6, 25, 10, 15),
                 (25, 121, 46, 68), (8, 27, 11, 14)):
        rows.append(" ".join(map(str, (*args, "|", *model(*args)))))
    for key in ("weight", "rank", "endpoint", "sweep", "span"):
        reject(key, lambda: model(35, 109, 20, 21, key))
    reject("rotation", lambda: thirds(True))
    reject("parity", lambda: model(6, 25, 10, 15, "parity"))
    reject("incompatible", lambda: lift(0, 1, 2**18-1, 63, 63, 0))
    for key, bad in (("line endings", b"x=0\r\n"), ("syntax", b"assert 0"),
                     ("syntax", b"x=1/2"), ("literal", b"x=1j"),
                     ("literal", b"x=0.1"), ("constructor", b"x=float(1)"),
                     ("constructor", b"x=complex(1)")):
        reject(key, lambda: audit(bad))
    rows.append("15 corruptions rejected")
    sys.stdout.buffer.write(("\n".join(rows)+"\n").encode("ascii"))


if __name__ == "__main__":
    main()
