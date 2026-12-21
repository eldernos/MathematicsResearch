#!/usr/bin/env python3
"""Replay exact F4 checks against the pinned repository inputs."""

import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
import json
from math import ceil, factorial, floor, gcd, isqrt, prod
from pathlib import Path
import re
import subprocess
import tomllib


HERE = Path(__file__).resolve().parent
SPEC = json.loads((HERE / "inputs.json").read_text(encoding="utf-8"), parse_float=F)


def require(condition, label):
    if not condition:
        raise SystemExit(f"F4 failed: {label}")


def inside(bounds, lower, upper, label):
    lo, hi = bounds
    require(F(lower) < lo <= hi < F(upper), label)


def alternating_arctan(denominator):
    terms = [F((-1) ** n, (2 * n + 1) * denominator ** (2 * n + 1)) for n in range(30)]
    lower = sum(terms)
    return lower, lower + F(1, 61 * denominator**61)


def pi_bounds():
    # Machin's formula.
    a, b = alternating_arctan(5)
    c, d = alternating_arctan(239)
    return 16 * a - 4 * d, 16 * b - 4 * c


def root_bounds(n):
    scale = 10**28
    lower = isqrt(n * scale**2)
    return F(lower, scale), F(lower + 1, scale)


def exp_bounds(x):
    # x in [0,4]. The first omitted term bounds the tail after multiplying by
    # 2, since each successive ratio in the tail is below 1/2.
    require(0 <= x <= 4, "exponential interval domain")
    lower = sum(x**j / factorial(j) for j in range(65))
    return lower, lower + 2 * x**65 / factorial(65)


def log_unit_bounds(x):
    y = (x - 1) / (x + 1)
    require(0 <= y <= F(1, 3), "logarithm series domain")
    lower = 2 * sum(y ** (2 * j + 1) / (2 * j + 1) for j in range(36))
    tail = 2 * y**73 / (73 * (1 - y**2))
    return lower, lower + tail


LN2 = log_unit_bounds(F(2))


@cache
def log_bounds(x):
    """Enclose log(x) for a positive rational x >= 1."""
    require(x >= 1, "positive logarithm argument")
    power = x.numerator.bit_length() - x.denominator.bit_length()
    if x < 2**power:
        power -= 1
    lo, hi = log_unit_bounds(x / 2**power)
    return lo + power * LN2[0], hi + power * LN2[1]


def gamma_bounds(k):
    # Substitute t=u^k in the defining integral. On 0<=u<=3 the
    # Taylor polynomials of even and odd degree enclose exp(-u^k).
    cutoff = 3**k
    terms = [F(3 * k * (-cutoff)**j, (k * j + 1) * factorial(j)) for j in range(401)]
    upper = sum(terms)
    lower = upper - terms[-1]
    # Beyond t=3^k, t^(1/k-1) <= 3^(1-k), and e > 5/2.
    return lower, upper + F(5, 2)**(-cutoff) * F(3)**(1 - k)


def continued_fraction(bounds, length):
    lo, hi = bounds
    quotients = []
    for _ in range(length):
        a = floor(lo)
        require(a == floor(hi) and lo > a, "stable continued-fraction quotient")
        quotients.append(a)
        lo, hi = 1 / (hi - a), 1 / (lo - a)
    return quotients


def gap(bounds, rat):
    lo, hi = bounds
    if rat < lo:
        return lo - rat
    return rat - hi


def partition_and_prime(pi, root3):
    primes = [p for p in range(2, 32) if all(p % d for d in range(2, isqrt(p) + 1))]
    prime = sum(F(1, p * 2**p) for p in primes)
    prime_hi = prime + F(1, 37 * 2**36)
    l_lo, l_hi = pi[0] / (3 * root3[1]), pi[1] / (3 * root3[0])
    euler_product = prod(1 - F(1, 2**n) for n in range(1, 51))
    part_lo = 1 / euler_product
    part_hi = part_lo / (1 - F(1, 2**50))
    for key, bounds in zip(("prime", "BC-24", "BC-32"), ((prime, prime_hi), (l_lo, l_hi), (part_lo, part_hi))):
        inside(bounds, *SPEC["separation"][key], key)
    require(l_lo - prime_hi > F("0.43051271"), "prime to BC-24 gap")
    require(part_lo - l_hi > F("2.85814683"), "BC-24 to BC-32 gap")
    print("Three-way separation: prime [0.17408707, 0.17408708], BC-24 [0.60459978, 0.60459979], BC-32 [3.46274661, 3.46274662]")
    return (l_lo, l_hi), (part_lo, part_hi)


def waldschmidt(pi, root2):
    epi = exp_bounds(pi[0])[0], exp_bounds(pi[1])[1]
    require(continued_fraction(epi, 7) == [23, 7, 9, 3, 1, 1, 591], "W1978 §4.1 continued fraction")
    inside(((epi[0] + 1)**2, (epi[1] + 1)**2), 582, 583, "analytic denominator cutoff")
    for q in range(1, 583):
        m = floor(q * epi[0])
        require(m == floor(q * epi[1]), f"stable nearest candidates q={q}")
        bound = F("0.14") if q <= 2 else F(1, 10**12)
        require(all(gap(epi, F(p, q)) > bound for p in (m, m + 1)), f"e^pi small q={q}")
    power = 2**60
    # log 3 > 1 + 1/16, log log 3 > 1/32. Thus the measure
    # is already < exp(-2^55) < 10^-12 at q=3.
    require(log_bounds(F(3))[0] > F(17, 16) and log_bounds(F(17, 16))[0] > F(1, 32), "q=3 monotonic cutoff")
    require(power // 32 > 12 * 4, "exponent dominates 12 log(10)")
    first_lo_area = log_bounds(2 * LN2[0])[0]
    first_hi_area = log_bounds(2 * LN2[1])[1]
    inside((2 + 2 * power * first_lo_area, 2 + 2 * power * first_hi_area), 7 * 10**17, 10**18, "BC-14 first switch")
    print("BC-14: W1978 C18 <= 2^60; analytic q >= 583; finite q=3..582; first binary switch < 10^18")

    beta_log = root2[0] * LN2[0], root2[1] * LN2[1]
    target = exp_bounds(beta_log[0])[0], exp_bounds(beta_log[1])[1]
    coefficients = []
    for log2, abs_beta_log, side in zip(LN2, beta_log, (0, 1)):
        # d=2, h(2)=log 2, h(sqrt(2))=log(2)/2, V=1+2 log 2.
        v = 1 + 2 * log2
        lv = log_bounds(v)[side]
        coefficients.append(6 * 2**53 * 2**4 * v * (1 + abs_beta_log)
                            * (1 + log2 / 2 + lv + log2 + abs_beta_log) * (1 + lv + log2))
    inside(tuple(coefficients), 4073 * 10**16, 4074 * 10**16, "BC-15 C22")
    inside((F(8, 3) - target[1], F(8, 3) - target[0]), "0.0014", "0.002", "BC-15 nearest rational")
    for q in range(1, 16):
        for p in range(-15, 16):
            if gcd(p, q) == 1 and F(p, q) != F(8, 3):
                require(gap(target, F(p, q)) > F("0.002"), f"BC-15 small height {p}/{q}")
    require(coefficients[0] > 12 and (4 * LN2[0]) > 2, "M=16 exponent exceeds 3 log(10)")
    require(target[0] / 3 > F("0.002"), "far approximations exceed clamped measure")
    require(F("3.67") * 4 < 16 < F("3.67") * 8, "BC-15 clamp active at n=1,2")
    first = tuple(1 + 4 * c * log_bounds(4 * log2)[side]
                  for side, (c, log2) in enumerate(zip(coefficients, LN2)))
    inside(first, 16 * 10**19, 2 * 10**20, "BC-15 first switch")
    print("BC-15: W1978 4.073e19 < C22 < 4.074e19; M=16 clamp; first binary switch < 2*10^20")
    return epi, target


def bruiltet():
    out = []
    log10 = log_bounds(F(10))
    for key, row in SPEC["gamma"].items():
        bounds = gamma_bounds(row["argument_denominator"])
        out.append(bounds)
        onset = 10**row["onset_power"]
        mu = 10**row["exponent_power"]
        power = 10**row["uniform_power"]
        require(bounds[1] < F(row["height_upper"]), f"{key} height envelope")
        for b, log_b, floor_value in zip((2, 10), (LN2, log10), row["coefficient_floors"]):
            # d=1 in B′: exp[-c(log H + log 2)]/q,
            # with c equal to the stored power of ten times (log 2)^2.
            c = power * LN2[1]**2
            envelope = (b - 1) * (F(row["height_upper"]) + 1)
            k = (log_bounds(F(b - 1))[1] + c * log_bounds(2 * envelope)[1]) / log_b[0]
            coefficient = (1 / (log_b[1] * row["exponent_power"] * log10[1]),
                           1 / (log_b[0] * row["exponent_power"] * log10[0]))
            inside(coefficient, floor_value, F(floor_value) + F(1, 10**6), f"{key} log coefficient base {b}")
            n0 = ceil(onset / LN2[0]) if b == 2 else ceil(((1 + c) * onset + c * LN2[1]) / log_b[0])
            first = ceil((1 + c) * n0 + k)
            limit_power = row["binary_first_power" if b == 2 else "decimal_first_power"]
            require(first < 10**limit_power, f"{key} first transition above threshold base {b}")
            if b == 2:
                for count, horizon in ((row["binary_count_at_10_pow_1000"], 1000), (11, 5000)):
                    last = first
                    for _ in range(count - 1):
                        last = mu * (last + 2)  # 1/log(2)<2
                    require(last < 10**horizon, f"{key} binary transition count at 10^{horizon}")
        print(f"{key}: Bruiltet h>=10^{row['onset_power']}, mu<=10^{row['exponent_power']}, "
              f"B' scale=10^{row['uniform_power']}; first switch after threshold <10^{row['binary_first_power']} "
              f"(base 2), <10^{row['decimal_first_power']} (base 10)")
    return tuple(out)


def check_arithmetic(constants):
    pi = pi_bounds()
    root2, root3 = root_bounds(2), root_bounds(3)
    l_value, partitions = partition_and_prime(pi, root3)
    epi, two_beta = waldschmidt(pi, root2)
    gamma14, gamma13 = bruiltet()
    e = exp_bounds(F(1))
    inside((pi[0] / e[1], pi[1] / e[0]), "1.155727349", "1.155727350", "pi/e numerical value")
    bounds_by_id = {
        "BC-01": root2, "BC-02": root3, "BC-08": pi, "BC-09": LN2,
        "BC-14": epi, "BC-15": two_beta, "BC-16": e, "BC-19": gamma14,
        "BC-20": gamma13, "BC-24": l_value, "BC-32": partitions,
    }
    for key, bounds in bounds_by_id.items():
        (display,) = re.findall(r"[0-9]+\.[0-9]+(?=…)", constants[key]["formula"])
        quantum = F(1, 10**len(display.split(".")[1]))
        inside(bounds, display, F(display) + quantum, f"{key} roster prefix")
    classical = SPEC["pi"]
    lo, hi = map(F, classical["zeilberger_zudilin_bracket"])
    require(F(classical["bai_v2_upper"]) < F(classical["inward_rounding"]) < lo < hi
            < F(classical["outward_replacement"]) < F("7.104")
            < F(classical["salikhov_upper"]) < 8 < classical["mahler_uniform_power"], "pi bound rounding")
    require(2 < F(classical["marcovecchio_strict_upper"]) < F("3.574554") < 4, "ln 2 outward bound")
    require(4 * F(1, 16) < F(1, 2) == 4 * F(1, 8), "DLZ strict marked support")
    require(2 * F(1, 8) < F(1, 2) and 6 * F(1, 8) < 1, "OpenAI marked/unmarked support")
    excess_lo, excess_hi = 2 - 1 / LN2[0], 2 - 1 / LN2[1]
    inside((excess_lo / 4, excess_hi / 4), 0, "0.139327", "DLZ conditional upper constant")
    require(3**600000 > 10**286272, "Ringer E.2 at W=729")
    print("Roster: 11 exact prefixes; pi/e enclosed independently; published pi and ln 2 rounding and source substitutions checked")
    print("CC-74: strict support inequalities, binary excess constant and Ringer E.2 scale checked")


def index(rows, key):
    res = {row[key]: row for row in rows}
    require(len(res) == len(rows), f"unique {key}")
    return res


def records(root, path, table):
    return tomllib.loads((root / path).read_text(encoding="utf-8"), parse_float=F).get(table, [])


def check_register(root, constants):
    results = index([row for path in sorted((root / "docs/registry").glob("*.toml"))
                     for row in records(root, path, "result")], "id")
    sources = index(records(root, "docs/data/external-inputs.toml", "source"), "key")
    users = defaultdict(set)
    for rid, row in results.items():
        keys = row.get("input_sources", [])
        require(len(keys) == len(set(keys)), f"{rid} source cited once")
        for key in keys:
            require(key in sources, f"{rid} references registered source {key}")
            users[key].add(rid)
    page = (root / "docs/external-inputs.md").read_text(encoding="utf-8")
    groups = {
        "preprint": "Preprints not yet published after refereeing",
        "unrefereed-claim": "Public claims without a paper",
        "withdrawn": "Withdrawn",
        "published": "Published after refereeing",
    }
    sections = dict(re.findall(r'^<a id="([a-z0-9-]+)"></a>\n(.*?)(?=^<a id=|^## |\Z)', page, re.M | re.S))
    require(set(sections) == set(sources), "39 source anchors")
    for status, title in groups.items():
        keys = {key for key, row in sources.items() if row["review_status"] == status}
        unique = set().union(*(users[key] for key in keys))
        require(f"| {title} | {len(keys)} | {len(unique)} |" in page, f"source table {status}")
        grouping = re.search(rf"^## {title}\n(.*?)(?=^## |\Z)", page, re.M | re.S)
        anchors = set(re.findall(r'<a id="([a-z0-9-]+)"></a>', grouping[1])) if grouping else set()
        require(keys == anchors, f"source section {status}")
    for key, row in sources.items():
        section = sections[key]
        cited = {match.upper() for match in re.findall(r'\]\(results\.md#([a-z]{2}-[0-9]+)\)', section)}
        require(cited == users[key], f"{key} reverse links")
        for field in ("authors", "title", "identifier", "checked"):
            require(str(row[field]) in section, f"{key} generated {field}")
        if row["review_status"] == "published":
            require(row["published_ref"] or row["doi"], f"{key} publication evidence")
    for key, (version, status, links, sha) in SPEC["source_pins"].items():
        require(sources[key]["identifier"] == version and sources[key]["review_status"] == status, f"{key} base pin")
        require(set(links) <= users[key] and re.fullmatch("[0-9a-f]{64}", sha), f"{key} fixture and backlinks")
    require("Huixi Li" in sources["ding-li-zhang-2026"]["authors"], "DLZ middle author")
    require(users["bugeaud-2022"] == {"CC-64", "CC-66"} and sources["bugeaud-2022"]["review_status"] == "preprint",
            "Bugeaud stale base status and apply targets")
    print(f"Register: {len(sources)} source rows, status counts and every generated reverse link match the base TOML")

    cc73, cc74 = results["CC-73"], results["CC-74"]
    require("reciprocal-prime subseries" in cc73["scope"] and "distinct from BC-24" in cc73["scope"], "CC-73 scope")
    for phrase in ("P_2^prime", "π/(3√3)", "∑ p(n)"):
        require(phrase in cc74["statement"], f"CC-74 distinguishes {phrase}")
    barriers = index(records(root, "docs/atlas/barriers.toml", "barrier"), "id")
    require(barriers["BA-324"]["benchmarks"] == ["BC-37", "BC-38", "BC-39"], "BA-324 benchmark list")
    require("π/(3√3)" in constants["BC-24"]["formula"] and "1/E_2" in constants["BC-32"]["formula"], "roster identities")
    for key in ("BC-24", "BC-32"):
        require(not {"CC-73", "CC-74", "GF-596"} & set(constants[key]["registry_ids"]), f"{key} backlinks")
    require(re.search(r"\b(?:BC-24|BC-32|P_2\^prime)\b", page) is None, "external page does not conflate constants")
    require("synthetic i.i.d.-block model" in cc73["statement"] and "unconditional arithmetic onset remains Open" in cc73["statement"],
            "CC-73 synthetic and arithmetic scopes")
    print("CC-73, CC-74, BA-324, the benchmark roster and source page preserve the three identities and onset scope")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=HERE.parent.parent.parent, help="pinned base checkout or F4 child")
    root = parser.parse_args().repo.resolve()
    revision = subprocess.check_output(
        ["git", "-C", str(root), "rev-parse", SPEC["base"] + "^{tree}"], text=True
    ).strip()
    require(revision == SPEC["tree"], "pinned base tree")
    clean = subprocess.run(
        ["git", "-C", str(root), "diff", "--quiet", SPEC["base"], "--", "docs"], check=False
    )
    require(clean.returncode == 0, "docs differ from pinned base")
    constants = index(records(root, "docs/benchmarks/classical-constants.toml", "constant"), "id")
    require(set(constants) == {f"BC-{n:02}" for n in range(1, 51)}, "fixed benchmark roster")
    check_arithmetic(constants)
    check_register(root, constants)
    print("F4 exact replay passed")


if __name__ == "__main__":
    main()
