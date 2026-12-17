"""Independent replay for initialized Pell clocks. Standard library only.

Reconstruct both rows from powers of 1+sqrt(2), check the exact floors
by integer square roots, and test the candidate words on the two grids.
No optimizer, row selection rule or stored decimal approximation is trusted.
"""

from math import gcd, isqrt

VERSION = "pell-check/1"


def _require(ok, reason):
    if not ok:
        raise ValueError(reason)


def _number(value, low, high):
    _require(type(value) is int and low <= value <= high, "out-of-range integer")
    return value


def _same(given, expected):
    """Exact structure, including integer types. True and 1 are different."""
    _require(type(given) is type(expected), "wrong witness type")
    if type(expected) is dict:
        _require(given.keys() == expected.keys(), "wrong witness fields")
        for key in expected:
            _same(given[key], expected[key])
    elif type(expected) is list:
        _require(len(given) == len(expected), "wrong witness length")
        for x, y in zip(given, expected):
            _same(x, y)
    else:
        _require(given == expected, "wrong witness value")


def _row(n):
    # Direct multiplication by 1+sqrt(2), not the scalar residue recursion.
    p, q = 1, 0
    for _ in range(n):
        p, q = p+2*q, p+q
    return p, q, p*q, p*p+2*q*q


def _clock(task, w):
    _require(type(task) is dict and set(task) == {"residue", "multiple", "offset",
             "eighths", "claim"} and task["claim"] == "coupled", "unsupported claim")
    r = _number(task["residue"], 0, 11)
    a = _number(task["multiple"], 2, 3)
    d = _number(task["offset"], 0, 4)
    pair = task["eighths"]
    _require(type(pair) is list and len(pair) == 2, "bad window")
    lo = _number(pair[0], 0, 7)
    hi = _number(pair[1], lo+1, 8)
    rows = [[M % 36, H % 36] for _, _, M, H in map(_row, range(14))]
    _same(w["cycle"], rows)
    _require(rows[:2] == rows[12:], "cycle did not close")
    M0, H0 = rows[r]
    _require(gcd(M0, 6) == 1 and gcd(H0, 18) == 3, "odd CRT condition failed")
    k = _number(w["k"], 0, 6)
    # M_2^2/M^4 = 32+4/M^2, M_3/M^3 = 32+3/M^2.
    left, right = (32**4, 6**8) if a == 2 else (32**8, 35**8)
    bounds = [3**(8*k), left*3**(a*lo), right*3**(a*hi), 3**(8*k+8)]
    _same(w["bounds"], bounds)
    _require(bounds[0] <= bounds[1] < bounds[2] <= bounds[3], "no uniform update")
    return r, a, d, lo, hi, k


def _check_lifts(M, H, N, A, s, power, a, factor):
    F, R = divmod(s*H, M)
    G, rem = divmod(power*A, N)
    _require(F == isqrt(8*s*s) and G == isqrt(8*power*power), "false initialized floor")
    _require((R*R-s*s) % M == 0 and F % 2 == 1-R % 2, "first lift failed")
    if a == 2:
        D = H//3
        _require(N == 6*M*D and A == 2*H*H-1, "false double")
        V, residue = divmod(rem % (M*H), 3)
        _require(residue == 0 and rem == 3*V + (1-V % 2)*M*H, "false canonical lift")
        _require((power*A-rem) % 4 == 2*(G % 2), "second parity failed")
        x, y = (factor//3 * R**2) % M, -(power//3) % D
    else:
        D = 32*M*M+3
        _require(N == M*D and A == H*(D-2), "false triple")
        V = rem
        _require(G % 2 == 1-V % 2, "second parity failed")
        x, y = (factor*R**3) % M, (-2*H*power) % D
    _require(gcd(M, D) == gcd(6, M*D) == 1, "bad odd factors")
    _require(0 <= V < M*D and V % M == x and V % D == y, "noncanonical CRT")
    t = V//M
    # Check the signed quotient against the actual canonical lift.
    quotient, residue = divmod((y-x)*pow(M, -1, D)-t, D)
    _require(residue == 0, "lost reduction quotient")
    return dict(F=F, R=R, D=D, x=x, y=y, quotient=quotient, t=t,
                V=V, remainder=rem, G=G, sign=(-1)**((F+G) % 2))


def _grid(hit, p, q, s, e):
    _require(type(hit) is dict, "bad grid")
    m = _number(hit.get("m"), 1, min(e, 6))
    digit = _number(hit.get("digit"), 0, 2)
    M, Q = p*q, 3**m
    b = 1 if 9*s <= 4*M else 3
    # delta < s/M * (1/b + 1/10) <= 1/2 since Q <= M.
    _require(Q <= s <= M and (10+b)*s <= 5*b*M, "unproved shift bound")
    denominator = 2*b*M
    numerator = denominator*Q*s*p//q + (b*Q+2)*s
    phase = numerator % (Q*denominator)
    U, rem = divmod(phase, denominator)
    minus = (U-int(2*rem < denominator)) % Q
    actual = isqrt(2*(Q*s)**2) % Q
    _require((U-actual) % Q in (0, 1) and (actual-minus) % Q in (0, 1),
             "wrong grid or initialized word")

    def omits(word):
        for _ in range(m):
            word, trit = divmod(word, 3)
            if trit == digit:
                return False
        return True

    # Independently enumerate the full small avoiding language, including leading zeros.
    words = [w for w in range(Q) if omits(w)]
    up = [w for w in words if (U-w) % Q <= 1]
    down = [w for w in words if (w-minus) % Q <= 1]
    _require(len(up) == len(down) == 1 and up != down and actual not in words,
             "need two feasible but incompatible avoidance constraints")
    _same(hit, dict(m=m, digit=digit, b=b, numerator=numerator, U=U, minus=minus,
                    upper=up, lower=down))
    return m, digit, actual


def verify(task, witness):
    w = witness
    _require(type(w) is dict and set(w) == {"cycle", "bounds", "k", "factor", "n", "p",
             "q", "j", "s", "next_power", "lifts", "grids"}, "wrong Pell witness fields")
    r, a, d, lo, hi, k = _clock(task, w)
    n = _number(w["n"], 7, 480)
    _require(n % 12 == r and n % 2 == 1, "wrong residue")
    p, q, M, H = _row(n)
    _, _, N, A = _row(a*n)
    _same([w["p"], w["q"]], [p, q])
    _require(p*p-2*q*q == -1 and H*H-8*M*M == 1, "false Pell seed")
    j = _number(w["j"], d+1, 800)
    _require(3**(8*j+lo) <= M**8 < 3**(8*j+hi), "wrong logarithm interval")
    s, power, factor = 3**(j-d), 3**(a*j+k-d), 3**(k+(a-1)*d)
    _same([w["s"], w["next_power"], w["factor"]], [s, power, factor])
    _require(power == factor*s**a and power*3**d <= N < power*3**(d+1), "wrong update")
    lifts = _check_lifts(M, H, N, A, s, power, a, factor)
    _same(w["lifts"], lifts)
    hits = w["grids"]
    _require(type(hits) is list and 1 <= len(hits) <= 6, "bad grid count")
    checked = [_grid(hit, p, q, s, j-d) for hit in hits]
    lengths = [m for m, _, _ in checked]
    _require(lengths == sorted(set(lengths)), "repeated or unsorted grids")
    return {
        "evidence": "Finite certificate",
        "source": "GF-571 section 1 and notes/phase71/Pell/README.md",
        "scope": "One initialized n for all grid conflicts. Uniform update on this class and interval.",
        "recurrence": "P,H start at (0,1),(1,3). Each x[n+2]=6*x[n+1]-x[n] modulo 36.",
        "update": {"multiple": a, "j_increment": k, "earlier_cut": d, "power_factor": factor},
        "first": "R=[sH]_M, F=1-R mod 2",
        "second": ("D=H/3, V=CRT((factor/3)R^2,-next_power/3;M,D), 0<=V<MD. "
                   "2G=next_power*(2H^2-1)-3V-MH*[V even] mod 4" if a == 2 else
                   "D=32M^2+3, V=CRT(factor*R^3,-2H*next_power;M,D), 0<=V<MD. G=1-V mod 2"),
        "sign": lifts["sign"], "n": n,
        "conflicts": [dict(length=m, digit=digit, actual_word=word) for m, digit, word in checked],
        "open": "(-1)^(F+G) = -1 arbitrarily late, or arbitrarily late conflicts for one digit",
    }
