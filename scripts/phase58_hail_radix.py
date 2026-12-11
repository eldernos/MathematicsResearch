"""Independent exact native-radix audit for monic larger quadratic roots."""

from fractions import Fraction as F
from hashlib import sha256
import json
from math import isqrt


ROOTS = tuple((0, -d) for d in range(2, 33) if isqrt(d)**2 != d) + (
    (-1, -1), (11, 29), (17, 71), (2469134, 1524155677487),
    (10**18, -(10**18 // 2)), (10**24, -1),
)
BASES = (2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 16)
STAGES = tuple(str(b) for b in BASES)
N = 128
PARAMETERS = {"monic_polynomials": [list(r) for r in ROOTS], "radices": list(BASES),
              "prefix_cuts": [1, N], "window_depths": [0, 1, 2, 3, 4, 5],
              "post_run_intervals": "all prefixes plus empty and nonempty grid intervals"}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def pair(x):
    return [x.numerator, x.denominator]


def coefficient(b, e, depth):
    a = sum(j * b**(j - 1) for j in range(1, depth + 1))
    return F(2 * e * b**depth, (b - 1) * (2 + e * a))


def weighted_convolution(a, limit):
    r = [0] * (limit + 1)
    for i in range(1, limit):
        if a[i]:
            for j in range(i, limit + 1 - i):
                r[i + j] += a[i] * a[j] * (1 if i == j else 2)
    return r


def root_data(b, original):
    B, C = original
    disc = B * B - 4 * C
    s = isqrt(disc)
    check(disc > 0 and s * s != disc, "not a real irrational quadratic")
    integer_part = (s - B) // 2
    b0, c0 = 2 * integer_part + B, -(integer_part * integer_part + B * integer_part + C)
    check(0 < c0 <= b0, "positive normalization")
    limit = N + b0.bit_length() + 24
    h = b**limit
    p = (isqrt(disc * h * h) - b0 * h) // 2
    check(0 < p < h and p * p + b0 * h * p < c0 * h * h
          < (p + 1) * (p + 1) + b0 * h * (p + 1), "independent floor bracket")
    a = [0] * (limit + 1)
    for i in range(limit, 0, -1):
        p, a[i] = divmod(p, b)
    check(p == 0, "fractional prefix overflow")
    return a, b0, c0, integer_part


def post_run_audit(b, e, a, r, t, A, W, R, P, b0):
    L = 1 if e == 2 else 2
    bonus = max(0, min(e * (b - 1) * b**L, e * (b**(L + 1) - 1) - 2 * (b - 1)**2))
    gamma = e * (b - 1) * sum(j * b**(j - 1) for j in range(1, L + 1))
    capacity = 2 * (b - 1) + gamma + bonus * L
    weight = e * b**L + bonus
    Kplus = F(2 * weight, capacity)
    if e == 2:
        check(Kplus == F(3 * b - 2, 2 * (b - 1)), "even post-run coefficient")
    else:
        D = b**3 - 2 * (b - 1)**2 - 1
        check(bonus == D and Kplus == F(2 * (b * b + D), (b - 1) * (2 * b + 3) + 2 * D),
              "odd post-run coefficient")
    grid = (0, 1, 4, 7, 16, 29, 48, 65, 97, N)
    intervals = sorted({(0, v) for v in range(N + 1)} | {(u, v) for u in grid for v in grid if u <= v})
    q = [0] + [(P[m] - P[m - 1] + A[m // 2] - A[(m - 1) // 2]) // 2 for m in range(1, N + 1)]
    cases = [0, 0, 0]
    minimum = None
    below = 0
    for u, v in intervals:
        U = sum(q[u + 1:v + 1])
        Z = sum(n > 0 for n in q[u + 1:v + 1])
        pair_count = P[v] - P[u]
        diagonal = A[v // 2] - A[u // 2]
        check(2 * U == pair_count + diagonal, "exact unordered interval count")
        M = 0
        for m in range(u + 1, v + 1):
            bad = m < u + L + 2 or any(
                a[j] != 0 or (e == 2 and j % 2 == 0 and a[j // 2] % 2)
                for j in range(m - L - 1, m + 1))
            M += bad
            Wm = e + e * (b - 1) * sum(b**(j - 1) for j in range(1, L + 1)
                                     if not any(q[max(u + 1, m - j + 1):m + 1]))
            Jm = not any(q[max(u + 1, m - L):m])
            lhs = t[m] - Wm + bonus * max(q[m] - 1, 0)
            check(lhs >= bonus * Jm - (weight if bad else 0), "local post-run charge")
            if not bad and Jm:
                cases[min(q[m], 2)] += 1
                if q[m] == 1:
                    check(r[m] <= 2 * (b - 1)**2, "one pair weight")
        total = sum(t[u + 1:v + 1])
        check(M <= L + 1 + (L + 2) * (A[v] + (A[v // 2] if e == 2 else 0)),
              "post-run exception cap")
        check(total >= weight * (v - u - M) - (gamma + bonus * (L - 1)) * Z - bonus * U,
              "post-run covered-window bound")
        correction = b * (t[u] - t[v]) - b0 * (W[v] - W[u])
        check(R[v] - R[u] == (b - 1) * total + correction <= (b - 1)**2 * pair_count,
              "exact interval endpoints and pairs")
        margin = F(pair_count) - Kplus * (v - u)
        allowance = F(2 * weight * M + (gamma + bonus * L) * diagonal, capacity) - F(
            2 * correction, (b - 1) * capacity)
        check(margin + allowance >= 0, "positive post-run pair coefficient with exact error")
        below += margin < 0
        if minimum is None or margin < minimum[0]:
            minimum = margin, u, v
    return {"D": bonus, "K_plus": pair(Kplus), "L": L, "intervals": len(intervals),
            "previous_empty_case_counts_q_0_1_ge2": cases, "intervals_below_K_plus_length": below,
            "min_raw_margin": [pair(minimum[0]), minimum[1], minimum[2]]}


def audit(b, original, stream):
    a, b0, c0, integer_part = root_data(b, original)
    limit = len(a) - 1
    r = weighted_convolution(a, limit)
    t = [c0]
    A = [0]
    W = [0]
    R = [0]
    P = [0]
    support = [False] * (N + 1)
    odd = [0]
    exceptional = [0]
    for n in range(1, N + 1):
        A.append(A[-1] + (a[n] != 0))
        W.append(W[-1] + a[n])
        R.append(R[-1] + r[n])
        active = sum((a[i] != 0 and a[n - i] != 0) for i in range(1, n))
        check((active != 0) == (r[n] != 0), "pair support equivalence")
        support[n] = active > 0
        P.append(P[-1] + active)
        t.append(b * t[-1] - r[n] - b0 * a[n])
        check(1 <= t[n] <= (b - 1) * A[n] + b + b0, "positive carry envelope")
        diagonal = a[n // 2] if n % 2 == 0 else 0
        check((r[n] - diagonal) % 2 == 0, "diagonal parity")
        odd.append(odd[-1] + t[n] % 2)
        exceptional.append(exceptional[-1] + ((diagonal + b0 * a[n]) % 2 != 0))
        if b % 2 == 0:
            check(t[n] % 2 == (diagonal + b0 * a[n]) % 2
                  and odd[n] <= A[n] + A[n // 2], "even radix parity count")
    # Independent finite suffix of the Cauchy product with a strict infinite tail cap.
    suffix, unit = 0, 1
    cap = (b - 1) * limit + 1 + b0
    for n in range(limit - 1, -1, -1):
        suffix += (r[n + 1] + b0 * a[n + 1]) * unit
        unit *= b
        if n <= N:
            check(suffix < t[n] * unit < suffix + cap, "direct tail enclosure")
    e = 2 if b % 2 == 0 else 1
    stats = []
    for L in range(6):
        K = coefficient(b, e, L)
        missed = 0
        covered = [0] * (L + 1)
        carry_total = 0
        margins = []
        below = 0
        clean = 0
        exact_at_depth = 0
        for n in range(1, N + 1):
            carry_total += t[n]
            for j in range(1, L + 1):
                used = any(support[max(1, n - j + 1):n + 1])
                covered[j] += used
                check(2 * covered[j] <= j * (P[n] + A[n // 2]), "unordered coverage bound")
            retain = (n >= L and not any(a[max(1, n - L + 1):n + 1])
                      and all(x >= e for x in t[n - L:n + 1]))
            if retain:
                clean += 1
                bound = e + e * (b - 1) * sum(
                    b**(j - 1) for j in range(1, L + 1) if not any(support[n - j + 1:n + 1]))
                check(t[n] >= bound, "nested local windows")
                exact_at_depth += t[n] == bound
            else:
                missed += 1
            correction = b * (t[0] - t[n]) - b0 * W[n]
            check(R[n] == (b - 1) * carry_total + correction
                  and R[n] <= (b - 1)**2 * P[n], "weighted and unweighted pair sandwich")
            charge = e * (b - 1) * sum(b**(j - 1) * covered[j] for j in range(1, L + 1))
            check(carry_total >= e * b**L * (n - missed) - charge, "nested aggregate")
            sigma = sum(j * b**(j - 1) for j in range(1, L + 1))
            denominator = F((b - 1)**2 * (2 + e * sigma), 2)
            error = ((b - 1) * e * b**L * missed - correction
                     + F(e * (b - 1)**2 * sigma * A[n // 2], 2))
            check(P[n] >= K * n - F(error, denominator), "exact finite K_b inequality")
            count_cap = max(0, L - 1) + L * A[n]
            if e == 2:
                count_cap += (L + 1) * (1 + A[n] + A[n // 2])
            check(missed <= count_cap, "uniform exception budget")
            margins.append(F(P[n]) - K * n)
            below += margins[-1] < 0
        idx = min(range(N), key=margins.__getitem__)
        stats.append({"L": L, "K": pair(K), "clean": clean, "clean_equalities": exact_at_depth,
                      "P_N": P[N], "P_N_minus_KN": pair(margins[-1]), "below_Kn": below,
                      "min_margin": [idx + 1, pair(margins[idx])], "bad": missed})
    stream.update((json.dumps([original, b0, c0, integer_part, a[:N + 1],
                               r[:N + 1], t, A, W, R, P]) + "\n").encode())
    return {"polynomial": list(original), "normalized": [b0, c0], "floor": integer_part,
            "first_digits": a[1:17], "T1_count": sum(x == 1 for x in t[1:]),
            "odd_carry_count": odd[-1], "odd_coefficients": exceptional[-1],
            "windows": stats, "post_run": post_run_audit(b, e, a, r, t, A, W, R, P, b0)}


def compute(stage, dependency):
    b = int(stage)
    stream = sha256()
    rows = [audit(b, root, stream) for root in ROOTS]
    e = 2 if b % 2 == 0 else 1
    best = max(coefficient(b, e, L) for L in range(6))
    ties = [L for L in range(6) if coefficient(b, e, L) == best]
    check(ties == ({2: [0, 1], 3: [1, 2]}.get(b, [1] if e == 2 else [2])),
          "optimal checked depth")
    even = {"radix": b, "pairs": len(rows), "best_depths": ties, "K_b": pair(best),
            "row_stream_sha256": stream.hexdigest(), "roots": rows}
    if b == 2:
        # Smaller root of X² - L X + 1 has a negative initial carry and a long zero run.
        l = 1 << 20
        L = 20
        limit = 2 * L - 1
        h = 2**limit
        scaled_disc = (l * l - 4) * h * h
        p = (l * h - isqrt(scaled_disc) - 1) // 2
        check(p == 1 << (limit - L), "signed root sparse prefix")
        carries = [-1]
        for n in range(1, limit + 1):
            carries.append(2 * carries[-1] + (l if n == L else 0))
        check(carries[L:] == [0] * L, "signed zero-run control")
        even["signed_control"] = {"polynomial": [-l, 1], "carries": carries,
                                  "orientation": "smaller; not a positive-normalized root"}
    return even
