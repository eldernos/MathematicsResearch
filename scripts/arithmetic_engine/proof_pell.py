"""Exact search on initialized Pell rows. See notes/phase71/Pell/README.md for the proofs."""

from itertools import product
from math import gcd

VERSION = "pell/1"
MAX_N = 480
CONTROLS = {
    "independent": "R^2 = s^2 modulo M. The common power fixes the second cut.",
    "shifted": "V plus the CRT modulus passes both congruences but is not canonical.",
    "order-transfer": "At 577 the order of u is 16 but 32 does not divide ord(3) = 48.",
    "split-grid": "The two grids require one n, cut, length and initialized numerator.",
}


def domain(spec):
    keys = {"classes", "multiples", "offsets", "eighths"}
    if type(spec) is not dict or set(spec) - {"claims"} != keys:
        raise ValueError("expected classes, multiples, offsets, eighths and optional claims")
    axes = [spec[k] for k in ("classes", "multiples", "offsets", "eighths")]
    axes.append(spec.get("claims", ["coupled"]))
    count = 1
    for axis in axes:
        if type(axis) is not list or not axis:
            raise ValueError("expected nonempty lists")
        count *= len(axis)
    if count > 32:
        raise ValueError("at most 32 Pell tasks")
    for axis, allowed in zip(axes, (range(12), (2, 3), range(5))):
        if any(type(i) is not int or i not in allowed for i in axis):
            raise ValueError("invalid residue, multiple or earlier cut")
    for pair in axes[3]:
        if (type(pair) is not list or len(pair) != 2 or any(type(i) is not int for i in pair)
                or not 0 <= pair[0] < pair[1] <= 8):
            raise ValueError("require an increasing pair of endpoints in eighths")
    if any(type(c) is not str or c not in ("coupled", *CONTROLS) for c in axes[4]):
        raise ValueError("unknown Pell claim")
    axes[3] = [tuple(pair) for pair in axes[3]]
    return [dict(residue=r, multiple=a, offset=d, eighths=list(pair), claim=c)
            for r, a, d, pair, c in product(*(sorted(set(x)) for x in axes))]


def _cycle():
    # P,H each obey x[n+2] = 6*x[n+1] - x[n].
    rows = [[0, 1], [1, 3]]
    for _ in range(12):
        rows.append([(6*y-x) % 36 for x, y in zip(rows[-2], rows[-1])])
    return rows


def _endpoints(a, lo, hi):
    # Squared bounds for P[an]/P[n]^a. Take eighth powers throughout.
    lower, upper = (32, 36) if a == 2 else (32**2, 35**2)
    left = lower**4 * 3**(a*lo)
    right = upper**4 * 3**(a*hi)
    k = 0
    while 3**(8*(k+1)) <= left:
        k += 1
    return k, [3**(8*k), left, right, 3**(8*(k+1))]


def _rows(r, lo, hi):
    p, q, j, t = 1, 0, 0, 1
    for n in range(1, MAX_N+1):
        p, q = p+2*q, p+q
        if n < 7 or n % 12 != r:
            continue
        M = p*q
        while 3*t <= M:
            t *= 3
            j += 1
        if 3**lo * t**8 <= M**8 < 3**hi * t**8:
            yield n, p, q, j, t


def _lift(M, H, a, s, factor):
    F, R = divmod(s*H, M)
    power = factor*s**a
    if a == 2:
        D = H//3
        left, right = factor//3 * R**2, -power//3
        A = 2*H*H-1
    else:
        D = 32*M*M+3
        left, right = factor * R**3, -2*H*power
        A = H*(D-2)
    x = left % M
    # Preserve the quotient and the least CRT representative.
    quotient, t = divmod((right % D-x)*pow(M, -1, D), D)
    V = x+M*t
    rem = 3*V + M*H*(1-V % 2) if a == 2 else V
    G = (power*A-rem)//(2*M*H if a == 2 else M*D)
    return dict(F=F, R=R, D=D, x=x, y=right % D, quotient=quotient, t=t,
                V=V, remainder=rem, G=G, sign=1-2*((F+G) % 2))


def _avoids(word, m, digit):
    return all(word//3**i % 3 != digit for i in range(m))


def _conflicts(p, q, s, e):
    """Search both grids. Each alone must still admit an avoiding word."""
    M = p*q
    b = 1 if 9*s <= 4*M else 3
    hits = []
    for m in range(1, min(e, 6)+1):
        Q = 3**m
        z = 2*b*Q*s*p*p + (b*Q+2)*s
        U = z//(2*b*M) % Q
        V = (z-b*M)//(2*b*M) % Q
        for digit in (0, 2, 1):
            upper = [w for w in [U, (U-1) % Q] if _avoids(w, m, digit)]
            lower = [w for w in [V, (V+1) % Q] if _avoids(w, m, digit)]
            if upper and lower and set(upper).isdisjoint(lower):
                hits.append(dict(m=m, digit=digit, b=b, numerator=z, U=U, minus=V,
                                 upper=upper, lower=lower))
    return hits


def _reject(reason, **metrics):
    return dict(status="rejected", witness=None, reason=reason, metrics=metrics, missing=[])


def evaluate(task):
    if type(task) is not dict or set(task) != {"residue", "multiple", "offset", "eighths", "claim"}:
        return _reject("invalid Pell task")
    r, a, d = task["residue"], task["multiple"], task["offset"]
    try:
        domain(dict(classes=[r], multiples=[a], offsets=[d], eighths=[task["eighths"]],
                    claims=[task["claim"]]))
    except ValueError as error:
        return _reject(str(error))
    if task["claim"] in CONTROLS:
        return _reject(CONTROLS[task["claim"]])
    cycle = _cycle()
    u, v = cycle[r]
    if gcd(u, 6) != 1 or v % 3 or gcd(v//3, 6) != 1:
        return _reject("cycle does not give M and H/3 prime to 6", residues=[u, v])
    lo, hi = task["eighths"]
    k, bounds = _endpoints(a, lo, hi)
    if bounds[2] > bounds[3]:
        return _reject("endpoint bounds do not prove one exponent increment", bounds=bounds)
    factor = 3**(k+(a-1)*d)
    best = None
    for n, p, q, j, t in _rows(r, lo, hi):
        s = t//3**d
        hits = _conflicts(p, q, s, j-d)
        if not hits:
            continue
        lifts = _lift(p*q, p*p+2*q*q, a, s, factor)
        score = (len({h["digit"] for h in hits}), lifts["sign"] < 0, len(hits), -n)
        if best is None or score > best[0]:
            best = score, dict(cycle=cycle, bounds=bounds, k=k, factor=factor, n=n, p=p, q=q,
                               j=j, s=s, next_power=factor*s**a, lifts=lifts, grids=hits)
    if best is None:
        return _reject("no simultaneous grid conflict found through the row cap", cap=MAX_N)
    w = best[1]
    return dict(status="certified", witness=w, reason="uniform update and finite same-row conflict",
                metrics=dict(n=w["n"], increment=k, sign=w["lifts"]["sign"], grids=len(w["grids"])),
                missing=["arbitrarily late actual sign mismatches or a fixed target grid conflict"])
