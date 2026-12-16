"""Bounded prime-power search for sparse menus in a logarithm series.

Version ``proof_primepower/3``.  Standard library only, exact integers and
``fractions.Fraction``; no floating point.

Mathematics (B2 of the Phase 74 charter, generalized).  Fix a digit base
``g`` >= 2, an odd prime ``p`` with p not dividing g, a multiplier ``c`` >= 1
and a menu ``A`` of exponents.  The menu at level t offers zero or one of the
quantities c / (m g^m), m = g^a p^t, a in A, so b = |A| + 1 choices.  At the
cut M = p^k every term with g^a p^t + a <= M has the exact head
c g^(M - m - a) / p^t, a rational with denominator p^t and no fractional tail.

Put d = ord_p(g), e = v_p(g^d - 1), w = v_p(c), nu = v_p(h).  Since d | p - 1,
p^t = 1 (mod d), so after dividing by the common unit c' g^(M - p^t)
(c = p^w c') the residue of menu entry a is g^(eps_a) mod p with
eps_a = 1 - g^a - a (mod d), independent of t and k.  If these residues are
distinct, the largest differing level of two choice vectors survives, and
h g^M (U - U') has reduced denominator p^r with r >= e + 1 on the active levels
nu + w + e + 1 <= t <= k - s, where s is least positive with p^s >= g^max(A) + max(A).
The orbit of g mod p^r has length d p^(r - e) (lifting the exponent), which
divides L = (p - 1) p^k, and is closed under multiplication by 1 + p^(r-1);
grouping the p lifts gives a complete sum zero.  So the b^l vectors (l active offers)
on the shell p^k <= n < p^(k+1) are orthonormal for every background.  When
two menu entries share a residue the pair differing only at the lowest active
level has r <= e. For r=0 the inner product is one. For 1 <= r <= e the
order-d subgroup has distinct reductions mod p and nonzero complete sum.

The producer computes residues from the actual numerators at actual levels,
enumerates orbits, and checks every pair of choice vectors on a replay shell
with two active levels.  The separate checker (``proof_primepower_check``)
uses the closed form eps_a, pow-based order tests and the lifting criterion.
"""

from fractions import Fraction
from itertools import product

VERSION = "proof_primepower/3"
SOURCE = "work/scripts/arithmetic_engine/proof_primepower.py"
MAX_TASKS = 32
MAX_BASE = 30
MAX_PRIME = 31
MAX_MULTIPLIER = 1000
MAX_MENU = 9
MAX_EXPONENT = 8
MAX_FREQUENCY = 10 ** 6
MAX_LIFT = 3
HELDOUT = (5, 7)
IDENTITIES = {"odd": 2, "all": 1, "free": None}
LICENSED = ("each_fixed_background", "countable_list")
QUANTIFIERS = LICENSED + ("every_background_one_mask", "specific_path", "every_path")
TASK_KEYS = {"identity", "base", "prime", "multiplier", "menu", "frequency", "quantifier"}
SPEC_KEYS = {"identity", "bases", "primes", "multipliers", "menus", "frequencies", "quantifiers"}

IDENTITY_TEXT = {
    "odd": "log((g+1)/(g-1)) = 2 * sum over odd m >= 1 of 1/(m g^m)",
    "all": "log(g/(g-1)) = sum over m >= 1 of 1/(m g^m)",
    "free": "no identity: arbitrary subtractions c/(m g^m)",
}

ADVERSARY = {
    "every_background_one_mask": (
        "One mask for every real x is not licensed. For any prescribed mask w0 take x = U_w0; "
        "then Y_w0 = 0, which is not normal. The theorem is for each fixed x, almost surely, "
        "with a null set depending on x."),
    "specific_path": (
        "A specified path has probability zero. The all-zero path is the unmodified constant; "
        "orthogonality and Borel-Cantelli say nothing about it."),
    "every_path": (
        "Every-path statements belong to the divergent converse, which uses a constructed "
        "adversarial background and the tail bound; orthogonality gives no per-path conclusion."),
}


def _int(value, name, lo, hi):
    if type(value) is not int or not lo <= value <= hi:
        raise ValueError(f"{name} must be an integer in [{lo}, {hi}]")
    return value


def _normalize(task):
    if not isinstance(task, dict):
        raise ValueError("task must be a JSON object")
    extra = set(task) - TASK_KEYS
    if extra:
        raise ValueError(f"unknown task keys {sorted(extra)}")
    for key in ("identity", "base", "prime", "menu"):
        if key not in task:
            raise ValueError(f"task needs {key}")
    identity = task["identity"]
    if type(identity) is not str or identity not in IDENTITIES:
        raise ValueError(f"identity must be one of {sorted(IDENTITIES)}")
    base = _int(task["base"], "base", 2, MAX_BASE)
    prime = _int(task["prime"], "prime", 2, MAX_PRIME)
    default = IDENTITIES[identity]
    if "multiplier" not in task and default is None:
        raise ValueError("free identity needs a multiplier")
    mult = _int(task.get("multiplier", default), "multiplier", 1, MAX_MULTIPLIER)
    menu = task["menu"]
    if not isinstance(menu, list) or not 1 <= len(menu) <= MAX_MENU:
        raise ValueError(f"menu must be a list of 1..{MAX_MENU} exponents")
    for a in menu:
        _int(a, "menu exponent", 0, MAX_EXPONENT)
    if len(set(menu)) != len(menu):
        raise ValueError("menu exponents must be distinct")
    freq = task.get("frequency", 1)
    if type(freq) is not int or freq == 0 or abs(freq) > MAX_FREQUENCY:
        raise ValueError(f"frequency must be a nonzero integer of size <= {MAX_FREQUENCY}")
    quant = task.get("quantifier", "each_fixed_background")
    if quant not in QUANTIFIERS:
        raise ValueError(f"quantifier must be one of {list(QUANTIFIERS)}")
    return {"identity": identity, "base": base, "prime": prime, "multiplier": mult,
            "menu": sorted(menu), "frequency": freq, "quantifier": quant}


def _order_key(t):
    return (t["identity"], t["base"], t["prime"], t["multiplier"], t["menu"],
            t["frequency"], QUANTIFIERS.index(t["quantifier"]))


def domain(spec):
    """Deterministic sorted task list, at most 32 tasks.

    Either {"tasks": [task, ...]} or a product over identity (single), bases,
    primes, multipliers, menus, frequencies and quantifiers.
    """
    if not isinstance(spec, dict):
        raise ValueError("spec must be a JSON object")
    if "tasks" in spec:
        if set(spec) != {"tasks"} or not isinstance(spec["tasks"], list):
            raise ValueError("explicit spec is {\"tasks\": [...]}")
        raw = spec["tasks"]
    else:
        extra = set(spec) - SPEC_KEYS
        if extra:
            raise ValueError(f"unknown spec keys {sorted(extra)}")
        for key in ("identity", "bases", "primes", "menus"):
            if key not in spec:
                raise ValueError(f"spec needs {key}")
        lists = {}
        for key in ("bases", "primes", "multipliers", "menus", "frequencies", "quantifiers"):
            if key in spec:
                v = spec[key]
                if not isinstance(v, list) or not v or len(v) > MAX_TASKS:
                    raise ValueError(f"{key} must be a nonempty list of at most {MAX_TASKS}")
                lists[key] = v
        count = 1
        for v in lists.values():
            count *= len(v)
        if count > 4 * MAX_TASKS:
            raise ValueError("spec product too large")
        raw = []
        for g, p, menu in product(lists["bases"], lists["primes"], lists["menus"]):
            for c in lists.get("multipliers", [None]):
                for h in lists.get("frequencies", [1]):
                    for q in lists.get("quantifiers", ["each_fixed_background"]):
                        t = {"identity": spec["identity"], "base": g, "prime": p,
                             "menu": menu, "frequency": h, "quantifier": q}
                        if c is not None:
                            t["multiplier"] = c
                        raw.append(t)
    tasks = {}
    for t in raw:
        n = _normalize(t)
        tasks[repr(_order_key(n))] = n
    out = sorted(tasks.values(), key=_order_key)
    if not 1 <= len(out) <= MAX_TASKS:
        raise ValueError(f"spec yields {len(out)} tasks, limit {MAX_TASKS}")
    return out


# --- arithmetic ---------------------------------------------------------

def is_prime(n):
    if n < 2:
        return False
    q = 2
    while q * q <= n:
        if n % q == 0:
            return False
        q += 1
    return True


def valuation(n, p):
    if n == 0:
        raise ValueError("valuation of zero")
    n, v = abs(n), 0
    while n % p == 0:
        n, v = n // p, v + 1
    return v


def orbit(g, modulus):
    """The cyclic orbit 1, g, g^2, ... mod modulus, by iteration."""
    out, x = [1], g % modulus
    while x != 1:
        out.append(x)
        x = x * g % modulus
    return out


def window_offset(g, p, amax):
    s = 1
    while p ** s < g ** amax + amax:
        s += 1
    return s


def residues_at(g, p, c, menu, k, t):
    """Residue of each entry's head numerator at cut p^k, level t, over the common unit."""
    w = valuation(c, p)
    unit_c = c // p ** w
    M = p ** k
    common = unit_c * pow(g, M - p ** t, p) % p
    inv = pow(common, p - 2, p)
    out = []
    for a in menu:
        E = M - g ** a * p ** t - a
        if E < 0:
            raise ValueError("head not integral at this level")
        out.append(unit_c * pow(g, E, p) * inv % p)
    return out


def heads(g, p, c, menu, k, levels):
    """head[t][j] = fractional part of g^M times choice j at level t (j=0 is zero)."""
    M = p ** k
    table = {}
    for t in levels:
        row = [Fraction(0)]
        for a in menu:
            E = M - g ** a * p ** t - a
            if E < 0:
                raise ValueError("head not integral at this level")
            row.append(Fraction(c * pow(g, E, p ** t) % p ** t, p ** t))
        table[t] = row
    return table


def reduced_exponent(x, p):
    """x is a Fraction mod 1 with p-power denominator; return r with denominator p^r."""
    x = x - (x.numerator // x.denominator)
    den, r = x.denominator, 0
    while den > 1:
        if den % p:
            raise ValueError("non p-power denominator")
        den, r = den // p, r + 1
    return r


def _base_metrics(task):
    g, p, c, menu, h = (task[k] for k in ("base", "prime", "multiplier", "menu", "frequency"))
    d = len(orbit(g, p))
    e = valuation(g ** d - 1, p)
    w, nu = valuation(c, p), valuation(h, p)
    s = window_offset(g, p, max(menu))
    T = nu + w + e + 1
    k = T + 1 + s
    return dict(order=d, lift=e, multiplier_valuation=w, frequency_valuation=nu,
                window_offset=s, lowest_level=T, replay_shell=k, choices=len(menu) + 1)


def _injective_prefix(g, p, c, t, limit):
    """Largest n <= limit + 1 such that the menu {0..n-1} has distinct residues."""
    for n in range(1, limit + 2):
        k = t + 1 + window_offset(g, p, n - 1)
        if len(set(residues_at(g, p, c, list(range(n)), k, t))) < n:
            return n - 1
    return limit + 1


def evaluate(task):
    try:
        task = _normalize(task)
    except ValueError as exc:
        return {"status": "rejected", "reason": f"invalid task: {exc}", "witness": None,
                "metrics": {}, "missing": []}
    g, p, c, menu, h, q = (task[k] for k in
                           ("base", "prime", "multiplier", "menu", "frequency", "quantifier"))
    ident = task["identity"]
    frozen = ((g,p) == HELDOUT and ident == "odd" and c == 2 and h in (1,7)
              and menu in (list(range(6)), list(range(7)))
              and q in ("each_fixed_background","every_background_one_mask"))
    selection = "held-out, frozen before tuning" if frozen else "development"

    def reject(reason, metrics, missing=()):
        metrics = dict(metrics, version=VERSION, selection=selection)
        return {"status": "rejected", "reason": reason, "witness": None,
                "metrics": metrics, "missing": list(missing)}

    if not is_prime(p) or p == 2:
        return reject(f"{p} is not an odd prime", {"obstruction": {"kind": "prime", "prime": p}})
    if g % p == 0:
        return reject(f"{p} divides the base {g}: every head is p-integral, no unit residues",
                      {"obstruction": {"kind": "base", "base": g, "prime": p}})
    kappa = IDENTITIES[ident]
    if ident == "odd" and g % 2 == 0 and max(menu) > 0:
        a = min(x for x in menu if x > 0)
        return reject(f"m = {g}^{a} {p}^t is even, not a term of the odd-index identity",
                      {"obstruction": {"kind": "identity", "entry": a}})
    if kappa is not None and c != kappa:
        return reject(f"multiplier {c} is not the identity coefficient {kappa}: the realized "
                      "number is not a subsum; use identity 'free'",
                      {"obstruction": {"kind": "identity", "multiplier": c, "coefficient": kappa}})
    m = _base_metrics(task)
    d, e, s, T, k = (m[x] for x in ("order", "lift", "window_offset", "lowest_level", "replay_shell"))
    if e > MAX_LIFT:
        return reject(f"lift v_p(g^d - 1) = {e} exceeds budget {MAX_LIFT}", m)
    levels = [T, T + 1]
    L = (p - 1) * p ** k
    res = residues_at(g, p, c, menu, k, T)
    res_hi = residues_at(g, p, c, menu, k, T + 1)
    if res != res_hi:
        raise ValueError("internal: residues depend on the level")
    # Orbit lengths and unit-sum cancellation by explicit enumeration.
    orbits = []
    for r in range(1, e + 3):
        orb = orbit(g, p ** r)
        closed = None
        if r >= e + 1:
            kern = 1 + p ** (r - 1)
            closed = sorted(x * kern % p ** r for x in orb) == sorted(orb)
        orbits.append({"r": r, "length": len(orb), "divides_L": L % len(orb) == 0,
                       "closed_under_kernel": closed})
    cancel_ok = all(o["closed_under_kernel"] and o["divides_L"] for o in orbits if o["r"] > e)
    # All pairs of choice vectors on the two active levels of the replay shell.
    table = heads(g, p, c, menu, k, levels)
    vectors = list(product(range(len(menu) + 1), repeat=len(levels)))
    value = {v: sum((table[t][j] for t, j in zip(levels, v)), Fraction(0)) for v in vectors}
    pairs, rmin, bad = 0, None, None
    for i, u in enumerate(vectors):
        for v in vectors[i + 1:]:
            r = reduced_exponent(h * (value[u] - value[v]), p)
            pairs += 1
            if rmin is None or r < rmin:
                rmin = r
            if r <= e and bad is None:
                bad = (u, v, r)
    prefix = _injective_prefix(g, p, c, T, MAX_EXPONENT)
    eps = [(1 - g ** a - a) % d for a in menu]
    rule = d % 2 == 0 and g % d == d - 1
    m.update({
        "version": VERSION, "selection": selection, "identity": IDENTITY_TEXT[ident],
        "residues": res, "exponents_mod_order": eps, "replay_levels": levels,
        "shell_length": L, "orbits": orbits, "pairs_checked": pairs,
        "min_reduced_exponent": rmin, "injective_prefix": prefix,
        "prediction": {"rule": "g = -1 (mod d), d even => menu {0..d-1} injective",
                       "applies": rule, "predicted_prefix_at_least": d if rule else None,
                       "pigeonhole_prefix_at_most": d},
        "threshold": f"sum over k of {len(menu) + 1}^(-m(k)) < infinity",
        "tail_bound": [*_frac(Fraction(c * len(menu), g * (p - 1) * p ** k))],
        "budget": {"max_tasks": MAX_TASKS, "max_base": MAX_BASE, "max_prime": MAX_PRIME,
                   "max_menu": MAX_MENU, "max_exponent": MAX_EXPONENT, "max_lift": MAX_LIFT},
    })
    if len(set(res)) < len(res):
        i, j = next((i, j) for i in range(len(res)) for j in range(i + 1, len(res))
                    if res[i] == res[j])
        a, b = menu[i], menu[j]
        # masks differing only at the lowest active level: entry a versus entry b
        u, v = (i + 1, 0), (j + 1, 0)
        r = reduced_exponent(h * (value[u] - value[v]), p)
        delta = p ** T * (g ** b - g ** a) + (b - a)
        m["obstruction"] = {
            "kind": "collapse", "entries": [a, b], "residue": res[i],
            "exponent_mod_order": eps[i], "level": T, "masks": [list(u), list(v)],
            "reduced_exponent": r, "lift": e, "delta_valuation": valuation(delta, p),
            "inner_product": "1" if r == 0 else "nonzero: complete sum over <g> mod p^r, "
                             "order d, elements distinct mod p",
        }
        return reject(f"menu collapses: entries {a} and {b} share residue {res[i]} mod {p}; "
                      f"masks differing only at level {T} have reduced exponent {r} <= {e}, "
                      "so their character vectors are not orthogonal", m,
                      ["drop one entry of each colliding pair"])
    if bad is not None or not cancel_ok:
        raise ValueError("internal: injective menu but a nonorthogonal pair or no cancellation")
    if q not in LICENSED:
        m["explanation"] = ADVERSARY[q]
        return reject(f"quantifier {q} is not licensed by orthogonality", m,
                      ["state the conclusion for each fixed background"])
    witness = {
        "kind": "orthogonality", "version": VERSION, "task": task,
        "order": d, "lift": e, "multiplier_valuation": m["multiplier_valuation"],
        "frequency_valuation": m["frequency_valuation"], "window_offset": s,
        "lowest_level": T, "replay_shell": k, "residues": res,
        "orbit_lengths": [[o["r"], o["length"]] for o in orbits],
        "pairs": pairs, "min_reduced_exponent": rmin, "tail_bound": m["tail_bound"],
    }
    return {"status": "certified",
            "reason": (f"{len(menu) + 1} choices with distinct residues mod {p}; active levels "
                       f"{T} <= t <= k - {s}; all {pairs} replay pairs have reduced exponent >= {e + 1}"),
            "witness": witness, "metrics": m, "missing": _missing(task)}


def _frac(x):
    return x.numerator, x.denominator


def _missing(task):
    out = ["Bessel, Markov, Borel-Cantelli and the Weyl assembly of B3 are a paper deduction, "
           "not replayed here",
           "no statement about the unmodified constant (the all-zero path)"]
    if task["identity"] == "free":
        out.append("subtractions are not terms of a named identity")
    return out
