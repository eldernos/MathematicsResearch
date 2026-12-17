"""Independent replay of six-bin certificates. No search imports, no asserts.

Series are recomputed from scratch as exact sums of 2*3^(n-m) mod 2m over a
common denominator, with a longer tail and a different proof of the tail
bound than the generator. Statistics use D=6*sum(H^2)-1 and a Fourier basis
built by multiplying through omega. Every witness field is compared.
"""
from fractions import Fraction
from math import gcd

VERSION = "sixbin-check/1"
TAIL = 64
UNIT = 10**12
POOLS = {"nine": (0, 1, 2, 5, 6, 7, 10, 11, 12), "adjacent": tuple(range(9)),
         "outside": (3, 4, 8, 9, 13, 14, 15, 16, 17)}
CONVENTIONS = dict(
    bins="floor(6*c*value) mod 6 on half-open sixths, c=1 for x, c=1/2 for x/2",
    tag="w=(u+v) mod 6; true phase of the sum lies in [w/6,(w+2)/6) modulo one",
    ties="no series value is rational; a bracket meeting a boundary is unresolved",
    half="F=floor(2*phase) of the total (parity of floor(3^n x) at x/2), G=floor(3*phase)",
    restore_coordinate="put the deleted cofactor back at the same starts: transitions w-minus to w",
    restore_character="Fourier character of the genuine histogram minus that of the deleted one",
    deleted="v-minus deletes the cofactor series from r, s and every start unchanged",
    swapped="u=bin of the cofactor series, v=bin of the complement; total x kept",
    quantifiers="finite packet only; no limit, rate or all-late statement is certified")


def _need(ok, why):
    if not ok:
        raise ValueError(why)


def _same(a, e, name="witness"):
    _need(type(a) is type(e), name + " type")
    if type(e) is dict:
        _need(a.keys() == e.keys(), name + " fields")
        for key, item in e.items():
            _same(a[key], item, name + "." + key)
    elif type(e) is list:
        _need(len(a) == len(e), name + " length")
        for i, (x, y) in enumerate(zip(a, e)):
            _same(x, y, name + "[" + str(i) + "]")
    else:
        _need(a == e, name + " value")


def _fr(x):
    return [x.numerator, x.denominator]


def _int(x, lo, hi):
    return type(x) is int and lo <= x <= hi


# ---- statistics ---------------------------------------------------------------

def _omega_powers():
    out, cur = [], (1, 0)
    for _ in range(6):
        out.append(cur)
        a, b = cur
        cur = (-b, a + b)  # omega*(a+b*omega) with omega^2 = omega - 1
    _need(cur == (1, 0), "omega has order six")
    return out


POWERS = _omega_powers()


def _character(H):
    out, norms = [], []
    for h in (1, 2, 3):
        a = b = Fraction(0)
        for w in range(6):
            pa, pb = POWERS[(h*w) % 6]
            a += H[w]*pa
            b += H[w]*pb
        out.append([_fr(a), _fr(b)])
        norms.append(a*a + a*b + b*b)
    return out, norms


def _hist(b):
    B = sum(b)
    _need(B > 0, "empty histogram")
    Q = [Fraction(x, B) for x in b]
    D = 6*sum((x*x for x in Q), Fraction(0)) - 1
    A, N = _character(Q)
    _need(D == 2*N[0] + 2*N[1] + N[2], "character identity")
    support = sum(1 for x in b if x > 0)
    h = 1
    while 6*D.denominator > h*(D.denominator + D.numerator):
        h += 1
    _need(support >= h, "support floor")
    sq = sum(x*x for x in b)
    lo, up = b[0] + b[1], b[3] + b[4]
    slack = B - b[2] - b[5]
    floors = []
    for w in range(6):
        if 6*b[w] < B:
            floors.append(5*D >= (1 - 6*Q[w])**2)
            _need(floors[-1], "occurrence floor")
        else:
            floors.append(None)
    one_fifth, half = D*5 < 1, D*2 < 1
    _need(one_fifth == (5*sq < B*B) and half == (4*sq < B*B), "integer target")
    ladder = [["D<1/5", one_fifth], ["D<1/2", half], ["support>=5", support >= 5],
              ["two-sided", abs(lo - up) < slack], ["even-bins", b[0] > 0 and b[2] > 0 and b[4] > 0],
              ["outer-bins", b[0] > 0 and b[4] > 0]]
    return dict(b=list(b), B=B, support=support, support_floor=h, Q=[_fr(x) for x in Q], D=_fr(D),
                A=A, norms=[_fr(x) for x in N], sum_squares=sq,
                integer=dict(all_trits=5*sq < B*B, outer=4*sq < B*B),
                tags=dict(lower=lo, upper=up, middle=[b[2], b[5]], signed=lo - up, slack=slack,
                          two_sided=abs(lo - up) < slack),
                digits_visited=[b[0] > 0, b[2] > 0, b[4] > 0], occurrence_floor=floors, ladder=ladder)


def _table(N):
    diag = [0]*6
    for u in range(6):
        for v in range(6):
            diag[(u + v) % 6] += N[u][v]
    out = _hist(diag)
    cols = [sum(N[u][v] for u in range(6)) for v in range(6)]
    out["table"] = [list(r) for r in N]
    out["columns"] = cols
    priv = {}
    if min(cols) == 0:
        out.update(columns_full=False, p=None, q=None, D_q=None, A_q=None, conditional_D=None)
        return out, priv
    p = [[Fraction(N[u][v], cols[v]) for v in range(6)] for u in range(6)]
    q = []
    for w in range(6):
        s = Fraction(0)
        for v in range(6):
            s += p[(w - v) % 6][v]
        q.append(Fraction(s.numerator, 6*s.denominator))
    A, norms = _character(q)
    Dq = 6*sum((x*x for x in q), Fraction(0)) - 1
    _need(Dq == 2*norms[0] + 2*norms[1] + norms[2], "diagonal character identity")
    cond = Fraction(0)
    for v in range(6):
        cond += 6*sum((p[u][v]*p[u][v] for u in range(6)), Fraction(0)) - 1
    cond = Fraction(cond.numerator, 6*cond.denominator)
    out.update(columns_full=True, p=[[_fr(x) for x in r] for r in p], q=[_fr(x) for x in q],
               D_q=_fr(Dq), A_q=A, norms_q=[_fr(x) for x in norms], conditional_D=_fr(cond))
    priv.update(p=p, q=q)
    return out, priv


def _compare(g, gp, m, mp):
    out = {}
    if gp and mp:
        lhs = 6*sum(((gp["q"][w] - mp["q"][w])**2 for w in range(6)), Fraction(0))
        rhs = sum(((gp["p"][u][v] - mp["p"][u][v])**2 for u in range(6) for v in range(6)), Fraction(0))
        lost = Fraction(0)
        for w in range(6):
            e = [gp["p"][u][(w - u) % 6] - mp["p"][u][(w - u) % 6] for u in range(6)]
            mean = sum(e, Fraction(0))
            lost += sum((x*x for x in e), Fraction(0)) - mean*mean*Fraction(1, 6)
        _need(rhs - lhs == lost and lhs <= rhs, "Cauchy-Schwarz bookkeeping")
        out["cauchy_schwarz"] = dict(lhs=_fr(lhs), rhs=_fr(rhs), within_diagonal_variance=_fr(lost), holds=True)
    else:
        out["cauchy_schwarz"] = dict(holds=None, reason="an empty column leaves a conditional row undefined")
    diff = []
    for h in range(3):
        a = Fraction(*g["A"][h][0]) - Fraction(*m["A"][h][0])
        b = Fraction(*g["A"][h][1]) - Fraction(*m["A"][h][1])
        diff.append(dict(a=_fr(a), b=_fr(b), norm=_fr(a*a + a*b + b*b)))
    out["restore_character"] = diff
    return out


# ---- direct series ------------------------------------------------------------

def _cofactor(m):
    while m % 3 == 0:
        m = m//3
    while m % 5 == 0:
        m = m//5
    return m


def _classes(top, d):
    """cls[m] in 0,1,2 for odd m<=top; None for even m."""
    out = [None]*(top + 1)
    for m in range(1, top + 1, 2):
        c = _cofactor(m)
        out[m] = 0 if c == 1 else 1 if d > 1 and c == d else 2
    return out


def _digit(lo, W, mult, mod):
    lo %= 2
    if lo + W >= 2:
        return None
    a = (lo*mult).__floor__()
    b = ((lo + W)*mult).__floor__()
    return a % mod if a == b else None


def _series(t):
    k, d, sh, mode = t["k"], t["d"], t["shift"], t["mode"]
    M = 5**k
    L = 4*M//25
    A = L//2 - 2
    starts = sorted(M + a + j*L for j in POOLS[t["pool"]] for a in range(A))
    top = starts[-1] + sh
    cls = _classes(top, d)
    C = 1
    for m in range(1, top + 1, 2):
        C = C*m//gcd(C, m)
    ratio = [0]*(top + 1)
    for m in range(1, top + 1, 2):
        ratio[m] = C//m
    c = Fraction(1) if t["scale"] == "x" else Fraction(1, 2)
    sets = {"genuine": ((0,), (1, 2), (0, 1, 2)), "deleted": ((0,), (2,), (0, 2)),
            "swapped": ((1,), (0, 2), (0, 1, 2))}[mode]
    memo = {}

    def at(n):
        if n not in memo:
            acc = [0, 0, 0]
            for m in range(1, n + 1, 2):
                acc[cls[m]] += ((2*pow(3, n - m, 2*m)) % (2*m))*ratio[m]
            low = [Fraction(a % (2*C), C) for a in acc]
            for m in range(n + 1, n + TAIL + 1):
                if m % 2 == 0:
                    continue
                cf = _cofactor(m)
                low[0 if cf == 1 else 1 if (d > 1 and cf == d) else 2] += Fraction(2, m*3**(m - n))
            memo[n] = low
        return memo[n]

    W = {}

    def val(n, cl):
        W[n] = Fraction(1, 3**TAIL*(n + TAIL + 1))
        return sum((at(n)[i] for i in cl), Fraction(0)) % 2, W[n]

    def sixth(n, cl):
        lo, w = val(n, cl)
        return _digit(lo, w, 6*c, 6)

    rows = {key: [] for key in "uvwFG"}
    ref = {"v": [], "w": []}
    jrow = []
    N = [[0]*6 for _ in range(6)]
    Ng = [[0]*6 for _ in range(6)]
    ident = dict(equal=0, minus_one=0, other=0, unresolved=0)
    lo_sum = [Fraction(0)]*6
    hi_sum = [Fraction(0)]*6
    unresolved = bad = 0
    for n in starts:
        u, v = sixth(n, sets[0]), sixth(n + sh, sets[1])
        lo, w0 = val(n, sets[2])
        F, G = _digit(lo, w0, 2*c, 2), _digit(lo, w0, 3*c, 3)
        w = None if (u is None or v is None) else (u + v) % 6
        for key, x in zip("uvwFG", (u, v, w, F, G)):
            rows[key].append("x" if x is None else str(x))
        if w is None:
            unresolved += 1
        else:
            N[u][v] += 1
            bad += (F is not None and ((F == 1 and w in (0, 1)) or (F == 0 and w in (3, 4))))
            bad += (G is not None and w % 2 == 0 and 2*G != w)
        if mode == "deleted":
            gv = sixth(n, (1, 2))
            ref["v"].append("x" if gv is None else str(gv))
            if w is None or gv is None:
                ref["w"].append("x")
            else:
                ref["w"].append(str((u + gv) % 6))
                Ng[u][gv] += 1
        if mode == "swapped":
            lo2, w2 = val(n, (0, 1, 2))
            top_ = (lo2 + w2)*6*c
            j = (lo2*6*c).__floor__()
            if w is None or lo2 + w2 >= 2 or j != top_.__floor__():
                jrow.append("x")
                ident["unresolved"] += 1
            else:
                jj = j % 6
                jrow.append(str(jj))
                if w == jj:
                    ident["equal"] += 1
                elif w == (jj + 5) % 6:
                    ident["minus_one"] += 1
                else:
                    ident["other"] += 1
                tl, th = lo2*6*c - j, top_ - j
                lo_sum[jj] += tl
                hi_sum[jj] += th
                lo_sum[(jj + 5) % 6] += 1 - th
                hi_sum[(jj + 5) % 6] += 1 - tl
    _need(sh != 0 or bad == 0, "tag does not match the digit of the total")
    flips = dict(up=0, down=0, up_old_lower=0, down_old_upper=0)
    where = {n: i for i, n in enumerate(starts)}
    for n in starts:
        i = where[n]
        if n + 1 in where and (i + 1) % A != 0:
            x, y, w = rows["F"][i], rows["F"][i + 1], rows["w"][i]
            if "x" in (x, y, w):
                continue
            if x == "0" and y == "1":
                flips["up"] += 1
                flips["up_old_lower"] += int(w) in (0, 1)
            if x == "1" and y == "0":
                flips["down"] += 1
                flips["down_old_upper"] += int(w) in (3, 4)
    _need(sh != 0 or (flips["up"] == flips["up_old_lower"] and flips["down"] == flips["down_old_upper"]),
          "flip bridge")
    main, mp = _table(N)
    body = dict(starts=dict(count=len(starts), first=starts[0], last=starts[-1], A=A),
                strings={key: "".join(v) for key, v in rows.items()},
                unresolved=unresolved, bridge_violations=bad, flips=flips)
    body["deleted_coordinate" if mode == "deleted" else "coordinate"] = main
    if mode == "deleted":
        gen, gp = _table(Ng)
        body["genuine_coordinate"] = gen
        body["reference_strings"] = {key: "".join(v) for key, v in ref.items()}
        trans = [[0]*6 for _ in range(6)]
        for a, b in zip(rows["w"], ref["w"]):
            if a != "x" and b != "x":
                trans[int(a)][int(b)] += 1
        body["restore_coordinate"] = dict(transitions=trans, changed=sum(map(sum, trans)) - sum(trans[i][i] for i in range(6)))
        body["comparison"] = _compare(gen, gp, main, mp)
        body["within_budget"] = False
    bounds = None
    if mode == "swapped":
        body["strings"]["j"] = "".join(jrow)
        bounds = (lo_sum, hi_sum, main["b"], ident)
    return body, bounds


def _task(t):
    _need(type(t) is dict and type(t.get("kind")) is str, "task shape")
    kind = t["kind"]
    if kind == "histogram":
        _need(set(t) == {"kind", "b"} and type(t["b"]) is list and len(t["b"]) == 6
              and all(_int(x, 0, 10**4) for x in t["b"]) and 1 <= sum(t["b"]) <= 10**4, "histogram task")
    elif kind == "table":
        _need(set(t) == {"kind", "table", "deleted"}, "table fields")
        mats = [t["table"]] + ([] if t["deleted"] is None else [t["deleted"]])
        for m in mats:
            _need(type(m) is list and len(m) == 6 and all(type(r) is list and len(r) == 6 for r in m)
                  and all(_int(x, 0, 10**4) for r in m for x in r) and 1 <= sum(map(sum, m)) <= 10**4,
                  "table entries")
        _need(len(mats) == 1 or sum(map(sum, mats[0])) == sum(map(sum, mats[1])), "unequal starts")
    elif kind == "series":
        _need(set(t) == {"kind", "k", "scale", "mode", "d", "pool", "shift"}, "series fields")
        _need(_int(t["k"], 3, 4) and t["scale"] in ("x", "half") and t["mode"] in ("genuine", "deleted", "swapped")
              and type(t["scale"]) is str and type(t["mode"]) is str and type(t["pool"]) is str
              and t["pool"] in POOLS and _int(t["d"], 0, 10**4) and _int(t["shift"], 0, 2), "series ranges")
        if t["mode"] == "genuine":
            _need(t["d"] == 0 and t["shift"] == 0, "genuine has no cofactor or shift")
        else:
            _need(7 <= t["d"] <= 1000 and gcd(t["d"], 30) == 1, "cofactor")
            _need(t["mode"] != "swapped" or t["shift"] == 0, "swapped clock")
    else:
        raise ValueError("unknown six-bin task")


def verify(task, witness):
    _task(task)
    _need(type(witness) is dict and witness.get("kind") == task["kind"], "witness kind")
    base = dict(kind=task["kind"], version="sixbin/1", task=task, conventions=CONVENTIONS)
    _same(witness.get("conventions"), CONVENTIONS, "conventions")
    scope = "Finite bounded packet. Nothing here is a limit, rate or unbounded-packet statement."
    if task["kind"] == "histogram":
        _same(witness, dict(base, stats=_hist(task["b"])))
        s = witness["stats"]
        return dict(status="verified", evidence="Finite certificate", D=s["D"], support=s["support"],
                    ladder=s["ladder"], scope=scope, missing=["Any infinite or limiting statement."])
    if task["kind"] == "table":
        g, gp = _table(task["table"])
        expect = dict(base, stats=g)
        if task["deleted"] is not None:
            m, mp = _table(task["deleted"])
            expect["deleted_stats"] = m
            expect["comparison"] = _compare(g, gp, m, mp)
        _same(witness, expect)
        return dict(status="verified", evidence="Finite certificate", D=g["D"], scope=scope,
                    cauchy_schwarz=expect.get("comparison", {}).get("cauchy_schwarz", {}).get("holds"),
                    missing=["Any infinite or limiting statement."])
    body, bounds = _series(task)
    expect = dict(base, tail=48, **body)
    got = dict(witness)
    if bounds is not None:
        pred = got.pop("prediction", None)
        _need(type(pred) is dict and pred.keys() == {"unit", "lower", "upper", "identity",
                                                       "deviation_lower", "deviation_upper"}, "prediction fields")
        lo_s, hi_s, b, ident = bounds
        _need(pred["unit"] == UNIT and type(pred["lower"]) is list and type(pred["upper"]) is list
              and len(pred["lower"]) == 6 and len(pred["upper"]) == 6, "prediction grid")
        _same(pred["identity"], ident, "identity")
        _need(ident["other"] == 0, "swapped identity")
        for w in range(6):
            a, z = pred["lower"][w], pred["upper"][w]
            _need(type(a) is int and type(z) is int, "prediction integers")
            _need(a <= (lo_s[w]*UNIT).__floor__() + 1 and z + 1 >= (-((-hi_s[w]*UNIT).__floor__())) and z - a <= 4,
                  "prediction does not enclose the series")
        _same(pred["deviation_lower"], [b[w]*UNIT - pred["upper"][w] for w in range(6)], "deviation")
        _same(pred["deviation_upper"], [b[w]*UNIT - pred["lower"][w] for w in range(6)], "deviation")
    _same(got, expect)
    main = witness.get("coordinate") or witness["deleted_coordinate"]
    return dict(status="verified", evidence="Finite certificate", mode=task["mode"], scale=task["scale"],
                starts=expect["starts"]["count"], unresolved=body["unresolved"], b=main["b"], D=main["D"],
                ladder=main["ladder"], bridge_violations=body["bridge_violations"], flips=body["flips"],
                scope=scope, missing=["Unbounded packets, deletion subsequence, all-late quantifier."])
