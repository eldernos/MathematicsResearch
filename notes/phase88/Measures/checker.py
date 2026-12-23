"""Finite checks for the guarded selector, with independent exact controls."""

from fractions import Fraction as F
from itertools import islice, permutations
from math import ceil, floor
from pathlib import Path
from runpy import run_path
from sys import argv


def require(condition, detail):
    if not condition:
        raise SystemExit(f"FAIL {detail}")


def bounded_rationals(lo, hi, cap):
    return {
        F(p, q)
        for q in range(1, cap + 1)
        for p in range(ceil(q * lo), floor(q * hi) + 1)
    }


def intervals(api):
    endpoints = sorted({F(p, q) for q in range(1, 10) for p in range(-11, 12)})
    count = 0
    for i, lo in enumerate(endpoints):
        for hi in endpoints[i:i + 11]:
            result = api["simplest"](lo, hi)
            candidates = bounded_rationals(lo, hi, min(lo.denominator, hi.denominator))
            require(lo <= result <= hi and result.denominator ==
                    min(value.denominator for value in candidates), "closed interval")
            count += 1
    print(f"closed signed rational intervals {count}")


def guards(api):
    choose, weight = api["guarded_choice"], api["weight"]
    cases = ((9, 3, (0, 1), F(0)), (9, 3, (0, 1), F(1, 148)),
             (15, 4, (729, 728, -729), F(0)),
             (15, 4, (-729, -728, 729), F(-1, 11)))
    for m, w, row, prefix in cases:
        chosen, cap, rational, (lo, hi) = choose(m, w, row, prefix)
        a = F(2, m * 3**m)
        h = max(map(abs, row))
        guard = a / 4
        margin = 9 * h * a / 8 + guard
        require(16 * h * a * cap**2 <= 1 < 16 * h * a * (cap + 1)**2, "cap")
        all_rationals = bounded_rationals(prefix - margin, prefix + margin, cap)
        require(all_rationals == (set() if rational is None else {rational}),
                "guard rational list")
        require(not bounded_rationals(lo - guard, hi + guard, cap), "unsafe chosen interval")
        # Enumerate two later complete blocks with the whole coefficient row,
        # then bound the remaining (signed) mass by a separate geometric sum.
        c = row + (0,) * (w - len(row))
        weights = [weight(m + 2 * j) for j in range(3 * w)]
        offset = prefix + sum(c[i] * weights[j] for j, i in enumerate(chosen))
        omitted = 9 * h * weight(m + 6 * w) / 8
        for start in (w, 2 * w):
            values = [sum(c[i] * weights[start + j] for j, i in enumerate(p))
                      for p in permutations(range(w))]
            if start == w:
                min_tail, max_tail = min(values), max(values)
            else:
                min_tail += min(values)
                max_tail += max(values)
        require(lo <= offset + min_tail - omitted <=
                offset + max_tail + omitted <= hi, "later block bounds")
        print(f"guard m={m} height={h} cap={cap} rational={rational} choice={chosen}")
    try:
        choose(15, 4, (730, 729), F(0))
    except ValueError:
        pass
    else:
        require(False, "excess height accepted")
    a = weight(15)
    swap = a - weight(17)
    two_slot_radius = 9 * 729 * weight(19) / 8
    require(swap < 2 * two_slot_radius, "two-slot-only interval separation")
    print("excess height rejected and two-slot-only boxes overlap")


def schedule(api):
    require(api["row"](0) == (1,) and api["row"](16) == () and
            api["row"](18) == (0, 0, -1), "row parser")
    # Choose a fresh shell past the birth of label 2. Compare slots with an
    # independent enumeration of their defining row classes.
    for r in (216, 217, 728, 729, 730):
        n, _, w = api["early_reference"]()["schedule"](r, True)
        count = n // w
        chosen = list(api["reservations"](r, count, w))
        require(0 < len(chosen) <= r and len(dict(chosen)) == len(chosen), "mesh count")
        main = [j for j, row in chosen if row == (1,)]
        require(main == [j * count // r for j in range(0, r, 2)], "row zero mesh")
        gaps = [b - a for a, b in zip(main, main[1:])]
        require(max(gaps) <= ceil(F(2 * count, r)), "mesh gap")
    print("five production meshes checked without forming slot-sized powers")


def early(api, negative):
    reference = api["early_reference"]()
    frozen = [0] * 4
    greedy = min(reference["scores"](2, True, frozen, []))[1]
    chosen, cap, rational, box = api["guarded_choice"](9, 3, (0, 1), F(0))
    require(greedy == (0, 1, 2) and chosen == (1, 0, 2) and rational == 0,
            "first actual differing block")
    a = api["weight"](9)
    greedy_first = api["weight"](11)
    if negative:
        require(greedy_first >= a / 4, "greedy branch admits a completion inside the guard")
        require(False, "negative control was inconclusive")
    require(greedy_first + 9 * api["weight"](15) / 8 < a / 4, "greedy box exclusion")
    require(box[0] >= a / 4 and cap == 74, "actual chosen guard")
    prefix = list(islice(api["stream"](reference), 14))
    require(prefix[:7] == [0, 0, 0, 0, 1, 0, 2], "actual emitted labels")
    # On the original stream all of these labels are zero. The two W0 values
    # differ already at slot 9, where the later change is smaller than a9/8.
    require(9 * api["weight"](11) / 8 < a / 8, "distinct W0 values")
    print(f"actual slot 9 greedy={greedy} guarded={chosen} labels={prefix}")


def fixed_grid(api):
    weight = api["weight"]
    cuts = []
    for t in (5, 7):
        lower = sum(weight(m) for m in range(1, t + 1, 2))
        upper = lower + 9 * weight(t + 2) / 8
        cuts.append((lower, upper))
    (lo, hi), (lo_next, hi_next) = cuts
    require(lo < lo_next < hi_next < hi, "nested actual prefix intervals")
    require(ceil(13 * lo) > floor(13 * hi), "prime grid exclusion")
    candidate = next(
        (p, q) for q in range(2, 100000)
        for p in range(ceil(q * lo), floor(q * hi) + 1)
        if not lo_next <= F(p, q) <= hi_next
    )
    p, q = candidate
    require(lo <= F(p, q) <= hi and F(p, q) < lo_next, "consecutive grid refinement")
    # Fixed-height power tests cannot be uniform in the label even at q=1.
    birth = 3**216
    require(birth.bit_length() == 343 and birth > 1000, "late birth")
    print(f"original W0 prime grid q=13 empty, old candidate {p}/{q} excluded at cut 7")


if __name__ == "__main__":
    api = run_path(str(Path(__file__).with_name("selector.py")))
    if argv[1:] == ["--reject-greedy"]:
        early(api, True)
    elif not argv[1:]:
        intervals(api)
        guards(api)
        schedule(api)
        early(api, False)
        fixed_grid(api)
    else:
        raise SystemExit("unknown argument")
