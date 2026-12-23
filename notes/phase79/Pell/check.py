"""Exact finite regression tests. All inputs below, no alternate -O path."""
from fractions import Fraction as F
from math import factorial, gcd, isqrt

LAST = 512
GRID_FIRST, GRID_LAST = 24, 96
D = 10**9


def require(ok, *context):
    if not ok:
        raise ArithmeticError(context)


def atan_sum(q, terms):
    return sum(F((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(terms))


def constants():
    # Machin's identity with alternating bounds.
    lo = 16*atan_sum(5, 10) - 4*atan_sum(239, 5)
    hi = 16*atan_sum(5, 11) - 4*atan_sum(239, 4)
    require(3141592653 < D*lo < D*hi < 3141592654)
    require(8*F(35, 4)*F(6, 1000)**2 > F(1, 400))
    require(2*hi*F(198, 10000) < F(1, 8)-F(1, 3200))
    z = 2*lo*F(202, 10000)
    require(z-z**3/6 > F(1, 8)+F(1, 3200))
    require(F(15, 29*27) < F(1, 52))
    require(1-8*hi/26 > F(1, 32))
    require(2*hi*(F(1, 52)-F(1, 100)) < F(1, 16))
    require(2*hi*(F(9, 100)+F(1, 52)) < F(7, 8))
    eta = F(1, 2*3**9)
    b = F(1, 52)+eta
    require(9*eta < F(1, 243) and 1-16*hi*b > F(1, 32))
    require(2*lo*(F(1, 12)-b) > F(5, 13))
    z = F(5, 13)
    require(1-z*z/2+z**4/24 < F(15, 16))
    # Intersections on the circle for closed intervals in units of 1/10000.
    arcs = [(2440, 2560), (5198, 5202), (9798, 9802)]
    cases = 0
    for k, low in [(3, F(17, 405)), (9, F(7, 108))]:
        for a, b in arcs:
            for c, d in arcs:
                for sign in (-1, 1):
                    u, v = sorted([sign*low, sign*F(7, 54)])
                    left = F(k*a-d, 10000) + u
                    right = F(k*b-c, 10000) + v
                    require(left//1 == right//1 and left % 1 != 0, k, a, c, sign)
                    cases += 1
    print(f"closed arc exclusions={cases}")


def poly(z, terms):
    return sum((-1)**h * z**(2*h+1) / factorial(2*h+1) for h in range(terms))


def score(u, q):
    """Return lower and upper bounds in units of 1/D and a strict-hit bit."""
    if 4*u == q:
        return 3*D, 3*D, False
    # Distance to the closer zero of sine, in turns. Extend the upper
    # endpoint by the Lipschitz bound to avoid crossing the maximum.
    v = min(2*u, abs(q-2*u), 2*(q-u))
    h = v * 3141592653 // q
    z = F(h, D)
    lo = (D*poly(z, 8))//1
    hi = (D*poly(z, 7))//1 + 3
    if 2*u > q:
        lo, hi = -hi, -lo
    require(-D-10 <= lo <= hi <= D+10, u, q)
    a = 4*D + 7*lo - 8*lo*lo//D
    lower, upper = a-1-24*(hi-lo), a+24*(hi-lo)
    require(upper < 3*D or lower > 3*D, u, q)
    return lower, upper, upper < 3*D


def centered(r, m):
    return (r+m//2) % m - m//2


def rounded(p, q, s, parity):
    # Nearest q-grid point for y=parity+1/4. The radical is irrational.
    n = q*s*(4*parity+1) + 8*s*p + 4
    return ((n-isqrt(128*(q*s)**2)-1)//8) % q


def grid(row, p, q, t, lift):
    # Finite GF-588 analogues. No filter on T, update or offset-1 hit.
    P, e = p*q, (-1)**row
    bin_id = sum((3*t)**48 >= P**48 * 3**h for h in range(1, 48))
    target = (e*(2*bin_id+17)) % 96 + 96*(row//2 % 2)
    for n in range(1, 200001):
        k = 1 + 54*n
        f, u = divmod(k*t*p, q)
        if abs(192*u-target*q) > 4*q or gcd(k*(2*k-1), q) != 1:
            continue
        H, r = divmod(2*p*u-e*t, P)
        if f % 2 or (2*f+H if lift else f) % 27 or P <= 3*r < 2*P:
            continue
        s = t//27
        v = k*s*p % q
        require(27*v == u+(f % 27)*q)
        require(gcd(v, q) == gcd(s, q))
        require(gcd(2*p*v-e*s, P) == gcd(s, P))
        if lift:
            require(27*((2*p*v-e*s) % P) == r)
        else:
            require(27*v == u)
        return v
    raise ArithmeticError(("search exhausted", row, lift))


def windows(data, scores):
    # Independent trit counts at all absolute cuts, including skipped ones.
    count = {1: 0}
    power = 1
    while power < data[-1][2]*3**9:
        count[3*power] = count[power] + (isqrt(18*power**2) % 3 == 2)
        power *= 3
    blocks = 0
    for start, (_, _, s, _) in enumerate(data):
        lower = 0
        for end in range(start, len(data)):
            lower += scores[end][0] - 3*D
            twos = count[data[end][2]*3**9] - count[s]
            require(64*lower >= D*(33*(end-start+1)-31-8361*twos), start, end)
            blocks += 1
    print(f"true subintervals={blocks} trits checked={len(count)-1}")


def main():
    constants()
    p, q, t = 1, 0, 1
    series = {key: [] for key in ("true", "even", "odd", "J", "lift")}
    for row in range(1, LAST+1):
        p, q = p+2*q, p+q
        while 3*t <= p*q:
            t *= 3
        if row < 3:
            continue
        s, e = t//27, (-1)**row
        require(27*s == t and t <= p*q < 3*t and p*p-2*q*q == e)
        u = s*p % q
        require(27*u == (t*p % q) + (t*p//q % 27)*q)
        require(s*(p*p+2*q*q)//(p*q) == isqrt(8*s*s))
        series["true"].append((row, q, s, u))
        if GRID_FIRST <= row <= GRID_LAST:
            for parity, key in enumerate(("even", "odd")):
                series[key].append((row, q, s, rounded(p, q, s, parity)))
            for lift, key in enumerate(("J", "lift")):
                series[key].append((row, q, s, grid(row, p, q, t, lift)))
    for key, data in series.items():
        scores = [score(u, q) for _, q, _, u in data]
        if key == "true":
            windows(data, scores)
        fail = near = 0
        counts = {3: 0, 9: 0}
        prev = None
        for h, (row, q, s, u) in enumerate(data):
            lo, hi, hit = scores[h]
            if key == "true":
                require(not hit or isqrt(8*s*s) % 2 == 1)
                if row in (3, 4, 6):
                    require({3: 5*u == 2*q and s == 1, 4: 4*u == q,
                             6: hit and isqrt(18*s*s) % 3 == 1}[row])
            if h == 0:
                continue
            old, Q, S, U = data[h-1]
            k = s//S
            counts[k] += 1
            require(row == old+1 and k*S == s and gcd(Q, q) == 1)
            err = centered(Q*u-k*q*U+(-1)**old*s, Q*q)
            if prev is not None:
                require((err+k*prev) % Q == 0)
            prev = err
            fail += err != 0
            near += 12*abs(err) < q
            if key == "true":
                require(err == 0)
                a, b, _ = scores[h-1]
                require(max(a-3*D, 3*D-b, lo-3*D, 3*D-hi) > D//400)
            if key in ("even", "odd"):
                require(abs(err) < 5*q)
        hits = sum(v[2] for v in scores)
        if key in ("even", "J"):
            require(hits == 0)
        if key == "odd":
            require(hits == len(data))
        if key == "lift":
            require(0 < hits < len(data))
        lower = sum(v[0] for v in scores)//(len(data)*1000)
        upper = -((-sum(v[1] for v in scores))//(len(data)*1000))
        print(f"{key} {data[0][0]}..{data[-1][0]} K3={counts[3]} K9={counts[9]} "
              f"hits={hits} errors={fail} small={near} mean*10^6=[{lower},{upper}]")


if __name__ == "__main__":
    main()
