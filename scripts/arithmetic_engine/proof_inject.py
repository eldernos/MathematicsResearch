"""Exact finite tests for the common-menu injection argument.

A menu is a short list of colours (the initial even labels of the menu
indices). A stage draws an ordered injection of r labels into the menu
uniformly. Every statement is an exact count over a menu of at most nine
entries. No tower-sized menu is enumerated and nothing here is an infinite
or analytic claim. The generator enumerates; the standalone checker uses
closed forms.

Task kinds:
  multiplicity  every colour-multiplicity vector, ordering bound r! >= C(r,2) prod n_i!
  menu          exchangeability, target all-match mass, three wrong pools
  subpool       uniform remaining rank versus conditioning on a tiny subpool
  prefix        all-equal prefixes and first and second mismatch times
  union         patterns chosen after the draw versus one fixed in advance
"""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import comb, factorial

VERSION = "proof_inject/1"
KEYS = {"multiplicity": {"kind", "r", "colors"},
        "menu": {"kind", "colouring", "target"},
        "subpool": {"kind", "B", "j", "i", "subpool"},
        "prefix": {"kind", "q", "length", "base"},
        "union": {"kind", "menus"}}
ALPHABET = 4
LIMIT = 61000
MISSING = [
    "Finite menus only. The tower-sized menu, the analytic grid and the Borel-Cantelli step are not tested.",
    "A finite sampling lemma does not certify the theorem or any digit.",
]


def _int(x, lo, hi):
    return type(x) is int and lo <= x <= hi


def _fall(n, k):
    out = 1
    for t in range(k):
        out *= n - t
    return out


def _colours(xs, lo, hi):
    return type(xs) is list and lo <= len(xs) <= hi and all(_int(x, 0, ALPHABET-1) for x in xs)


def _task(t):
    if type(t) is not dict or type(t.get("kind")) is not str or t["kind"] not in KEYS:
        raise ValueError("unknown injection test")
    if set(t) != KEYS[t["kind"]]:
        raise ValueError("injection task fields")
    kind = t["kind"]
    if kind == "multiplicity":
        if not (_int(t["r"], 3, 14) and _int(t["colors"], 2, 5)) or (t["r"]+1)**t["colors"] > 100000:
            raise ValueError("multiplicity box")
        return dict(t)
    if kind == "menu":
        c, g = t["colouring"], t["target"]
        if not _colours(c, 4, 9) or not _colours(g, 3, 6) or len(g) > len(c):
            raise ValueError("menu colouring or target")
        if _fall(len(c), len(g)) > LIMIT:
            raise ValueError("menu enumeration budget")
        if g[0] not in c:
            raise ValueError("first target colour absent from the menu")
        return dict(kind=kind, colouring=c.copy(), target=g.copy())
    if kind == "subpool":
        B, j, i, s = t["B"], t["j"], t["i"], t["subpool"]
        if not (_int(B, 4, 9) and _int(j, 2, 4) and j <= B and _int(i, 1, j)):
            raise ValueError("subpool box")
        if type(s) is not list or not 1 <= len(s) < B or not all(_int(x, 0, B-1) for x in s) \
                or len(set(s)) != len(s):
            raise ValueError("subpool must be a nonempty proper set of menu indices")
        if B - len(s) < i - 1:
            raise ValueError("conditioning event is empty")
        if _fall(B, j) > LIMIT:
            raise ValueError("subpool enumeration budget")
        return dict(kind=kind, B=B, j=j, i=i, subpool=sorted(s))
    if kind == "prefix":
        if not (_int(t["q"], 2, ALPHABET) and _int(t["length"], 2, 7) and _int(t["base"], 0, t["q"]-1
                if type(t["q"]) is int else 0)):
            raise ValueError("prefix box")
        return dict(t)
    ms = t["menus"]
    if type(ms) is not list or not 2 <= len(ms) <= 4:
        raise ValueError("union needs 2 to 4 stages")
    for j, m in enumerate(ms, 1):
        if not _colours(m, j, 8) or _fall(len(m), j) > LIMIT:
            raise ValueError("stage menu")
    return dict(kind=kind, menus=[m.copy() for m in ms])


def domain(spec):
    if type(spec) is not dict or set(spec) != {"tasks"}:
        raise ValueError("expected injection tasks")
    tasks = spec["tasks"]
    if type(tasks) is not list or not 1 <= len(tasks) <= 32:
        raise ValueError("need 1 to 32 tasks")
    rows = [_task(t) for t in tasks]
    keyed = sorted(rows, key=lambda t: repr(sorted(t.items())))
    if any(a == b for a, b in zip(keyed, keyed[1:])):
        raise ValueError("duplicate task")
    return keyed


def _fr(n, d):
    f = Fraction(n, d)
    return [f.numerator, f.denominator]


def _mult(seq):
    return tuple(seq.count(c) for c in range(ALPHABET))


def _compositions(n, k):
    if k == 1:
        yield (n,)
        return
    for a in range(n+1):
        for rest in _compositions(n-a, k-1):
            yield (a,) + rest


def _multiplicity(t):
    r, k = t["r"], t["colors"]
    total = bounded = passed = 0
    worst = None
    near, const = set(), set()
    n_near = n_const = 0
    for m in _compositions(r, k):
        prod = 1
        for x in m:
            prod *= factorial(x)
        ratio = Fraction(2*factorial(r), r*(r-1)*prod)
        total += 1
        if max(m) <= r-2:
            bounded += 1
            passed += ratio >= 1
            if worst is None or ratio < worst[0]:
                worst = (ratio, m)
        elif max(m) == r-1:
            near.add(ratio)
            n_near += 1
        else:
            const.add(ratio)
            n_const += 1
    if len(near) != 1 or len(const) != 1:
        raise ValueError("multiplicity ratios differ")
    nr, cr = near.pop(), const.pop()
    return dict(r=r, colors=k, vectors=total, bounded=bounded, bounded_pass=passed,
                worst_vector=None if worst is None else list(worst[1]),
                worst_ratio=None if worst is None else _fr(worst[0].numerator, worst[0].denominator),
                near_count=n_near, near_ratio=_fr(nr.numerator, nr.denominator),
                near_fails=nr < 1, const_count=n_const,
                const_ratio=_fr(cr.numerator, cr.denominator), const_fails=cr < 1)


def _menu(t):
    col, tg = t["colouring"], t["target"]
    B, r = len(col), len(tg)
    seqs = Counter()
    for p in permutations(range(B), r):
        seqs[tuple(col[m] for m in p)] += 1
    total = sum(seqs.values())
    groups = {}
    for s, n in seqs.items():
        groups.setdefault(_mult(s), []).append(n)
    rows = []
    for m in sorted(groups):
        counts = groups[m]
        if len(set(counts)) != 1:
            raise ValueError("exchangeability fails")
        prod = 1
        for x in m:
            prod *= factorial(x)
        rows.append([list(m), sum(counts), len(counts), counts[0], _fr(prod, factorial(r))])
    gm = _mult(tg)
    hit = seqs[tuple(tg)]
    msets = {tuple(row[0]): row[1] for row in rows}
    bound = Fraction(2, r*(r-1))
    prod = 1
    for x in gm:
        prod *= factorial(x)
    common_cond = Fraction(prod, factorial(r))
    hyp = max(gm) <= r-2
    models = {}

    def model(name, match, mset):
        cond = None if mset == 0 else match/mset
        models[name] = dict(match=_fr(match.numerator, match.denominator),
                            multiset=_fr(mset.numerator, mset.denominator),
                            conditional=None if cond is None else _fr(cond.numerator, cond.denominator),
                            exceeds=cond is not None and cond > bound)

    model("common", Fraction(hit, total), Fraction(msets.get(gm, 0), total))
    ns = [col.count(c) for c in range(ALPHABET)]
    seq_prob = Fraction(1)
    for x in tg:
        seq_prob *= Fraction(ns[x], B)
    orderings = factorial(r)//prod
    mprob = Fraction(orderings) * Fraction(1)
    for c in range(ALPHABET):
        mprob *= Fraction(ns[c], B)**gm[c]
    model("with_replacement", seq_prob, mprob)
    wins = [[col[(s+i) % B] for i in range(r)] for s in range(B)]
    model("cyclic", Fraction(sum(w == tg for w in wins), B),
          Fraction(sum(tuple(_mult(w)) == gm for w in wins), B))
    pools = [col[i*B//r:(i+1)*B//r] for i in range(r)]
    match = Fraction(1)
    for i, pool in enumerate(pools):
        match *= Fraction(pool.count(tg[i]), len(pool))
    mset = Fraction(0)
    for s in product(range(ALPHABET), repeat=r):
        if _mult(list(s)) == gm:
            q = Fraction(1)
            for i, c in enumerate(s):
                q *= Fraction(pools[i].count(c), len(pools[i]))
            mset += q
    model("disjoint", match, mset)
    b1, b2 = tg[0], tg[1]
    first = sum(n for s, n in seqs.items() if s[0] == b1)
    both = sum(n for s, n in seqs.items() if s[0] == b1 and s[1] == b2)
    second = sum(n for s, n in seqs.items() if s[1] == b2)
    return dict(B=B, r=r, total=total, colour_counts=ns, target_count=hit,
                target_probability=_fr(hit, total), target_multiset=list(gm),
                hypothesis=hyp, target_conditional=_fr(common_cond.numerator, common_cond.denominator),
                bound=_fr(bound.numerator, bound.denominator), bound_holds=common_cond <= bound,
                by_multiset=rows, models=models,
                transfer_failures=sorted(k for k, v in models.items() if v["exceeds"]),
                dependence=dict(unconditional=_fr(second, total), conditional=_fr(both, first),
                                dependent=Fraction(second, total) != Fraction(both, first)))


def _subpool(t):
    B, j, i, S = t["B"], t["j"], t["i"], set(t["subpool"])
    s = len(S)
    total = hit = early = first = 0
    per = Counter()
    keys = {}
    for p in permutations(range(B), j):
        total += 1
        d = p[i-1]
        per[d] += 1
        keys.setdefault(p[:i-1] + p[i:], []).append(d)
        out = not any(x in S for x in p[:i-1])
        early += out
        if d in S:
            hit += 1
            first += out
    if len(set(per.values())) != 1 or len(per) != B:
        raise ValueError("draw not uniform")
    rank = B-j+1
    sub = []
    for ds in keys.values():
        if len(ds) != rank:
            raise ValueError("remaining rank differs")
        sub.append(sum(d in S for d in ds))
    right = Fraction(1, rank)
    diag = Fraction(max(sub), rank*rank)
    return dict(B=B, j=j, i=i, size=s, total=total, in_subpool=_fr(hit, total),
                per_index=_fr(next(iter(per.values())), total), first_mismatch=_fr(first, total),
                first_conditional=_fr(first, early), first_conditioning_ratio=_fr(Fraction(first, early)*total, hit),
                frozen_configurations=len(keys), rank=rank,
                frozen_min=_fr(min(sub), rank), frozen_max=_fr(max(sub), rank),
                diagonal_max=_fr(diag.numerator, diag.denominator),
                right_bound=_fr(right.numerator, right.denominator), diagonal_ok=diag <= right,
                wrong=_fr(1, s), wrong_exceeds=Fraction(1, s) > right,
                inflation=_fr(B, s))


def _prefix(t):
    q, L, a = t["q"], t["length"], t["base"]
    rows = Counter()
    nonconst = 0
    for c in product(range(q), repeat=L):
        if len(set(c)) == 1:
            continue
        nonconst += 1
        bad = [k+1 for k, x in enumerate(c) if x != a]
        rows[(bad[0], bad[1] if len(bad) > 1 else 0)] += 1
    free = []
    for j in range(1, L):
        free.append([j, sum(1 for c in product(range(q), repeat=L)
                            if len(set(c)) > 1 and all(x == a for x in c[:j]))])
    out = [[w1, w2, n] for (w1, w2), n in sorted(rows.items())]
    return dict(q=q, length=L, base=a, nonconstant=nonconst, rows=out, witness_free=free,
                second_times=sorted({w2 for _, w2, _ in out if w2}),
                late_first=sum(n for w1, w2, n in out if w1 == L))


def _union(t):
    menus = t["menus"]
    S = len(menus)
    stages = []
    for j, m in enumerate(menus, 1):
        c = Counter()
        for p in permutations(range(len(m)), j):
            c[tuple(m[x] for x in p)] += 1
        stages.append(c)
    state = dict(stages[0])
    for c in stages[1:]:
        nxt = {}
        for s, n in state.items():
            for u, v in c.items():
                if u[:len(s)] == s:
                    nxt[u] = nxt.get(u, 0) + n*v
        state = nxt
    den = 1
    for m, j in zip(menus, range(1, S+1)):
        den *= _fall(len(m), j)
    post = sum(state.values())
    nonconst = sum(n for s, n in state.items() if len(set(s)) > 1)
    best = max(state.values(), default=0)
    best_c = min((s for s, n in state.items() if n == best), default=None)
    if post == 0:
        raise ValueError("no consistent pattern")
    return dict(stages=S, totals=[_fall(len(m), j) for j, m in enumerate(menus, 1)],
                patterns=ALPHABET**S, consistent=len(state),
                nonconstant_consistent=sum(1 for s in state if len(set(s)) > 1),
                post_selected=_fr(post, den), post_selected_nonconstant=_fr(nonconst, den),
                best_fixed=_fr(best, den), best_pattern=list(best_c),
                gain=_fr(post, best), fixed_bound_fails=post > best)


def _result(t):
    return {"multiplicity": _multiplicity, "menu": _menu, "subpool": _subpool,
            "prefix": _prefix, "union": _union}[t["kind"]](t)


def evaluate(task):
    try:
        t = _task(task)
        result = _result(t)
    except ValueError as exc:
        return dict(status="rejected", reason=str(exc), witness=None, metrics={}, missing=[str(exc)])
    witness = dict(kind="inject", version=VERSION, task=t, result=result,
                   scope="Exact finite count. Evidence label: Finite certificate.")
    return dict(status="certified", reason="Exact finite injection test", witness=witness,
                metrics=dict(family=t["kind"]), missing=MISSING.copy())
