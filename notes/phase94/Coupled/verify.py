"""Exact small cases for Phase 94 F. Python 3.10+, standard library only."""

from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import sys


ORIGIN = (0, 1, 0, 1)
BIASES = (Q(1, 4), Q(1, 2))
REPORT = []
REJECTED = []


class Failure(ValueError):
    pass


def check(ok, label):
    if not ok:
        raise Failure(label)


def reject(label, function, *args):
    try:
        function(*args)
    except Failure as exc:
        check(str(exc) == label, "unexpected failure during " + label)
        REJECTED.append(label)
    else:
        raise Failure("corruption accepted: " + label)


def digest(values):
    return sha256(" ".join(map(str, values)).encode("ascii")).hexdigest()


def weights(n, p):
    return tuple(p ** w.bit_count() * (1 - p) ** (n - w.bit_count())
                 for w in range(1 << n))


def advance(s, w, n, a2=5, c2=1):
    u, m, v, h = s
    j = k = 0
    for t in range(n):
        b = (w >> t) & 1
        e = (u + b) & 1
        f = (v + b) & 1
        u, m = ((u + m*b) * 3**e + e) // 2, m * 3**e
        v, h = ((v + h*b) * a2**f + c2*f) // 2, h * a2**f
        j += e
        k += f
    return (u, m, v, h), j, k


def direct(y, a, n):
    j = 0
    for _ in range(n):
        e = y & 1
        j += e
        y = (y * a**e + e) // 2
    return y, j


def jumps(s, n=3, a2=5, c2=1):
    result = []
    for w in range(1 << n):
        _, j, k = advance(s, w, n, a2, c2)
        result.append((j, j - k))
    return result


def mean_z(js, prob):
    return sum(d * mass for (_, d), mass in zip(js, prob))


def check_support(pair):
    check(pair in ((0, 1), (3, 0)), "projected carry")


def check_local():
    laws = [weights(3, p) for p in BIASES]
    minimum = Q(1)
    for u, m, v, h in product(range(8), range(1, 8, 2), range(8), range(1, 8, 2)):
        s = u, m, v, h
        js = jumps(s)
        for w in range(8):
            (l, a, r, b), j, k = advance(s, w, 3)
            check((l, j) == direct(u+m*w, 3, 3) and (r, k) == direct(v+h*w, 5, 3)
                  and (a, b) == (m * 3**j, h * 5**k), "affine lifting")
        for p, law in zip(BIASES, laws):
            pos = sum(mass for (_, d), mass in zip(js, law) if d > 0)
            neg = sum(mass for (_, d), mass in zip(js, law) if d < 0)
            check(min(pos, neg) >= p**3, "escape")
            if p == Q(1, 2):
                minimum = min(minimum, pos, neg)
                check(mean_z(js, law) == 0 and sum(a > 0 for a, _ in js) == 7,
                      "fair jumps")
        if (u, v) == (0, 1):
            nxt = advance(s, 0, 1)[0]
            check((nxt[0] % 4, nxt[2] % 4) == (0, 3), "one-step witness")
            nxt = advance(s, 0, 2)[0]
            check(nxt[0] % 2 == nxt[2] % 2 == 0, "two-step witness")
            check(mean_z(js, laws[0]) <= -Q(1, 4), "negative drift")
        if (u, v) == (7, 0):
            check(mean_z(js, laws[0]) >= Q(3, 8), "positive drift")
    for p in (*BIASES, Q(3, 4)):
        check(mean_z(jumps(ORIGIN, 2), weights(2, p)) == -p*(1-2*p), "origin")
        check(mean_z(jumps((0, 1, 1, 1), 1), weights(1, p)) == 2*p-1, "bias")
    reject("projected carry", check_support, (0, 3))
    REPORT.append(f"local states=1024 fair_min_sign={minimum} origin_2_p1/4=-1/8")


def uniform(table, size, count):
    check(len(table) == size and set(table.values()) == {count}, "carry balance")


def stationary(r, l, d):
    # Each word separately transports the uniform input law at l+d to l.
    M = 1 << (r-2)
    N = 1 << (l+d)
    L = 1 << l
    size = M*M*L*L
    slopes = [[pow(a, j, 1 << r) for j in range(M)] for a in (3, 5)]
    check(all(len(set(row)) == M and row[-1]*a % (1 << r) == 1
              for row, a in zip(slopes, (3, 5))), "slope order")
    out = [Counter() for _ in range(1 << d)]
    moves = Counter()
    for x, z in product(range(M), repeat=2):
        m, h = slopes[0][x], slopes[1][(x-z) % M]
        for u, v in product(range(N), repeat=2):
            moves[x, z, (u ^ v) & 1] += 1
            for w, dest in enumerate(out):
                (b, m1, c, h1), j, k = advance((u, m, v, h), w, d)
                i, t = (x+j) % M, (z+j-k) % M
                check((m1 % (1 << r), h1 % (1 << r))
                      == (slopes[0][i], slopes[1][(i-t) % M]), "slope transition")
                dest[i, t, b % L, c % L] += 1
    for dest in out:
        uniform(dest, size, 1 << (2*d))
    for x, z in product(range(M), repeat=2):
        check(moves[x, z, 0] - moves[(x-1) % M, z, 0]
              == moves[(x-1) % M, (z-1) % M, 1] + moves[x, (z+1) % M, 1]
              - 2*moves[x, z, 1], "one-step balance")
    for p in BIASES:
        prob = weights(d, p)
        law = Counter()
        for site in out[0]:
            mass = sum(pr * dest[site] for pr, dest in zip(prob, out)) / (M*M*N*N)
            check(mass == Q(1, size), "stationary mass")
            law[site[:2]] += mass
        collision = sum(v*v for v in law.values())
        check(set(law.values()) == {Q(1, M*M)} and collision == Q(1, M*M)
              and M*M == 2**(2*r-4), "uniform entropy")
        REPORT.append(f"r={r} p={p} carry={l+d}->{l} words={1<<d} "
                      f"sites={size} collision={collision} H={2*r-4} bits")
    dest = out[0].copy()
    dest[0, 0, 0, 0] += 1
    reject("carry balance", uniform, dest, size, 1 << (2*d))


def drift_table(a, p, t):
    # Exact conditional expected parity at t minus 1/2, indexed at t+1 bits.
    mod = 1 << (t+1)
    slopes = sorted({pow(a, j, mod) for j in range(mod)})
    prob = weights(t, p)
    tab = {}
    for m, u in product(slopes, range(mod)):
        sign = sum(pr * (2*(direct(u+m*w, a, t)[0] & 1)-1)
                   for w, pr in enumerate(prob))
        tab[m, u] = (1-2*p) * sign / 2
    return tab


def step_prediction(prev, a, p, mod, m, u):
    total = Q(0)
    for b, mass in enumerate((1-p, p)):
        e = (u+b) & 1
        v = ((u+m*b) * a**e + e) // 2
        total += mass * prev[(m * a**e) % mod, v % mod]
    return total


def correction():
    for a, p in product((3, 5), BIASES):
        q = p*p + (1-p)**2
        tables = []
        squares = []
        for t in range(6):
            tab = drift_table(a, p, t)
            norm = sum(z*z for z in tab.values()) / len(tab)
            check(norm <= (1-2*p)**2 * q**max(t-2, 0) / 4, "prediction norm")
            squares.append(norm)
            if t:
                for (m, u), value in tab.items():
                    check(value == step_prediction(tables[-1], a, p, 1 << t, m, u),
                          "prediction recursion")
            tables.append(tab)
        # Truncation F[6] = immediate drift + P F[5], without dropping the tail.
        sums = []
        for n in (5, 6):
            sums.append({(m, u): sum(table[m % (2 << t), u % (2 << t)]
                                      for t, table in enumerate(tables[:n]))
                         for m, u in tables[n-1]})
        for (m, u), value in sums[1].items():
            check(value == tables[0][1, u % 2]
                  + step_prediction(sums[0], a, p, 32, m, u), "Poisson recursion")
        REPORT.append(f"a={a} p={p} prediction_L2_squared=" + ",".join(map(str, squares)))


def variable_inputs():
    # Inhomogeneous product and a dependent law with all single-flip ratios in [1/3,3].
    n = 5
    profile = (1, 2, 3, 1, 3)
    independent, dependent = [], []
    for w in range(1 << n):
        mass = 1
        for i, num in enumerate(profile):
            mass *= num if w & (1 << i) else 4-num
        independent.append(mass)
        dependent.append(1 + 2*((w.bit_count() + (w >> 1)) % 2))
    for name, masses in (("profile", independent), ("dependent", dependent)):
        verify_tilt(masses)
        total = sum(masses)
        for a in (3, 5):
            square = 0
            slopes = {pow(a, j, 1 << n) for j in range(1 << n)}
            for m, u in product(slopes, range(1 << n)):
                centered = 0
                for w, mass in enumerate(masses):
                    y = u+m*w
                    sign = 2*(direct(y, a, n-1)[0] & 1)-1
                    e = y & 1
                    c = ((u+m*(w & 1))*a**e+e)//2
                    tail = c + m*a**e*(w >> 1)
                    check(sign == 2*(direct(tail, a, n-2)[0] & 1)-1, "tail update")
                    centered += sign*mass
                square += centered**2
            norm = Q(square, 4*total**2 * len(slopes) * (1 << n))
            check(norm <= Q(5, 8)**(n-3)/4, "variable prediction")
            REPORT.append(f"{name} a={a} last_prediction_L2_squared={norm}")



def jump_law(js, prob):
    law = Counter()
    for jump, mass in zip(js, prob):
        law[jump] += mass
    return law


def stationary_system(kernels, M):
    sites = list(kernels)
    n = len(sites)
    idx = {site: j for j, site in enumerate(sites)}
    mat = [[Q(i == j) for j in range(n)] + [Q(0)] for i in range(n)]
    for j, (x, z) in enumerate(sites):
        for (a, d), mass in kernels[x, z].items():
            mat[idx[(x+a) % M, (z+d) % M]][j] -= mass
    mat[-1] = [Q(1)] * (n+1)
    for j in range(n):
        pivot = next((i for i in range(j, n) if mat[i][j]), None)
        check(pivot is not None, "stationary rank")
        mat[j], mat[pivot] = mat[pivot], mat[j]
        mat[j] = [v / mat[j][j] for v in mat[j]]
        for i in range(n):
            if i != j and mat[i][j]:
                mat[i] = [u-mat[i][j]*v for u, v in zip(mat[i], mat[j])]
    pi = {site: row[-1] for site, row in zip(sites, mat)}
    check(sum(pi.values()) == 1 and min(pi.values()) >= 0, "stationary probability")
    transported = Counter()
    for (x, z), mass in pi.items():
        for (a, d), prob in kernels[x, z].items():
            transported[(x+a) % M, (z+d) % M] += mass*prob
    check(transported == Counter(pi), "stationarity")
    return pi


def energy(F, G, M):
    check(sum(v * G[site] for site, v in F.items()) * M*M
          == sum(F.values()) * sum(G.values()), "flux identity")


def flux_test(kernels, pi, M):
    # Unit-box smoothing. Two boxes at distance t overlap by (1-|t|)_+.
    F, G = Counter(), Counter()
    for (x, z), mass in pi.items():
        law = kernels[x, z]
        check(sum(d * prob for (_, d), prob in law.items()) == 0, "centering")
        for (a, d), prob in law.items():
            w = mass * prob
            for i in range(a):
                for j in (i, i+1):
                    F[(x+j) % M, (z+d) % M] += w/2
            sign = 1 if d > 0 else -1
            for i in range(abs(d)):
                # Integrate (|d|-i-t) against 1-t and t on [0,1].
                h = Q(abs(d)-i, 2)
                G[x, (z+sign*i) % M] += w * (h-Q(1, 6))
                G[x, (z+sign*(i+1)) % M] += w * (h-Q(1, 3))
    energy(F, G, M)
    check(min(F.values()) > 0 and min(G.values()) > 0, "positive flux")
    check(len(set(G.values())) > 1, "nonconstant flux")
    F[max(G, key=G.get)] += 1
    reject("flux identity", energy, F, G, M)


def collapsed():
    # BA-362 is a stationary exponent model. Its chosen carries fail check_local.
    M = 4
    for p in BIASES:
        kernels = {}
        for x, z in product(range(M), repeat=2):
            m, h = pow(3, x, 8), pow(5, (x-z) % M, 8)
            minus = jump_law(jumps((0, m, 1, h)), weights(3, p))
            plus = jump_law(jumps((7, m, 0, h)), weights(3, p))
            if z in (0, M//2):
                law = {j: (minus[j]+plus[j])/2 for j in minus.keys() | plus.keys()}
            else:
                law = minus if z < M//2 else plus
            kernels[x, z] = law
        pi = stationary_system(kernels, M)
        check(pi[0, 1] > 0, "unliftable mass")
        if p == Q(1, 2):
            flux_test(kernels, pi, M)
        else:
            reject("centering", flux_test, kernels, pi, M)
        REPORT.append(f"collapsed M={M} p={p} collision={sum(v*v for v in pi.values())} "
                      f"pi_sha256={digest(pi.values())}")


def barrier_test(law, label):
    # Green, hit probability and stopped coordinate by triangular elimination.
    M, L, k = 8, 8, 3
    lo, hi = -L+k, 2*L-k-1
    check(sum(law.values()) == 1 and sum(v*d for (_, d), v in law.items()) == 0,
          "barrier drift")
    check(sum(v for (a, _), v in law.items() if a > 0) == Q(7, 8)
          and sum(v for (_, d), v in law.items() if d > 0) >= Q(1, 8), "barrier escape")
    green, hit, stopped = {}, {}, {}
    sq = 0
    stay = law.get((0, 0), 0)
    for x in reversed(range(M)):
        for z in range(lo, hi+1):
            core = 0 <= z < L
            g = (1 + (3*x+z) % 5) if core else 0
            sq += g*g
            u, q, s = Q(g), Q(0), Q(0)
            for (a, d), prob in law.items():
                if not (a or d):
                    continue
                key = x+a, z+d
                if x+a < M and lo <= z+d <= hi:
                    u += prob * green[key]
                    q += prob * hit[key]
                    s += prob * stopped[key]
                else:
                    s += prob * (z+d)
            green[x, z] = u/(1-stay)
            hit[x, z] = Q(1) if core else q/(1-stay)
            stopped[x, z] = Q(z) if core else s/(1-stay)
            check(stopped[x, z] == z, "optional stopping")
    peak = max(green.values())
    check(7*peak**2 <= 96*L*sq, "ABP")
    face = []
    for x, z in product(range(M), (*range(-L, lo), *range(hi+1, 2*L))):
        q = sum(v*hit.get((x+a, z+d), 0) for (a, d), v in law.items())
        u = sum(v*green.get((x+a, z+d), 0) for (a, d), v in law.items())
        check(u <= peak*q and L*q <= 5, "incoming face")
        face.append(q)
    REPORT.append(f"ABP {label} box={len(green)} hit_max={max(face)} "
                  f"green_sha256={digest(green.values())}")


def barriers():
    barrier_test(jump_law(jumps(ORIGIN), weights(3, Q(1, 2))), "origin fair")
    for p in BIASES:
        law = Counter()
        for u, v in product(range(8), repeat=2):
            for key, pr in jump_law(jumps((u, 1, v, 1)), weights(3, p)).items():
                law[key] += pr/64
        barrier_test(law, f"Haar p={p}")
    reject("barrier drift", barrier_test,
           jump_law(jumps(ORIGIN), weights(3, Q(1, 4))), "biased origin")



def verify_tilt(masses):
    n = len(masses).bit_length()-1
    check(all(3*mass >= masses[w ^ (1 << i)]
              for w, mass in enumerate(masses) for i in range(n)), "two-sided tilt")


def forecast_test(masses, l=2):
    n = len(masses).bit_length()-1
    levels = [masses]
    while len(levels[-1]) > 1:
        v = levels[-1]
        levels.append([x+y for x, y in zip(v[:len(v)//2], v[len(v)//2:])])
    levels.reverse()
    total = levels[0][0]
    moments = [Q(0)]
    for row in levels[1:]:
        moments.append(sum(Q(row[i ^ 1]**2, w*total) for i, w in enumerate(row)))
    cost, energy_sum = Q(0), Q(0)
    for i in range(1, n-l+1):
        row, dest = levels[i], levels[i+l]
        for u, mass in enumerate(row):
            ratio = Q(row[u ^ 1], mass)
            change, variance = Q(0), Q(0)
            for w in range(1 << l):
                j = u + (w << i)
                a, b = Q(dest[j], mass), Q(dest[j ^ 1], row[u ^ 1])
                next_ratio = Q(dest[j ^ 1], dest[j])
                check(next_ratio/ratio == b/a, "forecast ratio")
                change += abs(a-b)
                variance += a*(next_ratio-ratio)**2
            check(change**2 <= 9*variance, "forecast Cauchy")
            cost += change**2 * mass / total
            energy_sum += variance * mass / total
    check(energy_sum == sum(moments[i+l]-moments[i] for i in range(1, n-l+1))
          and 0 < cost <= 9*energy_sum <= 81*l, "forecast telescoping")
    return cost


def character_controls():
    check(6*127**256 < 128**256, "tilt separation")
    values = ((1, 0), (0, 1), (-1, 0), (0, -1))
    targets = [(Q(1, 4), -Q(1, 4)), (0, 0), (Q(1, 128), Q(3, 128))]
    for n, expected in zip((3, 6, 9), targets):
        roots = [values[(2*a-d) % 4] for a, d in jumps(ORIGIN, n)]
        pair = tuple(Q(sum(v), len(roots)) for v in zip(*roots))
        check(pair == expected, "rebound")
        if n == 3:
            continue
        g = max(zip(*roots), key=lambda v: sum(x*x for x in v))
        g = [x if sum(g) >= 0 else -x for x in g]
        masses = [2+x for x in g]
        verify_tilt(masses)
        check(6*sum(x*w for x, w in zip(g, masses)) >= sum(masses), "tilt mean")
        cost = forecast_test(masses)
        reject("two-sided tilt", verify_tilt, [100] + masses[1:])
        REPORT.append(f"tilt n={n} forecast_cost={cost}")
    REPORT.append("rebound n=3,6,9: (1-i)/4,0,(1+3i)/128")


def state_controls():
    for w in range(64):
        for s, c in ((ORIGIN, 1), ((0, 1, 0, -1), -1)):
            _, j, k = advance(s, w, 6, 3, c)
            check(j == k, "diagonal")
        _, j, k = advance((-w, 1, -w, 1), w, 6)
        check(j == k == 0, "post-selection")
    check(advance((0, 1, 1, 1), 4, 3, 3)[0] == (2, 3, 2, 3), "coalescence")
    coset = {pow(3, j, 16) for j in range(4)}
    check(not coset.intersection({-m % 16 for m in coset}), "cosets")
    count = 0
    for u, m, v, h in product(range(16), coset, range(16), coset):
        ds = [d for _, d in jumps((u, m, v, h), 4, 3, -1)]
        check(min(ds) < 0 < max(ds), "equal-multiplier escape")
        count += 1
    REPORT.append(f"diagonal and post-selection words=64 disjoint_states={count}")


def main():
    check_local()
    stationary(4, 1, 3)
    stationary(5, 2, 2)
    correction()
    variable_inputs()
    collapsed()
    barriers()
    character_controls()
    state_controls()
    check("flux identity" in REJECTED, "missing flux corruption")
    REPORT.append("rejected: " + ", ".join(REJECTED))
    REPORT.append("PASS finite checks only")
    sys.stdout.buffer.write(("\n".join(REPORT) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
