"""Independent integer replay for finite patterns. No optimizer imports.

Visit current tuples first. Count the full product and both conditional
orders by indexing the fibers of each frozen column. Replay all patterns,
even those with no eligible frequency, but exclude those from the union.
"""

from itertools import product
from math import gcd

VERSION = "proof_patterns_check/1"


def _require(ok, name):
    if not ok:
        raise ValueError(name)


def _same(actual, expected, name):
    _require(type(actual) is type(expected), name)
    if type(expected) is dict:
        _require(actual.keys() == expected.keys(), name)
        for key, item in expected.items():
            _same(actual[key], item, name + "." + key)
    elif type(expected) is list:
        _require(len(expected) == len(actual), name)
        for a, e in zip(actual, expected):
            _same(a, e, name)
    else:
        _require(actual == expected, name)


def _parameters(t):
    keys = {"q", "bound", "numerators", "denominator", "later", "claim"}
    _require(type(t) is dict and t.keys() == keys, "pattern fields")
    n, d, q, r = t["numerators"], t["denominator"], t["q"], t["bound"]
    _require(type(n) is list and len(n) == 4, "four numerators")
    _require(all(type(x) is int and -64 <= x <= 64 for x in [*n,d,q,r,t["later"]]),
             "exact small integers")
    _require(q in (17,19) and 1 <= r <= 2, "finite field and box")
    _require(d >= 1 and gcd(*n, d) == 1, "canonical common denominator")
    _require(t["later"] == n[-1], "late label changed")
    _require(type(t["claim"]) is str and t["claim"] == "fixed-next", "quantifier")
    first = next((i for i in (1,2,3) if n[i] != n[0]), 0)
    _require(first in (1,2), "no nonzero active frequency")
    _require(all(n[0]-r <= x <= n[0]+r for x in n), "difference outside box")
    diff = [x - n[0] for x in n[1:]]
    # Compare coefficients on all four independent class generators.
    _require([n[0]] + [n[0]+z for z in diff] == n, "residual identity")
    return q, r, dict(background=n[0], scale=d, differences=diff, earliest=first,
                      scope="cleared prefix only")


def _hist(counts):
    return [[n, counts.count(n)] for n in sorted(set(counts))]


def _replay(q, r, toy):
    field = range(q)
    nexts = list(product(field, (0,1), (0,1)))
    width = len(nexts)
    nc = q*q
    rejected = [0]*width  # Each column is a bit set of current tuples.
    rows = []
    eligible = 0
    obstruction = None
    change = None
    for a,b,c in product(range(-r, r+1), repeat=3):
        label = next((i for i,v in enumerate((a,b), 1) if v), 0)
        columns = [0]*width
        x_first, y_first = [0]*(q*width), [0]*(q*width)
        row_counts = []
        for x in field:
            for y in field:
                count = 0
                cell = 1 << (q*x+y)
                for k,(u,v,w) in enumerate(nexts):
                    residue = (a*(x+u) + b*(y+v) + c*w) % q
                    if residue:
                        continue
                    count += 1
                    columns[k] += 1
                    x_first[k*q+y] += 1
                    y_first[k*q+x] += 1
                    if label:
                        rejected[k] |= cell
                    if (a,b,c) == (1,0,-1) and change is None and (x+u) % q != 0:
                        change = [x,y,u,v,w]
                row_counts.append(count)
        hits = sum(row_counts)
        _require(sum(columns) == hits, "row and column product totals")
        for k, column in enumerate(columns):
            for fibers in (x_first, y_first):
                _require(sum(fibers[k*q:(k+1)*q]) == column, "conditional average")
        if label:
            eligible += 1
            _require(all(s == 1 for s in (x_first, y_first)[label-1]), "active fiber")
            _require(hits*q == nc*width and set(columns) == {q}, "fixed-next rate")
        rows.append(dict(diff=[a,b,c], active=label, x_first=_hist(x_first),
                         y_first=_hist(y_first), rows=_hist(row_counts),
                         columns=_hist(columns), hits=hits))
        if (a,b,c) == (1,0,0):
            _require(16*max(columns) < nc and set(row_counts) == {4} and
                     4*max(row_counts) <= width, "counterexample rates")
            _require(all((x + (-x) % q) % q == 0 for x in field), "continuation")
            obstruction = dict(diff=[1,0,0], worst_column=[1,q], min_bad_next=4,
                               safe_for_all=0)
    _require(eligible == ((2*r+1)**2-1)*(2*r+1) and change is not None, "coverage")
    _same(toy, dict(current=nc, frozen=width, tested=eligible, patterns=rows,
                    union_columns=_hist([bits.bit_count() for bits in rejected]),
                    obstruction=obstruction, changed_label=change), "toy")
    return eligible


def _bounds():
    # Under the paper premises B >= p^(2R-2)/6 and K_j <= j,
    # 2K_j/B + p^(-4R) <= (12j+1)*5^(2-2R).
    # Check intercept and slope for j = 1+t, t >= 0.
    gram = 325
    _require(25*(12+1) <= gram and 25*12 <= gram and 16*gram == 5200, "Gram price")
    den = 25**32
    num = 5200 * (2*32+1)**2 * 32**6 * (1 << 64)
    _require(16*num < den, "first stage")
    g = gcd(num, den)
    # For integer s>=32, j<=s, R=2^s, take logs using j<=R,
    # 2R+1<=4R, 5200<2^13 and 4/25<1/4.
    def cap(s):
        return 13+s+6*s+(s+2)*(s+1)-2**(s+1)

    start = cap(32)
    step = cap(33)-start
    _require(5200 < 2**13 and 4*4 < 25 and start < -4 and step < 0
             and cap(34)-cap(33)-step == 2-2**33 < 0, "decreasing log cap")
    # 2^R-2R-2 starts positive and its increment is 2^R-2.
    # Hence log2(m) >= 8*2^(2^R) >= 32*4^R. To absorb
    # 2M log_3 b <= 2 R M, use 16*4^R + R + 2 <= 32*4^R.
    slack = (1 << 32)-66
    _require(slack >= 0 and 2**32 > 2 and 16*4**32 >= 34 and
             16*3*4**32 > 1, "tail exponent slack")
    return dict(gram_factor=gram, delta_factor=5200, first_delta=[num//g,den//g],
                log2_cap_at_32=start, log2_step_at_32=step,
                pattern_cap="(2R+1)^(j+1)",
                count=["sum K_s <= j K_j", "j K_j <= L omega(L) for L >= j"],
                tail=dict(start="m >= 5^(8*2^(2^R))", mass="A*3^(1-m)",
                          character="8*R*A*3^(1-m/2)", multiplicity=1,
                          exponent_slack_at_32=slack),
                scope="conditional on paper menu, Gram, stage, disjointness and tail hypotheses")


def verify(task, witness):
    q, r, focus = _parameters(task)
    fixed = dict(kind="finite-patterns", version="proof_patterns/1", task=task,
                 focus=focus, budgets=_bounds())
    _require(type(witness) is dict and witness.keys() == {*fixed, "toy"}, "witness fields")
    for name, item in fixed.items():
        _same(witness[name], item, name)
    count = _replay(q, r, witness["toy"])
    return dict(status="verified", evidence="Finite certificate", earliest=focus["earliest"],
                tested=count, fixed_next_rate=[1,q], safe_for_all=0, delta_factor=5200,
                scope="Rate per eligible toy pattern. No row survives every next tuple for x+u.",
                missing=["Uniform paper Gram and tail premises, infinite selection and Weyl limit."])
