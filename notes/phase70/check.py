"""Bounded integer checks for the paper. No assertions or floating point."""
from math import factorial, isqrt
from itertools import product
from collections import Counter

T = 10**24


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def rejects(fn):
    try:
        fn()
    except ArithmeticError:
        return
    raise ArithmeticError("mutation accepted")


def atan_floor(q, scale):
    return sum((-1)**i * (scale // ((2*i+1)*q**(2*i+1))) for i in range(50))


def pi_floor():
    # Machin. Each truncated arctangent has 50 roundings and tail <1 unit.
    b = 10**6
    require(5**101 > b*T, "Machin remainder")
    u = 16*atan_floor(5, b*T) - 4*atan_floor(239, b*T)
    require((u-1020)//b == (u+1020)//b, "pi rounding")
    return u//b


PI = pi_floor()


def cosine(a, q):
    # Error <= 50 units. For x <= pi, e_1 < 1 and e_j < 2 at j >= 2.
    a %= q
    x = 2*min(a, q-a)*PI//q
    w = x*x
    total = term = T
    for i in range(1, 21):
        term = term*w//(T*T*(2*i-1)*(2*i))
        total += (-1)**i*term
    return total


def row(m, p, q, n):
    r = m*p % q
    cols = []
    for _ in range(n):
        cols.append(cosine(r, q))
        r = 3*r % q
    return cols


def pell():
    require(4**42*T < factorial(42) and PI**2 < 10*T*T, "Taylor")
    for i, want in ((0, T), (1, T//2), (2, -T//2), (3, -T)):
        require(abs(cosine(i, 6) - want) <= 50, "special angle")
    for m in (1, 2):
        p = q = 1
        prev = None
        signs = Counter()
        last_cut = add = first = error = 0
        neg = pos = None
        for j in range(1, 257):
            require(p*p - 2*q*q == (-1)**j, "Pell norm")
            power = 1
            k = 0
            while power*3 <= q*q:
                k += 1
                power *= 3
            n = k - 6
            if n >= 1:
                a = row(m, p, q, n)
                # |sqrt(2)-p/q| < 1/(2q^2). Use pi < 4.
                bound = 50*n + (2*m*(3**n-1)*T + q*q-1)//(q*q)
                lo, hi = sum(a)-bound, sum(a)+bound
                if hi < 0:
                    signs["negative"] += 1
                    neg = (j, n, hi//T+1)
                elif lo > 0:
                    signs["positive"] += 1
                    pos = (j, n, lo//T)
                else:
                    signs["uncertain"] += 1
                if prev:
                    pp, qq, old, oldsum = prev
                    require(abs(p*qq-pp*q) == 1, "neighbor determinant")
                    require(n-old in (1, 2), "neighbor depth")
                    diff = sum(a[:old]) - oldsum
                    require(abs(diff)*q*qq <= 100*old*q*qq + 4*m*(3**old-1)*T,
                            "inherited difference")
                prev = p, q, n, sum(a)
                # Summable buffer, exact ceil(log_3(j^2)).
                t = 0
                while 3**t < j*j:
                    t += 1
                cut = n-t
                if cut > 0:
                    if not last_cut:
                        first = sum(a[:cut])
                    else:
                        require(0 <= cut-last_cut <= 2, "guarded increment")
                        add += sum(a[last_cut:cut])
                        error += (100*last_cut
                                  + (4*m*T*(3**last_cut-1)+q*qq-1)//(q*qq))
                    require(abs(sum(a[:cut]) - first - add) <= error, "guarded sum")
                    last_cut = cut
            p, q = p+2*q, p+q
        print("summable buffer", m, "last cut", last_cut, "added sum floor", add//T,
              "replacement error in millionths at most", (error*10**6+T-1)//T)
        print("Pell", m, sorted(signs.items()), "last certified negative", neg,
              "last certified positive", pos)


def prefixes(d, start):
    f = [start]
    for x in d:
        f.append(3*f[-1] + x)
    return f


def carry(p, a, b, mult):
    x = [p[0]] + [r-3*l for l, r in zip(p, p[1:])]
    f, u = [], []
    for i, xi in enumerate(x):
        col = sum(x[j]*x[i-j] for j in range(i+1)) - mult*a*xi
        if not i:
            col -= mult*mult*b
        f.append(col)
        u.append(col + (3*u[-1] if i else 0))
        require((u[-1]-p[i//2]) % 2 == 0, "duplicated parity")
    return x, f, u


def transitions(u, v):
    cost = abs(v-3*u)+2*(abs(v)-abs(u))
    require(cost >= abs(u)+abs(v), "triangle")
    if u % 2 and v % 2 and (v-3*u) % 4 == 0:
        require(cost >= 4, "odd edge")


def check_root(a, b):
    def floor(j, m):
        q = m*3**j
        return (q*a + isqrt(q*q*(a*a+4*b)))//2
    size = 256
    f = [floor(j, 1) for j in range(size+1)]
    g = [floor(j, 2) for j in range(size+1)]
    d = [r-3*l for l, r in zip(f, f[1:])]
    outer = [r-3*l != 1 for l, r in zip(g, g[1:])]
    P = [l+r+1 for l, r in zip(f, f[1:])]
    H = [2*i+1 for i in g]
    Z = [(l+r)//2 for l, r in zip(H, H[2:])]
    witness = None
    for tag, p, mult in (("P", P, 4), ("H", H, 4), ("Z", Z, 20)):
        x, col, u = carry(p, a, b, mult)
        J = 2
        K = max(J, abs(p[0]))
        mass = loss = pairs = 0
        for i in range(len(p)):
            mass += abs(x[i])
            require(4*abs(u[i]) <= 2*K*mass+3*K*K+2*abs(a*mult)*J, "real bound")
            if i:
                transitions(u[i-1], u[i])
                loss += 4 - abs(col[i]) - 2*(abs(u[i])-abs(u[i-1]))
                pairs += sum((x[j] % 2)*(x[i-j] % 2) for j in range(i+1))
            if tag == "P":
                require(loss <= 16*d[:i+1].count(1)+pairs, "edge charge")
                if i and u[i-1]*col[i] > 0 and witness is None:
                    witness = (i-1, u[i-1], col[i])
            elif tag == "H":
                require(u[i] % 2 and loss <= 0, "centered odd carry")
                require(mass-abs(x[0]) == 2*sum(outer[:i]), "centered mass")
            else:
                D = sum(d[j:j+4] in ([0, 0, 2, 2], [2, 2, 0, 0])
                        for j in range(i-1))
                require(mass-abs(x[0]) <= 2*(sum(outer[:i+2])-D), "second mass")
    print("root", a, b, "first same-sign (j,U_j,F_{j+1})", witness)


TOURS = ("20022020200202200022", "00022200202022020022")


def verify_tour(word):
    s = "0022"+word
    target = {''.join(w) for w in product("02", repeat=5) if w.count("2") in (2, 3)}
    require(len(word) == 20 and s.endswith("0022") and
            {s[i:i+5] for i in range(20)} == target, "tour edges")


def fake(d, b):
    f = prefixes(d, isqrt(b))
    p = [l+r+1 for l, r in zip(f, f[1:])]
    x, col, u = carry(p, 0, b, 4)
    K = max(2, abs(p[0]))
    L = sum(map(abs, x))
    Q = sum(abs(t)*sum(map(abs, x[:len(x)-i])) for i, t in enumerate(x))
    require(4*abs(u[-1]) > 2*K*L+3*K*K, "wrong tail not rejected")
    require(Q > 4*len(u), "coarse budget")
    require(2*sum(map(abs, u)) > Q + 3*(K*L+2*K*K), "true mass failure")
    for i in range(1, len(x)):
        transitions(u[i-1], u[i])
    rejects(lambda: require((u[-1]+1-p[(len(u)-1)//2]) % 2 == 0, "mutant parity"))


def controls():
    for tour in TOURS:
        verify_tour(tour)
    rejects(lambda: verify_tour("0"+TOURS[0][1:]))
    stages = 40
    mixed = "".join("0022"*(2*i)+"02"*(2*i) for i in range(1, stages+1))
    h = sum(w.count("0")*(w.count("0")-1)//2 + w.count("2")*(w.count("2")-1)//2 - 2
            for w in (mixed[i:i+4] for i in range(len(mixed)-3)))
    require(h == 2*stages-1 and len(mixed) == 6*stages*(stages+1), "mixture")
    print("mixture", len(mixed), h, "lag matches",
          [sum(x == y for x, y in zip(mixed, mixed[k:])) for k in (1, 2, 3)])
    for b in (2, 8):
        n = 32
        f = [isqrt(b*9**i) for i in range(n+1)]
        prefix = [r-3*l for l, r in zip(f, f[1:])]
        # Force divergence at the next place, even if the true tail omits 1.
        first = 0 if isqrt(b*9**(n+1))-3*f[-1] else 2
        for suffix in (mixed[:240], "0022"+TOURS[0]*12, "0022"+TOURS[1]*12):
            fake(prefix+[first]+list(map(int, suffix)), b)
    print("six splices pass duplicated parity and coarse budget, fail true tail and mass")


def grouped_cosines():
    # Periodic binary test with either no middle digit or a single insertion.
    # Ratios are exact rational orbits. Skip the two constant endpoint words.
    count = 0
    for bits in product("02", repeat=9):
        for j in range(-1, 9):
            s = "".join(bits)
            if j >= 0:
                s = s[:j]+"1"+s[j:]
            elif len(set(s)) == 1:
                continue
            w = s+s[:3]
            g = sum(w[i:i+2] in ("00", "22") for i in range(len(s)))
            d = sum(w[i:i+4] in ("0022", "2200") for i in range(len(s)))
            c = s.count("1")
            value = sum(row(1, int(s, 3), 3**len(s)-1, len(s)))
            targets = 8*g + g-d-2*c
            require(16*(value - 50*len(s) + c*T) >= T*targets, "periodic cosine")
            count += 1
    # The periodic equality 0022 would fail after increasing 1/2 by 1/100.
    value = sum(row(1, int("0022", 3), 80, 4))
    require(abs(value-T) <= 200, "sharp period")
    rejects(lambda: require(100*(value+200) >= 102*T, "sharpness mutation"))
    print("periodic cosine screens", count, "and sharp 0022")


def balanced(m):
    n = 192
    p = [(isqrt(8*m*m*9**j)+1)//2 for j in range(n+1)]
    x, _, u = carry(p, 0, 2*m*m, 1)
    require(all(abs(i) <= 1 for i in x[1:]), "nearest")
    # Work modulo 16 for the first lift, modulo 4 for the second.
    a = [i*pow(3, -j, 16) % 16 for j, i in enumerate(x)]
    v = [i*pow(3, -j, 16) % 16 for j, i in enumerate(u)]
    for current in range(m, 0, -1):
        mod = 16 if current == 2 or m == 1 else 4
        h = [sum(a[:i+1]) % 2 for i in range(n+1)]
        dh = [h[0]] + [r-l for l, r in zip(h, h[1:])]
        k = [2*t-d for t, d in zip(a, dh)]
        for i in range(n+1):
            require(v[i] % 2 == h[i//2], "balanced duplicate")
            require(x[i] != 0 or a[i] == 0, "support")
        val = [v[i]-sum(k[j]*h[i-j] for j in range(i+1)) for i in range(n+1)]
        if current == 1:
            require(all(t % 4 == 2 for t in val), "terminal obstruction")
        else:
            require(all(t % 4 == 0 for t in val), "descent")
            v = [t//4 % (mod//4) for t in val]
            a = [(t-d)//2 % (mod//4) for t, d in zip(a, dh)]
    print("balanced lifts", m, n, "nonzero corrections", sum(map(abs, x[1:])))


def main():
    for u, v in product(range(-32, 33), repeat=2):
        transitions(u, v)
    rejects(lambda: require(abs(1-3) >= 4, "dropped divisibility"))
    for a, b in ((0, 2), (0, 8), (1, 1), (2, 4)):
        check_root(a, b)
    controls()
    grouped_cosines()
    balanced(1)
    balanced(2)
    pell()
    print("PASS")


if __name__ == "__main__":
    main()
