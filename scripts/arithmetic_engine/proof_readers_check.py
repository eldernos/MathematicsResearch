"""Replay finite reader certificates without importing the search or trusting its floors."""
from math import gcd, isqrt

VERSION = "readers-check/2"


def _require(condition, reason):
    if not condition:
        raise ValueError(reason)


def _same(actual, expected):
    _require(type(actual) is type(expected), "incorrect witness type")
    if type(expected) is dict:
        _require(actual.keys() == expected.keys(), "incorrect witness fields")
        for key, value in expected.items():
            _same(actual[key], value)
    elif type(expected) is list:
        _require(len(actual) == len(expected), "incorrect witness length")
        for a, b in zip(actual, expected):
            _same(a, b)
    else:
        _require(actual == expected, "incorrect reader value")


def _pell_row(n):
    # Binary powering of 3 + sqrt(8). No candidate Pell coefficient is an input.
    H, M = 1, 0
    for bit in bin(n)[2:]:
        H, M = H*H+8*M*M, 2*H*M
        if bit == "1":
            H, M = 3*H+8*M, H+3*M
    return M, H


def _endpoint(n, j):
    M, H = _pell_row(n)
    s = 3**j
    _require(n % 12 in (7, 11) and 3**6*s**8 <= M**8 < 3**7*s**8, "unselected start")
    B = H//3
    D = M*B
    _require(H == 3*B and gcd(M, B) == gcd(6, D) == 1, "invalid CRT factors")
    m, J = _pell_row(2*n)
    T = 3**(2*j+3)
    _require(T <= m < 3*T and T == 27*s*s, "wrong doubled power")

    F = isqrt(8*s*s)
    G = isqrt(8*T*T)
    K = isqrt(32*T*T)
    R = s*H - F*M
    rem = T*J - G*m
    _require(0 < R < M and 0 < rem < m and 2*T*J//m == K, "rational floor mismatch")
    # Divide the actual doubled numerator first. Recover the CRT quotient
    # from K and check the complete division identity, including its low bit.
    V = 9*s*s*J % D
    b, a = divmod(9*s*s, M)
    y = (-9*s*s) % B
    _require(V % M == a == 9*R*R % M and V % B == y, "missing CRT limb")
    t = V//M
    Q = K-9*B*b
    _require(0 <= t < B and B*Q+t == 8*M*(9*s*s+a), "invalid reduction quotient")
    _require(T*J == M*H*K+3*V and rem == 3*V + (M*H if V % 2 == 0 else 0),
             "wrong doubled lift")
    _require((F+R) % 2 == 1 and (K+1) % 4 == V % 4
             and (G % 2 == 1) == (V % 4 in (0, 3)), "wrong parity endpoint")
    fields = dict(j=j, M=hex(M), H=hex(H), s=hex(s), T=hex(T), F=hex(F), R=hex(R),
                  G=hex(G), K=hex(K), kappa=K-2*G, remainder=hex(rem), V=hex(V),
                  a=hex(a), b=hex(b), y=hex(y), t=hex(t), Q=hex(Q), parity=[F % 2, G % 2])
    return fields, F, G


def _mixed(n, witness):
    _require(1 <= n <= 11000 and n % 12 == 11, "not a mixed start")
    M, _ = _pell_row(n)
    j, s = 0, 1
    while s*3 <= M:
        s *= 3
        j += 1
    _require(3**40*s**50 <= M**50 < 3**41*s**50, "outside mixed window")
    cut = 2*j+3
    left, _, G = _endpoint(n, j)
    right, F, _ = _endpoint(2*n+1, cut+1)
    digit = F-3*G
    _require(0 <= digit <= 2 and int(right["s"], 16) == 3*int(left["T"], 16),
             "disconnected absolute clocks")
    signs = [(-1)**(G % 2), (-1)**(F % 2)]
    edge = dict(cut=cut, signs=signs, sign=-1 if digit == 1 else 1, trit_2sqrt2=digit)
    _require(signs[0]*signs[1] == edge["sign"], "parity and trit disagree")
    _same(witness, dict(left=left, right=right, edge=edge))
    return dict(evidence="Finite certificate", n=n, **edge,
                open="arbitrarily late flips and upper estimates for the signed sum")


def _transfer(lo, hi):
    """Product of the Euler recurrence matrices, highest index on the left."""
    if hi-lo == 1:
        return 4*lo+2, 1, 1, 0
    mid = (lo+hi)//2
    a, b, c, d = _transfer(mid, hi)
    e, f, g, h = _transfer(lo, mid)
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def _trits(floor):
    return "".join(str(floor//place % 3) for place in (9, 3, 1))


def _square(k, n, witness):
    _require(type(k) is int and 128 <= k <= 13500 and 1 <= n <= 130000, "Euler indices")
    a, b, c, d = _transfer(1, k)
    P, D = 3*a+b, a+b
    P0, D0 = 3*c+d, c+d
    sigma = 1 if k % 2 else -1
    _require(P*D0-P0*D == 2*sigma and D % 2 == 1, "wrong adjacent determinant")
    q = 3**n
    scale = 500*q*q
    _require(137*k*D*D <= scale <= 142*k*D*D, "wrong square scale")
    doubled = 2*q*q*P
    J = (2*doubled+D)//(2*D)
    residual = doubled-J*D
    _require(100*abs(residual) <= D, "failed half-integer test")
    # Rows k+1 and k+2 strictly bracket e. Both endpoints must read the
    # same nearest integer at n and the same three fractional trits at 2n.
    U, V = (4*k+2)*P+P0, (4*k+2)*D+D0
    X, Y = (4*k+6)*U+P, (4*k+6)*V+D
    _require(X*V-U*Y == 2*sigma, "wrong bracketing determinant")
    def floors(A, B):
        return ((2*q*A+B)//(2*B), 27*q*q*A//B, 54*q*q*A//B)
    p, first, second = floors(U, V)
    _require((p, first, second) == floors(X, Y), "ambiguous bracket")
    centered = q*P-p*D
    _require(2*abs(centered) < D and (sigma*centered**2*D0-residual) % D == 0,
             "wrong centered inverse residue")
    e, twice = _trits(first), _trits(second)
    _require("1" in e[:2] and twice[2] == "1", "wrong digit conclusion")
    readings = dict(e=e, twice_e=twice, first_e=2*n+1+e.index("1"),
                    first_twice_e=2*n+1+twice.index("1"))
    _same(witness, dict(k=k, n=n, seed=[[1, 1], [3, 1]], P=hex(P), D=hex(D),
                        previous=[hex(P0), hex(D0)], J=hex(J), residual=hex(residual),
                        centered=hex(centered), readings=readings))
    return dict(evidence="Finite certificate", dependency="Initialized Pade brackets for e (GF-575, paper input)", k=k, n=n, J_parity=J % 2, **readings,
                open="infinitely many initialized square hits")


def verify(task, witness):
    _require(type(task) is dict and type(task.get("kind")) is str
             and type(task.get("n")) is int and type(witness) is dict, "invalid reader input")
    if task["kind"] == "pell" and set(task) == {"kind", "n"}:
        return _mixed(task["n"], witness)
    if task["kind"] == "euler" and set(task) == {"kind", "k", "n"}:
        return _square(task["k"], task["n"], witness)
    raise ValueError("unknown reader task")
