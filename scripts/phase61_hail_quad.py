"""Reflected quadratic support convolution and bounded Euler arrival coverage."""

from collections import Counter
from fractions import Fraction as F
from math import isqrt


CUTS = (16384, 32768)
E_WIDTH = 131072
E_TERMS = 20000
E_FIRST = 1932
E_SKIP = 27
CONTRACT = {"reflected_cuts": CUTS, "moduli": [2, 32], "tail_threshold": 4,
            "Euler_annulus_indices": [1, 60], "Euler_first_seed": E_FIRST,
            "Euler_posthit_skip": E_SKIP, "Euler_ternary_prefix": E_WIDTH,
            "Euler_max_greedy_start": E_WIDTH-32, "Euler_factorial_terms": E_TERMS}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def reflected_floor(root, scale):
    if root == "sqrt2":
        return 2*scale - 1 - isqrt(2*scale*scale)
    return 2*scale - 1 - (scale + isqrt(5*scale*scale))//2


def representation(support):
    # Kronecker substitution with a slot wider than the largest possible count.
    width = (len(support).bit_length()+7)//8
    packed = sum(1 << (8*width*p) for p in support)
    squared = (packed*packed).to_bytes((2*support[-1]+1)*width, "little")
    return [int.from_bytes(squared[k:k+width], "little") for k in range(0,len(squared),width)]


def residue_rows(support):
    result = {}
    total = len(support)
    for mod in range(2, 33):
        counts = [0]*mod
        for n in support:
            counts[n % mod] += 1
        tv = F(sum(abs(mod*c-total) for c in counts), 2*mod*total)
        result[str(mod)] = {"counts": counts, "TV_uniform": str(tv), "empty_classes": counts.count(0)}
    return result


def gap_charge(support, convolution, cut):
    p1 = support[0]
    total = min(p1,cut+1)
    preds = []
    sigma = last = 0
    for p, r in zip(support,support[1:]):
        if p > cut:
            break
        while last < r-4:
            last += 1
            if convolution[last]:
                sigma = last
        contribution = max(0,min(r,cut+1)-max(p,sigma))
        total += contribution
        preds.append([p,r,sigma,r-sigma,contribution])
    return total, preds


def reflected(root):
    depth = CUTS[-1]+512
    prefix = reflected_floor(root, 1 << depth)
    support = [p for p in range(1,depth+1) if prefix >> (depth-p) & 1]
    require(support[-1] > CUTS[-1], "successor guard exhausted")
    raw_counts = representation(support)
    all_carries = []
    b, t = (4,-2) if root == "sqrt2" else (3,-1)
    for m in range(1,CUTS[-1]+1):
        t = 2*t - raw_counts[m] + b*((prefix >> (depth-m)) & 1)
        all_carries.append(t)
    zero = [m for m,t in enumerate(all_carries,1) if t == 0]
    expected = [1,4,6,9,10] if root == "sqrt2" else [5,12,21]
    require(zero == expected, "Phase 60 sealed binary zero carries")
    result, detail = {}, {}
    for cut in CUTS:
        keep = [i for i in support if i <= cut]
        conv = representation(keep)
        pos = set(keep)
        require(sum(conv) == len(keep)**2 and conv[:cut+1] == raw_counts[:cut+1],
                "ordered pairs and exact truncated prefix")
        for m in set(range(1,49)) | {cut//2,cut-1,cut,cut+1,2*cut}:
            require((conv[m] if m < len(conv) else 0) == sum(m-p in pos for p in pos),
                    "direct ordered pair check")
        require(prefix >> (depth-cut) == reflected_floor(root,1 << cut), "independent root prefix")
        charge, tails = gap_charge(support, raw_counts, cut)
        quarter = isqrt(isqrt(cut))
        residues = residue_rows(keep)
        result[str(cut)] = {"support_count": len(keep), "residues": residues,
                            "floor_fourth_root": quarter, "Phi_g4": charge,
                            "longest_R_minus_sigma": max(row[3] for row in tails),
                            "last_gap": tails[-1][:4], "max_r_m_through_cut": max(raw_counts[:cut+1]),
                            "empty_positive_sum_columns_through_cut": raw_counts[1:cut+1].count(0)}
        detail[str(cut)] = {"support": keep, "gap_columns": ["p","R","sigma(R-4)","R-sigma(R-4)","charge"],
                            "gaps": tails, "r_m_restricted_to_support_through_cut_0_to_2N":
                                conv + [0]*(2*cut+1-len(conv))}
    return {"root": root, "checkpoints": result, "zero_carries": zero,
            "min_carry_after_last_zero": min(all_carries[zero[-1]:])}, {
        "root": root, "checkpoints": detail, "genuine_r_m_0_through_final_successor":
            raw_counts[:result[str(CUTS[-1])]["last_gap"][1]+1],
        "carry_1_to_32768": all_carries, "prefix_32768_hex": hex(prefix >> (depth-CUTS[-1]))}


def rounded_control():
    summary, detail = {}, {}
    for cut,k,mod,expected in ((65536,64,4,1665),(262144,128,6,4825)):
        support = []
        for j in range(2,1024):
            n = j*j*1000000**2//1595769**2
            support.append(mod*(n//mod) if k+mod < n <= cut else n)
            if support[-1] > cut:
                break
        require(support[-1] > cut and all(a < b for a,b in zip(support,support[1:])), "snapped support")
        # Direct sparse pair enumeration gives a distinct check of the summation convention.
        conv = [0]*(support[-1]+1)
        for a in support:
            for b in support:
                if a+b > support[-1]:
                    break
                conv[a+b] += 1
        charge,tails = gap_charge(support,conv,cut)
        require(charge == expected, "published BA-279 charge")
        box = [r for r in tails if cut//2 <= r[0] < r[1] <= cut]
        require(all(r[3] >= mod for r in box), "modular empty-tail witness")
        summary[str(cut)] = {"modulus": mod, "Phi_g4": charge, "upper_half_gaps": len(box),
                             "support_count": len(support)-1,
                             "snap_modulus_counts": residue_rows(support[:-1])[str(mod)]}
        detail[str(cut)] = {"support_and_successor": support, "gaps": tails, "r_m": conv}
    return summary, detail


def factorial_block(a,b):
    if b == a+1:
        return a,1
    mid = (a+b)//2
    left, ls = factorial_block(a,mid)
    right, rs = factorial_block(mid,b)
    return left*right,ls*right+rs


def root16(n):
    for _ in range(4):
        n = isqrt(n)
    return n


def annulus(label):
    j = (label.bit_length()-1)//3
    base = 8**j
    return j if j >= 1 and 8*base <= 7*label and 4*label <= 7*base else None


def euler():
    fac, inverse_sum = factorial_block(1,E_TERMS+1)
    den = 3**E_WIDTH
    prefix = den*(fac+inverse_sum)//fac
    require(den*(E_TERMS*(fac+inverse_sum)+1)//(E_TERMS*fac) == prefix, "factorial-tail prefix")
    annuli = [[j,(8*8**j+6)//7,7*8**j//4] for j in range(1,61)]
    unit = 1 << 96
    roots = [root16(3**r * unit**16) for r in range(16)]
    u = E_FIRST
    den //= 3**u
    prefix = (2*prefix) % den
    prior, current, following = 0, 1, 1
    k = 0
    power, prev_exponent = 1, 0
    rows = []
    hits = Counter()
    while u <= E_WIDTH-32:
        exponent, offset = divmod(15*u,16)
        power *= 3**(exponent-prev_exponent)
        prev_exponent = exponent
        lo = power*roots[offset]//unit
        hi = lo if offset == 0 else (power*(roots[offset]+1)-1)//unit
        while following <= hi:
            if following > lo and following**16 > 3**(15*u):
                break
            prior,current = current,following
            k += 1
            coeff = 2*((k+2)//3) if (k+1) % 3 == 2 else 1
            following = coeff*current+prior
        require(current <= hi and following > lo, "balancing columns bracket")
        if len(rows) < 32:
            literal = root16(3**(15*u))
            require(current <= literal < following, "integer-root balancing check")
        labels = sorted({j+d for j in ((k+1)//3,(k+2)//3) if j >= 1 for d in (0,1,2)})
        memberships = sorted({j for label in labels if (j := annulus(label)) is not None})
        require(all((j in memberships) == any(a <= x <= b for x in labels)
                    for j,a,b in annuli), "annulus endpoint agreement")
        hits.update(memberships)
        start = u
        next_hit = None
        while u <= E_WIDTH-32:
            at_hit = den <= 4*prefix and 4*(prefix+2) <= 3*den
            require(at_hit or 4*(prefix+2) <= den or 4*prefix >= 3*den, "ambiguous Euler threshold")
            if at_hit:
                next_hit = u
                break
            u += 1
            den //= 3
            prefix %= den
        rows.append([start,next_hit,k,labels,memberships])
        if next_hit is None:
            break
        u += E_SKIP
        den //= 3**E_SKIP
        prefix %= den
    require(len(rows) > 129, "too few arrivals for Phase 60 overlap")
    full_j = [j for j,a,b in annuli if min(rows[-1][3]) > b]
    attempted_j = [j for j,a,b in annuli if max(rows[-1][3]) >= a]
    return {"arrivals": len(rows), "first_start": rows[0][0], "first_128_jumps_terminal": rows[128][0],
            "last_certified_arrival": rows[-1][0], "last_balancing_labels": rows[-1][3],
            "last_departure_hit": rows[-1][1], "complete_annuli": full_j,
            "entered_annuli": attempted_j, "hits_per_entered_annulus": [[j,hits[j]] for j in attempted_j],
            "counts_first_60_arrivals": sorted(Counter(j for row in rows[:60] for j in row[4]).items()),
            "annuli_label_intervals": [[j,a,b,b-a+1] for j,a,b in annuli]}, {
        "columns": ["start","first_hit","lower_balancing_column","eligible_labels","covered_by_annuli"],
        "greedy_arrivals": rows}


def compute(stage):
    if stage == "modular-control":
        return rounded_control()
    if stage == "euler":
        return euler()
    require(stage in ("sqrt2","phi"), "unknown stage")
    return reflected(stage)
