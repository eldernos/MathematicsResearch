"""Independently reconstruct two GF-290 oriented binary word tables."""

from array import array
from collections import Counter
import json
from math import lcm
from pathlib import Path


RECEIPT = Path(__file__).resolve().parents[1] / "notes/phase44/theta-extension-receipt.json"
CASES = ((1_001_155, 200_231, 400_460), (1_001_755, 200_351, 400_700))


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def prime_factors(n):
    factors = []
    trial = 2
    while trial * trial <= n:
        if n % trial == 0:
            factors.append(trial)
            while n % trial == 0:
                n //= trial
        trial += 1
    if n > 1:
        factors.append(n)
    return factors


def check_order(d, order):
    require(pow(2, order, d) == 1 and all(pow(2, order // p, d) != 1 for p in prime_factors(order)),
            f"incorrect multiplicative order modulo {d}")


def reconstruct(d, prime, order):
    require(d == 5 * prime and prime_factors(prime) == [prime], "factorization failed")
    local = prime - 1
    for factor in prime_factors(local):
        while local % factor == 0 and pow(2, local // factor, prime) == 1:
            local //= factor
    check_order(prime, local)
    check_order(d, order)
    require(lcm(4, local) == order and order % 8 == 4 and local % 2 == 1 and local % 5 == 0,
            "unexpected local order or exponent-cap peeling condition")
    half = order // 2
    inverse = pow(2, -1, d)
    powers = array("L", [1])
    for _ in range(1, order):
        powers.append(powers[-1] * inverse % d)
    weights = Counter()
    zeros = [0, 0]
    head = d - 1
    for n in range(half):
        term = 2 * powers[n*n % order]
        head = (head + (-term if n % 2 else term)) % d
        if head:
            weights[head] += 1
        else:
            zeros[1 - n % 2] += 1
    require(head == d - 1, "half-period drift is nonzero")
    seen = bytearray(d)
    counts = [zeros[0] * order, 0, 0, 0, 0, 0, 0, zeros[1] * order]
    for first in sorted(weights):
        if seen[first]:
            continue
        residue, mass = first, 0
        bins = [0] * 8
        while not seen[residue]:
            seen[residue] = 1
            mass += weights[residue]
            bins[8 * residue // d] += 1
            residue = 2 * residue % d
        length = sum(bins)
        require(residue == first and order % length == 0, "radix rotation orbit failed closure")
        counts = [total + count * mass * (order // length) for total, count in zip(counts, bins)]
    words = {str(k): [sum(counts[start:start + (8 >> k)]) for start in range(0, 8, 8 >> k)]
             for k in (1, 2, 3)}
    total = half * order
    require(sum(counts) == total and words["1"] == [total // 2] * 2 and words["2"] != [total // 4] * 4,
            "word-law test did not certify exact binary normality order one")
    return dict(d=d, factorization=[5, prime], local_orders=[4, local], radix_order=order, half_period=half,
                half_period_drift=0, order_ceiling=3, exact_normality_order=1, oriented_sites=total,
                oriented_zero_rows=zeros, word_counts=words)


def receipt():
    return dict(theorem_ids=["GF-290"], table_evidence="Finite certificate", order_evidence="Paper proof",
                cases=[reconstruct(*case) for case in CASES])


def main():
    measured = receipt()
    require(measured == json.loads(RECEIPT.read_text(encoding="utf-8")), "committed receipt differs from reconstruction")
    print(json.dumps(measured, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
