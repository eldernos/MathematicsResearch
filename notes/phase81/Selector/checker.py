"""Finite identities for Phase 81 A. All phases are formal modulo one."""
import ast
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
import json
from math import factorial, isqrt
from pathlib import Path

source = Path(__file__)
data = json.loads(source.with_name("inputs.json").read_text(encoding="utf8"))


def check(condition, detail):
    if not condition:
        raise ValueError(detail)


def grid():
    empty = 0
    cases = 0
    for k in range(3, data["width_cap"] + 1):
        w = k // 3
        for j in range(1, data["grid_cap"] + 1):
            pts = [i*k//j for i in range(j+1)]
            rounded = [max(p for p in pts if p <= i) for i in range(k+1)]
            for a in range(k-w+1):
                b = a + w
                c, d = rounded[a], rounded[b]
                lost = set(range(a, b)) ^ set(range(c, d))
                check(c <= d and len(lost) <= 2*((k+j-1)//j), (k,j,a))
                empty += c == d
                cases += 1
    check(empty > 0, "empty rounded intervals missing")
    print(f"grid intervals={cases} empty={empty}")


def toy():
    for r, k in data["toy_shells"]:
        n0, w = 3**r, k//3
        end = n0 + 2*(n0//w)*w
        blocks = [set(range(m, m+2*w, 2)) for m in range(n0, end, 2*w)]
        check(set.union(*blocks) == set(range(n0, end, 2)), "partition")
        for b in data["bases"]:
            power, floor_x, low, high = 1, 0, 3**n0, 3**(3*n0)
            cuts = {}
            kept = dropped = nested = 0
            for n in range(6*n0):
                if power >= high:
                    break
                if power >= low:
                    while 3**(floor_x+1) <= power:
                        floor_x += 1
                    center = 2*((floor_x-r)//2)
                    l, u = center-2*k, center+k
                    check(3**(center+r) <= power < 3**(center+r+2), "center")
                    check((power*3**k <= 18*(u+1)*3**u), "scaled tail")
                    cuts[n] = (l, u)
                    if n-8*k in cuts:
                        check(cuts[n-8*k][1] <= l, "filtration")
                        nested += 1
                    if l < n0 or u >= end:
                        dropped += 1
                    else:
                        kept += 1
                        slots = set(range(l+1, center, 2))
                        start = n0+2*w*((l+1-n0+2*w-1)//(2*w))
                        full = next(block for block in blocks if block <= slots)
                        check(min(full) == start and max(full) <= u, "first block")
                        indices = sorted((center-m-1)//2 for m in full)
                        check(indices == list(range(indices[0], indices[0]+w))
                              and 0 <= indices[0] <= indices[-1] < k, "indices")
                        for m in full:
                            i = (center-m-1)//2
                            check(F(2*power, 3**m) == F(6*9**i*power, 3**center),
                                  "model numerator")
                power *= b
            check(power >= high and kept and dropped <= 2*(r+3*k+2+2*w)+2,
                  ("boundary", r,b))
            good = [n for n,(l,u) in cuts.items() if l >= n0 and u < end]
            check(good == list(range(good[0],good[-1]+1)), "consecutive")
            chunks = [good[i:i+k] for i in range(0,len(good)-k+1,k)]
            for before, after in zip(chunks,chunks[9:]):
                check(cuts[before[-1]][1] <= cuts[after[0]][0], "chunk nesting")
            print(f"toy r={r} b={b} kept={kept} dropped={dropped} nested={nested}")


def counts():
    # Each prefix count is maximized by taking the first slot.
    total = 0
    samples = 0
    for r in range(1, data["scale_cap"]+1):
        n, k, p = 3**r, max(3,r//4), max(1,r//2)
        w, v = k//3, max(1,p//12)
        q, rem = divmod(n,w)
        if r >= 12:
            check(4*k <= r and 9**(2*k) <= n and n >= 2*(r+2*k+2), "cap")
        if r >= 2:
            check(3**(r//2) <= isqrt(n), "early cost")
        for j in {1, w, w+1, q*w, n}:
            x = n+2*(j-1)
            upper = total + min(q,(j+w-1)//w)
            lower = total + min(q,j//w)
            check(lower <= upper <= lower+1 and upper <= isqrt(x)+x//v+r,
                  ("prefix",r,j))
            check(rem < w and q*w+rem == n, "division")
            if r >= 12:
                check(n-r-2*k-2 >= n//2 and 3*n-r+k < n+2*q*w, "ends")
            samples += 1
        total += q
    for w in range(1, data["permutation_cap"]+1):
        law = Counter(p.index(0) for p in permutations(range(w)))
        check(law == Counter({i: factorial(w-1) for i in range(w)}), "coupling")
        for size in range(w, 6*w+1):
            q, rem = divmod(size,w)
            for draws in product(range(w), repeat=q):
                chosen = [i*w+t for i,t in enumerate(draws)]
                bzero = [-1] + chosen + ([q*w] if rem else [])
                for j in range(size+1):
                    count = sum(x < j for x in chosen)
                    check(min(q,j//w) <= count <= min(q,(j+w-1)//w), "partial")
                    check(sum(x < j for x in bzero)-count == 1+(j > q*w),
                          "remainder")
    print(f"rapid shells={r} sampled prefixes={samples} permutation widths=1..{w}")


def conditional():
    p = data["pair"]
    w, l, u, v = (p[key] for key in ("width","lower","upper","later"))
    blocks = [range(a,a+2*w,2) for a in
              (p["first"]+2*w*j for j in range(p["blocks"]))]
    old = [s for s in blocks if s.start <= l]
    fresh = [s for s in blocks if s.start > l]
    check(old[-1][-1] > l and fresh[0][-1] <= u and
          any(s.start <= u < s[-1] for s in fresh) and
          any(s.start <= v < s[-1] for s in fresh), "straddles")
    hbn = p["h"] * p["base"]**p["n"]
    mult = p["base"]**p["lag"]
    weights = {m: F(2*hbn,m*3**m) for s in blocks for m in s}

    def phase(m, pair):
        return (weights[m]*((m <= u)-pair*mult*(m <= v))) % 1

    histories = 0
    for history in product(*old):
        for pair in (False, True):
            shift = sum(phase(m,pair) for m in history)
            direct = Counter((shift+sum(phase(m,pair) for m in draw)) % 1
                             for draw in product(*fresh))
            law = Counter({shift % 1: 1})
            for block in fresh:
                new = Counter()
                for t, count in law.items():
                    for m in block:
                        new[(t+phase(m,pair)) % 1] += count
                law = new
            check(law == direct, "formal phase convolution")
            for m in fresh[0]:
                check(phase(m,pair) == (weights[m]*(1-pair*mult)) % 1, "difference")
            histories += 1
    # Knowing that the straddling draw missed the first two slots forces the third.
    check(len([m for m in old[-1] if m > l]) == 1, "exposure control")
    print(f"formal laws={histories} fresh outcomes={w**len(fresh)} pair d={1-mult}")


def chunk():
    # One toy chunk. Compare a direct squared sum with the lag expansion
    # averaged by independent block convolutions, including partial upper blocks.
    blocks = [range(a,a+4,2) for a in range(27,51,4)]
    cuts = (37,39,39,41,43,45)
    b, k = 2, len(cuts)
    phases = [{m: F(b**(69+i)*2, m*3**m) if m <= u else F(0)
               for block in blocks for m in block} for i,u in enumerate(cuts)]
    direct = Counter()
    for draw in product(*blocks):
        values = [sum(row[m] for m in draw) for row in phases]
        direct.update((x-y) % 1 for x in values for y in values)
    moment = Counter({F(0): k*2**len(blocks)})
    for lag in range(1,k):
        for i in range(k-lag):
            law = Counter({F(0): 1})
            for block in blocks:
                new = Counter()
                for m in block:
                    diff = phases[i][m]-phases[i+lag][m]
                    if block[-1] <= cuts[i]:
                        check(diff == phases[i][m]*(1-b**lag), "common slot")
                    for t, count in law.items():
                        new[(t+diff) % 1] += count
                law = new
            for t, count in law.items():
                moment[t] += count
                moment[(-t) % 1] += count
    check(direct == moment, "chunk moment")
    print(f"chunk length={k} ordered terms={sum(direct.values())} phases={len(direct)}")


def controls():
    for k in range(6, data["width_cap"]+1):
        check((1-F(2,k))**k >= F(1,16), "bounded Bernoulli occupancy")
    for b in data["bases"]:
        for k in (3, 6, 9, 16):
            r = 4*k + 2*k*b
            check((b**k * 9**k)**2 <= 3**r, "growing frequency slack")
    check((10**5*9**6)**2 > 3**24, "saturated cap control")
    print("controls: straddle forced, Bernoulli floor, lag slack and cap failure")


check(not any(isinstance(x, ast.Assert) for x in ast.walk(ast.parse(
      source.read_text(encoding="utf8")))), "optimization-dependent test")
grid()
toy()
counts()
conditional()
chunk()
controls()
print("PASS")
