"""Phase 84 A. Finite certificate only. All comparisons use integers or Fractions."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json
from math import factorial, isqrt
from pathlib import Path


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


data = json.loads(Path(__file__).with_name("inputs.json").read_text(encoding="ascii"))
bits = data["bits"]
scale = 1 << bits


def atan_inv(q):
    return sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(24))


pi = 16*atan_inv(5) - 4*atan_inv(239)
pi_error = F(20, 49*5**49)
# Round radians downward, then round both coordinates downward, all at scale.
require(2*pi_error < F(1, scale) and 2*pi < 7, "Machin error")
require(F(7**64, factorial(64)) < F(1, scale), "Taylor error")


@lru_cache(None)
def phase(t):
    require(0 <= t < 1, "unreduced turn")
    x = (2*pi*t*scale).__floor__()
    # Taylor through order 63 with common denominator 63! * scale^63.
    den = factorial(63)*scale**63
    a = [0, 0]
    power = 1
    for j in range(64):
        a[j % 2] += (-1)**(j//2)*power*(den//(factorial(j)*scale**j))
        power *= x
    return tuple(v*scale//den for v in a)


def norm2(v):
    return sum(x*x for x in v)


def inverse(t):
    # Regularized reciprocal with matching radius 1.
    return 1/t if abs(t) >= 1 else 3*t - 3*t**3 + t**5


def controls():
    for j in (-1, 1):
        t = F(j)
        require((3*t-3*t**3+t**5, 3-9*t**2+5*t**4, -18*t+20*t**3)
                == (1/t, -1/t**2, 2/t**3), "join")
    require([inverse(F(s)) for s in (-3, 0, 2)] == [F(-1, 3), 0, F(1, 2)], "poles")
    require(inverse(F(-1, 2)) == F(-37, 32), "negative interior")
    require(F(-2, 3)*inverse(F(-4, 3))+0*inverse(F(0)) == F(1, 2), "division")
    lo = sum(F(2, m*3**m) for m in range(1, 12, 2))
    hi = lo + F(1, 12*3**11)
    def certified(a, b):
        return a > 0 or b < 0
    require(certified(lo, hi) and certified(lo-1, hi-1)
            and not certified(lo-hi, hi-lo), "coefficient certificate")
    require(3 < 1/(1-lo) < 1/(1-hi) < 4, "reciprocal enclosure")
    require(phase(F(0)) == (scale, 0), "zero")
    for a, b in data["turn_examples"]:
        z = phase(F(a, b) % 1)
        require((scale-6)**2 <= norm2(z) <= (scale+6)**2, "unit norm")
    require(abs(phase(F(1, 2))[0]+scale) <= 6, "negative real")
    print("C2 joins, signed division, zero pole, certified unit controls OK")


def geometry():
    count = empty = 0
    births = {}
    for r in range(65):
        N = 3**r
        K = max(3, r//4) if r else 1
        w = max(1, K//3)
        c = N//K
        require(4*N+1 <= 8*K*c and c*K <= N and 2*w-1 <= K, "schedule")
        for i in range(w):
            births.setdefault(i, r)
        if r >= 32:
            require(N > 2560*r**6, "centered threshold")
        if r > 5:
            continue
        for b in data["bases"]:
            low, high = 3**N, 3**(3*N)
            n, power = 0, 1
            while power < low:
                power *= b
                n += 1
            start = n
            E = 3*N-2*(N % w)
            while power < high:
                # B is the greatest even j with 3^(r+j) <= b^n.
                B = 0
                while 3**(r+B+2) <= power:
                    B += 2
                l, u = B-2*K, B+K
                threshold = u+2*K
                require(3**(r+B) <= power and
                        3**(r+threshold+threshold % 2) <= power*b**(8*K), "nest")
                if l >= N and u < E:
                    first = N+2*w*((l+1-N+2*w-1)//(2*w))
                    require(l < first <= first+2*w-2 <= B, "fresh")
                n += 1
                power *= b
                count += 1
            empty += n == start
            require(n-start <= 4*N+1, "prefix count")
    require(empty and list(births.values()) == [0, 24, 36, 48, 60], "births")
    print("schedule r=0..64 births", list(births.values()), "starts", count, "empty", empty)


r, K, w = (data[k] for k in ("shell", "K", "toy_width"))
N = 3**r
past = tuple(data["past"])
blocks = tuple(range(N, 3*N-2*(N % w), 2*w))
candidates = list(product((0, 1), repeat=len(blocks)))
require((N, K, w, past, blocks) == (9, 3, 2, (1, 0, 0), (9, 13, 17, 21)), "fixture")
# One frozen reversed pair in shell 1, one deterministic remainder.
histories = [(1, 0, 0), (0, 1, 0)]
starts = []
for n in range(N, 3*N):
    B = (n-r)//2*2
    l, u = B-2*K, B+K
    if N <= l and u < 3*N-2*(N % w):
        starts.append((n, l, u))
require([n for n, _, _ in starts] == list(range(18, 24)), "retention")


def labels(history, candidate):
    result = [0, *history]
    for bit in candidate:
        result.extend((bit, 1-bit))
    return result + [0]


def turn(history, candidate, n, u, pattern, h, nonlinear):
    lab = labels(history, candidate)
    X = sum(F(2*pattern[lab[m//2]], m*3**m) for m in range(1, u+1, 2))
    value = F(-2, 3)*X**2*inverse(2*X-1) if nonlinear else X
    return (h*3**n*value) % 1


def centered(history, a, n, l, u, pattern, h, nonlinear):
    def obs(c):
        return turn(history, c, n, u, pattern, h, nonlinear)
    # Direct completion only through the upper cut, keeping later bits fixed.
    fresh = [j for j, m in enumerate(blocks) if l < m <= u]
    direct = Counter()
    for replacement in product((0, 1), repeat=len(fresh)):
        c = list(a)
        for j, bit in zip(fresh, replacement):
            c[j] = bit
        direct[obs(c)] += 1
    # Independent grouping of ALL candidates by the visible slot labels.
    # A visible first slot determines both slots for this width.
    key = labels(history, a)[:(l+1)//2]
    group = [c for c in candidates if labels(history, c)[:(l+1)//2] == key]
    full = Counter(obs(c) for c in group)
    require(full == Counter({t: k*(len(group)//direct.total()) for t, k in direct.items()}),
            "conditional law")
    z = phase(obs(a))
    return tuple(F(z[j])-sum(k*phase(t)[j] for t, k in direct.items())/F(direct.total())
                 for j in (0, 1))


def stage(history):
    scores = []
    nonzero = ties = 0
    for a in candidates:
        worst = F(0)
        for pattern, nonlinear in product(data["patterns"], (False, True)):
            opposite = []
            for h in data["frequencies"]:
                total = (0, 0)
                prefix = [0]
                for n, l, u in starts:
                    dz = centered(history, a, n, l, u, pattern, h, nonlinear)
                    nonzero += dz != (0, 0)
                    total = tuple(x+y for x, y in zip(total, dz))
                    prefix.append(norm2(total))
                if pattern == [0, 0]:
                    require(max(prefix) == 0, "constant tie")
                    ties += 1
                opposite.append(prefix)
                worst = max(worst, max(prefix))
            require(all(abs(isqrt(int(x))-isqrt(int(y))) <= 24*len(starts)+2
                        for x, y in zip(*opposite)), "signed prefixes")
        scores.append(isqrt(int(worst))//N)
    require(nonzero and ties and len(set(scores)) > 1, "vacuous score")
    require(F(12*len(starts), N*scale)+F(1, scale) < F(1, 4*r), "score precision")
    winner = scores.index(min(scores))
    print("past", history, "nonzero", nonzero, "tied tests", ties, "winner", candidates[winner],
          "score units", min(scores), "of", scale)
    return scores


controls()
geometry()
print("toy starts", starts)
original = stage(past)
other = stage(histories[1])
require(original != other, "past must affect nonlinear test")
print("all finite controls passed")
