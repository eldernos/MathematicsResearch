"""Two current pools, three next pools and a complete finite character test.

Current x,y run through F_q. Next u,v,w range over F_q x {0,1}^2.
With zero history the squared complete Fourier mean is the indicator
a(x+u)+b(y+v)+cw = 0 mod q. Labels use the same coefficients at both
cuts. This toy is separate from the conditional large-stage inequalities.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd

VERSION = "proof_patterns/1"
FIELDS = ("q", "bound", "numerators", "denominator", "later", "claim")
MISSING = [
    "The toy does not establish uniform Gram estimates for the odd logarithm.",
    "Large-stage bounds assume the paper hypotheses. Selection and the limit remain separate.",
]


def _task(t):
    if type(t) is not dict or set(t) != set(FIELDS):
        raise ValueError("pattern task fields")
    n = t["numerators"]
    if type(n) is not list or len(n) != 4:
        raise ValueError("need residual and three label numerators")
    if any(type(i) is not int or abs(i) > 64 for i in
           [*n, t["q"], t["bound"], t["denominator"], t["later"]]):
        raise ValueError("bounded integer fields required")
    if t["q"] not in (17, 19) or t["bound"] not in (1, 2):
        raise ValueError("unsupported finite box")
    if type(t["claim"]) is not str or t["claim"] not in ("fixed-next", "all-next", "ignore-new"):
        raise ValueError("unknown scope")
    return {k: n.copy() if k == "numerators" else t[k] for k in FIELDS}


def domain(spec):
    if type(spec) is not dict or set(spec) != {"tasks"}:
        raise ValueError("expected pattern tasks")
    tasks = spec["tasks"]
    if type(tasks) is not list or not 1 <= len(tasks) <= 16:
        raise ValueError("need 1 to 16 tasks")
    rows = sorted(map(_task, tasks), key=lambda t: tuple(t.values()))
    if any(a == b for a, b in zip(rows, rows[1:])):
        raise ValueError("duplicate task")
    return rows


def _focus(t):
    n, d = t["numerators"], t["denominator"]
    if d <= 0:
        raise ValueError("no validated common denominator")
    if gcd(d, *n) != 1:
        raise ValueError("nonminimal common denominator")
    diff = [i - n[0] for i in n[1:]]
    if not any(diff):
        raise ValueError("all equal gives zero frequency")
    if not any(diff[:2]):
        raise ValueError("first difference only in the next pool")
    if max(map(abs, diff)) > t["bound"]:
        raise ValueError("difference outside tested box")
    if n[3] != t["later"]:
        raise ValueError("changed late coefficient requires a different test")
    if t["claim"] != "fixed-next":
        raise ValueError("freeze every next coordinate separately for each estimate")
    return dict(background=n[0], scale=d, differences=diff,
                earliest=1 if diff[0] else 2, scope="cleared prefix only")


def _hist(values):
    return [list(item) for item in sorted(Counter(values).items())]


def _toy(q, bound):
    field = range(q)
    futures = list(product(field, range(2), range(2)))
    union = [set() for _ in futures]
    patterns = []
    obstruction = change = None
    for a, b, c in product(range(-bound, bound+1), repeat=3):
        active = 1 if a else 2 if b else 0
        by_current = [0] * (q*q)
        by_next, x_first, y_first = [], [], []
        for k, (u, v, w) in enumerate(futures):
            x_sums, y_sums = [0]*q, [0]*q
            hits = 0
            offset = a*u + b*v + c*w
            for x, y in product(field, repeat=2):
                if (a*x + b*y + offset) % q == 0:
                    hits += 1
                    x_sums[y] += 1
                    y_sums[x] += 1
                    by_current[q*x+y] += 1
                    if active:
                        union[k].add(q*x+y)
            if sum(x_sums) != hits or sum(y_sums) != hits:
                raise ValueError("inconsistent conditional sums")
            if active and set(x_sums if active == 1 else y_sums) != {1}:
                raise ValueError("nonuniform active pool")
            x_first.extend(x_sums)
            y_first.extend(y_sums)
            by_next.append(hits)
        total = sum(by_current)
        if not total == sum(by_next) == sum(x_first) == sum(y_first):
            raise ValueError("product mismatch")
        patterns.append(dict(diff=[a,b,c], active=active, x_first=_hist(x_first),
                             y_first=_hist(y_first), rows=_hist(by_current),
                             columns=_hist(by_next), hits=total))
        # Find a single test invalidating the stronger quantifier.
        if (a > 0 and (obstruction is None or a+abs(b)+abs(c) < sum(map(abs, obstruction["diff"])))
                and max(by_next)*16 < q*q
                and min(by_current) > 0 and max(by_current)*4 <= len(futures)):
            obstruction = dict(diff=[a,b,c], worst_column=[1,q],
                               min_bad_next=min(by_current), safe_for_all=0)
        # Reusing the test without the new label can change a pass to a failure.
        if (a,b,c) == (1,0,-1):
            change = next([x,y,u,v,w] for x,y in product(field, repeat=2)
                          for u,v,w in futures if (x+u) % q and (x+u-w) % q == 0)
    if obstruction is None or change is None:
        raise ValueError("missing counterexample")
    return dict(current=q*q, frozen=len(futures), tested=(2*bound+1)**3-(2*bound+1),
                patterns=patterns, union_columns=_hist(map(len, union)),
                obstruction=obstruction, changed_label=change)


def _budgets():
    # Given 1/B <= 6 p^(2-2R), restricted diagonal <= 2j/B.
    # Add p^(-4R) <= p^(2-2R), then use 12j+1 <= 13j.
    gram = (2*6+1)*25
    coefficient = 16*gram
    first = Fraction(coefficient*32**6*65**2*4**32, 25**32)
    # At integer s=log2 R >= 32 the forward difference is
    # 2s+11-2^(s+1), decreasing. Only its starting value is needed.
    s = 32
    cap = s*s + 10*s + 15 - 2*(1 << s)
    step = 2*s+11 - (2 << s)
    if 16*first >= 1 or cap >= -4 or step >= 0:
        raise ValueError("stage budget")
    return dict(gram_factor=gram, delta_factor=coefficient,
                first_delta=list(first.as_integer_ratio()), log2_cap_at_32=cap,
                log2_step_at_32=step, pattern_cap="(2R+1)^(j+1)",
                count=["sum K_s <= j K_j", "j K_j <= L omega(L) for L >= j"],
                tail=dict(start="m >= 5^(8*2^(2^R))", mass="A*3^(1-m)",
                          character="8*R*A*3^(1-m/2)", multiplicity=1,
                          exponent_slack_at_32=2**32-2*32-2),
                scope="conditional on paper menu, Gram, stage, disjointness and tail hypotheses")


def evaluate(task):
    try:
        t = _task(task)
        focus = _focus(t)
        toy = _toy(t["q"], t["bound"])
        budgets = _budgets()
    except ValueError as exc:
        return dict(status="rejected", reason=str(exc), witness=None, metrics={}, missing=[str(exc)])
    witness = dict(kind="finite-patterns", version=VERSION, task=t, focus=focus,
                   toy=toy, budgets=budgets)
    return dict(status="certified", reason="Exact finite product and fixed-next obstruction",
                witness=witness, metrics=dict(earliest=focus["earliest"], tested=toy["tested"],
                                              delta_factor=budgets["delta_factor"]),
                missing=MISSING.copy())
