"""Independent replay of the common-menu injection tests. No optimizer imports.

Closed forms replace enumeration. A target colour sequence with multiplicities
m on a menu with colour counts n is realized by prod_c falling(n_c, m_c)
injections. Every probability is an exact pair of integers, never a float.
Nothing here is an infinite statement.
"""

from itertools import product
from math import factorial, gcd

VERSION = "proof_inject_check/1"
GENERATOR = "proof_inject/1"
A = 4
LIMIT = 61000
KEYS = {"multiplicity": {"kind", "r", "colors"},
        "menu": {"kind", "colouring", "target"},
        "subpool": {"kind", "B", "j", "i", "subpool"},
        "prefix": {"kind", "q", "length", "base"},
        "union": {"kind", "menus"}}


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


def _int(x, lo, hi):
    return type(x) is int and lo <= x <= hi


def _fall(n, k):
    out = 1
    for t in range(k):
        out *= n - t
    return out


def _fr(n, d):
    _require(d > 0, "zero denominator")
    g = gcd(n, d)
    return [n//g, d//g]


def _lt(a, b):
    return a[0]*b[1] < b[0]*a[1]


def _cols(xs, lo, hi):
    return type(xs) is list and lo <= len(xs) <= hi and all(_int(x, 0, A-1) for x in xs)


def _task(t):
    _require(type(t) is dict and type(t.get("kind")) is str and t["kind"] in KEYS, "kind")
    _require(set(t) == KEYS[t["kind"]], "task fields")
    k = t["kind"]
    if k == "multiplicity":
        _require(_int(t["r"], 3, 14) and _int(t["colors"], 2, 5), "multiplicity box")
        _require((t["r"]+1)**t["colors"] <= 100000, "multiplicity budget")
    elif k == "menu":
        c, g = t["colouring"], t["target"]
        _require(_cols(c, 4, 9) and _cols(g, 3, 6) and len(g) <= len(c), "menu box")
        _require(_fall(len(c), len(g)) <= LIMIT and g[0] in c, "menu budget")
    elif k == "subpool":
        B, j, i, s = t["B"], t["j"], t["i"], t["subpool"]
        _require(_int(B, 4, 9) and _int(j, 2, 4) and j <= B and _int(i, 1, j), "subpool box")
        _require(type(s) is list and 1 <= len(s) < B and all(_int(x, 0, B-1) for x in s)
                 and len(set(s)) == len(s) and s == sorted(s), "subpool set")
        _require(B - len(s) >= i - 1 and _fall(B, j) <= LIMIT, "subpool budget")
    elif k == "prefix":
        _require(_int(t["q"], 2, A) and _int(t["length"], 2, 7), "prefix box")
        _require(_int(t["base"], 0, t["q"]-1), "prefix base")
    else:
        ms = t["menus"]
        _require(type(ms) is list and 2 <= len(ms) <= 4, "stages")
        for j in range(len(ms)):
            _require(_cols(ms[j], j+1, 8) and _fall(len(ms[j]), j+1) <= LIMIT, "stage menu")
    return k


def _vectors(r, k):
    for m in product(range(r+1), repeat=k):
        if sum(m) == r:
            yield m


def _prodfact(m):
    out = 1
    for x in m:
        out *= factorial(x)
    return out


def _multiplicity(t):
    r, k = t["r"], t["colors"]
    n = bounded = passed = near = const = 0
    worst = None
    ratios = {}
    for m in _vectors(r, k):
        n += 1
        ratio = _fr(2*factorial(r), r*(r-1)*_prodfact(m))
        if max(m) <= r-2:
            bounded += 1
            passed += 1 if _require_ge1(ratio) else 0
            if worst is None or _lt(ratio, worst[0]):
                worst = (ratio, m)
        elif max(m) == r-1:
            near += 1
            ratios["near"] = ratio
        else:
            const += 1
            ratios["const"] = ratio
    return dict(r=r, colors=k, vectors=n, bounded=bounded, bounded_pass=passed,
                worst_vector=None if worst is None else list(worst[1]),
                worst_ratio=None if worst is None else worst[0],
                near_count=near, near_ratio=ratios["near"], near_fails=ratios["near"][0] < ratios["near"][1],
                const_count=const, const_ratio=ratios["const"],
                const_fails=ratios["const"][0] < ratios["const"][1])


def _require_ge1(ratio):
    return ratio[0] >= ratio[1]


def _mset(seq):
    return [seq.count(c) for c in range(A)]


def _ways(ns, m):
    out = 1
    for c in range(A):
        out *= _fall(ns[c], m[c])
    return out


def _menu(t):
    col, tg = t["colouring"], t["target"]
    B, r = len(col), len(tg)
    ns = _mset(col)
    total = _fall(B, r)
    rows = []
    for m in _vectors(r, A):
        w = _ways(ns, m)
        if w == 0:
            continue
        orderings = factorial(r)//_prodfact(m)
        rows.append([list(m), orderings*w, orderings, w, _fr(_prodfact(m), factorial(r))])
    gm = _mset(tg)
    hit = _ways(ns, gm)
    mt = 0
    for row in rows:
        if row[0] == gm:
            mt = row[1]
    cond = _fr(_prodfact(gm), factorial(r))
    bound = _fr(2, r*(r-1))
    models = {}

    def model(name, mn, md, tn, td):
        # match = mn/md, multiset probability = tn/td
        match = _fr(mn, md)
        mp = _fr(tn, td)
        c = None if tn == 0 else _fr(mn*td, md*tn)
        models[name] = dict(match=match, multiset=mp, conditional=c,
                            exceeds=c is not None and _lt(bound, c))

    model("common", hit, total, mt, total)
    top = 1
    for x in tg:
        top *= ns[x]
    wp = factorial(r)//_prodfact(gm)
    for c in range(A):
        wp *= ns[c]**gm[c]
    model("with_replacement", top, B**r, wp, B**r)
    mc = 0
    hc = 0
    for s in range(B):
        w = [col[(s+i) % B] for i in range(r)]
        hc += 1 if w == tg else 0
        mc += 1 if _mset(w) == gm else 0
    model("cyclic", hc, B, mc, B)
    pools = [col[i*B//r:(i+1)*B//r] for i in range(r)]
    den = 1
    pm = 1
    for i in range(r):
        den *= len(pools[i])
        pm *= pools[i].count(tg[i])
    states = {tuple([0]*A): 1}
    for i in range(r):
        nxt = {}
        for key, w in states.items():
            for c in range(A):
                cnt = pools[i].count(c)
                if cnt:
                    k2 = list(key)
                    k2[c] += 1
                    k2 = tuple(k2)
                    nxt[k2] = nxt.get(k2, 0) + w*cnt
        states = nxt
    model("disjoint", pm, den, states.get(tuple(gm), 0), den)
    b1, b2 = tg[0], tg[1]
    dep_c = _fr(ns[b2] - (1 if b1 == b2 else 0), B-1)
    dep_u = _fr(ns[b2], B)
    return dict(B=B, r=r, total=total, colour_counts=ns, target_count=hit,
                target_probability=_fr(hit, total), target_multiset=gm,
                hypothesis=max(gm) <= r-2, target_conditional=cond, bound=bound,
                bound_holds=not _lt(bound, cond), by_multiset=rows, models=models,
                transfer_failures=sorted(k for k, v in models.items() if v["exceeds"]),
                dependence=dict(unconditional=dep_u, conditional=dep_c, dependent=dep_u != dep_c))


def _subpool(t):
    B, j, i, S = t["B"], t["j"], t["i"], t["subpool"]
    s = len(S)
    total = _fall(B, j)
    rank = B-j+1
    lo = max(0, (j-1)-(B-s))
    hi = min(s, j-1)
    first = _fall(B-s, i-1)*s*_fall(B-i, j-i)
    early = _fall(B-s, i-1)*_fall(B-i+1, j-i+1)
    diag = _fr(s-lo, rank*rank)
    right = _fr(1, rank)
    return dict(B=B, j=j, i=i, size=s, total=total, in_subpool=_fr(s*_fall(B-1, j-1), total),
                per_index=_fr(_fall(B-1, j-1), total), first_mismatch=_fr(first, total),
                first_conditional=_fr(first, early), first_conditioning_ratio=_fr(B, B-i+1),
                frozen_configurations=_fall(B, j-1), rank=rank,
                frozen_min=_fr(s-hi, rank), frozen_max=_fr(s-lo, rank),
                diagonal_max=diag, right_bound=right, diagonal_ok=not _lt(right, diag),
                wrong=_fr(1, s), wrong_exceeds=_lt(right, _fr(1, s)), inflation=_fr(B, s))


def _prefix(t):
    q, L, a = t["q"], t["length"], t["base"]
    cells = {}
    for w1 in range(1, L+1):
        cells[(w1, 0)] = q-1
        for w2 in range(w1+1, L+1):
            cells[(w1, w2)] = (q-1)**2 * q**(L-w2)
    cells[(1, 2)] -= q-1
    # A single mismatch at w1 forces every other coordinate to equal the base,
    # so only (w1, 0) cells with all later symbols fixed are counted above.
    rows = [[w1, w2, n] for (w1, w2), n in sorted(cells.items()) if n > 0]
    free = [[j, q**(L-j) - 1] for j in range(1, L)]
    return dict(q=q, length=L, base=a, nonconstant=q**L - q, rows=rows, witness_free=free,
                second_times=sorted({w2 for _, w2, _ in rows if w2}),
                late_first=sum(n for w1, w2, n in rows if w1 == L))


def _union(t):
    menus = t["menus"]
    S = len(menus)
    ns = [_mset(m) for m in menus]
    den = 1
    for j in range(S):
        den *= _fall(len(menus[j]), j+1)
    post = nonconst = best = used = nc_count = 0
    best_c = None
    for c in product(range(A), repeat=S):
        w = 1
        for j in range(S):
            w *= _ways(ns[j], _mset(list(c[:j+1])))
        if w == 0:
            continue
        used += 1
        post += w
        if len(set(c)) > 1:
            nonconst += w
            nc_count += 1
        if w > best:
            best, best_c = w, list(c)
    _require(post > 0, "no consistent pattern")
    return dict(stages=S, totals=[_fall(len(menus[j]), j+1) for j in range(S)],
                patterns=A**S, consistent=used, nonconstant_consistent=nc_count,
                post_selected=_fr(post, den), post_selected_nonconstant=_fr(nonconst, den),
                best_fixed=_fr(best, den), best_pattern=best_c, gain=_fr(post, best),
                fixed_bound_fails=post > best)


def verify(task, witness):
    kind = _task(task)
    fixed = {"multiplicity": _multiplicity, "menu": _menu, "subpool": _subpool,
             "prefix": _prefix, "union": _union}[kind](task)
    expect = dict(kind="inject", version=GENERATOR, task=task, result=fixed,
                  scope="Exact finite count. Evidence label: Finite certificate.")
    _require(type(witness) is dict and witness.keys() == expect.keys(), "witness fields")
    for name, item in expect.items():
        _same(witness[name], item, name)
    return dict(status="verified", evidence="Finite certificate", family=kind,
                summary=_summary(kind, fixed),
                scope="Exact count on the stated finite menu or box. No infinite statement.",
                missing=["Tower-sized menu, analytic grid and Borel-Cantelli step."])


def _summary(kind, r):
    if kind == "multiplicity":
        return dict(bounded=r["bounded"], bounded_pass=r["bounded_pass"],
                    near_fails=r["near_fails"], const_fails=r["const_fails"])
    if kind == "menu":
        return dict(hypothesis=r["hypothesis"], bound_holds=r["bound_holds"],
                    transfer_failures=r["transfer_failures"])
    if kind == "subpool":
        return dict(diagonal_ok=r["diagonal_ok"], wrong_exceeds=r["wrong_exceeds"],
                    inflation=r["inflation"])
    if kind == "prefix":
        return dict(nonconstant=r["nonconstant"], second_times=r["second_times"])
    return dict(fixed_bound_fails=r["fixed_bound_fails"], gain=r["gain"])
