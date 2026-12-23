"""Finite exact controls. Run with python3 -I -B check.py, also with -O."""
import json
from fractions import Fraction
from itertools import product
from math import factorial
from pathlib import Path

CFG = json.loads(Path(__file__).with_name("inputs.json").read_text(encoding="utf8"))
S = CFG["scale"]


def require(ok, *context):
    if not ok:
        raise ValueError(context)


def joint():
    b, depth = CFG["axis_base"], CFG["axis_depth"]
    q = b**depth
    for d in CFG["dimensions"]:
        axes = {(0,) * d}
        for j, t in product(range(d), range(depth)):
            axes.add(tuple(b**t if i == j else 0 for i in range(d)))
        sums = {(0,) * d}
        for r in range(1, d+1):
            sums = {tuple((a+c) % q for a, c in zip(x, y))
                    for x in sums for y in axes}
            if r < d:
                require(all(0 in x for x in sums), d, r)
        # The d sums include the product grid. Test strict covering radius 1/4.
        best = []
        for m in range(1, q+1):
            grid = sorted({0} | {m*b**t % q for t in range(depth)})
            if max(y-x for x, y in zip(grid, grid[1:]+[q])) < q//2:
                target = set(product(grid, repeat=d))
                require(target <= {tuple(m*a % q for a in x) for x in sums}, d, m)
                best.append(m)
        require(best and q not in best, d)
        print("axes d,depth,points,d-sums,grid successes,first m:",
              d, depth, len(axes), len(sums), len(best), best[0])
    # Complete-period mean square equals collision count divided by n^2.
    # Two dependent frequencies, nontrivial finite kernel, two samples.
    t = CFG["torsion_order"]
    xs = [(j, 0) for j in range(t)]
    ys = [(0, j) for j in range(t)]
    for h, k in [(1, 0), (2, 0), (0, 3), (2, -3), (t, 0)]:
        def collisions(points):
            vals = [(h*a+k*c) % t for a, c in points]
            return Fraction(sum(x == y for x in vals for y in vals), len(vals)**2)
        z = [(a, c) for a, _ in xs for _, c in ys]
        means = [collisions(points) for points in (xs, ys, z)]
        require(means[2] <= min(means[:2]), h, k)
        if (h, k) == (2, 0):
            require(means[0] == Fraction(2, t), means)
        if h == t:
            require(means[2] == 1, means)
        print("torsion h,means:", (h, k), *means)


def pi_bounds():
    # Alternating arctangent series in Machin's identity.
    def partial(q, n):
        return sum(Fraction((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(n))
    low = 16*partial(5, 16)-4*partial(239, 17)
    high = 16*partial(5, 17)-4*partial(239, 16)
    return int(S*low), int(S*high)+1


PL, PH = pi_bounds()
require(CFG["mode"] == 1 and PH < 4*S and 4**31*S < factorial(31), "precision")


def cos_bounds(a, q):
    # |angle| <= pi. Enclose degree 30 Taylor terms by outward rounding.
    a = min(a, q-a)
    lo, hi = 2*PL*a//q, -(-2*PH*a//q)
    l = u = left = right = S
    for i in range(2, 31, 2):
        den = S*S*i*(i-1)
        l, u = l*lo*lo//den, -(-u*hi*hi//den)
        if i % 4:
            left, right = left-u, right-l
        else:
            left, right = left+l, right+u
    return left-1, right+1


def floor_log3(x):
    l, u = 0, x.bit_length()
    while u-l > 1:
        mid = (l+u)//2
        if 3**mid <= x:
            l = mid
        else:
            u = mid
    require(3**l <= x < 3**(l+1), x)
    return l


def digits(n, length):
    out = []
    for _ in range(length):
        n, a = divmod(n, 3)
        out.append(a)
    return out[::-1]


def stoneham():
    last = CFG["stoneham_last_level"]
    q = {k: 2**(3**k) for k in range(1, last+3)}
    d = {k: 3**k*v for k, v in q.items()}
    r = {k: floor_log3(d[k]) for k in range(1, last+2)}
    end = r[last+1]
    guard = 40
    # Independent rational enclosure of the true digits, including lookahead.
    p = sum(Fraction(1, d[k]) for k in range(1, last+2))
    factor = 3**(end+guard)
    head = int(factor*p)
    require(head == int(factor*(p+Fraction(2, d[last+2]))), "guard")
    true = digits(head, end+guard)
    true_cos = []
    den = 3**guard
    a = head % den
    for n in reversed(range(end)):
        a = a//3 + true[n]*(den//3)
        lo, hi = cos_bounds(a, den)
        require(2*PH < den, "tail")
        true_cos.append((lo-1, hi+1))
    true_cos.reverse()
    stitch = true[:r[1]]
    switched = set()
    model = true_cos[:r[1]]
    A = 1
    print("k start stop residue(mod 8) carry suffix outer middle cos-sum bounds /", S)
    for k in range(1, last+1):
        start, stop, Q = r[k], r[k+1], q[k]
        residue = A*pow(3, start-k, Q) % Q
        require(residue in range(1, Q) and residue % 8 in (1, 3), k)
        y, left, right = residue, 0, 0
        for n in range(start, stop):
            lo, hi = cos_bounds(y, Q)
            model.append((lo, hi))
            left, right = left+lo, right+hi
            z, y = divmod(3*y, Q)
            stitch.append(z)
            require(abs(left-right) < S, k, n)
        u, v = divmod(3**stop*A, d[k])
        carry = int(v*d[k+1]+3**stop*d[k] >= d[k]*d[k+1])
        require(u+carry == head//3**(end+guard-stop), "carry", k)
        require(digits(u, stop-start) == stitch[start:stop], "digits", k)
        w = stop
        while carry and w > start and stitch[w-1] == 2:
            w -= 1
            switched.add(w)
            require(true[w] == 0, k, w)
        for n in range(start, w):
            require(true[n] == stitch[n]+int(carry and n == w-1), k, n)
        pairs = [3*true[n]+true[n+1] for n in range(start, stop)]
        print(k, start, stop, residue % 8, carry, stop-w,
              sum(z not in (0, 8) for z in pairs), sum(z != 4 for z in pairs), left, right)
        # Same cycle, even same mod-8 class. Preserve section length when clipping.
        if k >= 3:
            length = floor_log3(Q)-3
            require(0 < length < stop-start and Q//2 % 8 == 0, k)
            for center, sign in [(0, 1), (Q//2, -1)]:
                y = center + residue % 8
                total = 0
                for _ in range(length):
                    require(9*y//Q == (0 if sign == 1 else 4), k, y)
                    lo, hi = cos_bounds(y, Q)
                    total += S-lo if sign == 1 else S+hi
                    y = 3*y % Q
                require(total < S, "shifted gap", k)
        A = 1+3*Q*Q*A
    require(switched, "no signed test")
    # Include the seam after the final scanned level.
    stitch.append(3*(A*pow(3, end-last-1, q[last+1]) % q[last+1])//q[last+1])
    delta = [0]*9
    z = left = right = ml = mu = outer = middle = joins = 0
    for n in range(end):
        N = n+1
        joins += int(N in r.values())
        z += int(n in switched)
        pair = 3*true[n]+true[N]
        delta[pair] += 1
        delta[3*stitch[n]+stitch[N]] -= 1
        outer += int(pair not in (0, 8))
        middle += int(pair != 4)
        cost = 4*(joins+1)
        require(all(abs(v-z*((i == 0)-(i == 8))) <= cost for i, v in enumerate(delta)), N)
        left += true_cos[n][0]
        right += true_cos[n][1]
        ml += model[n][0]
        mu += model[n][1]
        require(max(right-ml, mu-left) <= 7*S*(joins+1), "transfer", N)
        for count, low, high in [(outer, N*S-right, N*S-left),
                                 (middle, N*S+left, N*S+right)]:
            excess = max(0, 5*high-(5*count+2)*S)
            require(excess**2 <= 27*(count*S)**2, "upper", N)
            require(20*low >= count*S, "lower", N)
        if N in (end, r[last]+(end-r[last])//2):
            print("prefix outer middle Z signed-00 signed-22 true cos bounds:",
                  N, outer, middle, z, delta[0], delta[8], left, right)
    print("all prefixes:", end, "switched digits (1-based):", sorted(n+1 for n in switched))


if __name__ == "__main__":
    joint()
    stoneham()
