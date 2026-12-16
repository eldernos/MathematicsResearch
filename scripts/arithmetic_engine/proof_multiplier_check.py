"""Independent checker for proof_multiplier witnesses (version proof_multiplier/1).

Never imports or calls the producer.  Integer floor division only: no floats,
no complex numbers, no division operator, no assert.

Criterion used here (different from the producer's breakpoint sampling): for
fixed m != 0 the map u -> floor(B m u) is monotone.  On the open cell
(lo, hi) = (W, W+1) / B^n, which contains u = frac(B^(i-1) x) for every
irrational x whose digits d_i..d_(i+n-1) spell the window, it takes exactly
the integers between floor(A) and ceil(Z) - 1 (m > 0) or between floor(Z)
and ceil(A) - 1 (m < 0), where A = B m lo and Z = B m hi.  It is constant iff
those bounds agree.  Then c_prev = floor(m u) = floor(floor(B m u) / B) is
constant and d_i(m x) = floor(B m u) - B c_prev is forced.  The two endpoint
states floor(A), floor(Z) are recomputed and compared with the witness; they
decide the half-open (every real x) and closed-cell flags.
"""

VERSION = "proof_multiplier/1"
LIMITS = {"base": (2, 10), "lag": (1, 8), "multiplier": (-729, 729)}
MAX_WINDOWS = 59049
MAX_POINT_BITS = 4096
DEFAULT_SEEDS = ["0022", "1"]
FORCING_KEYS = {"kind", "version", "base", "lag", "multiplier", "target", "seeds", "language",
                "scope", "half_open_cell_forced", "closed_cell_forced", "quantifiers",
                "statement", "boundary_loss"}
REFUTATION_KEYS = {"kind", "version", "base", "lag", "multiplier", "target", "seeds", "points"}


def _is_int(v):
    return type(v) is int


def _no_floats(obj, path="witness", depth=0):
    """Whitelist of JSON types: object, array, string, int, bool, null."""
    if depth > 5:
        raise ValueError("oversized nesting")
    if isinstance(obj, dict):
        for k, v in obj.items():
            if not isinstance(k, str):
                raise ValueError(f"{path}: non-string key")
            _no_floats(v, f"{path}.{k}", depth+1)
    elif isinstance(obj, list):
        for j, v in enumerate(obj):
            _no_floats(v, f"{path}[{j}]", depth+1)
    elif not (obj is None or type(obj) in (str, int, bool)):
        raise ValueError(f"{path}: unsupported JSON value (only exact integers allowed)")


def _bounded(name, v):
    lo, hi = LIMITS[name]
    if not _is_int(v) or not lo <= v <= hi:
        raise ValueError(f"{name} out of range")
    return v


def _cyclic_windows(seeds, n):
    seen = set()
    for s in seeds:
        p = len(s)
        for start in range(p):
            seen.add("".join(s[(start + k) % p] for k in range(n)))
    return sorted(seen)


def _value(word, base):
    total = 0
    for ch in word:
        total = total * base + int(ch)
    return total


def _task_params(task, witness):
    if not isinstance(task, dict) or not isinstance(witness, dict):
        raise ValueError("task and witness must be objects")
    if set(task) - {"lag","multiplier","base","seeds","target"}:
        raise ValueError("unexpected task field")
    _no_floats(task, "task")
    _no_floats(witness)
    base = _bounded("base", task.get("base", 3))
    lag = _bounded("lag", task.get("lag"))
    m = _bounded("multiplier", task.get("multiplier"))
    if m == 0:
        raise ValueError("multiplier zero")
    if base ** (lag + 1) > MAX_WINDOWS:
        raise ValueError("oversized window space")
    seeds = task.get("seeds", DEFAULT_SEEDS if base == 3 else None)
    if not isinstance(seeds, list) or not seeds or len(seeds) > 8:
        raise ValueError("bad seeds")
    for s in seeds:
        if not isinstance(s, str) or not 1 <= len(s) <= 16:
            raise ValueError("bad seed")
        for ch in s:
            if ch not in "0123456789" or int(ch) >= base:
                raise ValueError("seed digit out of range")
    for key, want in (("version", VERSION), ("base", base), ("lag", lag),
                      ("multiplier", m), ("seeds", seeds)):
        got = witness.get(key)
        if got != want or type(got) is not type(want):
            raise ValueError(f"witness {key} does not match task")
    target = task.get("target")
    if target is not None and (not _is_int(target) or not 0 <= target < base):
        raise ValueError("bad target")
    return base, lag, m, seeds, target


def _state(big, base, m, first):
    c_prev = big // base
    return [big - base * c_prev, c_prev, big - m * first]


def _forced(word, base, m):
    """(open-cell state or None, left state, right state, half-open flag, closed flag)."""
    n = len(word)
    den = base ** n
    w = _value(word, base)
    first = int(word[0])
    a_num, z_num = base * m * w, base * m * (w + 1)
    floor_a, floor_z = a_num // den, z_num // den
    ceil_a, ceil_z = -((-a_num) // den), -((-z_num) // den)
    low, high = (floor_a, ceil_z - 1) if m > 0 else (floor_z, ceil_a - 1)
    left, right = _state(floor_a, base, m, first), _state(floor_z, base, m, first)
    if low != high:
        return None, left, right, False, False
    return (_state(low, base, m, first), left, right, floor_a == low,
            floor_a == low and floor_z == low)


def _check_forcing(base, lag, m, seeds, target, witness):
    if set(witness) != FORCING_KEYS:
        raise ValueError("forcing witness keys")
    t = witness["target"]
    if not _is_int(t) or not 0 <= t < base or (target is not None and t != target):
        raise ValueError("forcing target mismatch")
    if witness["boundary_loss"] != lag or not _is_int(witness["boundary_loss"]):
        raise ValueError("boundary loss must equal the lag")
    expected_statement = (f"for N >= {lag}: #{{1<=i<=N-{lag}: d_i({m}x) != {t}}} <= "
                          f"#{{1<=i<=N-{lag}: d_i..d_(i+{lag})(x) not in language}}; "
                          f"so T_{t}({m}x, N) <= D_N + {lag}")
    if witness["statement"] != expected_statement:
        raise ValueError("wrong inequality or direction")
    if witness["quantifiers"] != ("for every x in scope, every integer i >= 1 and every N >= lag; digits are "
                                   "ordinary fractional base-B digits d_i(y) = floor(B^i y) - B floor(B^(i-1) y)"):
        raise ValueError("wrong quantifiers")
    for key in ("quantifiers", "statement"):
        if not isinstance(witness[key], str) or not witness[key]:
            raise ValueError(f"missing {key}")
    for key in ("half_open_cell_forced", "closed_cell_forced"):
        if type(witness[key]) is not bool:
            raise ValueError(f"{key} must be boolean")
    entries = witness["language"]
    if not isinstance(entries, list):
        raise ValueError("language must be a list")
    windows = [e.get("window") if isinstance(e, dict) else None for e in entries]
    expected = _cyclic_windows(seeds, lag + 1)
    if windows != expected:
        raise ValueError("language differs from the cyclic windows of the seeds")
    closed = half = True
    for e in entries:
        if set(e) != {"window", "digit", "carries", "left_endpoint", "right_endpoint"}:
            raise ValueError("language entry keys")
        got, left, right, half_here, closed_here = _forced(e["window"], base, m)
        if got is None:
            raise ValueError(f"window {e['window']}: output not constant on its open cell")
        for key, want in (("left_endpoint", left), ("right_endpoint", right)):
            if e[key] != want or not all(_is_int(v) for v in e[key]):
                raise ValueError(f"window {e['window']}: {key} state {e[key]} != {want}")
        closed = closed and closed_here
        half = half and half_here
        digit, c_prev, c_cur = got
        if digit != t or e["digit"] != t or not _is_int(e["digit"]):
            raise ValueError(f"window {e['window']}: forced digit {digit}, claimed {e['digit']}")
        carries = e["carries"]
        if (not isinstance(carries, list) or len(carries) != 2
                or not all(_is_int(c) for c in carries) or carries != [c_prev, c_cur]):
            raise ValueError(f"window {e['window']}: carry states {carries} != {[c_prev, c_cur]}")
        if m * int(e["window"][0]) + c_cur - base * c_prev != t:
            raise ValueError("carry identity fails")
    if closed != witness["closed_cell_forced"] or half != witness["half_open_cell_forced"]:
        raise ValueError("endpoint flags are wrong")
    scope = "every real x" if half else "every irrational x"
    if witness["scope"] != scope:
        raise ValueError("scope does not match the endpoint states")
    return {"verified": "forcing", "base": base, "lag": lag, "multiplier": m, "target": t,
            "closed_cell_forced": closed, "half_open_cell_forced": half, "scope": scope,
            "language_size": len(expected), "boundary_loss": lag,
            "conclusion": (f"for {scope} and N >= {lag}: #(digits != {t} of {m}x in 1..N-{lag}) "
                           f"<= #(windows of x of length {lag + 1} starting in 1..N-{lag} "
                           "outside the language)")}


def _check_refutation(base, lag, m, seeds, target, witness):
    if set(witness) != REFUTATION_KEYS:
        raise ValueError("refutation witness keys")
    if witness["target"] != target or type(witness["target"]) is not type(target):
        raise ValueError("refutation target mismatch")
    points = witness["points"]
    if not isinstance(points, list) or not 1 <= len(points) <= 2:
        raise ValueError("refutation needs one or two points")
    lang = set(_cyclic_windows(seeds, lag + 1))
    digits = []
    for p in points:
        if not isinstance(p, dict) or set(p) != {"window", "u", "digit", "where"}:
            raise ValueError("point keys")
        word, u = p["window"], p["u"]
        if not isinstance(word, str) or word not in lang:
            raise ValueError("point window not in language")
        if (not isinstance(u, list) or len(u) != 2 or not all(_is_int(v) for v in u)
                or u[1] <= 0 or u[0].bit_length() > MAX_POINT_BITS
                or u[1].bit_length() > MAX_POINT_BITS):
            raise ValueError("point u must be [p, q] with q > 0")
        den = base ** len(word)
        w = _value(word, base)
        num, q = u
        if not (w * q < num * den < (w + 1) * q):
            raise ValueError("point not strictly inside the cell of its window")
        digit = (base * m * num) // q - base * ((m * num) // q)
        if p["where"] != ("breakpoint" if (base*m*num) % q == 0 else "interior"):
            raise ValueError("wrong point classification")
        if not _is_int(p["digit"]) or digit != p["digit"]:
            raise ValueError("point digit recomputation differs")
        digits.append(digit)
    if target is not None:
        if all(d == target for d in digits):
            raise ValueError("no point violates the target")
    elif len(points) != 2 or digits[0] == digits[1]:
        raise ValueError("refutation without target needs two different digits")
    return {"verified": "refutation", "digits": digits, "interior_points": True,
            "base": base, "lag": lag, "multiplier": m}


def verify(task, witness):
    """Return a summary dict for a valid witness; raise ValueError otherwise."""
    base, lag, m, seeds, target = _task_params(task, witness)
    kind = witness.get("kind")
    if kind == "forcing":
        return _check_forcing(base, lag, m, seeds, target, witness)
    if kind == "refutation":
        return _check_refutation(base, lag, m, seeds, target, witness)
    raise ValueError("unknown witness kind")


def _audit_exact_source():
    import ast
    from pathlib import Path
    for node in ast.walk(ast.parse(Path(__file__).read_bytes())):
        if isinstance(node,(ast.Assert,ast.Div)) or (
            isinstance(node,ast.Constant) and type(node.value).__name__ in ("float","complex")
        ) or (isinstance(node,ast.Call) and (
            getattr(node.func,"id","") in ("float","complex","eval","exec") or
            getattr(node.func,"attr","") in ("float","complex","from_float")
        )):
            raise ValueError("non-exact checker syntax")


_audit_exact_source()
