"""Exact lifted ranks, physical native matches and disjoint logarithm pairs."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import shake_256
from math import gcd, isqrt, lcm, prod

ORIGINS = ("literal","one-third","fair-Cantor","B2-coupled","BA-268","X-star")
CONTRACT = {"discovery_q": [81,243], "inherited_holdout_q": [729,2187],
            "fresh_holdout_q": [6561], "origins": ORIGINS, "physical_columns": [0,3,6],
            "lag_selection": "right endpoint ascending, lag ascending with no shared endpoint",
            "classes": ["fixed lag","pooled lags","reduced odd clock denominator","odd part of lag"],
            "activated_Taylor_odd_parts": [[1,3,5,7],[1,3],[5,7]],
            "regions": "full B_q and early W_q"}


def require(condition,message):
    if not condition:
        raise ValueError(message)


def floor_box(box,multiplier,offset=0):
    lo,hi = (x*multiplier+offset for x in box)
    floor = lo.numerator//lo.denominator
    require(lo < hi and floor == (hi.numerator-1)//hi.denominator, "unresolved open floor")
    return floor


def shift(box,delta):
    return tuple(x+delta for x in box)


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def times(box,k):
    return tuple(x*k for x in box)


def subtract(a,b):
    return a[0]-b[1],a[1]-b[0]


def log_box(precision):
    # 2 atanh(1/3); each scaled prefix term is rounded outwards.
    unit = 1 << precision
    terms = precision//3+8
    power = 3
    total = 0
    for t in range(terms):
        total += 2*unit//((2*t+1)*power)
        power *= 9
    tail = F(9,4*(2*terms+1)*power)
    atanh = F(total,unit),F(total+terms,unit)+tail
    # Independent ordinary Taylor expansion with a positive tail bound.
    terms = precision+8
    total = sum(unit//(m << m) for m in range(1,terms+1))
    taylor = F(total,unit),F(total+terms,unit)+F(1,(terms+1) << terms)
    intersection = max(atanh[0],taylor[0]),min(atanh[1],taylor[1])
    require(intersection[0] < intersection[1], "independent logarithm enclosures")
    return intersection, (atanh,taylor)


def core_box(precision):
    head,slot = F(),3
    while slot <= precision:
        head += F(1,slot << slot)
        slot *= 3
    return head,head+F(2,slot << slot)


def protected_lift(q,log):
    first = q+1
    grid = lcm(*(m for m in range(1,(first+2)//3+1) if gcd(m,210) == 1))
    if grid == 1:
        return F()
    fresh = 9*prod(p for p in range(first+1,3*q)
                   if all(p%d for d in range(2,isqrt(p)+1)))
    aim = floor_box(log,grid << first,F(1,2))
    aim += int(aim%grid == 0)
    z = fresh*(-aim*pow(fresh,-1,grid)%grid)
    require(0 < z and z%grid and (z+aim)%grid == 0,"protected CRT lift")
    return F(z,grid << first)


def control_boxes(q,end,log,core):
    length = end//2+48
    unit = 1 << (2*length)
    seed = shake_256(b"Phase 61 fair Cantor v1").digest((length+7)//8)
    word = floor_box(core,3*unit)
    fair = coupled = xstar = 0
    run,remaining,bit = 1,1,0
    for k in range(length):
        fair = 4*fair+1+((seed[k//8] >> (7-k%8))&1)
        coupled = 4*coupled+1+int(((word >> (2*(length-1-k))) & 3) >= 2)
        xstar = 4*xstar+bit
        remaining -= 1
        if remaining == 0:
            run += bit
            bit = 1-bit
            remaining = run
    cantor = [(F(3*head+1,3*unit),F(3*head+2,3*unit)) for head in (fair,coupled)]
    lift = protected_lift(q,log)
    core4 = times(core,4)
    return (log,shift(core4,F(1,3)),*(add(core4,box) for box in cantor),
            shift(log,lift),(F(xstar,unit),F(xstar+1,unit))),lift


def labels(g,b,unit):
    h = [(unit*j)%9 for j in range(9)]
    return [(((g+4*x)//3)%4,((b-4*x)//9)%4) for x in h]


def packet_rows(q):
    first,end = q+1,3*q-1
    # Two independent floors and >200 guard bits cover the CRT and Cantor lifts.
    precision = end+256
    log,independent = log_box(precision)
    core = core_box(precision)
    totals,lift = control_boxes(q,end,log,core)
    terminal_clock = floor_box(core,36 << end)
    terminal = [floor_box(subtract(box,core),36 << end) for box in totals]
    terminal_total = [floor_box(box,4 << end) for box in totals]
    for box in independent:
        require(floor_box(subtract(box,core),36 << end) == terminal[0],
                "independent literal terminal floor")
    lanes,clock = {},[]
    for name in ORIGINS:
        lanes[name] = []
    component,unit = q-1,pow(4,first//2,9)
    for i in range(first,end+1,2):
        g = (terminal_clock >> (end-i)) % 36
        require(g == 36*component//q, "finite Stoneham clock")
        clock.append(component)
        for name,head,total in zip(ORIGINS,terminal,terminal_total):
            b = (head >> (end-i)) % 36
            v = (g+b+1)%36
            table = labels(g,b,unit)
            mask = sum(1 << j for j,(a,c) in enumerate(table) if a == c)
            k = v%12
            require(mask.bit_count() == min(k,12-k,3), "lifted match count")
            phase = g%3
            for j in (0,3,6):
                allowed = phase+1 <= k <= phase+9 and (v//12-g//3)%3 == j//3
                require(bool(mask & (1 << j)) == allowed,"physical column sector test")
            if mask&1:
                ordinary = (total >> (end-i))%4
                require(ordinary in (v//12,v//12+1),"native hit ordinary digit support")
            if name == "BA-268" and q >= 243 and i <= 2*(5*q//8):
                require(v == 0,"published BA-268 early lifted collapse")
            lanes[name].append((v,mask,b,table))
        component,unit = (4*component)%q,(4*unit)%9
    return lanes,clock,lift


def lags_for(q):
    return sorted({1,2,3,4,5,6,7,8,9,12,18,27,q//9,2*(q//9),q//3,q-1})


def class_groups(q,lags):
    bins = defaultdict(list)
    for lag in lags:
        den = q//gcd(q,pow(4,lag,q)-1)
        odd = lag//(lag&-lag)
        bins[f"odd_clock_denominator:{den}"].append(lag)
        bins[f"odd_lag:{odd}"].append(lag)
        bins[f"lag:{lag}"].append(lag)
    bins["pooled"] = lags
    return dict(sorted(bins.items()))


def select(rows,lags,constraint=None):
    used = set()
    result = []
    for right in range(1,len(rows)):
        if right in used:
            continue
        for lag in lags:
            left = right-lag
            if left < 0:
                break
            if left not in used and rows[left][0] != rows[right][0] and (
                    constraint is None or constraint[left] == constraint[right]):
                used.update((left,right))
                result.append((left,right))
                break
    require(len(used) == 2*len(result), "pair endpoints are disjoint")
    return result


def activation_states(q,odd_parts):
    first,end = q+1,3*q-1
    modulus = lcm(*odd_parts)
    events = defaultdict(list)
    for d in odd_parts:
        m,k = d,0
        while m+k <= end:
            if not (k == 0 and d == 3):
                events[m+k].append(modulus//d)
            m,k = 2*m,k+1
    state,segment = 0,0
    states = []
    for i in range(end+1):
        state = (2*state+sum(events[i]))%modulus
        segment += bool(events[i])
        if i >= first and i%2 == 0:
            states.append((segment,state))
    return states


def same_label_groups(q,rows,clock):
    block = q//9
    unequal = []
    same = eligible = 0
    for t in range(3):
        for j in range(block):
            ix = [j+(3*t+k)*block for k in range(3)]
            if ix[-1] >= len(rows):
                continue
            gs = [36*clock[k]//q for k in ix]
            require(len({v%12 for v in gs}) == 1 and len(set(gs)) == 3,
                    "same-label clock triples")
            v = [rows[k][0] for k in ix]
            if len(set(v)) == 1:
                flag = [(rows[k][1]&73) != 0 for k in ix]
                require(len(set(flag)) == 1 and sum(bool(rows[k][1]&1) for k in ix) == int(flag[0]),
                        "same-label native alternative")
                same += 1
                eligible += flag[0]
            else:
                unequal.append(next((i,j) for i,j in zip(ix,ix[1:]) if rows[i][0] != rows[j][0]))
    return {"equal_V_groups": same,"equal_eligible_groups": eligible,
            "unequal_V_groups": len(unequal)},unequal


def sparse(counter):
    return [[a,b,count] for (a,b),count in sorted(counter.items())]


def edge_profile(rows,pairs,clock,q):
    unequal = native_both = native_either = 0
    by_columns = [0,0,0]
    counts,denoms = Counter(),Counter()
    for left,right in pairs:
        a,ma,_,_ = rows[left]
        b,mb,_,_ = rows[right]
        counts[a,b] += 1
        differs = a != b
        unequal += differs
        native_both += differs and ma&mb&1 != 0
        native_either += differs and (ma|mb)&1 != 0
        for j,col in enumerate((0,3,6)):
            by_columns[j] += differs and (ma&mb)&(1 << col) != 0
        d = q//gcd(q,clock[right]-clock[left])
        require(d == q//gcd(q,pow(4,right-left,q)-1), "reduced odd clock denominator")
        denoms[d] += 1
    return {"pairs": len(pairs),"unequal": unequal,"both_native": native_both,
            "either_native": native_either,"both_columns_0_3_6": by_columns,
            "odd_denominator_counts": denoms},sparse(counts)


def row_profile(rows):
    counts,lifted = Counter(),Counter()
    tables = [Counter(),Counter(),Counter()]
    for v,mask,_,labels_here in rows:
        lifted[v] += 1
        counts[mask.bit_count()] += 1
        for table,col in zip(tables,(0,3,6)):
            table[tuple(labels_here[col])] += 1
    return {"V_counts": [lifted[x] for x in range(36)], "match_multiplicities": counts,
            "match_cols_0_3_6": [sum(table[i,i] for i in range(4)) for table in tables],
            "L_by_C_cols_0_3_6": [sparse(table) for table in tables]}


def compute(stage):
    q = int(stage)
    first = (q+1)//2
    lanes,clock,lift = packet_rows(q)
    regions = {"full": q,"early": 5*q//8-first+1}
    groups = class_groups(q,lags_for(q))
    state_sets = {"-".join(map(str,parts)): activation_states(q,parts)
                  for parts in CONTRACT["activated_Taylor_odd_parts"]}
    summary,detail = {},{}
    for region,width in regions.items():
        rows = {name: data[:width] for name,data in lanes.items()}
        pairs = {name: select(rows["literal"],lags) for name,lags in groups.items()}
        returns = {f"{key}:{kind}": (states,eligible)
                   for key,states in state_sets.items()
                   for kind,eligible in (("lag6",[6]),("multilag",groups["pooled"]))}
        fixed_returns = {key: select(rows["literal"],lags,states)
                         for key,(states,lags) in returns.items()}
        measurements,tables = {},{}
        for origin,data in rows.items():
            info,edges = {},{}
            for name,lags in groups.items():
                adaptive = pairs[name] if origin == "literal" else select(data,lags)
                a,_ = edge_profile(data,adaptive,clock,q)
                fixed,table = edge_profile(data,pairs[name],clock,q)
                info[name] = [a["pairs"],a["both_native"],fixed["unequal"],fixed["both_native"]]
                if name == "pooled":
                    edges["pooled"] = {"adaptive": [[first+l,first+r] for l,r in adaptive],
                                       "fixed_profile": fixed,"fixed_V_by_V": table}
            active_profiles = {}
            for name,(states,lags) in returns.items():
                adaptive = select(data,lags,states)
                adaptive_stats,_ = edge_profile(data,adaptive,clock,q)
                fixed_stats,_ = edge_profile(data,fixed_returns[name],clock,q)
                active_profiles[name] = [adaptive_stats["pairs"],adaptive_stats["both_native"],
                                         fixed_stats["unequal"],fixed_stats["both_native"]]
                edges[f"activation:{name}"] = [[first+l,first+r] for l,r in adaptive]
            triple,unequal_groups = same_label_groups(q,data,clock)
            population = Counter(row[0] for row in data)
            exact_unrestricted_maximum = min(width//2,width-max(population.values()))
            measurements[origin] = {"rows": row_profile(data), "classes": info,
                                    "on_literal_pooled": edges["pooled"]["fixed_profile"],
                                    "activation_classes": active_profiles, "same_label_triples": triple,
                                    "unrestricted_unequal_maximum": exact_unrestricted_maximum}
            edges["same_label_unequal"] = [[first+l,first+r] for l,r in unequal_groups]
            tables[origin] = edges
        summary[region] = {"starts": [first,first+width-1],"origins": measurements}
        detail[region] = {"literal_positions": {name: [[first+l,first+r] for l,r in ps]
                                                for name,ps in pairs.items()},
                          "activation_literal_positions": {
                              name: [[first+l,first+r] for l,r in ps] for name,ps in fixed_returns.items()},
                          "tables": tables}
    old = {729: (26,192),2187: (68,558)}
    if q in old:
        results = tuple(summary[phase]["origins"]["literal"]["rows"]["match_cols_0_3_6"][0]
                        for phase in ("early","full"))
        require(results == old[q],"Phase 61 native counts")
        lag6 = tuple(summary[phase]["origins"]["literal"]["activation_classes"]["1-3-5-7:lag6"][0]
                     for phase in ("early","full"))
        require(lag6 == {729:(38,344),2187:(134,1072)}[q],"Wave I B1 activation return overlap")
    summary.update({"q": q, "lag_classes": groups, "class_count_order":
                    ["adaptive_unequal","adaptive_both_native","fixed_unequal","fixed_both_native"],
                    "lift_nonzero": bool(lift)})
    detail.update({"full_rows": lanes,"clock_numerators": clock,"lift": [hex(lift.numerator),hex(lift.denominator)]})
    return summary,detail
