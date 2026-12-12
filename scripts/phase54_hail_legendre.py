"""Compare the exported base-4 Legendre cards on the Phase 53 common windows."""

import argparse
import json
from fractions import Fraction
from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path

SOURCE_SHA256 = "6b9c9b09b2a9934bcdf4c7b7be000f58332a08d119c8f160f91258edcaf60b15"
CONTROLS = (
    (9, 11, (140, 34020, 3780, 280)),
    (27, 29, (78278200, 171194423400, 19021602600, 156556400)),
)


def shifted(value, n, lo, hi):
    scale = 4**n
    fraction = value * scale
    phase = fraction % 1
    word_phase = (16 * phase) % 1
    error_lo, error_hi = (lo - value) * scale, (hi - value) * scale
    if error_lo <= 0 <= error_hi:
        raise ArithmeticError("enclosure does not resolve error sign")
    return {
        "n": n,
        "phase": str(phase),
        "error_times_base_to_n": [str(error_lo), str(error_hi)],
        "distance_to_digit_boundary": str(min(phase, 1 - phase)),
        "distance_to_word_boundary": str(min(word_phase, 1 - word_phase) / 16),
        "actual_word": ((16 * lo * scale) // 1) % 16,
        "word_resolved": (16 * lo * scale) // 1 == (16 * hi * scale) // 1,
    }


def compare(source, cards):
    if sha256(source.read_bytes()).hexdigest() != SOURCE_SHA256:
        raise ValueError("unexpected Phase 53 source")
    phase53 = run_path(str(source))
    lo, hi = phase53["atanh_bracket"](201)
    result = []
    for q, prime, expected in CONTROLS:
        lower = max((q + 1) // 2, (prime + 1) // 2)
        upper = min((3 * q - 5) // 2, prime - 1)
        three = phase53["prefix"](tuple((z, a, q) for z, a in phase53["THREE"]))
        direct = sum(Fraction(phase53["three_numerator"](j), j * 3**(3*j)) for j in range(1, q+1))
        if direct != three:
            raise ArithmeticError("independent cleared three-node sum disagrees")
        level = {"q": q, "p": prime, "window": [lower, upper], "heads": []}
        for order, expected_gcd in zip((None, q-1, q, q+1, 2*q), (three.denominator, *expected)):
            value = three
            candidate = None
            if order is not None:
                card = json.loads((cards / f"legendre-{order}.json").read_text(encoding="utf-8"))
                if card["input"] != {"base": 4, "n": order, "target": "ln 2"}:
                    raise ValueError(f"wrong Legendre card for {order}")
                candidate = card["id"]
                value = Fraction(card["result"]["approximation"])
                lower_target, upper_target = map(Fraction, card["result"]["target_enclosure"])
                if not max(lo, lower_target) < min(hi, upper_target):
                    raise ArithmeticError("card and Phase 53 target brackets are disjoint")
            common = gcd(value.denominator, three.denominator)
            if common != expected_gcd:
                raise ArithmeticError(f"q={q}, order={order}, gcd={common} != {expected_gcd}")
            level["heads"].append({
                "legendre_order": order,
                "certificate_id": candidate,
                "numerator": value.numerator,
                "denominator": value.denominator,
                "common_divisor_with_three_node": common,
                "shifts": [shifted(value, n, lo, hi) for n in range(lower, upper+1)],
            })
        result.append(level)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("cards", type=Path)
    args = parser.parse_args()
    source = args.checkout / "scripts" / "phase53_l1_log2_engine_sol.py"
    print(json.dumps({"phase53_sha256": SOURCE_SHA256, "levels": compare(source, args.cards)}, indent=2))


if __name__ == "__main__":
    main()
