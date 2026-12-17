"""Require every `#print axioms` report in a Lean log to match the exact 28 expected
declarations and use only the standard three axioms.

Usage: python3 check_axioms.py lean.log
"""
import re
import sys

EXPECTED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}

EXPECTED_DECLARATIONS = [
    "OAI.NumberTheory.ABC.abc.variants.lt_constant_mul",
    "Phase64.AbcComposition.rad_eq_radical",
    "Phase64.AbcComposition.rad_eq_prod_primeFactors",
    "Phase64.AbcComposition.rad_seventy_two",
    "Phase64.AbcComposition.pairwise_coprime_triple",
    "Phase64.AbcComposition.pairwise_coprime_one_one",
    "Phase64.AbcComposition.bound_mono",
    "Phase64.AbcComposition.rationalABC",
    "Phase64.AbcComposition.rationalABC_iff_conjecture",
    "Phase64.AbcComposition.conjecture",
    "Phase64.AbcComposition.radical_power_bounds",
    "Phase64.AbcComposition.quadratic_radical_tendsto",
    "Phase64.AbcComposition.sqrt_radical_power_bounds",
    "Phase64.AbcComposition.sqrt_radical_tendsto",
    "Phase64.AbcComposition.shifted_sqrt_radical_tendsto",
    "Phase64.AbcComposition.phi_radical_tendsto",
    "Phase64.AbcComposition.sqrt_no_large_square_divisors",
    "Phase64.AbcComposition.sqrt_two_radical_tendsto",
    "Phase64.AbcComposition.sqrt_five_radical_tendsto",
    "Phase64.AbcComposition.sqrt_eight_radical_tendsto",
    "Phase64.AbcComposition.sqrt_twelve_radical_tendsto",
    "Phase64.AbcComposition.decimal_sqrt_radical_tendsto",
    "Phase64.AbcComposition.decimal_phi_radical_tendsto",
    "Phase64.AbcComposition.not_isSquare_eighteen",
    "Phase64.AbcComposition.sqrt_eighteen_base_six_radical_tendsto",
    "Phase64.AbcComposition.shifted_sqrt_eighteen_base_six_radical_tendsto",
    "Phase64.AbcComposition.sqrt_eighteen_base_six_no_large_square_divisors",
    "Phase64.AbcComposition.phi_base_four_radical_tendsto",
]


def main() -> None:
    text = open(sys.argv[1], encoding="utf-8").read()
    reports = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", text)
    names = [name for name, _ in reports]
    expected_set = set(EXPECTED_DECLARATIONS)
    seen_set = set(names)
    missing = [n for n in EXPECTED_DECLARATIONS if n not in seen_set]
    extra = [n for n in names if n not in expected_set]
    dups = sorted({n for n in names if names.count(n) > 1})
    bad = [
        (name, axioms)
        for name, axioms in reports
        if not {a.strip() for a in axioms.split(",") if a.strip()} <= EXPECTED_AXIOMS
    ]
    if (
        "sorry" in text
        or "error" in text.lower()
        or missing
        or extra
        or dups
        or bad
        or len(reports) != len(EXPECTED_DECLARATIONS)
    ):
        for name, axioms in bad:
            print(f"UNEXPECTED AXIOM {name}: [{axioms}]")
        if missing:
            print(f"MISSING DECLARATIONS ({len(missing)}): {missing}")
        if extra:
            print(f"EXTRA DECLARATIONS ({len(extra)}): {extra}")
        if dups:
            print(f"DUPLICATE DECLARATIONS ({len(dups)}): {dups}")
        print(
            f"axiom audit FAILED ({len(reports)} reports; expected {len(EXPECTED_DECLARATIONS)})"
        )
        sys.exit(1)
    print(
        f"axiom audit OK: all {len(reports)} expected declarations present once, "
        "each within [propext, Classical.choice, Quot.sound]; no sorryAx"
    )


if __name__ == "__main__":
    main()
