"""Exact six-bin tags for the odd logarithm series, and finite histogram controls.

Terms a_m = 2/(m 3^m), odd m = d 3^e 5^t with (d,30)=1. Class 0 is d=1
(the series s), class 1 is the chosen cofactor d, class 2 is the rest.
Every series value is bracketed by an exact partial sum and a proved
geometric tail. Boundaries inside a bracket are reported, never guessed.
Finite counts here say nothing about the infinite statement.
"""

from fractions import Fraction
from math import gcd

VERSION = "sixbin/1"
TAIL = 48          # exact terms beyond the cut; tail bound 3^-TAIL/(n+TAIL+1)
UNIT = 10**12      # outward rounding grid for the predicted counts
POOLS = {"nine": (0, 1, 2, 5, 6, 7, 10, 11, 12),
         "adjacent": (0, 1, 2, 3, 4, 5, 6, 7, 8),
         "outside": (3, 4, 8, 9, 13, 14, 15, 16, 17)}
MODES = ("genuine", "deleted", "swapped")
FIELDS = dict(series={"kind", "k", "scale", "mode", "d", "pool", "shift"},
              histogram={"kind", "b"}, table={"kind", "table", "deleted"})
COST = {3: 1, 4: 6}
MAX_COST = 24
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
MISSING = ["Finite bounded packet. No limit, unbounded packet or digit statement follows.",
           "The proposed limiting formulas and deletion subsequence are paper claims."]


def _starts(k, pool):
    M = 5**k
    L = 4*M//25
    A = L//2 - 2
    return sorted(M + a + j*L for j in POOLS[pool] for a in range(A)), A


def _isint(x, lo, hi):
    return type(x) is int and lo <= x <= hi


def _shape(t):
    """Types and ranges only. Semantic rejection is left to evaluate."""
    if type(t) is not dict or type(t.get("kind")) is not str or t["kind"] not in FIELDS:
        raise ValueError("unknown six-bin task kind")
    if set(t) != FIELDS[t["kind"]]:
        raise ValueError("six-bin task fields")
    if t["kind"] == "histogram":
        b = t["b"]
        if type(b) is not list or len(b) != 6 or not all(_isint(x, 0, 10**4) for x in b):
            raise ValueError("six nonnegative integer counts required")
        return dict(kind="histogram", b=list(b))
    if t["kind"] == "table":
        out = {}
        for name in ("table", "deleted"):
            m = t[name]
            if m is None and name == "deleted":
                out[name] = None
            elif (type(m) is list and len(m) == 6 and all(type(r) is list and len(r) == 6 for r in m)
                  and all(_isint(x, 0, 10**4) for r in m for x in r)):
                out[name] = [list(r) for r in m]
            else:
                raise ValueError("six by six nonnegative integer table required")
        return dict(kind="table", **out)
    if not (_isint(t["k"], 1, 9) and type(t["scale"]) is str and type(t["mode"]) is str
            and type(t["pool"]) is str and _isint(t["d"], 0, 10**4) and _isint(t["shift"], 0, 9)):
        raise ValueError("series task fields out of range")
    return {key: t[key] for key in sorted(FIELDS["series"])}


def _task(t):
    t = _shape(t)
    if t["kind"] == "histogram":
        if not 1 <= sum(t["b"]) <= 10**4:
            raise ValueError("empty or oversized histogram")
        return t
    if t["kind"] == "table":
        for m in (t["table"], t["deleted"]):
            if m is not None and not 1 <= sum(map(sum, m)) <= 10**4:
                raise ValueError("empty or oversized table")
        if t["deleted"] is not None and sum(map(sum, t["deleted"])) != sum(map(sum, t["table"])):
            raise ValueError("genuine and deleted tables use different starts")
        return t
    k, d, sh = t["k"], t["d"], t["shift"]
    if k not in COST or t["scale"] not in ("x", "half") or t["mode"] not in MODES or t["pool"] not in POOLS or sh > 2:
        raise ValueError("series task outside the bounded menu")
    if t["mode"] == "genuine":
        if d != 0 or sh != 0:
            raise ValueError("genuine coordinate has no cofactor and no shifted clock")
    else:
        if d < 7 or gcd(d, 30) != 1 or d > 1000:
            raise ValueError("cofactor must exceed one, be coprime to 30 and be at most 1000")
        if t["mode"] == "swapped" and sh:
            raise ValueError("a swapped split has one clock")
    return t


def domain(spec):
    if type(spec) is not dict or set(spec) != {"tasks"} or type(spec["tasks"]) is not list \
            or not 1 <= len(spec["tasks"]) <= 16:
        raise ValueError("need 1 to 16 six-bin tasks")
    rows = [_shape(t) for t in spec["tasks"]]
    if sum(COST.get(t.get("k"), 1) for t in rows) > MAX_COST:
        raise ValueError("six-bin cost budget exceeded")
    key = lambda t: sorted((a, str(b)) for a, b in t.items())
    rows.sort(key=lambda t: str(key(t)))
    if any(a == b for a, b in zip(rows, rows[1:])):
        raise ValueError("duplicate task")
    return rows


def fr(x):
    x = Fraction(x)
    return [x.numerator, x.denominator]


# ---- exact statistics on integer tables -------------------------------------

_W = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))  # powers of omega=exp(2 pi i/6) in (1,omega)


def _norm(a, b):
    return a*a + a*b + b*b


def _fourier(H):
    """A_h = sum H_w omega^(hw), omega^2=omega-1, |a+b omega|^2=a^2+ab+b^2."""
    out, norms = [], []
    for h in (1, 2, 3):
        a = sum((H[w]*_W[h*w % 6][0] for w in range(6)), Fraction(0))
        b = sum((H[w]*_W[h*w % 6][1] for w in range(6)), Fraction(0))
        out.append([fr(a), fr(b)])
        norms.append(_norm(a, b))
    return out, norms


def _score(H):
    return 6*sum(((x - Fraction(1, 6))**2 for x in H), Fraction(0))


def _hist_stats(b):
    B = sum(b)
    Q = [Fraction(x, B) for x in b]
    D = _score(Q)
    A, N = _fourier(Q)
    if D != 2*N[0] + 2*N[1] + N[2]:
        raise ValueError("Fourier identity failed")
    support = sum(1 for x in b if x)
    # smallest support h with 6/h - 1 <= D, that is h >= 6/(1+D)
    h = 1
    while 6 > h*(1 + D):
        h += 1
    if support < h:
        raise ValueError("support below the Cauchy-Schwarz floor")
    sq = sum(x*x for x in b)
    low, up = b[0] + b[1], b[3] + b[4]
    slack = B - b[2] - b[5]
    floors = []
    for w in range(6):
        if 6*b[w] < B:
            floors.append(5*D >= (1 - 6*Q[w])**2)
            if not floors[-1]:
                raise ValueError("occurrence floor failed")
        else:
            floors.append(None)
    ladder = [("D<1/5", D < Fraction(1, 5)), ("D<1/2", D < Fraction(1, 2)),
              ("support>=5", support >= 5), ("two-sided", abs(low - up) < slack),
              ("even-bins", b[0] > 0 and b[2] > 0 and b[4] > 0), ("outer-bins", b[0] > 0 and b[4] > 0)]
    if (5*sq < B*B) != (D < Fraction(1, 5)) or (4*sq < B*B) != (D < Fraction(1, 2)):
        raise ValueError("integer target mismatch")
    if (abs(low - up) < slack) != (low > 0 and up > 0):
        raise ValueError("two-sided test mismatch")
    return dict(b=list(b), B=B, support=support, support_floor=h, Q=[fr(x) for x in Q], D=fr(D),
                A=A, norms=[fr(x) for x in N], sum_squares=sq,
                integer=dict(all_trits=5*sq < B*B, outer=4*sq < B*B),
                tags=dict(lower=low, upper=up, middle=[b[2], b[5]], signed=low - up, slack=slack,
                          two_sided=abs(low - up) < slack),
                digits_visited=[b[0] > 0, b[2] > 0, b[4] > 0], occurrence_floor=floors,
                ladder=[[n, v] for n, v in ladder])


def _table_stats(N):
    b = [sum(N[u][(w - u) % 6] for u in range(6)) for w in range(6)]
    out = _hist_stats(b)
    cols = [sum(N[u][v] for u in range(6)) for v in range(6)]
    out["table"] = [list(r) for r in N]
    out["columns"] = cols
    if 0 in cols:
        out.update(columns_full=False, p=None, q=None, D_q=None, A_q=None, conditional_D=None)
        return out
    p = [[Fraction(N[u][v], cols[v]) for v in range(6)] for u in range(6)]
    q = [sum((p[(w - v) % 6][v] for v in range(6)), Fraction(0))/6 for w in range(6)]
    Aq, Nq = _fourier(q)
    if _score(q) != 2*Nq[0] + 2*Nq[1] + Nq[2]:
        raise ValueError("diagonal Fourier identity failed")
    cond = sum((6*sum(((p[u][v] - Fraction(1, 6))**2 for u in range(6)), Fraction(0))
                for v in range(6)), Fraction(0))/6
    out.update(columns_full=True, p=[[fr(x) for x in r] for r in p], q=[fr(x) for x in q],
               D_q=fr(_score(q)), A_q=Aq, norms_q=[fr(x) for x in Nq], conditional_D=fr(cond))
    out["_p"], out["_q"] = p, q
    return out


def _compare(g, m):
    """Cauchy-Schwarz comparison of q and q-minus, and the two meanings of restore."""
    out = {}
    if g["columns_full"] and m["columns_full"]:
        pg, pm, qg, qm = g["_p"], m["_p"], g["_q"], m["_q"]
        lhs = 6*sum(((qg[w] - qm[w])**2 for w in range(6)), Fraction(0))
        rhs = sum(((pg[u][v] - pm[u][v])**2 for u in range(6) for v in range(6)), Fraction(0))
        lost = Fraction(0)
        for w in range(6):
            e = [pg[(w - v) % 6][v] - pm[(w - v) % 6][v] for v in range(6)]
            mean = sum(e, Fraction(0))/6
            lost += sum(((x - mean)**2 for x in e), Fraction(0))
        if rhs - lhs != lost or lhs > rhs:
            raise ValueError("Cauchy-Schwarz bookkeeping failed")
        out["cauchy_schwarz"] = dict(lhs=fr(lhs), rhs=fr(rhs), within_diagonal_variance=fr(lost), holds=True)
    else:
        out["cauchy_schwarz"] = dict(holds=None, reason="an empty column leaves a conditional row undefined")
    Ag, Am = g["A"], m["A"]
    diff = []
    for h in range(3):
        a = Fraction(*Ag[h][0]) - Fraction(*Am[h][0])
        b = Fraction(*Ag[h][1]) - Fraction(*Am[h][1])
        diff.append(dict(a=fr(a), b=fr(b), norm=fr(_norm(a, b))))
    out["restore_character"] = diff
    return out


# ---- series brackets --------------------------------------------------------

def _cls(m, d):
    if m % 2 == 0:
        return None
    while m % 3 == 0:
        m //= 3
    while m % 5 == 0:
        m //= 5
    return 0 if m == 1 else 1 if m == d else 2


def _lows(need, d):
    """Exact lower brackets per class and start: head by the doubling recurrence mod 2."""
    top = max(need)
    E = [Fraction(0)]*3
    snap = {}
    for n in range(1, top + 1):
        c = _cls(n, d)
        E = [(3*E[i] + (Fraction(2, n) if c == i else 0)) % 2 for i in range(3)]
        if n in need:
            snap[n] = list(E)
    out = {}
    for n, base in snap.items():
        acc = list(base)
        for m in range(n + 1, n + TAIL + 1):
            c = _cls(m, d)
            if c is not None:
                acc[c] += Fraction(2, m * 3**(m - n))
        out[n] = acc
    return out


def _digit(lo, W, mult, mod):
    if lo + W >= 2:
        return None
    a, b = (lo*mult)//1, ((lo + W)*mult)//1
    return int(a) % mod if a == b else None


def _series(task):
    k, d = task["k"], task["d"]
    starts, A = _starts(k, task["pool"])
    sh = task["shift"]
    need = set(starts) | {n + sh for n in starts}
    low = _lows(need, d)
    c = Fraction(1) if task["scale"] == "x" else Fraction(1, 2)
    mode = task["mode"]
    sets = dict(genuine=((0,), (1, 2), (0, 1, 2)), deleted=((0,), (2,), (0, 2)),
                swapped=((1,), (0, 2), (0, 1, 2)))[mode]

    def val(n, cl):
        return sum((low[n][i] for i in cl), Fraction(0)) % 2, Fraction(1, 3**TAIL*(n + TAIL + 1))

    def sixth(n, cl):
        lo, W = val(n, cl)
        return _digit(lo, W, 6*c, 6)

    rows = dict(u=[], v=[], w=[], F=[], G=[])
    ref = dict(v=[], w=[])
    pred_lo = [Fraction(0)]*6
    pred_hi = [Fraction(0)]*6
    jstr, ident = [], dict(equal=0, minus_one=0, other=0, unresolved=0)
    N = [[0]*6 for _ in range(6)]
    Ng = [[0]*6 for _ in range(6)]
    bad_bridge = 0
    unresolved = 0
    for n in starts:
        u = sixth(n, sets[0])
        v = sixth(n + sh, sets[1])
        lo, W = val(n, sets[2])
        F, G = _digit(lo, W, 2*c, 2), _digit(lo, W, 3*c, 3)
        w = None if u is None or v is None else (u + v) % 6
        for key, x in zip("uvwFG", (u, v, w, F, G)):
            rows[key].append("x" if x is None else str(x))
        if w is None:
            unresolved += 1
        else:
            N[u][v] += 1
            if F is not None and ((w in (0, 1) and F == 1) or (w in (3, 4) and F == 0)):
                bad_bridge += 1
            if G is not None and w % 2 == 0 and G != w//2:
                bad_bridge += 1
        if mode == "deleted":
            gv = sixth(n, (1, 2))
            gw = None if u is None or gv is None else (u + gv) % 6
            ref["v"].append("x" if gv is None else str(gv))
            ref["w"].append("x" if gw is None else str(gw))
            if gw is not None:
                Ng[u][gv] += 1
        if mode == "swapped":
            lo2, W2 = val(n, (0, 1, 2))
            scaled = lo2*6*c
            j = scaled//1
            if j != ((lo2 + W2)*6*c)//1 or w is None or lo2 + W2 >= 2:
                jstr.append("x")
                ident["unresolved"] += 1
            else:
                jj = int(j) % 6
                jstr.append(str(jj))
                ident["equal" if w == jj else "minus_one" if w == (jj - 1) % 6 else "other"] += 1
                t_lo, t_hi = scaled - j, (lo2 + W2)*6*c - j
                pred_lo[jj] += t_lo
                pred_hi[jj] += t_hi
                pred_lo[(jj - 1) % 6] += 1 - t_hi
                pred_hi[(jj - 1) % 6] += 1 - t_lo
    if bad_bridge and sh == 0:
        raise ValueError("tag does not match the digit of the total")
    # consecutive starts inside one slot: tripling switches and the old tag
    sw = dict(up=0, down=0, up_old_lower=0, down_old_upper=0)
    pos = {n: i for i, n in enumerate(starts)}
    for n in starts:
        if n + 1 in pos and (pos[n] + 1) % A:
            a, b, w = rows["F"][pos[n]], rows["F"][pos[n + 1]], rows["w"][pos[n]]
            if "x" in (a, b, w):
                continue
            if (a, b) == ("0", "1"):
                sw["up"] += 1
                sw["up_old_lower"] += w in "01"
            if (a, b) == ("1", "0"):
                sw["down"] += 1
                sw["down_old_upper"] += w in "34"
    if sh == 0 and (sw["up"] != sw["up_old_lower"] or sw["down"] != sw["down_old_upper"]):
        raise ValueError("flip bridge failed")
    gen = _table_stats(N)
    wit = dict(starts=dict(count=len(starts), first=starts[0], last=starts[-1], A=A),
               strings={key: "".join(vals) for key, vals in rows.items()},
               unresolved=unresolved, bridge_violations=bad_bridge, flips=sw)
    wit["deleted_coordinate" if mode == "deleted" else "coordinate"] = _strip(gen)
    if mode == "deleted":
        genuine = _table_stats(Ng)
        wit["genuine_coordinate"] = _strip(genuine)
        wit["reference_strings"] = {key: "".join(vals) for key, vals in ref.items()}
        trans = [[0]*6 for _ in range(6)]
        for a, b in zip(rows["w"], ref["w"]):
            if a != "x" and b != "x":
                trans[int(a)][int(b)] += 1
        wit["restore_coordinate"] = dict(transitions=trans, changed=sum(map(sum, trans)) - sum(trans[i][i] for i in range(6)))
        wit["comparison"] = _compare(genuine, gen)
        wit["within_budget"] = False
    if mode == "swapped":
        wit["strings"]["j"] = "".join(jstr)
        scaled = lambda x, up: [int(-((-x[i]*UNIT)//1)) if up else int((x[i]*UNIT)//1) for i in range(6)]
        plo, phi = scaled(pred_lo, False), scaled(pred_hi, True)
        b = gen["b"]
        wit["prediction"] = dict(unit=UNIT, lower=plo, upper=phi, identity=ident,
                                 deviation_lower=[b[i]*UNIT - phi[i] for i in range(6)],
                                 deviation_upper=[b[i]*UNIT - plo[i] for i in range(6)])
    return wit, dict(unresolved=unresolved, bridge=bad_bridge)


def _strip(stats):
    return {k: v for k, v in stats.items() if not k.startswith("_")}


def evaluate(task):
    try:
        t = _task(task)
        if t["kind"] == "histogram":
            w = dict(kind="histogram", version=VERSION, task=t, stats=_hist_stats(t["b"]),
                     conventions=CONVENTIONS)
            return dict(status="certified", reason="exact counts, Fourier score and integer target",
                        witness=w, metrics=dict(D=w["stats"]["D"], support=w["stats"]["support"]),
                        missing=MISSING.copy())
        if t["kind"] == "table":
            g = _table_stats(t["table"])
            w = dict(kind="table", version=VERSION, task=t, stats=_strip(g), conventions=CONVENTIONS)
            if t["deleted"] is not None:
                m = _table_stats(t["deleted"])
                w["deleted_stats"] = _strip(m)
                w["comparison"] = _compare(g, m)
            return dict(status="certified", reason="exact table, conditional fractions and diagonal law",
                        witness=w, metrics=dict(D=g["D"]), missing=MISSING.copy())
        body, metrics = _series(t)
        w = dict(kind="series", version=VERSION, task=t, conventions=CONVENTIONS, tail=TAIL, **body)
        return dict(status="certified", reason="exact bracketed series replay of one pooled packet",
                    witness=w, metrics=dict(metrics, starts=body["starts"]["count"]), missing=MISSING.copy())
    except ValueError as exc:
        return dict(status="rejected", reason=str(exc), witness=None, metrics={}, missing=[str(exc)])
