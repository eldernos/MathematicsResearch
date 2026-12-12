"""Exact signed carry gates for reflected quadratics and BA-285 fixtures."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from math import isqrt

CUTS = (16384, 32768, 65536, 131072)
MODULI = (4, 5, 6, 8)
CONTRACT = {"reflected_cuts": CUTS, "balanced_control_M": MODULI,
            "control_cut": "(4M)^4", "target": "G(N) at N=2X with true successor",
            "energy": "sum_(1<=s<=X)(r_s-2)^2; screens 87X/50 and 19X/10"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def true_bits(root, end):
    scale = 1 << end
    if root == "sqrt2":
        head = (2 * scale - isqrt(2 * scale * scale)) - 1
    else:
        head = (3 * scale - isqrt(5 * scale * scale) - 1) // 2
    word = head.to_bytes((end + 7) // 8)
    return [0] + [int(bit) for byte in word for bit in f"{byte:08b}"][-end:]


def dense_columns(bits):
    packed = bytearray(3 * len(bits))
    packed[::3] = bytes(bits)
    encoded = int.from_bytes(packed, "little")
    square = (encoded * encoded).to_bytes(2 * len(packed), "little")
    return [square[i] | square[i+1] << 8 | square[i+2] << 16
            for i in range(0, len(packed), 3)]


def sparse_columns(points, end):
    columns = [0] * (end + 1)
    for index, p in enumerate(points):
        if 2 * p <= end:
            columns[2 * p] += 1
        for k in range(index + 1, bisect_right(points, end - p)):
            columns[p + points[k]] += 2
    return columns


def signed_carries(bits, columns, h, c, cut, coefficient_bound):
    carry = [-c]
    saturated = None
    for j in range(1, cut + 1):
        carry.append(2 * carry[-1] + h * bits[j] - columns[j])
        if coefficient_bound is not None and carry[-1] <= -h:
            saturated = {"index": j, "sign": -1, "carry": carry[-1]}
            break
        if coefficient_bound is not None and carry[-1] > coefficient_bound:
            saturated = {"index": j, "sign": 1, "carry": carry[-1]}
            break
    return carry, saturated


def profiles(points, bits, columns, cuts, h, c, control=False):
    prev_sum = [0]
    for index, count in enumerate(columns[1:], 1):
        prev_sum.append(index if count else prev_sum[-1])
    # The second successor is retained for every cut. Bounds for isolated-gap
    # verification may also need the carry at R-3 outside the requested cut.
    last_gap = bisect_right(points, cuts[-1]) - 1
    require(len(points) >= last_gap + 3, "support successor guard")
    carry_end = max(cuts[-1], points[last_gap + 1] - 3)
    carry, saturated = signed_carries(bits, columns, h, c, carry_end, len(points) if control else None)
    rows = []
    for k, (p, r, v) in enumerate(zip(points, points[1:], points[2:]), 1):
        if p > cuts[-1]:
            break
        if r - p < 3:
            rows.append((p, r, v, None))
            continue
        depth = (k - 1).bit_length()
        integer_part = columns[r] + 2 * columns[r-1] + 4 * columns[r-2]
        score = coarse = integer_part
        for j in range(1, depth + 4):
            s = r + j
            # Count an ordered pair once when both members are fresh.
            fresh = sum(bits[a] * bits[s-a] * (1 if s-a >= r else 2)
                        for a in range(r, s))
            old = columns[s] - fresh
            require(0 <= old <= k, "old-pair column range")
            score = 2 * score + old
            if j == depth:
                coarse = score
        gate = (1 << depth) < coarse < (7 << depth)
        truncated = score >> (depth+3)
        direct = carry[r-3] if r-3 < len(carry) else None
        if not control:
            require(gate == (direct == 0), "signed carry gate")
            if v-r >= 6:
                require(truncated == 8*direct + 2, "isolated signed identity")
        rows.append((p, r, v, (depth, coarse, gate, truncated, direct, prev_sum[r-3])))
    result = {}
    detail = {}
    for cut in cuts:
        gates = Counter()
        signed = Counter()
        mins = [0, 0, 0]
        zero = [i for i, x in enumerate(carry[:cut+1]) if x == 0]
        reconstructed = {i for i in zero if i < points[0]}
        full_charge = min(points[0], cut+1)
        failures = []
        passing_weights = []
        for p, r, v, data in rows:
            if p > cut:
                break
            full_charge += max(0, min(r,cut+1) - max(p, prev_sum[max(0,r-4)]))
            if data is None:
                lower = p
            else:
                depth, coarse, gate, integer, direct, sigma = data
                lower = max(p,r-2)
                weight = max(0,min(cut,r-3)-max(p,sigma)+1)
                mins[0] += weight
                mins[1] += weight * gate
                mins[2] += weight * (direct == 0)
                if gate:
                    passing_weights.append(weight)
                gates["eligible"] += 1
                gates["pass"] += gate
                gates["score_zero"] += coarse == 0
                gates["positive_weight"] += weight > 0
                gates["false_positive"] += gate and direct != 0
                gates["false_negative"] += not gate and direct == 0
                signed["saturated" if direct is None else str(direct)] += 1
                if v-r >= 6:
                    gates["isolated"] += 1
                    if direct is None or integer != 8*direct+2:
                        gates["isolated_identity_failures"] += 1
                        if len(failures) < 3:
                            failures.append([p,r,v,integer,direct,weight])
                if gate and not control:
                    reconstructed.update(range(max(p,sigma), min(cut,r-3)+1))
            if not control:
                reconstructed.update(i for i in range(lower,min(cut+1,r)) if carry[i] == 0)
        ones = bisect_right(points,cut)
        if not control:
            require(reconstructed == set(zero), "clipped zero reconstruction")
            require(mins[1] <= len(zero) <= mins[1] + points[0] + 2*ones, "weighted zero bounds")
        key = str(cut)
        energy = sum((r-2)**2 for r in columns[1:cut//2+1])
        result[key] = {"support": ones, "phi4": full_charge, "ungated_B": mins[0],
                       "G": mins[1], "signed_zero_weight": mins[2], "zero_positions": zero,
                       "gates": gates, "signed_carry_at_gate": signed,
                       "first_isolated_failures": failures, "saturation": saturated,
                       "last_support": points[ones-1], "next_two_support": points[ones:ones+2],
                       "max_passing_weight": max(passing_weights,default=0),
                       "X": cut//2, "energy_X": energy, "energy_over_X": str(Fraction(energy,cut//2)),
                       "G_power_5_over_N_power_3": str(Fraction(mins[1]**5,cut**3))}
        detail[key] = [row for row in rows if row[0] <= cut]
    return result, detail


def atan_box(d, terms):
    total = sum((Fraction((-1)**k, (2*k+1)*d**(2*k+1)) for k in range(terms)), Fraction())
    alternate = total + Fraction((-1)**terms, (2*terms+1)*d**(2*terms+1))
    return min(total,alternate), max(total,alternate)


def control_points(m, end):
    a,b = atan_box(5,28)
    c,d = atan_box(239,12)
    lo,hi = 2*a-d*Fraction(1,2), 2*b-c*Fraction(1,2)
    cut = (4*m)**4
    threshold = 3*isqrt(cut)//4 + 4*m
    points = []
    for j in range(2, 2*isqrt(end)):
        left,right = lo*j*j,hi*j*j
        b = left.numerator // left.denominator
        require(b == (right.numerator-1)//right.denominator, "Machin baseline floor")
        if b > end:
            break
        point = b - (b-(m+j%m))%(4*m) if threshold < b <= cut else b
        require(not points or points[-1] < point, "strict BA-285 support")
        points.append(point)
    return points


def controls():
    summaries, details = {}, {}
    for m in MODULI:
        cut = (4*m)**4
        end = cut + 16*isqrt(cut)+128
        points = control_points(m,end)
        bits = bytearray(end+1)
        for point in points:
            bits[point] = 1
        columns = sparse_columns(points,end)
        by_root = {}
        for root,h,c in (("sqrt2",4,2),("phi",3,1)):
            groups, rows = profiles(points,bits,columns,(cut,),h,c,True)
            by_root[root] = groups[str(cut)]
            details[f"{m}:{root}"] = rows[str(cut)]
        bins = Counter(p % m for p in points if p <= cut)
        total = sum(bins.values())
        summaries[str(m)] = {"N": cut, "bins": [bins[j] for j in range(m)],
                              "max_relative_balance_error":
                                  str(Fraction(max(abs(m*bins[j]-total) for j in range(m)),total)),
                              "profiles": by_root}
    return summaries, details


def compute(stage):
    if stage == "ba285":
        return controls()
    end = CUTS[-1]+128
    bits = true_bits(stage,end)
    points = [i for i,b in enumerate(bits) if b]
    columns = dense_columns(bits)
    h,c = (4,2) if stage == "sqrt2" else (3,1)
    summaries, details = profiles(points,bits,columns,CUTS,h,c)
    expected = (8155,16422) if stage == "sqrt2" else (8175,16350)
    require(tuple(summaries[str(cut)]["support"] for cut in CUTS[:2]) == expected,
            "Phase 61 support overlap")
    require(all(summaries[str(cut)]["G"] == 1 for cut in CUTS[:2]), "Phase 61 G overlap")
    # The weights are clipped, so G is nondecreasing. Equal end values certify
    # all intervening G values using the same true successors and gate scores.
    weight = summaries[str(CUTS[0])]["G"]
    require(weight == summaries[str(CUTS[-1])]["G"], "monotone full interval weight")
    tally = Counter()
    energy = 0
    margins = []
    for x,r in enumerate(columns[1:CUTS[-1]//2+1],1):
        energy += (r-2)**2
        if x < CUTS[0]//2:
            continue
        for name,a,b,num,den in (("87/50",87,50,1,20),("19/10",19,10,7,100)):
            if b*energy >= a*x:
                tally[name] += 1
                require((den*weight)**5 <= num**5*(2*x)**3, "finite upper side on energy cut")
        margins.append([x,energy])
    summaries["energy_cut_scan"] = {"X_min": CUTS[0]//2,"X_max": CUTS[-1]//2,"G": weight,
                                    "N_step": 2,"cuts_passing_energy": tally,
                                    "cuts_sampled": len(margins)}
    return summaries, {"profiles": details, "ones": points,"energy_cuts": margins}
