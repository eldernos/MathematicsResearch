"""Exact replay for the octal circulation and binary companion inequalities."""

import ast
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement, product
from math import factorial
from pathlib import Path

import phase40_cross_track_exploitation_astra as prior
from phase41_captwo_audit_sol import audit_zero_float


def audit():
    tree = audit_zero_float(Path(__file__))
    prior_path = Path(prior.__file__)
    prior.audit(prior_path.read_text(encoding="utf-8"))
    dependency = "phase40_cross_track_exploitation_astra"
    imports = [node for node in tree.body if isinstance(node, ast.Import)
               and any(alias.name == dependency for alias in node.names)]
    assert len(imports) == 1 and len(imports[0].names) == 1
    assert imports[0].names[0].asname == "prior"
    tree.body.remove(imports[0])  # This exact import was separately audited above.
    helper_imports = [node for node in tree.body if isinstance(node, ast.ImportFrom)
                      and node.module == "phase41_captwo_audit_sol"]
    assert len(helper_imports) == 1 and helper_imports[0].level == 0
    assert [(alias.name, alias.asname) for alias in helper_imports[0].names] == [
        ("audit_zero_float", None)
    ]
    tree.body.remove(helper_imports[0])
    prior.audit(ast.unparse(tree))
    print("Source AST audit passed: 0 float/complex literals, true divisions, or forbidden references")
    print("Phase 40 dependency passed its own AST audit")


def endpoint(value):
    return prior.ceil_div(value.numerator * 10**9, value.denominator)


# Each triple gives initial state, injected integer, multiplicity.
# Each pair gives the state immediately before division and multiplicity.
FLOWS = {
    8: (2000000, (
        (0,1,223156),(4,1,35233),(0,2,241964),(1,2,21909),(-1,4,51103),(0,4,224081),
        (0,3,45080),(-1,6,394),(0,6,44345),(7,6,341),(0,12,45080),(0,5,2940),
        (0,10,2940),(0,20,2940),(-1,7,51),(0,7,145),(-1,14,196),(0,28,196),
        (18,9,2548),(0,18,2548),(0,36,2548),(-1,15,196),(-1,30,196),(0,60,196),
        (-1,-1,112308),(-1,-2,112308),(-8,-4,980),(-7,-4,32340),(-1,-4,78988),
        (0,-3,37828),(-1,-6,32340),(0,-6,5488),(-1,-12,37828),(-6,-5,5488),
        (-1,-10,5488),(0,-20,5488),(-4,-7,1176),(0,-14,1176),(0,-28,1176),
        (-1,-9,4312),(-1,-18,4312),(-1,-36,4312),(-4,-15,980),(0,-30,980),(-1,-60,980)
    ), (
        (-61,980),(-37,4312),(-30,980),(-28,1176),(-20,5488),(-19,5292),(-14,1176),
        (-13,37828),(-12,980),(-11,44492),(-10,4312),(-5,83300),(-3,160916),
        (-2,201096),(-1,250000),(0,250000),(1,250000),(2,244904),(3,121032),
        (4,191396),(5,38567),(6,44396),(10,2940),(12,45080),(13,537),(14,196),
        (20,2940),(27,2548),(28,196),(29,196),(36,2548),(60,196)
    )),
    4: (1000000, (
        (0,1,126128),(-1,2,86387),(0,2,31215),(0,3,11221),(3,3,11319),(0,6,22540),
        (0,5,1470),(0,10,1470),(-1,7,98),(0,14,98),(-1,-1,56154),(-4,-2,588),
        (0,-2,55566),(-3,-3,10829),(0,-3,8085),(0,-6,18914),(-1,-5,2744),
        (0,-10,2744),(0,-7,588),(0,-14,588)
    ), (
        (-14,588),(-10,2744),(-7,588),(-6,33075),(-2,145383),(-1,250000),
        (0,250000),(1,247942),(2,32685),(5,1470),(6,33957),(10,1470),(14,98)
    )),
}


def check_flow(base, laws):
    total, inject, emit = FLOWS[base]
    balance, digits, uses = Counter(), Counter(), Counter()
    neighbors = {}
    def edge(z, t, count):
        assert count > 0
        balance[z] -= count
        balance[t] += count
        neighbors.setdefault(z, set()).add(t)
    for z, a, count in inject:
        edge(z, z + a, count)
        uses[a] += count
    for z, count in emit:
        q, d = divmod(z, base)
        edge(z, q, count)
        digits[d] += count
    assert all(x == 0 for x in balance.values())
    assert [digits[d] for d in range(base)] == [total // base] * base
    seen = {0}
    while True:
        more = {t for z in seen for t in neighbors[z]} - seen
        if not more:
            break
        seen.update(more)
    assert seen == set(balance)
    for a, count in uses.items():
        n = prior.odd(abs(a))
        assert abs(a) // n < base
        mass = laws[int(a < 0)][0][n]
        assert F(count, total) <= F(98 * mass, 300 * prior.SCALE)
    print("flow", base, "digits", total, "edges", len(inject) + len(emit),
          "states", len(seen), "source use <= 98% of each capacity")


TICKS = 10**15
DEPTH = 16
DISTANCE = 22


@cache
def atom(n, h, cap):
    return min(cap, F(n % (1 << h), 1 << h))


@cache
def price(x, y):
    if x + y >= 1:
        return TICKS
    cost = x*y*(F(1, 1-x) + F(1, 1-y)) * TICKS
    return prior.ceil_div(cost.numerator, cost.denominator)


@cache
def kernel(a, b, d, cap):
    if d < 0:
        return kernel(b, a, -d, cap)
    partial = sum(price(atom(a, h, cap), atom(b, h+d, cap)) for h in range(1, DEPTH+1))
    tail = F(2*a*b, 3 * (1 << (2*DEPTH+d))) * F(1, 1-cap)
    return partial + prior.ceil_div(tail.numerator*TICKS, tail.denominator)


@cache
def spread(a, b, width, cap):
    # The two exterior sums start at physical separation DISTANCE+1.
    center = sum(max(kernel(a, b, d+t, cap) for t in range(-width, width+1))
                 for d in range(-DISTANCE-width, DISTANCE+width+1))
    return F(center, TICKS) + F(4*a*b, 3 * (1 << DISTANCE)) * F(1, 1-cap)


def companion(k, cap, cutoff, inverse, gamma, left, right, laws):
    if k == 14:
        rates, residual = {1: F(1, 4*k)}, F(0)
    else:
        masses, missing = laws[1]
        rates = {n: F(c, k*prior.SCALE) for n, c in masses.items() if n <= cutoff}
        residual = F(missing + sum(c*n.bit_count() for n,c in masses.items() if n > cutoff),
                     k*prior.SCALE)
    low, high = prior.cdf(inverse)
    y = F(1, 2) - gamma - F(1, 10000)
    factor = F(1 + F(1,10**7), 1-prior.chernoff(y*inverse, 2, 2))
    missed = min(prior.chernoff(gamma*inverse,1,tilt) for tilt in (2,3,4)
                 if gamma*inverse*tilt > {2:4,3:9,4:20}[tilt])
    missed += F(1,10**6) + (high[left-1] if left else 0) + 1-low[right]
    raw = sum(p*n.bit_count() for n,p in rates.items())
    clipped = sum(p * sum(max(0, F(n % (1 << h), 1 << h)-cap)
                          for h in range(1,n.bit_length()+1)) for n,p in rates.items())
    # At single-bit cuts the greedy dyadic partition bounds sum x/(1-x).
    penalty = (1 + sum(F(1, (1 << h)-1) for h in range(1,13)) + F(2,1 << 12)
               if k == 14 else 1 + F(cap,1-cap) + F(1-cap,cap))
    pairs = sum(pa*pb*spread(a,b,right-left,cap) for a,pa in rates.items()
                for b,pb in rates.items() if a < b)
    pairs += sum(F(pa**2,2)*spread(a,a,right-left,cap) for a,pa in rates.items())
    credit = raw - penalty*(raw*missed + clipped) - (penalty-1)*residual - factor*pairs
    baseline, old = prior.SELECTOR_BASELINES[k]
    return F(baseline,10**12) + F(old,10**9) - credit


def transport(blocks):
    # Integral transportation polytope after scaling the total mass to 8*blocks.
    p = tuple(x+1+j%2 for j in range(blocks) for x in (1,2,4))
    m = tuple(x+2-j%2 for j in range(blocks) for x in (6,12,3))
    assert all(v[(i+1)%len(v)] <= 2*x for v in (p,m) for i,x in enumerate(v))
    rows = [[prior.costs(d,p,m,3*j,3,True,1) for d in range(8)] for j in range(blocks)]
    states = {(0,)*blocks: 0}
    choices = [x for x in product(range(blocks+1),repeat=blocks) if sum(x)==blocks]
    for d in range(8):
        nxt = {}
        for used, old_cost in states.items():
            for x in choices:
                counts = tuple(a+b for a,b in zip(used,x))
                if max(counts) <= 8:
                    cost = old_cost + sum(n*row[d] for n,row in zip(x,rows))
                    nxt[counts] = min(nxt.get(counts,cost),cost)
        states = nxt
    answer = F(states[(8,)*blocks],8*blocks)
    print("period",3*blocks,"minimum marginal floor",answer)
    return answer


P = (1, 2, 4)
M = (6, 12, 3)


def recode(z, phase):
    plus, minus = (P, M) if z >= 0 else (M, P)
    return prior.costs(abs(z), plus, minus, phase, abs(z).bit_length()+3, False)


def matching_size(positives, negatives):
    """Greedy maximum matching on the ordered, inclusive negative intervals."""
    negatives = sorted(negatives)
    cursor = matched = 0
    for bit in sorted(positives):
        lower = bit - bit % 3
        upper = bit + int(bit % 3 == 2)
        while cursor < len(negatives) and negatives[cursor] < lower:
            cursor += 1
        if cursor < len(negatives) and negatives[cursor] <= upper:
            cursor += 1
            matched += 1
    return matched


def check_matching(edges):
    @cache
    def brute(positives, negatives):
        if not positives:
            return 0
        head, rest = positives[0], positives[1:]
        values = [brute(rest, negatives)]
        for i, bit in enumerate(negatives):
            if (head % 3, bit-head) in edges:
                values.append(1+brute(rest, negatives[:i]+negatives[i+1:]))
        return max(values)
    piles = [p for length in range(4)
             for p in combinations_with_replacement(range(5),length)]
    for positives, negatives in product(piles,repeat=2):
        assert matching_size(positives,negatives) == brute(positives,negatives)


def packing():
    edges = []
    for i in range(3):
        for d in range(-2, 3):
            z = (1 << max(0,-d)) - (1 << max(0,d))
            saving = recode(1,i) + recode(-1,(i+d)%3) - recode(z,(i+min(0,d))%3)
            assert saving in (0,7)
            if saving:
                edges.append((i,d))
    assert edges == [(0,0),(1,-1),(1,0),(2,-2),(2,-1),(2,0),(2,1)]
    check_matching(edges)
    # A saving-free negative octal digit is dominated by one of these triples.
    assert [recode(-(1 << i),0) for i in range(3)] == [6,5,3]
    maximal = ((0,0,3),(0,1,2),(1,0,2))
    for x in range(3):
        for y in range(3):
            for z in range(5):
                cheap = recode(-x-2*y-4*z,0) < 6*x+5*y+3*z
                assert cheap == (not any(x<=a and y<=b and z<=c for a,b,c in maximal))
    size, width, u, gamma = 20, 3, 385, F(1,8)
    distances = []
    for phase in range(3):
        minimum = 0
        for length in range(1,size+2):
            slots = range(phase,phase+length)
            maximum = sum(max(sum(row[i%3] for i in slots if i//3 == group) for row in maximal)
                          for group in {i//3 for i in slots})
            minimum += max(0,size-maximum)
        distances.append(minimum)
    threshold = min(distances)
    assert threshold == 159
    assert gamma + F(prior.band_exponent(size),u) + F(1,2) < 1
    assert 2*gamma + F(prior.band_exponent(2*size),u) < 1
    retained = 1-F(size,gamma*u)
    eta = F(1,1000)
    ratio = F(1+eta,1-eta)
    square_loss = F(1,10**5)
    assert ratio * F(size,retained*((1<<24)-1)) < square_loss
    mean = 1 + ratio * prior.log_upper(F(u,2)) + F(width-1,2)
    success = 1-square_loss-F(size*mean,threshold)
    assert success > 0
    assert F(1,9)+F(1,25)+F(1,49)+F(1,14) < F(1,4)
    high = F(13*width,64*3)
    low = high * F(3,4) * F(99,100)
    first = F((1-eta)*retained*success*prior.exact_power(low,size),factorial(size))
    second = (1+eta)*sum(F(prior.exact_power(high,size+t),
                           factorial(size-t)*factorial(t)**2) for t in range(size+1))
    per_digit = F(3*7*first**2,width*second)
    exponent = 0
    while per_digit <= F(1,prior.exact_power(10,exponent)):
        exponent += 1
    print("negative unit packing: saving per octal digit >", "10^(-%d)" % exponent)
    return exponent


def window_budgets():
    # At t=44 the CRT and product-trim bounds hold. The note proves monotonicity.
    t = 44
    u = 1 << t
    r = 32768 * t
    band_degree = 64 * r + 128
    assert F(1, 8) + F(2 * band_degree + 5, u) < 1
    assert u // (8 * r) // 2 - 3 >= 12000 * t
    assert 4 * band_degree - 2 * r - 2 >= 12000 * t
    # Rational slack in the trial proof. Logs are needed only at 2.
    assert F(69,100) < 2*(F(1,3)+F(1,81)) < prior.log_upper(F(2)) < F(7,10)
    assert sum(F(1,factorial(i)) for i in range(6)) + F(7,6*factorial(6)) < F(11,4)
    assert F(11,4)*F(7,10) < 2
    assert F(3,4)*1280 < 1400*F(69,100)
    assert 2*768-1400 > 100 and 896+768-1400 > 100
    assert 1792-1400 > 100 and 3000-1400 > 100
    assert F(3*1922,32768-4) < F(1,4)
    assert F(100,3002) > F(1,32)
    print("fixed stretch: constant-word exponent >= 1/32")


def generalized(laws):
    odd_laws = (laws[0],laws[0])
    symmetric = lambda w, n: prior.costs(n,w,w,0,len(w),True)
    for w in ((1,1,2,2),(1,1,2,2,2)):
        ell = len(w)
        floor = F(sum(symmetric(w,n) for n in range(1<<ell)),1<<ell)
        cap = ell*prior.source_interval(w,w,odd_laws,4,ell)[1]
        assert cap < floor
        print("odd-index ordinary, k=4, width",ell,"floor",floor,"cap billionths",endpoint(cap))
    cost = prior.source_interval((1,),(1,),odd_laws,1,1)[1]
    for ell in range(2,12):
        floor = F(sum(symmetric((1,)*ell,n) for n in range(1<<ell)),ell*(1<<ell))
        assert floor >= F(1,4)
        if ell >= 6:
            assert 4*floor > cost
    assert cost < F(5,4)
    print("odd-index ordinary signed unit cap billionths",endpoint(cost))
    local_excess = F(9,4) * (F(1,25)+F(1,10))
    assert F(1,3*(1-local_excess)) == F(200,411) < F(1,2)
    for exponent in range(20):
        second_difference = exponent+1-2*max(0,exponent)+max(0,exponent-1)
        assert second_difference == int(exponent == 0)
    for width in range(1,9):
        mask = (1 << width)-1
        def transitions(n):
            return ((n ^ (n >> 1)) & (mask >> 1)).bit_count()
        for n in range(mask+1):
            for bit, sign in product(range(width),(-1,1)):
                changed = (n+sign*(1 << bit)) & mask
                assert abs(transitions(n)-transitions(changed)) <= 2


if __name__ == "__main__":
    audit()
    laws = prior.mark_bounds()
    for base in (4,8):
        check_flow(base, laws)
    for blocks in (2,3):
        assert transport(blocks) == F(7,2)
    assert packing() == 41
    window_budgets()
    generalized(laws)
    for k, cap, cutoff, inverse, right, tick in (
        (14,F(1,2),1,22,6,507045813), (15,F(3,4),63,24,7,502700256)
    ):
        ans = companion(k,cap,cutoff,inverse,F(1,4),1,right,laws)
        assert endpoint(ans) == tick
        print("binary",k,"upper billionths",tick)
