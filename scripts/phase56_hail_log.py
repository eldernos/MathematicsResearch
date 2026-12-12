"""Known-answer Lambert control and literal ln 2 cofactor/carry diagnostics."""

import json
import sys
from contextlib import redirect_stdout
from fractions import Fraction as Q
from hashlib import sha256
from io import StringIO
from math import gcd, isqrt, lcm, prod


PAIRED_PLAN = "notes/phase54/manifests/paired-log-wave2.json"
PAIRED_PACKET = "notes/phase54/manifests/paired-log-results.json"
PAIRED_SHA = "9caa676b8d72eef7dbcae3a2ff6a4e8edaa7873216cfa03d51d30b2fbb42de01"
INPUTS = (PAIRED_PLAN, PAIRED_PACKET, "scripts/arithmetic_research_engine.py",
          "scripts/arithmetic_engine/paired_log.py", "scripts/arithmetic_engine/cli.py",
          "scripts/phase43_intrinsic_transfer_sol.py")
LAMBERT_SAMPLES = (2, 3, 4, 7, 8, 15, 16, 31, 32, 63, 64, 127, 128, 255, 256, 511, 512)
LOG_ORDERS = (3, 9, 27, 81, 243)


def stages(require, plan):
    require(plan == {"job": "P56-W1-F", "lambert_max_n": 512, "lambert_tail_terms": 48,
                     "log_orders": list(LOG_ORDERS), "taylor_max_even_index": 512, "taylor_tail_terms": 32},
            "paired-head diagnostic plan")
    return ["paired-log", "lambert", "taylor", "legendre"]


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def rational(x):
    return [hex(x.numerator), hex(x.denominator)]


def residue(require, numerator, denominator, modulus):
    g = gcd(numerator, denominator)
    require(gcd(denominator // g, modulus) == 1, "undefined rational residue")
    return (numerator // g) * pow(denominator // g, -1, modulus) % modulus


def carry(lower, upper, scale):
    lo = floor(scale * lower)
    hi = ceil(scale * upper) - 1
    margin = (lo + 1) - scale * upper
    return lo, hi, margin


def paired(require, load, checkout):
    sys.path.insert(0, str(checkout.joinpath("scripts")))
    try:
        cli = load(checkout.joinpath("scripts/arithmetic_research_engine.py"))
        with redirect_stdout(StringIO()) as output:
            rc = cli.main(["paired-log", "replay", str(checkout.joinpath(PAIRED_PLAN)),
                           str(checkout.joinpath(PAIRED_PACKET))])
    finally:
        sys.path.pop(0)
    data = output.getvalue().encode("utf-8")
    digest = sha256(data).hexdigest()
    require(rc == 0 and digest == PAIRED_SHA, "paired-log invariance")
    return {"stdout_sha256": digest, **json.loads(data)}


def lambert_carry(require, n, d, head):
    end = n + 48
    known_tail = sum((Q((j**3 - d*d*j) << n, (1 << j) - 1) for j in range(n + 1, end + 1)), Q())
    # Use 1/(2^j-1) <= 2/2^j and the first three geometric moments.
    upper_error = Q(2 * (end**3 + 6*end**2 + 18*end + 26), 1 << (end - n))
    lo, hi, margin = carry(head + known_tail, head + known_tail + upper_error, 1)
    require(known_tail > 0 and hi >= lo, "positive tail and nonempty real carry interval")
    return {"N": n, "D": d, "carry_from_head": [lo - floor(head), hi - floor(head)],
            "reduced_denominator_sha256": sha256(hex(head.denominator).encode()).hexdigest(),
            "reduced_denominator_bits": head.denominator.bit_length(), "carry_margin": rational(margin),
            "remaining_tail_bound": rational(upper_error)}


def lambert(require):
    denominator = 1
    first = third = original_first = original_third = 0
    sample_rows = []
    for n in range(1, 513):
        pole = (1 << n) - 1
        combined = lcm(denominator, pole)
        lift, new = combined // denominator, combined // pole
        old_divisors = [j for j in range(1, n) if n % j == 0]
        first = 2 * lift * first + n * new - combined * sum(old_divisors)
        third = 2 * lift * third + n**3 * new - combined * sum(j**3 for j in old_divisors)
        original_first = lift * original_first + n * new
        original_third = lift * original_third + n**3 * new
        denominator = combined
        if n == 1:
            continue

        d = 1 << (n.bit_length() - 1)
        j = (1 << (d // 2)) + 1
        weight = d*d
        # This covers composite J and its complete prime-power part without factoring J.
        collisions = [m for m in range(1, n + 1) if gcd((1 << m) - 1, j) > 1]
        require(collisions == [d], ("unique cofactor-bearing term", n))
        expected = -d * (1 << (n % d)) * pow(2, -1, j) % j
        require(residue(require, j * first, denominator, j) == expected and
                residue(require, j * third, denominator, j) == weight * expected % j,
                ("two literal Lambert residues", n))
        difference = third - weight * first
        require(gcd(Q(difference, denominator).denominator, j) == 1, ("cofactor cancellation", n))

        # An unreduced, unshifted prefix disguises individual denominator terms.
        disguised_first = original_first << n
        disguised_third = original_third << n
        require((disguised_first - first) % denominator == (disguised_third - third) % denominator == 0 and
                residue(require, j * disguised_first, denominator, j) == expected and
                residue(require, j * disguised_third, denominator, j) == weight * expected % j,
                ("disguised head", n))

        # Advance both heads at the same frozen cutoff, then advance only one.
        require(residue(require, j * (2 * disguised_third - weight * 2 * disguised_first), denominator, j) == 0
                and gcd(residue(require, j * (2 * disguised_third - weight * first), denominator, j), j) == 1,
                ("shifted and mismatched origins", n))
        wrong = third - (weight + 1) * first
        require(gcd(residue(require, j * wrong, denominator, j), j) == 1 and
                Q(wrong, denominator).denominator % j == 0, ("wrong coefficient keeps the full cofactor", n))
        if n in LAMBERT_SAMPLES:
            sample_rows.append(lambert_carry(require, n, d, Q(difference, denominator)))
    return {"first_N": 2, "last_N": 512, "cases": 511, "controls_per_case": 4,
            "carry_samples": sample_rows}


def primes_through(cap):
    return [p for p in range(2, cap + 1) if all(p % q for q in range(2, isqrt(p) + 1))]


def denominator_blocks(require, denominator, primes):
    remaining = denominator
    blocks = []
    for p in primes:
        part = 1
        while remaining % p == 0:
            remaining //= p
            part *= p
        if part != 1:
            blocks.append((p, part))
    if remaining != 1:
        blocks.append((None, remaining))
    require(prod(part for _, part in blocks) == denominator, "denominator factor product")
    return blocks


def cofactor(require, head, scale, primes):
    denominator = head.denominator
    numerator = scale * head.numerator
    blocks = denominator_blocks(require, denominator, primes)
    terms = [(p, block, numerator * pow(denominator // block, -1, block) % block) for p, block in blocks]
    phase = Q(numerator % denominator, denominator)
    restored = sum((Q(r, block) for _, block, r in terms), Q()) % 1
    kept = sum((Q(r, block) for p, block, r in terms if p == 3), Q())
    require(restored == phase, "full denominator restoration")
    return {"blocks": [[p, hex(block), hex(r)] for p, block, r in terms], "restored_phase": rational(phase),
            "three_primary_phase": rational(kept), "omitted_phase": rational((phase - kept) % 1)}


def taylor(require):
    sparse = {3, 9, 27, 81, 243}
    # 729 exceeds the largest checked Taylor term 544.
    head = Q()
    common = 1
    rows = []
    primes = primes_through(512)
    for i in range(2, 513, 2):
        head = (4 * head + Q(0 if i - 1 in sparse else 2, i - 1) + Q(1, i)) % 1
        common = lcm(common, i - 1, i)
        v = common * head
        require(v.denominator == 1 and 0 <= v < common, "Taylor literal same-seed residue")
        if i in (2, 6, 18, 54, 162, 486, 512):
            independent = sum((Q(1 << (i - j), j) for j in range(1, i + 1) if j not in sparse), Q()) % 1
            require(independent == head, "literal Taylor prefix cross-check")
        stop = i + 32
        tail = sum((Q(1, j << (j - i)) for j in range(i + 1, stop + 1) if j not in sparse), Q())
        bound = Q(1, (stop + 1) << 32)
        lo, hi, margin = carry(head + tail, head + tail + bound, 4)
        require(0 <= hi - lo <= 1, "Taylor carry interval cap")
        rows.append({"i": i, "E_i": hex(common), "V_i": hex(v.numerator), "head_digit": floor(4 * head),
                     "candidate_digits": sorted({k % 4 for k in range(lo, hi + 1)}),
                     "carry_delta": [lo - floor(4*head), hi - floor(4*head)], "carry_margin": rational(margin),
                     "cofactors": cofactor(require, head, 4, primes)})
    return {"evaluated": len(rows), "singletons": sum(len(row["candidate_digits"]) == 1 for row in rows),
            "head_digit_changes": sum(row["candidate_digits"] != [row["head_digit"]] for row in rows),
            "rows": rows}


def legendre(require):
    d0, d1, n0, n1 = 1, 3, Q(0), Q(2)
    lq = Q()
    rows = []
    for q in range(1, LOG_ORDERS[-1] + 1):
        f = (1 << (q + 1)) + (1 + 4 * (-1)**(q - 1)) * 3**q
        lq += Q(f, q * 27**q)
        aa = 3 * (2*q + 1)
        d2, rem = divmod(aa*d1 - q*d0, q + 1)
        require(rem == 0, "integral Legendre denominator")
        n2 = (aa*n1 - q*n0) * Q(1, q + 1)
        if q in LOG_ORDERS:
            require(d0 % 3 == 1 and residue(require, n0.numerator, n0.denominator, 9) == 0,
                    "absolute Legendre numerator anchor")
            require(d1*n2 - d2*n1 == Q(2, q+1), "Legendre determinant")
            lower = n2 * Q(1, d2)
            upper = min(lq, lower + Q(1, 7 * (q+1) * d1 * d2))
            require(lower < upper, "literal signed bracket")
            # A wider singleton yields a singleton at every shorter length.
            h = 1
            while h <= 3*q + 32:
                lo, hi, _ = carry(lower, upper, 1 << (2*h))
                if lo != hi:
                    break
                h += 1
            require(1 < h <= 3*q + 32, "first ambiguous carry within budget")
            stop = 2*h + 48
            ordinary = sum((Q(1, j << j) for j in range(1, stop + 1)), Q())
            tail = Q(1, (stop + 1) << stop)
            require(max(lower, ordinary) < min(upper, ordinary + tail), "independent Taylor enclosure overlap")
            samples = []
            for width in (h-1, h, h+1):
                scale = 1 << (2*width)
                lo, hi, margin = carry(lower, upper, scale)
                a, b, _ = carry(ordinary, ordinary + tail, scale)
                require(lo <= a <= b <= hi and b == a, "independent Taylor carry")
                window_modulus = 1 << (2 * min(width, 12))
                samples.append({"width": width, "carry_candidates": hi - lo + 1,
                                "candidate_range": [hex(lo), hex(hi)], "carry_margin": rational(margin),
                                "actual_suffix_base4_as_integer": a % window_modulus,
                                "legendre": cofactor(require, lower, scale, primes_through(q+1)),
                                "three_node_taylor": cofactor(require, lq, scale, primes_through(q+1))})
            rows.append({"q": q, "first_ambiguous_width": h, "samples": samples})
        d0, d1, n0, n1 = d1, d2, n1, n2
    return {"rows": rows}


def evaluate(require, load, checkout, stage):
    if stage == "paired-log":
        return paired(require, load, checkout)
    return {"lambert": lambert, "taylor": taylor, "legendre": legendre}[stage](require)


def summarize(record):
    stage = record["stage"]
    result = record["result"]
    if stage == "lambert":
        result = {k: v for k, v in result.items() if k != "carry_samples"}
        result["carry_sample_count"] = len(LAMBERT_SAMPLES)
    if stage == "taylor":
        result = {k: v for k, v in result.items() if k != "rows"}
    if stage == "legendre":
        result = {"orders_and_first_ambiguous_widths": [[r["q"], r["first_ambiguous_width"]] for r in result["rows"]]}
    return {"stage": stage, **result}
