"""Cross-check selected log heads and all paired floors, and audit gcd controls."""

from collections import Counter
from fractions import Fraction as F
from math import gcd, prod
from pathlib import Path
from runpy import run_path
import json
import sys


ROOT = Path(__file__).resolve().parent
WORKER = run_path(str(ROOT.joinpath("phase60_hail_worker.py")))
check = WORKER["check"]


def stages(directory, job):
    file = directory.joinpath(f"p60-{job}-results.json")
    return [stage["result"] for stage in json.loads(file.read_bytes())["stages"]]


def check_log(packets):
    samples, rows, separated = [], 0, [0, 0]
    for packet in packets:
        q = packet["q"]
        labels = packet["rows"]
        for row in labels:
            i = row["i"]
            residue = (-pow(2, i - q - 1, q)) % q
            check(12 * residue // q % 4 == row["L"], "independent modular clock")
            mask = sum(1 << j for j, (c, l) in enumerate(zip(row["C_shifts"], row["L_shifts"])) if c == l)
            check(mask == row["match_mask"], "genuine match mask")
            for k, status in enumerate(row["separated"]):
                separated[k] += status
                check(not status or mask, "cover on separated row")
        rows += len(labels)
        selected = {labels[0]["i"], labels[-1]["i"]}
        if q == 2187:
            selected.add(5168)
        for row in labels:
            i = row["i"]
            if i not in selected:
                continue
            core = set()
            k = 3
            while k <= i:
                core.add(k)
                k *= 3
            total = sum((F(1 << (i - k), k) for k in range(1, i + 1)), F())
            short = total - sum((F(1 << (i - k), k) for k in core), F())
            check((4 * short).__floor__() % 4 == row["short"], "direct rational short head")
            for m in (1, 3):
                check((m * total + F(1, 2)).__floor__() % 4 == row["rounded"][str(m)], "direct rounded head")
            samples.append([q, i])
    return {"clock_and_shift_rows": rows, "direct_rational_heads": samples, "separated_counts": separated}


def check_phi(packets):
    counts = Counter()
    previous = None
    for result in packets:
        if "band_counts" not in result:
            continue
        for n, p, q, c, a, b, _, bands, ap, bq in result["rows"]:
            d = 3**n
            d5 = 5 * d**2
            check(q * q < d5 < (q + 1)**2 and (2 * p - d)**2 < d5 < (2 * p - d + 2)**2,
                  "paired squares bound")
            check(q + d == 2 * p + c and 0 <= c <= 1, "carry identity")
            if previous:
                pn, qn, pa, qb, pap, qbq = previous
                check(p == 3 * pn + pa and q == 3 * qn + qb and pap // 3 == pa and qbq // 3 == qb,
                      "paired trit prefixes")
            counts.update(bands)
            previous = p, q, a, b, ap, bq
    graph = next(p for p in packets if "cases" in p)
    outcomes = Counter()
    for result in graph["cases"].values():
        for scc in result["cyclic_components"]:
            interior = scc["interior_cycle"]
            witness = interior or scc["boundary_only_cycle"]
            x = F(witness["u"])
            u = x
            for i, j in zip(witness["cells"], witness["cells"][1:] + witness["cells"][:1]):
                lhs, rhs, a, _, _, _, outgoing = graph["partition_cells"][i]
                check(j in outgoing and F(lhs) <= u <= F(rhs), "cyclic path and closure")
                check((F(lhs) < u < F(rhs)) == (i not in witness["endpoint_cells"]),
                      "cycle endpoint witness")
                if not interior:
                    check(len(set(outgoing).intersection(scc["cells"])) == 1, "boundary-only itinerary")
                u = 3 * u - a
            check(u == x, "affine periodic point")
            outcomes["interior" if interior else "boundary_only"] += 1
    return {"paired_cuts": 2049, "band_counts": dict(counts), "cyclic_components": dict(outcomes)}


def check_carry_and_gcd(packets):
    carry, floor_gcd = {}, {}
    for data in packets:
        root = data["root"]
        if "signed_carries_0_to_last" in data:
            base, depth = data["radix"], data["last_cut"]
            B, C = data["coefficients_B_C"]
            prefix = int(data["reflected_prefix_integer_hex"], 16)
            digits = [0] * depth
            for k in range(depth - 1, -1, -1):
                prefix, digits[k] = divmod(prefix, base)
            ts = data["signed_carries_0_to_last"]
            check(ts[0] == -C and not prefix, "reflected initial value")
            for n in data["direct_convolution_cuts"]:
                convolution = sum(digits[j - 1] * digits[n - j - 1] for j in range(1, n))
                check(base * ts[n - 1] - convolution - B * digits[n - 1] == ts[n],
                      "independent direct convolution")
            check(data["zeros"] == [n for n, t in enumerate(ts) if t == 0], "zero list")
            carry[f"{root}:{base}"] = {"zeros": data["zeros"], "direct_convolution_rows": len(data["direct_convolution_cuts"])}
        else:
            base = data["base"]
            primitive = {}
            for _, p, q, norm, values in data["rows"]:
                for name, (g, actual, factors, cofactor, scaled) in values.items():
                    check(gcd(norm, g - norm) == actual, "Euclidean reduction of gcd")
                    check(cofactor * prod(prime**exp for prime, exp in factors) == actual, "factor product")
                    if scaled is not None:
                        common = gcd(p, q)
                        check(scaled * common**2 == actual, "remove common coordinate factors")
                        primitive.setdefault(name, Counter())[scaled] += 1
            floor_gcd[f"{root}:{base}"] = {name: sorted(counts.items()) for name, counts in primitive.items()}
    return {"carries": carry, "primitive_homogeneous_gcd_census": floor_gcd}


def main():
    sys.set_int_max_str_digits(0)
    directory = Path(sys.argv[1])
    files = ["phase60_hail_worker.py", *WORKER["JOBS"].values(),
             *WORKER["CONTROLS"], Path(__file__).name]
    print(json.dumps({
        "evidence": "Finite certificate",
        "source_audits": [WORKER["audit_only"](ROOT.joinpath(name)) for name in files],
        "log": check_log(stages(directory, "ln2-same-rows")),
        "phi": check_phi(stages(directory, "phi-paired-floors")),
        "quadratic": check_carry_and_gcd(stages(directory, "quad-opp-carry")),
    }, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
