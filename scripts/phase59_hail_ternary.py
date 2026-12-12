"""Exact ternary cut, return-word, square-divisor and Pell diagnostics."""

from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, lcm
from pathlib import Path
from runpy import run_path


DEPTH = 400
PRIMES = (2, 3, 5, 7, 11, 13)
SQUARE_LIMIT = 257
STAGES = ("sqrt5", "sqrt2", "phi", "pell5", "pell2", "BA-267")
PARAMETERS = {"genuine_cut_interval": [2, DEPTH], "primes": list(PRIMES),
              "exhaustive_square_root_limit": SQUARE_LIMIT, "pell_half_indices": [1, 24],
              "exhaustive_unit_modulus_limit": 100000, "linked_lengths": [1, 2, 4, 8, 16]}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def valuations(value):
    check(value > 0, "positive argument for valuations")
    powers = []
    for p in PRIMES:
        v = 0
        while value % p == 0:
            value //= p
            v += 1
        powers.append(v)
    return powers


def prime_part(powers):
    value = 1
    for p, v in zip(PRIMES, powers, strict=True):
        value *= p**v
    return value


def ratio_bin(norm, q):
    # floor(10 log(norm) / log(q)), without evaluating either logarithm.
    power, tenth = norm**10, 0
    while q**(tenth + 1) <= power:
        tenth += 1
    return tenth


def linked(p, norm, distance, w, next_norm):
    r = 3**distance
    lhs = r*r*norm - next_norm - w*w
    check(lhs == 2*r*w*p, "exact linked norm equation")
    return lhs, 2*r*w


def paired_nonzero_gaps(d, digits, prefixes, norms):
    positions = [m for m, digit in enumerate(digits, 1) if digit != "0"]
    records = []
    for index, (m, n, end) in enumerate(zip(positions, positions[1:], positions[2:])):
        j, ell = n-m, end-n
        if digits[n-1] != "2":
            continue
        a, b = 3**j, 3**ell
        p, norm, next_norm = prefixes[m], norms[m], norms[n]
        v = int(digits[end-1])
        delta1 = next_norm-a*a*norm
        delta2 = norms[end]-b*b*next_norm
        check(2*delta2-b*v*delta1 == -2*v*(2*b+v), "consecutive three-cut elimination")
        k = a*norm-4*p
        check(k > 0 and a*k == next_norm+4 and k % a == -4*p % a,
              "return coefficient and same-prefix residue")
        check(k % 8 == a*(d-(a*p+2)**2+4) % 8, "mod-8 return sieve")
        check((b*next_norm)**2 < 36*d*3**(2*n), "Archimedean return bound")
        if index:
            h = m-positions[index-1]
            t = min(h, j)
            if digits[m-1] == "2" and t >= 3:
                check(k % 3**t == -8 % 3**t and ell <= m-t+2, "three-gap restriction")
        trigger = []
        s = m-j
        if j >= 3:
            h, shift = 3**max(s, 0), 3**max(-s, 0)
            g = gcd(shift*norm, 4*h)
            u, den = shift*norm//g, 4*h//g
            approximation_norm = u*u-d*den*den
            check(approximation_norm > 0, "smaller-denominator upper approximation")
            bounds = {5: {1: 5, 4: 2}, 2: {1: 4, 2: 3}}
            check(ell <= 2*max(s, 0)+bounds[d][g], "paired-gap upper bound")
            if d == 5 and ell >= s+3 and s >= 1:
                check(digits[s-1] == "1", "sqrt5 displaced middle trit")
                trigger.append("sqrt5_at_s")
            if d == 2 and ell >= s+2 and s >= 1:
                if p % 2:
                    check(digits[s-1] == "1", "odd sqrt2 displaced middle trit")
                    trigger.append("sqrt2_odd_at_s")
                if s >= 2 and p % 2 == 0 and digits[m-2] == "0":
                    check(digits[s-2:s] == "10", "even sqrt2 displaced word")
                    trigger.append("sqrt2_even_10")
                if p % 4 == 2:
                    check("1" in digits[s:m], "sqrt2 middle trit in the displacement interval")
                    trigger.append("sqrt2_mod4_in_interval")
        else:
            approximation_norm = None
        records.append({"cuts": [m, n, end], "gaps": [j, ell], "K": k,
                        "smaller_approximation_norm": approximation_norm, "trigger": trigger})
    return records


def cuts(stage):
    d = 2 if stage == "sqrt2" else 5
    prefixes, raw, norms = [], [], []
    for m in range(DEPTH + 1):
        q = 3**m
        root_prefix = isqrt(d*q*q)
        raw_prefix = (root_prefix + q) // 2 if stage == "phi" else root_prefix
        p = 2*raw_prefix - q if stage == "phi" else raw_prefix
        norm = d*q*q - p*p
        width = 2 if stage == "phi" else 1
        check(0 < norm < 2*width*p + width*width, "genuine floor bound")
        if stage == "phi":
            check(root_prefix - p in (0, 1), "same-cut companion offset")
            check(norm == 4*(q*q + raw_prefix*q - raw_prefix*raw_prefix), "phi native norm")
        prefixes.append(p)
        raw.append(raw_prefix)
        norms.append(norm)

    digits = "".join(str(raw[m] % 3) for m in range(1, DEPTH + 1))
    ones = [m for m, digit in enumerate(digits, 1) if digit == "1"]
    returns = Counter(digits[left:right] for left, right in zip(ones, ones[1:]))
    returns_by_length = Counter(right-left for left, right in zip(ones, ones[1:]))
    ratios, links, band_counts = Counter(), Counter(), Counter()
    rows = []
    for m in range(2, DEPTH + 1):
        p, norm, q = prefixes[m], norms[m], 3**m
        pv, dv = valuations(p), valuations(norm)
        square_root = prime_part([v//2 for v in dv])
        check(norm % (square_root*square_root) == 0, "maximal supported square")
        b = ratio_bin(norm, q)
        ratios[b] += 1
        residue = F(p*p % q, q)
        in_band = (residue <= F(1, 350) if d == 2 else
                   residue <= F(1, 20000) or F(4, 81) <= residue <= F(1, 2))
        band_counts["in" if in_band else "out"] += 1
        equations = []
        for t in (1, 2, 4, 8, 16):
            if m+t <= DEPTH:
                w = prefixes[m+t] - 3**t*p
                digit_word = digits[m:m+t]
                expected = int(digit_word, 3)
                check(w == (2*expected if stage == "phi" else expected), "same-cut linked word")
                lhs, coefficient = linked(p, norm, t, w, norms[m+t])
                if equations:
                    prev_lhs, prev_coefficient = equations[-1][-2:]
                    check(lhs*prev_coefficient == prev_lhs*coefficient, "multi-cut elimination")
                equations.append([t, digit_word, lhs, coefficient])
                links["outer_only" if "1" not in digit_word else "contains_1"] += 1
                links["zero_coefficient" if coefficient == 0 else "nonzero_coefficient"] += 1
        rows.append([m, str(p), str(raw[m]), str(norm), pv, dv, str(prime_part(pv)),
                     str(prime_part(dv)), str(square_root),
                     [s for s in range(2, SQUARE_LIMIT + 1) if norm % (s*s) == 0], b,
                     [[t, word, str(lhs), str(c)] for t, word, lhs, c in equations],
                     in_band])
    return {"columns": ["m", "P_or_Z", "raw_prefix", "D", "P_valuations", "D_valuations",
                        "P_T_part", "D_T_part", "max_T_square_root", "s_le_257_with_s2_dividing_D",
                        "floor_of_ten_times_log_ratio", "links_t_word_numerator_coefficient",
                        "in_selected_raw_residue_band"],
            "digits": digits, "rows": rows, "ones": ones, "return_words_after_one": dict(returns),
            "return_lengths": {str(k): v for k, v in returns_by_length.items()},
            "ratio_bins": {str(k): v for k, v in ratios.items()}, "link_counts": dict(links),
            "raw_band_counts": dict(band_counts),
            "paired_nonzero_return_gaps": [] if stage == "phi" else
            paired_nonzero_gaps(d, digits, prefixes, norms)}


def floor_log(value, base):
    n = 0
    while base**(n+1) <= value:
        n += 1
    return n


def visits(seed, r, horizon):
    n = seed % r
    out = []
    for j in range(horizon):
        if r <= 8*n and 6*n <= r:
            out.append(j)
        n = 3*n % r
    return out


def cover_member(seed, r, blocks):
    n = seed % r
    for _ in range(blocks):
        digit_block, n = divmod(81*n, r)
        if digit_block in (11, 12):
            return False
    return True


def seed_exhaustion(r, horizon, blocks):
    avoiders = covered = units = 0
    for seed in range(1, r):
        if gcd(seed, r) != 1:
            continue
        units += 1
        avoids = not visits(seed, r, horizon)
        covered_seed = cover_member(seed, r, blocks)
        check(not avoids or covered_seed, "exceptional cover must contain every avoider")
        avoiders += avoids
        covered += covered_seed
    check(covered*81**blocks <= 2*r*79**blocks, "exceptional cover size bound")
    return {"units": units, "avoiders": avoiders, "covered_units": covered}


def pell(d):
    p, q = 1, 0
    unit = 2 if d == 5 else 1
    rows = []
    for k in range(1, 25):
        p, q = unit*p + d*q, p + unit*q
        sigma = (-1)**k
        check(p*p-d*q*q == sigma, "primitive Pell norm")
        s = 2*k
        pn, qn = 2*p*p-sigma, 2*p*q
        a, b = 2*p, 2*q
        common = gcd(a, b)
        crt = (-sigma + a*((2*sigma//common)*pow(a//common, -1, b//common) % (b//common))) % qn
        check(common == 2 and lcm(a, b) == qn and crt == pn % qn, "signed CRT seed")
        check(pn*pn-d*qn*qn == 1, "doubled Pell norm")
        v = valuations(qn)[1]
        r = qn//3**v
        mmax = floor_log(qn*qn, 3)
        horizon = mmax-v+1
        blocks = min(horizon//4, floor_log(r, 81))
        candidates = {}
        for name, seed in (("specified", pn), ("unit", 1)):
            check(gcd(seed, r) == 1 and seed*seed % r == 1 % r, "seed norm congruence")
            hits = visits(seed, r, horizon)
            member = cover_member(seed, r, blocks)
            check(bool(hits) or member, "cover implication at tested seed")
            candidates[name] = {"seed_mod_R": seed % r, "cuts": [v+j for j in hits],
                                "in_exceptional_cover": member,
                                "matches_both_signed_branches": seed % a == (-sigma) % a
                                and seed % b == sigma % b}
        early = None
        if r <= PARAMETERS["exhaustive_unit_modulus_limit"]:
            early = seed_exhaustion(r, horizon, blocks)
        period_control = None
        if d == 5 and s == 6:
            period = 1
            while pow(3, period, r) != 1:
                period += 1
            period_control = {name: visits(seed, r, period) for name, seed in
                              (("specified", pn), ("unit", 1))}
            check((pn, qn, period, mmax) == (2889, 1292, 144, 13), "canonical Pell fixture")
            check(period_control["specified"] == [16, 113, 115, 122]
                  and early["units"]-early["avoiders"] == 248, "canonical early-visit counts")
            period_control["length"] = period
        actual_words = []
        for m in candidates["specified"]["cuts"]:
            qcut = 3**m
            prefix = isqrt(d*qcut*qcut)
            word = isqrt(d*(9*qcut)**2)-9*prefix
            actual_words.append([m, str(word//3)+str(word % 3)])
        rows.append({"s": s, "p_k": p, "Q_k": q, "p_s": pn, "Q_s": qn,
                     "moduli": [a, b], "signs": [-sigma, sigma], "v3": v, "R": r,
                     "window": [v, mmax], "cover_blocks": blocks,
                     "cover_bound": [2*r*79**blocks, 81**blocks],
                     "seeds": candidates, "exhaustive": early, "full_period_fixture": period_control,
                     "actual_next_two_trits_at_specified_rational_visits": actual_words})
    return {"d": d, "rows": rows}


def controls():
    folder = Path(__file__).resolve().parent
    bridge = run_path(str(folder.joinpath("phase58_w1_a1_ternary_sol.py")))
    odd = run_path(str(folder.joinpath("phase58_w2_ex_ternary_ac_sol.py")))
    bridges = []
    for anchor, word, modulus in ((20, [0, 2]*6, 8), (56, [2, 0]*10, 16),
                                   (90, [0]*8+[2]*8+[0, 2, 2, 0, 2, 0, 0, 2], 32)):
        depth = bridge["check_bridge"](anchor, word, modulus)
        _, h, p, _, level = bridge["trial_bridge"](anchor, word, modulus)
        norm = 5*h*h-p*p
        check(norm > 2*p+1, "bridge rejects the genuine sqrt5 floor")
        bridges.append({"anchor": anchor, "graft": depth, "modulus": modulus,
                        "word": "".join(map(str, word)), "level": level, "norm": norm,
                        "floor_bound": 2*p+1, "norm_modulus": norm % modulus})
    cycles = []
    for length in (2, 8, 32, 100):
        bits = [0]*(8*length)
        for pos in (*range(2, 2*length+1, 2), 6*length):
            bits[pos-1] = 1
        u = 6*length
        h, p, head, _ = odd["prefix_data"]([2*a for a in bits], u)
        linear = (-1-head)*pow(p, -1, h) % h or h
        constant, rem = divmod(1+linear*p+head, h)
        disc = linear*linear+4*constant
        check(rem == 0 and isqrt(disc)**2 < disc, "irreducible varying quadratic")
        carries, norms, phases, columns = odd["replay"](bits, 4, 2*linear, constant)
        checked = []
        for m in range(u, 8*length+1):
            check(odd["radical_prefix"](disc, linear, m) == p*3**(m-u), "exact cycle floors")
            check(norms[m] % 2 == 1, "odd genuine norm")
            checked.append(carries[m])
        check(checked == [1, 3]*length+[1], "odd-norm carry cycle")
        cycles.append({"u": u, "end": 8*length, "linear": linear, "constant": constant,
                       "carry_cycle": checked, "norm_mod_8": [n % 8 for n in norms[u:]],
                       "phase_mod_8": phases[u:], "ordered_mass": sum(columns[u+1:8*length+1])})
    return {"bridges": bridges, "cycles": cycles}


def compute(stage):
    if stage.startswith("pell"):
        return pell(int(stage[-1]))
    if stage == "BA-267":
        return controls()
    return cuts(stage)


if __name__ == "__main__":
    worker = run_path(str(Path(__file__).with_name("phase59_hail_worker.py")))
    print(worker["canon"](worker["audit_only"](Path(__file__))))
