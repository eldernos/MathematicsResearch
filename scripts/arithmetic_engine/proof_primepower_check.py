"""Independent checker for prime-power menu orthogonality. No search import.

Criteria differ from the producer: residues come from the closed form
eps_a = 1 - g^a - a (mod d); orders are verified by pow tests on prime
divisors; cancellation by the lifting criterion g^(d p^(r-1-e)) = 1 + p^(r-1) u
with p not dividing u; replay pairs use integer numerators over p^(T+1).
Integers only: no floats, no true division.
"""

VERSION = "proof_primepower_check/4"
IDENT = {"odd": 2, "all": 1, "free": None}
LICENSED = ("each_fixed_background", "countable_list")
ALL_Q = LICENSED + ("every_background_one_mask", "specific_path", "every_path")
WITNESS_KEYS = {"kind", "version", "task", "order", "lift", "multiplier_valuation",
                "frequency_valuation", "window_offset", "lowest_level", "replay_shell",
                "residues", "orbit_lengths", "pairs", "min_reduced_exponent", "tail_bound"}
SCOPE = {
    "each_fixed_background": "for each fixed real x separately; the null set depends on x",
    "countable_list": "simultaneously for a specified countable list of x (countable intersection)",
}


def _fail(msg):
    raise ValueError(msg)


def _small(v, lo, hi, name):
    if type(v) is not int or not lo <= v <= hi:
        _fail("bad " + name)
    return v


def _task(task):
    if not isinstance(task, dict) or set(task) != {"identity", "base", "prime", "multiplier",
                                                   "menu", "frequency", "quantifier"}:
        _fail("primepower task fields")
    if type(task["identity"]) is not str or task["identity"] not in IDENT or task["quantifier"] not in ALL_Q:
        _fail("identity or quantifier")
    g = _small(task["base"], 2, 30, "base")
    p = _small(task["prime"], 3, 31, "prime")
    c = _small(task["multiplier"], 1, 1000, "multiplier")
    menu = task["menu"]
    if (not isinstance(menu, list) or not 1 <= len(menu) <= 9
            or any(type(a) is not int or not 0 <= a <= 8 for a in menu)
            or menu != sorted(set(menu))):
        _fail("menu must be sorted distinct exponents 0..8")
    h = task["frequency"]
    if type(h) is not int or h == 0 or abs(h) > 10 ** 6:
        _fail("frequency")
    return g, p, c, menu, h


def _vp(n, p):
    v = 0
    n = abs(n)
    while n and n % p == 0:
        n //= p
        v += 1
    return v


def _prime_factors(n):
    out, q = [], 2
    while q * q <= n:
        if n % q == 0:
            out.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        out.append(n)
    return out


def _is_order(g, n, mod):
    """n is the multiplicative order of g mod mod."""
    return pow(g, n, mod) == 1 % mod and all(pow(g, n // q, mod) != 1 for q in _prime_factors(n))


def verify(task, witness):
    g, p, c, menu, h = _task(task)
    if not isinstance(witness, dict) or set(witness) != WITNESS_KEYS:
        _fail("primepower witness fields")
    if witness["version"] != "proof_primepower/3":
        _fail("wrong generator version")
    _task(witness["task"])
    for field in ("lift", "multiplier_valuation", "frequency_valuation", "window_offset",
                  "lowest_level", "replay_shell", "pairs", "min_reduced_exponent"):
        _small(witness[field], 0, 1 << 30, field)
    if type(witness["orbit_lengths"]) is not list or any(
            type(row) is not list or len(row) != 2 or any(type(x) is not int for x in row)
            for row in witness["orbit_lengths"]):
        _fail("expected pairs of integers")
    for field in ("residues", "tail_bound"):
        if type(witness[field]) is not list or any(type(x) is not int for x in witness[field]):
            _fail("expected integer list: " + field)
    if witness["kind"] != "orthogonality" or witness["task"] != task:
        _fail("witness kind or task mismatch")
    if _prime_factors(p) != [p] or g % p == 0:
        _fail("p must be an odd prime not dividing g")
    ident = task["identity"]
    if IDENT[ident] is not None and c != IDENT[ident]:
        _fail("multiplier differs from the identity coefficient")
    if ident == "odd" and g % 2 == 0 and menu[-1] > 0:
        _fail("even m is not a term of the odd-index identity")
    if task["quantifier"] not in LICENSED:
        _fail("quantifier not licensed by orthogonality")
    # order and lift
    d = witness["order"]
    if type(d) is not int or not 1 <= d or (p - 1) % d or not _is_order(g, d, p):
        _fail("wrong order of g mod p")
    e = _vp(pow(g, d) - 1, p)
    if witness["lift"] != e or not 1 <= e <= 3:
        _fail("wrong lift")
    w, nu = _vp(c, p), _vp(h, p)
    if witness["multiplier_valuation"] != w or witness["frequency_valuation"] != nu:
        _fail("wrong valuation loss")
    amax = menu[-1]
    s = witness["window_offset"]
    if (type(s) is not int or not 1 <= s <= 32 or p ** s < g ** amax + amax
            or (s > 1 and p ** (s - 1) >= g ** amax + amax)):
        _fail("wrong window offset")
    T = nu + w + e + 1
    k = T + 1 + s
    if witness["lowest_level"] != T or witness["replay_shell"] != k:
        _fail("wrong active window")
    # residues by the closed form eps_a = 1 - g^a - a (mod d)
    eps = [(1 - g ** a - a) % d for a in menu]
    res = [pow(g, x, p) for x in eps]
    if witness["residues"] != res:
        _fail("residues do not match the closed form")
    if len(set(res)) != len(res) or 0 in res:
        _fail("menu residues not distinct nonzero")
    # orbit lengths for r = 1..e+2 and the lifting criterion for r > e
    L = (p - 1) * p ** k
    want = []
    for r in range(1, e + 3):
        n = d * p ** max(0, r - e)
        if not _is_order(g, n, p ** r) or L % n:
            _fail("orbit length at p^%d" % r)
        if r > e:
            lift = pow(g, d * p ** (r - 1 - e), p ** r)
            if (lift - 1) % p ** (r - 1) or ((lift - 1) // p ** (r - 1)) % p == 0:
                _fail("kernel 1 + p^(r-1) not in the orbit at p^%d" % r)
        want.append([r, n])
    if witness["orbit_lengths"] != want:
        _fail("orbit length list")
    # replay: integer numerators over p^(T+1) on levels T, T+1 at cut M = p^k
    M, top = p ** k, p ** (T + 1)
    rows = []
    for t in (T, T + 1):
        row = [0]
        for a in menu:
            E = M - g ** a * p ** t - a
            if E < 0:
                _fail("nonintegral head on the replay shell")
            row.append(c * pow(g, E, p ** t) % p ** t * p ** (T + 1 - t))
        rows.append(row)
    b = len(menu) + 1
    vals = [(rows[0][i] + rows[1][j]) % top for i in range(b) for j in range(b)]
    pairs, rmin = 0, None
    for i in range(len(vals)):
        for j in range(i + 1, len(vals)):
            diff = h * (vals[i] - vals[j]) % top
            r = 0 if diff == 0 else T + 1 - _vp(diff, p)
            if r <= e:
                _fail("non-orthogonal replay pair")
            rmin = r if rmin is None or r < rmin else rmin
            pairs += 1
    if witness["pairs"] != pairs or witness["min_reduced_exponent"] != rmin:
        _fail("replay pair summary")
    # tail bound c|A| / (g (p-1) p^k) on choices at levels t > k, cuts n < p^(k+1)
    num, den = c * len(menu), g * (p - 1) * p ** k
    q = _gcd(num, den)
    if witness["tail_bound"] != [num // q, den // q]:
        _fail("tail bound")
    lost = nu + w + e + s
    return dict(
        status="verified", base=g, prime=p, multiplier=c, menu=menu, choices=b, frequency=h,
        order=d, lift=e, lowest_level=T, window_offset=s, residues=res,
        exponents_mod_order=eps, replay_shell=k, pairs=pairs, min_reduced_exponent=rmin,
        tail_bound=[num // q, den // q], quantifier=task["quantifier"],
        scope=SCOPE[task["quantifier"]],
        statement=(
            f"For every real background x, every frozen choice outside the active levels, every "
            f"schedule I and every k: on the shell {p}^k <= n < {p}^(k+1) the {b}^d vectors "
            f"n -> e({h} {g}^n Y_w), w ranging over the {b} choices at the d active offered levels "
            f"{T} <= t <= k - {s}, are orthonormal for counting measure / L, L = {p - 1}*{p}^k; "
            f"d >= m(k) - {lost}. Future levels t > k move the unweighted orbit at any cut "
            f"by at most {num}/({g*(p-1)}*{p}^k). Multiply this by {abs(h)} for the frequency phase. "
            f"The numerical tail_bound {num // q}/{den // q} is unweighted and only for replay k={k}."),
        consequence=(
            f"Paper deduction (B3): if sum_k {b}^(-m(k)) < infinity then, {SCOPE[task['quantifier']]}, "
            f"Y_w is normal in base {g} almost surely."),
        evidence="Finite certificate on the replay shell plus elementary lemmas "
                 "(p^t = 1 mod d, lifting the exponent, window integrality)",
        missing=["Bessel/Borel-Cantelli/Weyl assembly is a paper deduction",
                 "the all-zero path (unmodified constant) is not covered",
                 "no single mask for every x"],
    )


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def check_obstruction(task, obstruction):
    """Replay a stored menu-collapse obstruction: two masks with non-orthogonal vectors."""
    g, p, c, menu, h = _task(task)
    if not isinstance(obstruction, dict) or obstruction.get("kind") != "collapse":
        _fail("not a collapse obstruction")
    if _prime_factors(p) != [p] or g % p == 0:
        _fail("need a unit and a prime modulus")
    if IDENT[task["identity"]] not in (None, c) or (
            task["identity"] == "odd" and g % 2 == 0 and menu[-1] > 0):
        _fail("inapplicable identity")
    d = next(i for i in range(1, p) if pow(g, i, p) == 1)
    e = _vp(pow(g, d) - 1, p)
    if not 1 <= e <= 3:
        _fail("unsupported lift")
    eps = [(1 - g ** a - a) % d for a in menu]
    pair = next(((i,j) for i in range(len(menu)) for j in range(i+1,len(menu))
                 if eps[i] == eps[j]), None)
    if pair is None:
        _fail("no colliding entries")
    i, j = pair
    a, b = menu[i], menu[j]
    T = _vp(h,p) + _vp(c,p) + e + 1
    amax = menu[-1]
    s = 1
    while p ** s < g ** amax + amax:
        s += 1
    M = p ** (T + 1 + s)
    na = c * pow(g, M - g ** a * p ** T - a, p ** T) % p ** T
    nb = c * pow(g, M - g ** b * p ** T - b, p ** T) % p ** T
    diff = h * (na - nb) % p ** T
    r = 0 if diff == 0 else T - _vp(diff, p)
    expected = {
        "kind":"collapse", "entries":[a,b], "residue":pow(g,eps[i],p),
        "exponent_mod_order":eps[i], "level":T, "masks":[[i+1,0],[j+1,0]],
        "reduced_exponent":r, "lift":e,
        "delta_valuation":_vp(p**T * (g**b - g**a) + b - a,p),
        "inner_product":("1" if r == 0 else
                         "nonzero: complete sum over <g> mod p^r, order d, elements distinct mod p")
    }

    def equal(x,y):
        if type(x) is not type(y):
            return False
        if type(y) is list:
            return len(x)==len(y) and all(equal(i,j) for i,j in zip(x,y))
        return x == y

    if r > e or set(obstruction)!=set(expected) or not all(
            equal(obstruction[key], val) for key,val in expected.items()):
        _fail("pair is orthogonal or exponent mismatch")
    return {"status": "verified obstruction", "entries": [a, b], "level": T,
            "reduced_exponent": r, "lift": e,
            "statement": (f"masks choosing {a} versus {b} at level {T} (all else equal) give "
                          f"h*g^M*(U - U') at shell start M with denominator {p}^{r}, r <= {e}: their character "
                          "vectors on every shell containing that level as active are not "
                          "orthogonal. " + ("Inner product 1." if r == 0 else
                          "The complete sum over the order-d subgroup is nonzero."))}


def _audit_exact_source():
    import ast
    from pathlib import Path
    for node in ast.walk(ast.parse(Path(__file__).read_bytes())):
        if isinstance(node, (ast.Assert, ast.Div)) or (
            isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex")
        ) or (isinstance(node, ast.Import) or isinstance(node, ast.ImportFrom)) and any(
            "proof_primepower" == (getattr(node, "module", None) or "").split(".")[-1]
            or "proof_primepower" == n.name.split(".")[-1] for n in node.names
        ) or (isinstance(node, ast.Call) and (
            getattr(node.func, "id", "") in ("float", "complex", "eval", "exec") or
            getattr(node.func, "attr", "") in ("float", "complex", "from_float")
        )):
            raise ValueError("non-exact or dependent checker syntax")


_audit_exact_source()
