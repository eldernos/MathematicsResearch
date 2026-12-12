"""Exact multibase digit, geometric-range and discrepancy envelope tests."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd, isqrt

BASES = (2,3,6,10,12,15)
GROUPS = ((6,12),(6,10,15),(2,3))
END = 8192
GUARD = 48
PRECISION = 4*(END+GUARD+2)+96
SCALE = 1 << PRECISION
CONTRACT = {"bases": BASES,"groups": GROUPS,"max_cut": END,"phase_guard": GUARD,
            "R": "N(1-D)/(log N)^2; also report natural-log and base-log scalings",
            "changes": "DC_b(N) compares positions j and j+1 for 1 <= j <= N",
            "geometric_source": "Bugeaud, Distribution Modulo One, Theorem 6.8, ranges u -> 2u+c"}


def require(ok,message):
    if not ok:
        raise ValueError(message)


def ilog(base,x):
    a,b = 0,x.bit_length()
    while b-a > 1:
        m = (a+b)//2
        if base**m <= x:
            a = m
        else:
            b = m
    return a


def floor_box(box,m):
    left,right = (x*m for x in box)
    lo = left.numerator//left.denominator
    require(left < right and lo == (right.numerator-1)//right.denominator, "uncertified common digit")
    return lo


def word(x,b,n):
    result = [0]*n
    for j in reversed(range(n)):
        x,result[j] = divmod(x,b)
    require(x == 0, "digit conversion overflow")
    return result


def words(box):
    return {b: word(floor_box(box,b**(END+GUARD+2)),b,END+GUARD+2) for b in BASES}


def change_positions(digits):
    return [j for j in range(1,len(digits)) if digits[j-1] != digits[j]]


def approximant(base,digits,cut):
    head = 0
    for digit in digits[:cut]:
        head = base*head+digit
    return F((base-1)*head+digits[cut],(base-1)*base**cut)


def reverse_ranges(base,digits,end):
    if end < 2:
        return []
    numerator = approximant(base,digits,end)*((base-1)*base**end)
    require(numerator.denominator == 1 and numerator.numerator%base != 0,"true last change")
    p,e = (3,1) if base == 6 else (2,2)
    value,valuation = numerator.numerator,0
    while value%p == 0:
        value,valuation = value//p,valuation+1
    result = []
    start = 1
    while 2*(start+2) < end:
        upper = 2*(start+2)
        if p**min(valuation,e*(upper+1)) > base**(start+2):
            hits = [end-j-1 for j in range(start,upper)
                    if digits[end-j-1] != digits[end-j-2]]
            require(hits and all(end-upper <= k <= end-start-1 for k in hits),
                    "Bugeaud reversed-prefix range")
            result.append([start,upper,hits,valuation])
        start = upper
    return result


def rational_reverse_fixtures():
    outputs = {}
    for source,target in ((6,12),(12,6)):
        cases = []
        for n in (32,80,192,512,1024):
            cut = n if target == 12 else 2*n
            numerator,rem = divmod(target**cut,source**n)
            require(rem == 0,"true terminating dimension")
            digits = word(numerator,target,cut)+[0]
            require(approximant(target,digits,cut) == F(1,source**n),"exact reversed source")
            cases.append([n,cut,reverse_ranges(target,digits,cut)])
        outputs[f"{source},{target}"] = cases
    return outputs


def lacunary(bases,initial,step):
    head = F()
    exponent = initial
    j = 0
    events = []
    while True:
        base = bases[j % len(bases)]
        denominator = base**exponent
        if denominator > 2*SCALE:
            return (head,head+F(2,denominator)),events,[base,exponent]
        head += F(1,denominator)
        events.append([base,exponent])
        exponent = step(exponent)
        j += 1


def mechanical(base,intercept):
    # alpha = (sqrt(5)-1)/2, rho = sqrt(5)/5 in the Ostrowski fixture.
    last,value = 0,0
    for n in range(1,PRECISION+1):
        radicand = 5*(5*n+2*intercept)**2
        cut = (isqrt(radicand)-5*n)//10
        value = base*value+cut-last
        last = cut
    unit = base**PRECISION
    return F(value,unit),F(value*(base-1)+1,unit*(base-1))


def schedule_cylinders(base,cuts,width):
    ends = [0,*cuts,width]
    unit = base**width
    powers = [base**(j-i) for i,j in zip(ends,ends[1:])]
    found = []
    for ds in product(range(base),repeat=len(powers)):
        if any(a == b for a,b in zip(ds,ds[1:])):
            continue
        head = 0
        for digit,radix in zip(ds,powers):
            head = head*radix+digit*((radix-1)//(base-1))
        found.append((F(head,unit),F(head+1,unit)))
    return found


def fibonacci_schedules():
    report,shadow = [],None
    for first in (0,1):
        for start in ((2,3),(3,5),(5,8),(8,13)):
            for offset in (-1,0,1):
                previous,next_value = start
                targets = {2: [],3: []}
                counts = []
                last_box = None
                for j in range(10):
                    b = 2+(j+first)%2
                    targets[b].append(1+ilog(b,(1 << previous)-1)+offset)
                    if targets[b][-1] < 1 or len(set(targets[b])) != len(targets[b]):
                        counts.append(0)
                        break
                    height = b**targets[b][-1]
                    w = {base: max(1+ilog(base,height),1+max(targets[base],default=0))
                         for base in (2,3)}
                    a,c = [schedule_cylinders(base,targets[base],w[base]) for base in (2,3)]
                    intersections = [(max(p,r),min(q,s)) for (p,q),(r,s) in product(a,c)
                                     if max(p,r) < min(q,s)]
                    counts.append(len(intersections))
                    if not intersections:
                        break
                    last_box = min(intersections)
                    previous,next_value = next_value,previous+next_value
                if last_box is not None and (shadow is None or len(counts) > shadow[0]):
                    shadow = len(counts),last_box,[first,list(start),offset]
                report.append([first,list(start),offset,counts])
    _,(left,right),parameters = shadow
    alpha = isqrt(2*SCALE*SCALE)-SCALE
    box = left+(right-left)*F(alpha,SCALE),left+(right-left)*F(alpha+1,SCALE)
    return box,{"schedules": report,"shadow_parameters": parameters,
                "shadow_interval": [str(left),str(right)]}


def geometric(digits,changes,r,s):
    c = 2+ilog(r,s*s)
    outcomes = []
    u = 1
    while 2*u+c < END:
        right = 2*u+c
        h0,h1 = ilog(s,r**u),ilog(s,r**right)
        if h1 >= END:
            break
        m = bisect_right(changes[r],u)
        before = changes[r][m-1] if m else 0
        delta_r = bisect_right(changes[r],right)-m
        delta_s = bisect_right(changes[s],h1)-bisect_right(changes[s],h0)
        padded,removed,reversed_case = None,None,None
        if not delta_r:
            height = r**(right-before-1)
            h = ilog(s,height)-1
            if h >= 0:
                rational = approximant(r,digits[r],before)
                padded = (rational*((s-1)*s**h)).denominator == 1
                # The proof's source-prime obstruction for this actual run.
                removal = F(1,(r-1)*r**before)
                removed = gcd(removal.denominator,rational.denominator)
                if padded and {r,s} == {6,12}:
                    partner = bisect_right(changes[s],h)
                    other = changes[s][partner-1] if partner else 0
                    if rational == approximant(s,digits[s],other):
                        large,length = (r,before) if r**before >= s**other else (s,other)
                        reversed_case = [large,length,reverse_ranges(large,digits[large],length)]
        outcomes.append([u,right,h0,h1,delta_r,delta_s,padded,removed,reversed_case])
        u = right
    phase_counts = Counter("both_quiet" if row[4]+row[5] == 0
                           else "r_quiet" if row[4] == 0 else "r_changes" for row in outcomes)
    return {"counts": phase_counts,"padded_coincidences": sum(row[6] is True for row in outcomes),
            "true_coincidences_reversed_ranges": [row[8] for row in outcomes if row[8] is not None],
            "first_both_quiet": next((row[:7] for row in outcomes if row[4]+row[5] == 0),None)},outcomes


@cache
def log_core(x):
    z = (x-1)*F(x.denominator,x.numerator+x.denominator)
    partial = sum((2*z**(2*j+1)*F(1,2*j+1) for j in range(24)),F())
    denominator = 49*(1-z*z)
    return partial,partial+2*z**49*F(denominator.denominator,denominator.numerator)


@cache
def logarithm(x):
    n = x.bit_length()-1
    a,b = log_core(F(2))
    c,d = log_core(F(x,1 << n))
    return n*a+c,n*b+d


def rec(lo,hi):
    unit = 10**6
    return [lo.numerator*unit//lo.denominator,-((-hi.numerator*unit)//hi.denominator)]


def quotient(lo,hi,m,n):
    return lo*F(n.denominator,n.numerator),hi*F(m.denominator,m.numerator)


def phi_reference():
    precision = 10**15
    root = (precision+isqrt(5*precision*precision))//2
    a = log_core(F(root,precision))[0]
    b = log_core(F(root+1,precision))[1]
    return rec(*quotient(F(1),F(1),a,b))


def phases(digits,b):
    # Truncate each orbit point to the next GUARD certified digits.
    bound = b**GUARD
    numerator = 0
    for d in digits[:GUARD]:
        numerator = b*numerator+d
    points = []
    for d in digits[GUARD:GUARD+END]:
        points.append(numerator)
        numerator = (b*numerator+d)%bound
    return points,bound


def envelope(points,den,n):
    levels = [i*den-n*point for i,point in enumerate(sorted(points[:n]))]
    # The range of the empirical CDF minus the identity varies by at most
    # twice the rounding radius, even if some truncated points coincide.
    proxy = F((n-1)*den-max(levels)+min(levels),den)
    radius = F(2*n,den)
    return max(F(),proxy-radius),proxy+radius


def cut_list(events):
    cuts = {2**k for k in range(4,14)}
    for b,p in events:
        height = b**p
        for base in BASES:
            earliest = ilog(base,height)
            cuts.update(i for i in (earliest-1,earliest+2,2*p,p) if 16 <= i <= END)
    return sorted(cuts)


def separation(summaries,cuts):
    out = {}
    fields = ("R_b_micro","scaled_base_log_micro","R_natural_micro","changes_over_log_micro")
    for field in fields:
        summary = {}
        for n in cuts:
            first,second = [summaries[str(b)][str(n)][field] for b in (6,12)]
            if first[0] > second[1]:
                summary.setdefault("6_greater",n)
            if second[0] > first[1]:
                summary.setdefault("12_greater",n)
        for b in (6,12):
            values = [(n,*summaries[str(b)][str(n)][field]) for n in cuts]
            lowest = min(values,key=lambda row: row[2])
            highest = max(values,key=lambda row: row[1])
            summary[str(b)] = {"low_cut_and_box": lowest,"high_cut_and_box": highest}
        out[field] = summary
    return out


def common_height_ranges(group,changes):
    report = []
    u = 4
    while True:
        cuts = [(b,ilog(b,1 << u),ilog(b,1 << (2*u))) for b in group]
        if max(right for _,_,right in cuts) > END:
            break
        report.append([u,2*u,[[b,a,c,bisect_right(changes[b],c)-bisect_right(changes[b],a)]
                              for b,a,c in cuts]])
        u *= 2
    return report


def compute(stage):
    extra,events = {},[]
    if stage == "extremal":
        box,events,next_spike = lacunary((6,12),10,lambda n: 7*n)
        shadow,extra = fibonacci_schedules()
        extra.update({"series_spikes": events,"first_omitted_spike": next_spike})
        extra["bugeaud_exact_6_12_rational_reverse_fixtures"] = rational_reverse_fixtures()
        fixtures = {"alternating_6_12": box,"fibonacci_schedule_shadow": shadow}
    elif stage == "sparse":
        binary,events,next_spike = lacunary((2,),4,lambda n: n*n)
        ternary,ternary_events,next_ternary = lacunary((3,),4,lambda n: n*n)
        common,common_events,next_common = lacunary((2,),4,lambda n: 1 << n)
        fixtures = {"dyadic_lacunary": binary,"ternary_lacunary": ternary,
                    "common_prime_double_exponential": common}
        events += ternary_events
        extra = {"series_spikes": events,"common_prime_spikes": common_events,
                 "first_omitted_spikes": [next_spike,next_ternary,next_common]}
    elif stage == "ostrowski":
        fixtures = {"ostrowski_intercept_base6": mechanical(6,1)}
    else:
        fixtures = {"zero_intercept_sturmian_base2": mechanical(2,0)}
    summaries,details = {},{}
    for name,box in fixtures.items():
        digits = words(box)
        changes = {b:change_positions(ds) for b,ds in digits.items()}
        cuts = cut_list(events)
        summary,detail,cost = {},{},{}
        for b in BASES:
            all_points,den = phases(digits[b],b)
            ll,lh = logarithm(b)
            values,bounds,cost[b] = {},{},{}
            for n in cuts:
                lo,hi = envelope(all_points,den,n)
                nl,nh = logarithm(n)
                dc = bisect_right(changes[b],n)
                cost[b][n] = lo,hi
                values[str(n)] = {"DC": dc,"cost_micro": rec(lo,hi),
                                  "scaled_base_log_micro": rec(*quotient(lo*ll,hi*lh,nl,nh)),
                                  "R_natural_micro": rec(*quotient(lo,hi,nl,nh)),
                                  "R_b_micro": rec(*quotient(lo,hi,nl*nl,nh*nh)),
                                  "changes_over_log_micro": rec(*quotient(F(dc),F(dc),nl,nh))}
                bounds[str(n)] = [str(lo),str(hi)]
            summary[str(b)],detail[str(b)] = values,bounds
        geom,geom_detail = {},{}
        for r,s in ((2,3),(3,2),(6,12),(12,6),(6,10),(6,15),(10,15)):
            key = f"{r},{s}"
            geom[key],geom_detail[key] = geometric(digits,changes,r,s)
        grouped,weighted,height_ranges = {},{},{}
        for group in GROUPS:
            key = ",".join(map(str,group))
            grouped[key] = []
            weighted[key] = []
            height_ranges[key] = common_height_ranges(group,changes)
            for n in cuts:
                counts = [summary[str(b)][str(n)]["DC"] for b in group]
                group_ratio = rec(*quotient(F(sum(counts)),F(sum(counts)),*logarithm(n)))
                grouped[key].append([n,counts,group_ratio])
                nl,nh = logarithm(n)
                lo = sum(logarithm(b)[0]*cost[b][n][0] for b in group)
                hi = sum(logarithm(b)[1]*cost[b][n][1] for b in group)
                weighted[key].append([n,rec(*quotient(lo,hi,nl*nl,nh*nh))])
        target = phi_reference()
        closest = min(grouped["2,3"],key=lambda row: abs(sum(row[2])-sum(target)))
        weighted_closest = {
            key: min((row for row in values if row[0] >= 512),
                     key=lambda row: abs(sum(row[1])-sum(target)))
            for key,values in weighted.items()}
        summaries[name] = {"per_base": summary,"cuts": cuts,"grouped_changes": grouped,
                           "weighted_R_b_micro": weighted,"common_height_ranges": height_ranges,
                           "R_6_12_separation": separation(summary,cuts),
                           "geometric": geom,"closest_coprime_change_ratio_to_phi": closest,
                           "closest_weighted_R_to_phi_for_N_ge_512": weighted_closest}
        details[name] = {"digits": digits,"change_positions": changes,
                         "exact_cost_enclosures": detail,"geometric_rows": geom_detail}
    return {"fixtures": summaries,"construction": extra,"inv_log_phi_micro": phi_reference()},details
