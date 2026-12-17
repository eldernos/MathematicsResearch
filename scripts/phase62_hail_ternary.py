"""Ternary phase cylinders, near-doubling tests and norm profiles."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

LAST = 32768
DEPTHS = (3, 6, 10)
BANDS = ((345,419), (669,709), (172,212))
ROOTS = {"phi": (5,1,2), "sqrt5": (5,0,1),
         "sqrt2": (2,0,1), "sqrt8": (8,0,1)}
SHARED = {"phi": (5,F(9,4)), "sqrt5": (20,F(9,2)),
          "sqrt2": (8,F(3)), "sqrt8": (32,F(6))}
CONTRACT = {"genuine_cuts": [12,LAST], "shallow_trit_depths": DEPTHS,
            "near_doubling_deficits": [0,12], "controls": ["02002","00202"],
            "shared_endpoint_cuts": [20,2048], "shared_endpoint_lookahead": [5,8,10],
            "arbitrary_shift_lags": [1,2,3,5,8,13,21,34,55,89,144,233,377],
            "norm_prime_sets": {"phi/sqrt5": [2,3,5], "sqrt2/sqrt8": [2,3]}}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digits(value, base, width):
    result = [0]*width
    for i in range(width-1,-1,-1):
        value,result[i] = divmod(value,base)
    require(value == 0, "fixed-width word")
    return result


def heads(root, end):
    d,a,k = ROOTS[root]
    scale = 3**end
    integer = (a*scale + isqrt(d*scale*scale))//k
    whole,fraction = divmod(integer,scale)
    return whole,digits(fraction,3,end)


def flags(q,norm,other):
    r,t = -norm%q,-other%q
    in_a = any(left*q < 1000*r < right*q for left,right in BANDS)
    wide = 4*q <= 81*t and 2*t <= q
    target = in_a or 20000*t <= q or wide and t%2 == 0
    return target,wide and t%2 == 1


def shallow(flags_at_cut, trits, first, last):
    target_hits, all_trits, either = Counter(),Counter(),Counter()
    misses, runs = [],[]
    active = None
    for n in range(first,last+1):
        for depth in DEPTHS:
            direct = any(flags_at_cut[i][0] for i in range(n,n+depth+1))
            word = len(set(trits[n:n+depth])) == 3
            target_hits[depth] += direct
            all_trits[depth] += word
            either[depth] += direct or word
        if flags_at_cut[n][1]:
            if active is None:
                active = n
        elif active is not None:
            exit_cut = n-1
            hit = next((step for step in range(1,5) if flags_at_cut[exit_cut+step][0]), None)
            runs.append([active,exit_cut,hit])
            if hit is None:
                misses.append(exit_cut)
            active = None
    return {"cuts": last-first+1, "target_visits_in_lookahead": target_hits,
            "all_three_observed_in_next_trits": all_trits, "either": either,
            "odd_wide_runs": len(runs),
            "missed_four_probes": len(misses), "first_misses": misses[:8],
            "largest_completed_run": max((b-a+1 for a,b,_ in runs), default=0)}, runs


def rotation_word(m,n,p,q_n,w):
    a = 3**(2*m-n)
    r = p*p%a
    floor = (isqrt(5*(a*w)**2)+r)//a
    # Compare lower and upper endpoints by integer squaring.
    v = (floor*a-r)*600
    x = 5*(600*a*w)**2
    low, high = v+475*a, v+500*a+6
    passed = (low < 0 or low*low < x) and high > 0 and x < high*high
    return [m,n,2*m-n,r,passed, floor == q_n-1 if a == 1 else None]


def genuine():
    p,trits = heads("phi",LAST+12)
    s,companion = heads("sqrt5",LAST+12)
    q = 1
    norm,other = 1+p-p*p,5-s*s
    flags_at_cut,positive,store = [],set(),{}
    for cut in range(LAST+13):
        if cut <= LAST:
            if q < 6*norm and 24*norm < 5*q:
                positive.add(cut)
                store[cut] = p,norm
        flags_at_cut.append(flags(q,norm,other))
        if cut < LAST+12:
            u,v = trits[cut],companion[cut]
            norm = 9*norm+3*(q-2*p)*u-u*u
            other = 9*other-6*s*v-v*v
            p,s,q = 3*p+u,3*s+v,3*q
    tested, endpoints = [],Counter()
    for m in sorted(positive):
        if m < 12:
            continue
        for deficit in range(13):
            n = 2*m-deficit
            if n <= m or n > LAST:
                continue
            endpoints[deficit] += 1
            if n not in positive:
                continue
            p,norm = store[m]
            w = store[n][0] - 3**(n-m)*p
            line = rotation_word(m,n,p,norm,w)
            require(line[4] and line[5] is not False, "genuine near-doubling theorem")
            tested.append(line)
    summary,runs = shallow(flags_at_cut,trits,12,LAST)
    summary_s,_ = shallow(flags_at_cut,companion,12,LAST)
    summary.update({"companion_all_three": summary_s["all_three_observed_in_next_trits"],
                    "positive_sources": sum(c >= 12 for c in positive),
                    "near_doubling_trials_by_deficit": endpoints, "positive_pairs": tested})
    return summary, {"runs": runs,"positive_sources": sorted(positive), "trits": trits,
                     "companion_trits": companion}


def box_flag(word, scale, q):
    # Bounds for sqrt(5) times the interval, with phi and companion corrections.
    precision = 10**10
    lam = isqrt(5*precision**2)
    lo,hi = F(word,scale),F(word+1,scale)
    carry = 2*word//scale
    if 2*hi > carry+1:
        return False,False,False
    a,b = 2*lo-carry,2*hi-carry
    fl,fh = F(lam,precision)*lo-hi*hi*F(1,q), F(lam+1,precision)*hi
    el,eh = F(2*lam,precision)*a-b*b*F(1,q), F(2*(lam+1),precision)*b
    j = el.numerator//el.denominator+1
    i = fl.numerator//fl.denominator+1
    known = fh < i and eh < j and fl > i-1 and el > j-1
    if not known:
        return False,False,False
    rlo,rhi,tlo,thi = i-fh,i-fl,j-eh,j-el
    in_a = any(F(l,1000) < rlo and rhi < F(h,1000) for l,h in BANDS)
    wide = F(4,81) <= tlo and thi <= F(1,2)
    in_n = thi <= F(1,20000)
    target = in_a or in_n or (wide and (j-carry)%2 == 0)
    avoid_a = all(rhi <= F(l,1000) or rlo >= F(h,1000) for l,h in BANDS)
    avoid_w = (j-carry)%2 == 1 or thi < F(4,81) or tlo > F(1,2)
    avoids = avoid_a and avoid_w and tlo > F(1,20000)
    return target,wide and (j-carry)%2 == 1,avoids


def shallow_cylinders():
    scale = 3**10
    q = 3**12
    classified = [box_flag(word,scale,q) for word in range(scale)]
    target = [word for word,row in enumerate(classified) if row[0]]
    union = set(target)
    cumulative = [len(union)]
    for k in (1,2):
        factor = 3**k
        for word in range(scale):
            prefix = factor*word%scale
            if all(classified[i][0] for i in range(prefix,prefix+factor)):
                union.add(word)
        cumulative.append(len(union))
    positive_escape = []
    lam = isqrt(5*10**20)
    for word in range(scale//10+1):
        if len(set(digits(word,3,10))) < 3:
            continue
        lo,hi = F(word,scale),F(word+1,scale)
        if F(lam,10**10)*lo-hi*hi*F(1,q) <= F(1,6) or F(lam+1,10**10)*hi >= F(5,24):
            continue
        if all(all(classified[i][2] for i in range((3**k*word)%scale,(3**k*word)%scale+3**k))
               for k in range(5)):
            require(word not in union, "separate positive escape cylinder")
            positive_escape.append(word)
    return {"grid": scale, "certified_union_by_offset_0_to_2": cumulative,
            "additional_positive_escape_cylinders": len(positive_escape),
            "combined_certified_coverage": str(F(len(union)+len(positive_escape),scale)),
            "first_positive_escape": positive_escape[:1]}, [sorted(union),positive_escape]


def prefix_values(head,trits):
    values = [head]
    for digit in trits:
        values.append(3*values[-1]+digit)
    return values


def shared_check(values,m,n,k,discriminant,bound):
    a,b,c = 3**(2*m-n),3**(n-m),3**k
    word = values[n]-b*values[m]
    early = values[m+k]-c*values[m]
    terminal = values[n+k]-c*values[n]
    denominator = a*c*c
    irr = a*c*(word*c+terminal)
    rat = (values[m]**2%a)*c*c-early*early
    root_square = discriminant*irr*irr
    nearest_below = (isqrt(root_square)+rat)//denominator
    scale = bound.denominator
    center = (nearest_below*denominator-rat)*scale
    radius = bound.numerator*a*c
    x = root_square*scale*scale
    upper,lower = center+radius,center+scale*denominator-radius
    return (upper > 0 and x < upper*upper) or lower < 0 or x > lower*lower


def shared_endpoint():
    result,details = {},{}
    last = 2048
    for root,(d,bound) in SHARED.items():
        whole,seq = heads(root,2*last+10)
        blocks = [int(c) for j in range((2*last+14)//5)
                  for c in ("02002","00202")[j.bit_count()%2]]
        for name,trits in (("genuine",seq),("avoiding",seq[:20]+blocks)):
            values = prefix_values(whole,trits)
            counts = Counter()
            first_fail = {}
            rows = []
            for m in range(20,last+1):
                if trits[m] != 2:
                    continue
                twin = tuple((shared_check(values,m,2*m,k,d,bound),
                              shared_check(values,m+1,2*m,k,d,bound)) for k in (5,8,10))
                for k,(a,b) in zip((5,8,10),twin):
                    counts[f"{k}:checked"] += 1
                    counts[f"{k}:both_pass"] += a and b
                    counts[f"{k}:one_pass"] += a != b
                    if not (a and b):
                        first_fail.setdefault(str(k),m)
                gap = 1
                while trits[m+gap] == 0:
                    gap += 1
                counts["zero_run_max"] = max(counts["zero_run_max"],gap-1)
                counts["next_nonzero_is_2"] += trits[m+gap] == 2
                rows.append([m,gap-1,trits[m+gap],twin])
                if name == "genuine":
                    require(all(a and b for a,b in twin),"three-depth shared-endpoint test")
            result[f"{root}:{name}"] = {"counts": counts,"first_failure_cut": first_fail}
            details[f"{root}:{name}"] = rows
    return result,details


def controls():
    summary,cylinders = shallow_cylinders()
    entries = []
    for m,deficit in ((40,0),(41,1),(42,2),(43,3),(44,4)):
        n = 2*m-deficit
        a = 3**deficit
        # All completions use the Phase 61 00202 block at both endpoints.
        prefix = int("1" + ("02002"*8+"00202")[-m:],3)
        r = prefix*prefix%a
        passed,failed = [],[]
        require((n-m)%5 == 0, "whole control blocks")
        count = (n-m)//5
        for arms in product((20,56),repeat=count-1):
            w = 20
            for arm in arms:
                w = 243*w+arm
            row = rotation_word(m,n,prefix,0,w)
            (passed if row[4] else failed).append([w,r])
        entries.append({"m": m,"n": n,"A": a,"r": r, "pass": len(passed),
                        "fail": len(failed), "first_pass": passed[:1], "first_fail": failed[:1]})
        cylinders.append([m,n,passed,failed])
    shared,shared_details = shared_endpoint()
    return {"shallow_cylinders": summary,"avoiding_rotation_controls": entries,
            "shared_endpoint_tests": shared},{"cylinders": cylinders,"shared_endpoint": shared_details}


def smooth_profile(value, primes):
    exponents = []
    for p in primes:
        count = 0
        while value % p == 0:
            value //= p
            count += 1
        exponents.append(count)
    return tuple(exponents),value


def norms():
    result,detail = {},{}
    lags = CONTRACT["arbitrary_shift_lags"]
    limit = 1536
    cases = [(root,params,*heads(root,limit)) for root,params in ROOTS.items()]
    genuine_head,genuine_trits = heads("phi",20)
    graft = genuine_trits + [int(ch) for j in range(306) for ch in ("02002","00202")[j.bit_count()%2]]
    fraction = 0
    for trit in graft:
        fraction = 3*fraction+trit
    unit = 3**len(graft)
    companion_head, companion_prefix = divmod(2*(genuine_head*unit+fraction)-unit,unit)
    cases.extend((
        ("avoiding_phi",ROOTS["phi"],genuine_head,graft[:limit]),
        ("avoiding_companion",ROOTS["sqrt5"],companion_head,digits(companion_prefix,3,len(graft))[:limit]),
    ))
    for root,(d,a,k),p,trits in cases:
        q = 1
        values = []
        for cut in range(1537):
            x = k*p-a*q
            norm = d*q*q-x*x
            require(norm != 0, "nonzero discriminant norm")
            values.append((q,p,x,norm))
            if cut < 1536:
                q,p = 3*q,3*p+trits[cut]
        primes = (2,3,5) if d == 5 else (2,3)
        lag_summaries,rows = {},[]
        for lag in lags:
            b = 3**lag
            hist = Counter()
            max_reduced = (0,0)
            max_active = (0,0)
            smooth_only = zero_words = active_smooth_only = 0
            for n in range(16+lag,1537):
                m = n-lag
                _,pm,xm,nm = values[m]
                _,pn,xn,nn = values[n]
                w = pn-b*pm
                require(xn == b*xm+k*w, "affine transport")
                require(nn == b*b*nm-2*b*xm*k*w-(k*w)**2, "arbitrary-shift discriminant transport")
                value = gcd(nm,nn)
                exponents,reduced = smooth_profile(value,primes)
                hist[",".join(map(str,exponents))] += 1
                smooth_only += reduced == 1
                max_reduced = max(max_reduced,(reduced,n))
                zero_words += w == 0
                if w:
                    active_smooth_only += reduced == 1
                    max_active = max(max_active,(reduced,n))
                rows.append([m,n,exponents,format(value,"x"),format(reduced,"x"),w == 0])
            lag_summaries[str(lag)] = {"pairs": sum(hist.values()),"smooth_only": smooth_only,
                                       "zero_words": zero_words,"active_smooth_only": active_smooth_only,
                                       "valuation_histogram": hist,
                                       "max_coprime_part_hex": format(max_reduced[0],"x"),
                                       "max_at_cut": max_reduced[1],
                                       "max_active_coprime_part_hex": format(max_active[0],"x"),
                                       "max_active_at_cut": max_active[1]}
        result[root] = lag_summaries
        detail[root] = rows
    return result,detail


def compute(stage):
    return {"genuine": genuine, "controls": controls, "norms": norms}[stage]()
