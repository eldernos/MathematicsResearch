"""Paired raw-square ternary exits and signed Fibonacci/Pell floor margins."""

from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt


LAST = 4096
CONTRACT = {"cuts": [0, LAST], "exit_lookahead": 4, "min_long_one_free_trits": 8,
            "theta": ["1/4", "3/4"], "convergents": [1, 400],
            "gcd_pair_population": "all proximal-scale endpoint pairs of recorded long runs, plus all interior pairs in each long run"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def bands(q, p, s):
    r, t = p*p % q, s*s % q
    return [
        any(a*q < 1000*r < b*q for a, b in ((345,419), (669,709), (172,212))),
        4*q <= 81*t and 2*t <= q and t % 2 == 0,
        20000*t <= q,
        4*q <= 81*t and 2*t <= q and t % 2 == 1]


def orbit(last):
    q = 3**last
    s = isqrt(5*q*q)
    full_p = (q+s)//2
    p = full_p
    rows = []
    while q:
        f, d = q*q+p*q-p*p, 5*q*q-s*s
        c = s-(2*p-q)
        require(0 < f < 2*p-q+1 and 0 < d < 2*s+1 and c in (0, 1) and
                d == 4*f-c*(4*p-2*q+c), "independent floor/norm brackets and doubling")
        rows.append((q, p, s, c, f, d, *bands(q, p, s)))
        q, p, s = q//3, p//3, s//3
    return rows[::-1]


def transition(rows, n):
    _, p, s, c, f, d, a, even, narrow, odd = rows[n]
    _, pp, ss, cc, *_ = rows[n+1]
    x, y = pp-3*p, ss-3*s
    require(0 <= x < 3 and 0 <= y < 3 and y == 2*x+cc-3*c, "trit transition")
    return [n, x, y, c, cc, hex(f), hex(d), a, even, narrow, odd]


def stretches(flags):
    first = None
    for index, flag in enumerate([*flags, False]):
        if flag and first is None:
            first = index
        elif not flag and first is not None:
            yield first, index-1
            first = None


def tiling(word):
    return all(k in (1, 2) for k in map(len, word.split("2")[:-1])) and word.endswith("2")


def exits_and_gcd():
    rows = orbit(LAST+5)
    transitions = [transition(rows, n) for n in range(LAST+1)]
    # The wide-band classification begins at n=4. Cut 4096 is right-censorable.
    odd = [n >= 4 and row[-1] for n, row in enumerate(rows[:LAST+1])]
    odd_runs, exits = [], Counter()
    word_by_branch = {1: "00", 2: "20", 3: "02", 4: "22"}
    next_branch = {1: 3, 3: 4, 4: 2, 2: 1}
    for a, b in stretches(odd):
        branch = []
        for n in range(a, b+1):
            q, _, _, _, _, d, *_ = rows[n]
            k = (d+q-1)//q
            require(k in word_by_branch and "".join(str(transition(rows, m)[1]) for m in (n, n+1))
                    == word_by_branch[k],
                    "odd-wide branch word")
            require(not branch or k == next_branch[branch[-1]], "odd-wide cycle")
            branch.append(k)
        exit_rows = [transition(rows, n) for n in range(b, b+5)] if not rows[b+1][-1] else []
        hit = next((step for step in range(1, 5) if any(exit_rows[step][7:10])), None) if exit_rows else None
        exits[str(hit) if exit_rows else "right-censored"] += 1
        odd_runs.append([a, b, branch, hit, exit_rows])
    trits = [str(t[1]) for t in transitions]
    long_runs = []
    for a, b in stretches([t != "1" for t in trits]):
        if b-a+1 < CONTRACT["min_long_one_free_trits"]:
            continue
        word = "".join(trits[a:b+1])
        twos = [i for i, t in enumerate(word) if t == "2"]
        first = twos[0]+1 if twos else len(word)
        last = twos[-1]+1 if twos else len(word)
        interior = word[first:last]
        long_runs.append([a, b+1, word, tiling(word), bool(interior) and tiling(interior),
                          b == LAST, [y-x for x, y in zip(twos, twos[1:])]])
    points = sorted({point for a, b, *_ in long_runs for point in (a, b) if point <= LAST})
    admissible = {(m, n) for n in points for m in points if n <= 4*(n-m) <= 3*n and m < n}
    inner = {(m, n) for a, b, *_ in long_runs for n in range(a+1, min(b,LAST)+1)
             for m in range(a, n) if n <= 4*(n-m) <= 3*n}
    results, maxima = [], [0]*4
    nontrivial = [0]*4
    for m, n in sorted(admissible | inner):
        fm, dm = rows[m][4:6]
        fn, dn = rows[n][4:6]
        g = [gcd(fm, fn), gcd(dm, dn), gcd(fm, dn), gcd(dm, fn)]
        maxima = [max(a, b) for a, b in zip(maxima, g)]
        nontrivial = [a + (b > 1) for a, b in zip(nontrivial, g)]
        results.append([m, n, *g])
    hist = sorted(Counter(b-a+1 for a, b, *_ in odd_runs).items())
    return {"cut_count": LAST+1, "odd_wide_runs": len(odd_runs), "odd_wide_run_lengths": hist,
            "first_target_hit_steps": dict(exits), "long_one_free_runs": long_runs,
            "gcd_pair_count": len(results), "within_run_pair_count": len(inner),
            "gcd_order": ["F_m,F_n", "D_m,D_n", "F_m,D_n", "D_m,F_n"],
            "gcd_maxima": maxima, "gcd_nontrivial": nontrivial}, {
        "transition_columns": ["cut", "phi trit", "sqrt5 trit", "carry", "next carry",
                               "F hex", "D hex", "A", "W even", "N", "W odd"],
        "all_transitions": transitions, "odd_wide_runs": odd_runs, "paired_gcd": results}


def seeds(family):
    if family == "fibonacci":
        q, p = 1, 1
        for k in range(1, 401):
            yield k, F(p, q)
            q, p = p, p+q
    else:
        hp, h, qp, q = 1, 2, 0, 1
        for k in range(1, 401):
            yield k, F(h, q)
            hp, h, qp, q = h, 4*h+hp, q, 4*q+qp


def error_bracket(seed, family):
    # The exact signed error is norm / factor. Rational factor bounds use 2 < sqrt5 < 9/4.
    if family == "fibonacci":
        norm = seed*seed-seed-1
        a, b = seed+F(1,2), seed+F(5,8)
    else:
        norm = seed*seed-5
        a, b = seed+2, seed+F(9,4)
    return sorted((F(norm,a), F(norm,b)))


def scan_convergents(family):
    rows = orbit(1100)
    records = []
    first_expired, total, covered = 0, Counter(), Counter()
    for k, seed in seeds(family):
        ph, sq = (seed, 2*seed-1) if family == "fibonacci" else (F(1+seed,2), seed)
        elo, ehi = error_bracket(seed, family)
        if family == "fibonacci":
            brackets = [[elo,ehi], [2*elo,2*ehi]]
        else:
            brackets = [[F(elo,2), F(ehi,2)], [elo,ehi]]
        phden, sqden = ph.denominator, sq.denominator
        horizon = max(n for n, (q,*_) in enumerate(rows) if q <= seed.denominator**2)
        hits = {"A": [], "W_even": []}
        ambiguous = []
        smallest_margins = None
        offsets = None
        expiration = None
        for n, (q,p,s,*_) in enumerate(rows[:horizon+12]):
            phfloor, pr = divmod(q*ph.numerator, phden)
            sqfloor, sr = divmod(q*sq.numerator, sqden)
            if (phfloor, sqfloor) != (p,s):
                expiration = n
                offsets = [phfloor-p, sqfloor-s]
                break
            margins = []
            for rem, denom, (lo, hi) in zip((pr,sr), (phden,sqden), brackets):
                frac = F(rem, denom)
                margins.append((frac-q*hi, 1-frac+q*lo))
            smallest_margins = margins if smallest_margins is None else [
                tuple(min(a,b) for a,b in zip(old,new)) for old,new in zip(smallest_margins,margins)]
            # If either coarse signed bound overlaps a floor, the raw quadratic
            # inequalities from orbit independently certify the equal floors.
            if any(min(pair) <= 0 for pair in margins):
                ambiguous.append(n)
            a, even, _, _ = bands(q, phfloor, sqfloor)
            for name, hit in (("A", a), ("W_even", even)):
                if hit:
                    hits[name].append(n)
        require(expiration is not None, "floor expiration outside bounded guard")
        first_expired = max(first_expired, expiration)
        for name, visited in hits.items():
            total[name] += len(visited)
            covered[name] += bool(visited)
        records.append({"k": k, "seed": str(seed), "denominator_squared_horizon": horizon,
                        "first_expired": expiration, "seed_minus_genuine_floors_at_expiration": offsets,
                        "minimum_signed_floor_margins": [[str(a),str(b)] for a,b in smallest_margins]
                        if smallest_margins is not None else [],
                        "signed_seed_minus_root": [
                            [str(a), str(b)] for a,b in brackets], "A": hits["A"],
                        "W_even": hits["W_even"], "exact_square_fallback": ambiguous})
    return {"convergents": len(records), "visits": dict(total), "seeds_with_visit": dict(covered),
            "latest_expiration": first_expired,
            "last_seed": {key: value for key, value in records[-1].items() if key not in ("A", "W_even")}}, records


def compute(stage):
    if stage == "orbit":
        return exits_and_gcd()
    require(stage in ("fibonacci", "pell"), "unknown stage")
    return scan_convergents(stage)
