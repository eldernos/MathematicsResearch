"""Phase 48 Lane W1-D: exact replay of the log 2 base-4 location probe.

Only int and fractions.Fraction are used.  There are no floats and no assert
statements, so the output is identical under `python` and `python -O`.
"""

from fractions import Fraction as Q
from math import lcm


N_FAM = 600          # largest n in the subsequence families
TERMS = 1300         # Taylor order for the reference enclosure of ln 2
ONE32, ONE4, ONE3 = Q(1, 32), Q(1, 4), Q(1, 3)
GAPS = ((Q(0), Q(1, 3)), (Q(1, 2), Q(7, 12)), (Q(3, 4), Q(5, 6)))


def need(condition, message):
    if not condition:
        raise RuntimeError(message)


def floor(x):
    return x.numerator // x.denominator


def frac(x):
    return x - floor(x)


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def valuation(n, p):
    count = 0
    while n % p == 0:
        n //= p
        count += 1
    return count


_LCM = [1, 1]


def lcm_to(n):
    while len(_LCM) <= n:
        _LCM.append(lcm(_LCM[-1], len(_LCM)))
    return _LCM[n]


def mod_p(value, p):
    """Residue of a p-integral rational modulo p."""
    need(value.denominator % p != 0, "p-adic non-integral")
    return value.numerator * pow(value.denominator, -1, p) % p


def build_heads(limit):
    heads = [Q(0)]
    for k in range(1, limit + 1):
        heads.append(2 * heads[-1] + Q(1, k))
    return heads


def delta(n):
    return Q(2, 2 * n + 1) + Q(1, 2 * n + 2)


def tail_star(k, h_count):
    """Enclosure of t*_k = sum_{h>=1} 2^-h/(k+h), and the partial sum."""
    part = sum(Q(1, 2**h * (k + h)) for h in range(1, h_count + 1))
    return part, (part + Q(1, 2**h_count * (k + h_count + 2)),
                  part + Q(1, 2**h_count * (k + h_count + 1)))


def comp_star(k, h_count):
    """Enclosure of v*_k = sum_{h>=1} 2^-h/((k+h)(k+h+1))."""
    part = sum(Q(1, 2**h * (k + h) * (k + h + 1)) for h in range(1, h_count + 1))
    rest = Q(1, 2**h_count)
    return (part + rest * Q(1, (k + h_count + 2) * (k + h_count + 3)),
            part + rest * Q(1, (k + h_count + 1) * (k + h_count + 2)))


def gap_index(point):
    phase = frac(point)
    for index, (low, high) in enumerate(GAPS):
        if low <= phase < high:
            return index
    return None


def classify(r):
    """z: hit window [1/32,1/4); b: [1/4,1/3); a: below 1/32; k: [1/3,1)."""
    if r < ONE32:
        return "a"
    if r < ONE4:
        return "z"
    if r < ONE3:
        return "b"
    return "k"


# ---------------------------------------------------------------------------
# S1 exact recurrence and denominator form
# ---------------------------------------------------------------------------

def check_recurrence(heads):
    for k in range(0, 2 * 300 + 2):
        need(heads[k + 1] == 2 * heads[k] + Q(1, k + 1), f"R recurrence at {k}")
        need(lcm_to(k + 1) * heads[k + 1] % 1 == 0, f"denominator form at {k + 1}")
    for n in range(0, 301):
        need(heads[2 * n + 2] == 4 * heads[2 * n] + delta(n), f"Delta recurrence at {n}")
        need(delta(n) == Q(2 * (2 * n + 2) + (2 * n + 1), (2 * n + 1) * (2 * n + 2)),
             f"Delta closed form at {n}")
    for k in (1, 7, 40, 150):
        need(heads[k] == sum(Q(2**(k - j), j) for j in range(1, k + 1)), f"R sum formula {k}")
    return 301


# ---------------------------------------------------------------------------
# S2 tail series t*_k, forward map, margin lemma, agreement with Taylor box
# ---------------------------------------------------------------------------

def check_tails(heads):
    reference = (Q(1, 2**TERMS) * (heads[TERMS] + Q(1, TERMS + 2)),
                 Q(1, 2**TERMS) * (heads[TERMS] + Q(1, TERMS + 1)))
    need(reference[0] < reference[1], "reference box")
    checked = 0
    worst_ratio = Q(0)
    for k in range(1, 401):
        part, (t_lo, t_hi) = tail_star(k, 60)
        part_next = tail_star(k + 1, 59)[0]
        need(2 * part - Q(1, k + 1) == part_next, f"forward map 2t_k - delta_k = t_(k+1) at {k}")
        v_lo, v_hi = comp_star(k, 60)
        delta_k = Q(1, k + 1)
        need(t_lo + v_lo < delta_k < t_hi + v_hi, f"t+v enclosure at {k}")
        need(Q(1, k + 2) < t_lo and t_hi < Q(1, k + 1), f"tail window at {k}")
        margin = v_lo - Q(1, (k + 2) * (k + 3))
        bound = Q(3, 2 * (k + 3)**4)
        need(margin >= bound, f"complement-window margin bound at {k}")
        worst_ratio = max(worst_ratio, bound / margin)
        if k <= 300:
            t_x = (2**k * reference[0] - heads[k], 2**k * reference[1] - heads[k])
            need(max(t_x[0], t_lo) < min(t_x[1], t_hi), f"Taylor and series tails overlap at {k}")
            need(t_x[1] - t_x[0] < t_hi - t_lo, f"Taylor tail sharper at {k}")
        checked += 1
    return reference, checked, floor(100 * worst_ratio)


# ---------------------------------------------------------------------------
# S3 avoider arithmetic: forced windows and the residue criterion
# ---------------------------------------------------------------------------

def phase_of_reference(reference, n):
    low, high = 4**n * reference[0], 4**n * reference[1]
    need(floor(low) == floor(high), f"unresolved reference phase at {n}")
    return frac(low), frac(high)


def check_avoider_windows(heads, reference):
    for n in range(6, 401):
        need(ONE3 - Q(1, 2 * n + 1) > ONE4, f"late avoiders have r_n above 1/4 at {n}")
    hit_visits = 0
    last_zero_visits = 0
    for n in range(16, N_FAM + 1):
        r = frac(heads[2 * n])
        y_lo, y_hi = phase_of_reference(reference, n)
        if ONE32 <= r < ONE4:
            need(y_hi < ONE3, f"hit implies y in [0,1/3) at {n}")
            hit_visits += 1
        if Q(1, 16) <= y_lo and y_hi < ONE4:
            need(ONE32 <= r < ONE4, f"last zero implies r hit at {n}")
            last_zero_visits += 1
        if r + Q(1, 2 * n + 1) < 1:
            need(r + Q(1, 2 * n + 2) < y_lo and y_hi < r + Q(1, 2 * n + 1),
                 f"y_n lies in the tail window above r_n at {n}")
    return hit_visits, last_zero_visits


# ---------------------------------------------------------------------------
# S4 arithmetic subsequences: no forced phase (negative controls)
# ---------------------------------------------------------------------------

def families():
    pow2 = [2**k for k in range(0, 10)]
    return {
        "n=2^k": [n for n in pow2 if n <= N_FAM],
        "n=2^k-1": [2**k - 1 for k in range(1, 10) if 2**k - 1 <= N_FAM],
        "n=2^k+1": [2**k + 1 for k in range(1, 10) if 2**k + 1 <= N_FAM],
        "2n+1 prime": [n for n in range(3, N_FAM + 1) if is_prime(2 * n + 1)],
        "n+1 prime": [n for n in range(3, N_FAM + 1) if is_prime(n + 1)],
        "n prime": [n for n in range(3, N_FAM + 1) if is_prime(n)],
    }


def check_families(heads):
    table = {}
    for name, members in families().items():
        counts = {"a": 0, "z": 0, "b": 0, "k": 0}
        for n in members:
            counts[classify(frac(heads[2 * n]))] += 1
        table[name] = (len(members), counts)
        if len(members) >= 8:
            need(counts["z"] > 0 and counts["k"] > 0 and counts["z"] < len(members),
                 f"family {name} has a forced phase")
    return table


# ---------------------------------------------------------------------------
# S5 local (p-adic) data carries no location
# ---------------------------------------------------------------------------

def check_padic(heads):
    visited = 0
    for p in range(5, 200):
        if not is_prime(p):
            continue
        fermat = (2**(p - 1) - 1) // p
        need(mod_p(heads[p - 1], p) == fermat % p, f"R_(p-1) is the Fermat quotient at {p}")
        if p >= 7:
            need(mod_p(p * heads[2 * p], p) == 5 * pow(2, -1, p) % p, f"p R_2p = 5/2 at {p}")
        visited += 1
    for n in range(6, 61):
        for p in range(n + 1, 2 * n + 1):
            if is_prime(p):
                need(mod_p(p * heads[2 * n], p) == pow(2, 2 * n - p, p), f"p R_2n = 2^(2n-p) at {n},{p}")
    # the same 5/2 residue accompanies hits and misses
    classes = {"z": 0, "other": 0}
    for p in range(7, 200):
        if is_prime(p):
            need(mod_p(p * heads[2 * p], p) == 5 * pow(2, -1, p) % p, f"5/2 at {p}")
            classes["z" if classify(frac(heads[2 * p])) == "z" else "other"] += 1
    need(classes["z"] > 0 and classes["other"] > 0, "5/2 residue must not decide location")
    return visited, classes


# ---------------------------------------------------------------------------
# S6 Legendre columns at special orders
# ---------------------------------------------------------------------------

def legendre_columns(limit):
    u, v = [1, 3], [Q(0), Q(2)]
    for m in range(1, limit):
        numerator = 3 * (2 * m + 1) * u[m] - m * u[m - 1]
        next_u, remainder = divmod(numerator, m + 1)
        need(remainder == 0, f"Legendre integrality at {m + 1}")
        u.append(next_u)
        v.append((3 * (2 * m + 1) * v[m] - m * v[m - 1]) / (m + 1))
    return u, v


def check_legendre():
    u, v = legendre_columns(128)
    running = Q(0)
    for m in range(1, 129):
        step = Q(2, m * u[m] * u[m - 1])
        need(v[m] * u[m - 1] - v[m - 1] * u[m] == Q(2, m), f"determinant at {m}")
        running += step
        need(running == v[m] / u[m], f"telescoping Engel-type series at {m}")
        den = v[m].denominator
        nu_v = -valuation(v[m].denominator, 2) if v[m].denominator % 2 == 0 else valuation(v[m].numerator, 2)
        need(nu_v == 1 - (m.bit_length() - 1), f"nu_2(V_m) at {m}")
        need(u[m] % 2 == 1 and den > 0, f"U_m odd at {m}")
    rows = []
    for k in range(1, 8):
        m = 2**k
        center = v[m] / u[m]
        denominator = center.denominator
        s = valuation(denominator, 2)
        odd_part = denominator >> s
        first = (s + 1) // 2
        counts = {"z": 0, "b": 0, "a": 0, "k": 0}
        visits = [0, 0, 0, 0]
        n = first
        while 12 * odd_part * 4**n < 5**m * u[m]:
            point = 4**n * center
            phase = frac(point)
            counts[classify(phase)] += 1
            gap = gap_index(point)
            visits[3 if gap is None else gap] += 1
            # guard transfer on this grid window
            upper = 12 * (point + Q(4**n, 5**m * u[m]))
            low_cell, high_cell = floor(12 * point), (upper.numerator - 1) // upper.denominator
            need(low_cell == high_cell, f"grid guard at {m},{n}")
            n += 1
        rows.append((m, first, n - 1, dict(counts), visits))
    need(sum(row[3]["z"] for row in rows) > 0 and sum(row[3]["k"] for row in rows) > 0,
         "Legendre order 2^k must show both phases")
    return rows


# ---------------------------------------------------------------------------
# S7 window barrier and gauge lemma
# ---------------------------------------------------------------------------

def periodic_value(digits):
    """Exact rational with the given repeating base-4 digit block."""
    length = len(digits)
    block = sum(d * 4**(length - 1 - i) for i, d in enumerate(digits))
    return Q(block, 4**length - 1)


AVOIDERS = [periodic_value(d) for d in ((2,), (1,), (3, 1), (1, 2), (2, 3, 1), (1, 3, 2, 2), (3, 3, 1, 2, 1))]


def check_avoider_orbit(y):
    seen = set()
    point = y
    while point not in seen:
        seen.add(point)
        need(point >= ONE3 and floor(4 * point) % 4 != 0, f"avoider orbit leaves K at {point}")
        point = frac(4 * point)
    return len(seen)


def sufficient_length(n):
    d = lcm_to(n)
    need(2 * (n + 3)**4 <= 3 * d, f"sufficient inequality fails at length 0 for n={n}")
    length = 0
    while 2**(length + 2) * (n + length + 4)**4 <= 3 * d:
        length += 1
    return length


def window_heads(y, n, length):
    """Lattice center R'_n in (1/D_n)Z and its recurrence-consistent chain."""
    d = lcm_to(n)
    h_count = d.bit_length() + length + 20
    centre = sum(tail_star(n, h_count)[1]) / 2
    r0 = Q(floor(d * (2**n * y - centre)), d)
    chain = [r0]
    for k in range(n, n + length):
        chain.append(2 * chain[-1] + Q(1, k + 1))
    return chain


def window_ok(y, n, length, chain):
    for offset, head in enumerate(chain):
        k = n + offset
        t = 2**k * y - head
        if not (Q(1, k + 2) < t < Q(1, k + 1) - Q(1, (k + 2) * (k + 3))):
            return False
        if lcm_to(k) * head % 1 != 0:
            return False
    return True


def check_window_barrier():
    rows = []
    for y in AVOIDERS:
        check_avoider_orbit(y)
    for n in (16, 32, 48, 64, 96):
        length = sufficient_length(n)
        positive = 0
        location_checked = 0
        for y in AVOIDERS:
            chain = window_heads(y, n, length)
            need(window_ok(y, n, length, chain), f"proved window fails at n={n}, y={y}")
            for offset in range(1, len(chain)):
                k = n + offset
                need(chain[offset] == 2 * chain[offset - 1] + Q(1, k), f"chain recurrence at {k}")
                if k % 2 == 0 and k // 2 >= 16:
                    m = k // 2
                    t = 2**k * y - chain[offset]
                    r = frac(chain[offset])
                    need(frac(4**m * y) >= ONE3, f"model phase in K at {m}")
                    need(r == frac(4**m * y) - t, f"model residue at {m}")
                    need(not (Q(0) <= r < ONE4), f"model avoids [0,1/4) at {m}")
                    location_checked += 1
            positive += 1
        d = lcm_to(n)
        failures = 0
        long_length = d.bit_length() + 10
        for y in AVOIDERS:
            chain = window_heads(y, n, long_length)
            if not window_ok(y, n, long_length, chain):
                failures += 1
        need(failures > 0, f"negative control failed to leave the window at n={n}")
        rows.append((n, d.bit_length(), length, positive, location_checked, failures, len(AVOIDERS)))
    for n in range(7, 401):
        need(lcm_to(n) >= 2**n, f"lcm lower bound at {n}")
    need(sufficient_length(128) >= 128, "linear length sample")
    return rows


def check_gauge(heads, reference):
    """Gauge lemma: shifting R_n by rho in D_n^-1 Z keeps all chain data."""
    summary = []
    flips = 0
    unchanged = 0
    for n in (10, 20, 30, 40):
        d = lcm_to(n)
        for numerator in (1, -3, 7, d // 3 + 1, d // 7 + 2):
            rho = Q(numerator, d)
            y_lo = reference[0] + rho / 2**n
            y_hi = reference[1] + rho / 2**n
            shifted = {n: heads[n] + rho}
            for k in range(n, n + 200):
                shifted[k + 1] = 2 * shifted[k] + Q(1, k + 1)
            for k in range(n, n + 201):
                need(shifted[k] - heads[k] == 2**(k - n) * rho, f"gauge shift of heads at {k}")
                need(lcm_to(k) * shifted[k] % 1 == 0, f"gauge denominator form at {k}")
                need(2**k * y_lo - shifted[k] == 2**k * reference[0] - heads[k], f"gauge tail low at {k}")
                need(2**k * y_hi - shifted[k] == 2**k * reference[1] - heads[k], f"gauge tail high at {k}")
                if k % 2 == 0 and k // 2 >= 16:
                    m = k // 2
                    a, b = classify(frac(heads[k])) == "z", classify(frac(shifted[k])) == "z"
                    flips += a != b
                    unchanged += a == b
        summary.append(n)
    # integer rho moves nothing: the dyadic gauge leaves every phase fixed
    for n in (10, 25):
        for rho in (1, -2, 5):
            shifted = heads[n] + rho
            for k in range(n, n + 120):
                need(frac(shifted) == frac(heads[k]), f"integer gauge phase at {k}")
                shifted = 2 * shifted + Q(1, k + 1)
    need(flips > 0 and unchanged > 0, "non-integer gauge must change some phases and not others")
    return summary, flips, unchanged


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main():
    heads = build_heads(TERMS + 4)
    steps = check_recurrence(heads)
    reference, tails, worst = check_tails(heads)
    hits, last_zero = check_avoider_windows(heads, reference)
    table = check_families(heads)
    padic = check_padic(heads)
    legendre = check_legendre()
    barrier = check_window_barrier()
    gauge = check_gauge(heads, reference)
    print("S1 recurrence checks:", steps)
    print("S2 tail indices; worst bound/margin in percent (below 100):", tails, worst)
    print("S3 hit visits n>=16; last-zero visits:", hits, last_zero)
    print("S4 family: (size, counts a/z/b/k)")
    for name, row in table.items():
        print("  ", name, row)
    print("S5 primes; residue 5/2 hit/other:", padic)
    print("S6 Legendre m=2^k: (m, first n, last n, counts, gap visits 0/1/2/none)")
    for row in legendre:
        print("  ", row)
    print("S7 barrier (n, bits of D_n, L, ok, location checks, long-L failures, models)")
    for row in barrier:
        print("  ", row)
    print("S7 gauge: n values, phase-class flips, unchanged:", gauge)


if __name__ == "__main__":
    main()
