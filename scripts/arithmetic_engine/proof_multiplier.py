"""Bounded multiplier discovery for windows of a periodic digit language.

Version ``proof_multiplier/1``.  Standard library only, exact integers and
``fractions.Fraction``; no floating point, no division operator.

Mathematics.  Fix a base ``B`` >= 2, a nonzero integer multiplier ``m`` and a
lag ``L`` >= 1.  For real ``x`` and ``i`` >= 1 put
``d_i(x) = floor(B^i x) - B floor(B^(i-1) x)`` and ``u = frac(B^(i-1) x)``.  Then
exactly (all real ``x``, all ``i`` >= 1)

    d_i(m x) = floor(B m u) - B floor(m u) = m d_i + c_cur - B c_prev,
    c_prev = floor(m u),   c_cur = floor(m frac(B^i x)) = floor(B m u) - m d_i.

For every real ``x`` the window ``w = d_i ... d_(i+L)`` occurs exactly when
``u`` lies in the half-open cell ``[W, W+1) / B^(L+1)`` (``W`` the integer
value of ``w``; ordinary expansions never end in B-1 forever); for irrational
``x`` the point ``u`` lies in the open cell.  Certification uses the open cell
(scope: every irrational x).  Both endpoint carry states are kept in the
witness, with flags saying whether the half-open cell (scope: every real x)
and the closed cell are also forced.  If every window of the language forces
one output digit ``t`` on its cell then, for every x in scope and N >= L,

    #{1 <= i <= N-L : d_i(m x) != t} <= #{1 <= i <= N-L : window_i(x) not in language}.

The producer finds the output set by enumerating the breakpoints of
``floor(B m u)`` in the cell and sampling endpoints, breakpoints and midpoints.
The separate checker (``proof_multiplier_check``) uses a different criterion
(monotonicity: on the open cell the floor is constant iff its one-sided
limits at the two ends agree).
"""

from fractions import Fraction

VERSION = "proof_multiplier/1"
SOURCE = "work/scripts/arithmetic_engine/proof_multiplier.py"
MAX_TASKS = 64
MAX_LAG = 8
MAX_ABS_MULTIPLIER = 729
MAX_WINDOWS = 59049          # B^(L+1) bound for the full window scan
MAX_SEEDS = 8
MAX_SEED_LENGTH = 16
DEFAULT_SEEDS = ("0022", "1")
TASK_KEYS = {"lag", "multiplier", "base", "seeds", "target"}
SPEC_KEYS = {"lag", "lags", "multipliers", "base", "seeds", "target"}
QUANTIFIERS = ("for every x in scope, every integer i >= 1 and every N >= lag; digits are "
               "ordinary fractional base-B digits d_i(y) = floor(B^i y) - B floor(B^(i-1) y)")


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
    if "lag" not in task or "multiplier" not in task:
        raise ValueError("task needs lag and multiplier")
    base = _int(task.get("base", 3), "base", 2, 10)
    lag = _int(task["lag"], "lag", 1, MAX_LAG)
    m = _int(task["multiplier"], "multiplier", -MAX_ABS_MULTIPLIER, MAX_ABS_MULTIPLIER)
    if m == 0:
        raise ValueError("multiplier must be nonzero")
    if base ** (lag + 1) > MAX_WINDOWS:
        raise ValueError(f"base^(lag+1) = {base ** (lag + 1)} exceeds {MAX_WINDOWS}")
    if "seeds" in task:
        seeds = task["seeds"]
    elif base == 3:
        seeds = list(DEFAULT_SEEDS)
    else:
        raise ValueError("seeds are required when base != 3")
    if not isinstance(seeds, list) or not 1 <= len(seeds) <= MAX_SEEDS:
        raise ValueError(f"seeds must be a list of 1..{MAX_SEEDS} digit strings")
    for s in seeds:
        if (not isinstance(s, str) or not 1 <= len(s) <= MAX_SEED_LENGTH
                or any(ch not in "0123456789" or int(ch) >= base for ch in s)):
            raise ValueError(f"bad seed {s!r}: digit string of length 1..{MAX_SEED_LENGTH}")
    target = task.get("target")
    if target is not None:
        _int(target, "target", 0, base - 1)
    return base, lag, m, list(seeds), target


def domain(spec):
    """Deterministic task list: sorted by (lag, multiplier); at most 64 tasks."""
    if not isinstance(spec, dict):
        raise ValueError("spec must be a JSON object")
    extra = set(spec) - SPEC_KEYS
    if extra:
        raise ValueError(f"unknown spec keys {sorted(extra)}")
    if ("lag" in spec) == ("lags" in spec):
        raise ValueError("spec needs exactly one of lag, lags")
    lags = [spec["lag"]] if "lag" in spec else spec["lags"]
    mults = spec.get("multipliers")
    if not isinstance(lags, list) or not isinstance(mults, list) or not lags or not mults:
        raise ValueError("lags and multipliers must be nonempty lists")
    if len(lags) > MAX_TASKS or len(mults) > MAX_TASKS:
        raise ValueError("too many lags or multipliers")
    lags = sorted(set(_int(v, "lag", 1, MAX_LAG) for v in lags))
    mults = sorted(set(_int(v, "multiplier", -MAX_ABS_MULTIPLIER, MAX_ABS_MULTIPLIER)
                       for v in mults) - {0})
    if len(lags) * len(mults) > MAX_TASKS:
        raise ValueError(f"spec yields {len(lags) * len(mults)} tasks, limit {MAX_TASKS}")
    shared = {k: spec[k] for k in ("base", "seeds", "target") if k in spec}
    for lag in lags:
        _normalize(dict(shared, lag=lag, multiplier=1))
    tasks = []
    for lag in lags:
        for m in mults:
            task = {"lag": lag, "multiplier": m}
            task.update(shared)
            base, _, _, seeds, target = _normalize(task)
            canonical = {"lag":lag, "multiplier":m}
            if base != 3:
                canonical["base"] = base
            if base != 3 or sorted(set(seeds)) != sorted(DEFAULT_SEEDS):
                canonical["seeds"] = sorted(set(seeds))
            if target is not None:
                canonical["target"] = target
            tasks.append(canonical)
    return tasks


def language(seeds, lag):
    """Sorted cyclic windows of length lag+1 of the periodic seed words."""
    out = set()
    for s in seeds:
        rep = s * (lag // len(s) + 2)
        for j in range(len(s)):
            out.add(rep[j:j + lag + 1])
    return sorted(out)


def _digits_value(word, base):
    value = 0
    for ch in word:
        value = value * base + int(ch)
    return value


def _state(u, base, m, first):
    big = (base * m * u.numerator) // u.denominator
    c_prev = (m * u.numerator) // u.denominator
    return big - base * c_prev, c_prev, big - m * first


def scan_window(word, base, m):
    """Right endpoint uses the frozen first digit for its formal carry. States for ``word`` (both endpoints kept)."""
    n = len(word)
    width = base ** n
    w_val = _digits_value(word, base)
    lo, hi = Fraction(w_val, width), Fraction(w_val + 1, width)
    scale = base * abs(m)
    k_lo = -((-scale * w_val) // width)          # ceil
    k_hi = (scale * (w_val + 1)) // width        # floor
    points = {lo, hi}
    points.update(Fraction(k, scale) for k in range(k_lo, k_hi + 1))
    ordered = sorted(points)
    samples = [(p, "endpoint" if p in (lo, hi) else "breakpoint") for p in ordered]
    samples += [((a + b) * Fraction(1, 2), "interior") for a, b in zip(ordered, ordered[1:])]
    first = int(word[0])
    states = []
    for u, where in sorted(samples):
        digit, c_prev, c_cur = _state(u, base, m, first)
        states.append({"u": u, "where": where, "digit": digit, "carries": (c_prev, c_cur)})
    return {"window": word, "lo": lo, "hi": hi, "states": states,
            "breakpoints": k_hi - k_lo + 1,
            "digits": sorted({s["digit"] for s in states}),
            "half_open_digits": sorted({s["digit"] for s in states if s["u"] != hi}),
            "open_digits": sorted({s["digit"] for s in states if s["u"] not in (lo, hi)})}


def seed_image(seed, base, m):
    """Exact digits of frac(m * 0.(seed)) over one period, by integer arithmetic."""
    p = len(seed)
    modulus = base ** p - 1
    r = (m * _digits_value(seed, base)) % modulus
    digits = []
    for _ in range(p):
        digits.append(str(r // base ** (p - 1 - len(digits)) % base))
    return "".join(digits)


def _point(scan, state):
    return {"window": scan["window"], "u": [state["u"].numerator, state["u"].denominator],
            "digit": state["digit"], "where": state["where"]}


def _pick(scan, avoid):
    """An interior state (never a cell endpoint) whose digit is not in ``avoid``."""
    for where in ("interior", "breakpoint"):
        for st in scan["states"]:
            if st["where"] == where and st["digit"] not in avoid:
                return st
    return None


def _missing(base, target, m):
    gap = ("upper estimate on #{i <= N-L : window_i(x) not in language} for a named constant "
           "(the open step; this certificate only converts digits of m*x into windows of x)")
    if base == 3 and target == 1:
        return [gap, "transfer is lower-bound only: GF-568 (odd_bound) applied to m*x needs "
                f"x^2 = a x + b with integers a,b; then (m x)^2 = ({m}a)(m x) + {m * m}b"]
    if base == 3 and target in (0, 2):
        which = "larger" if target == 0 else "smaller"
        return [gap, f"GF-512 needs m*x the {which} irrational root with integral trace and product; "
                     "a negative multiplier reverses the root order"]
    return [gap, "no arithmetic transfer wired for this base and target"]


def evaluate(task):
    try:
        base, lag, m, seeds, target = _normalize(task)
    except ValueError as exc:
        return {"status": "rejected", "reason": f"invalid task: {exc}", "witness": None,
                "metrics": {}, "missing": []}
    lang = language(seeds, lag)
    scans = {w: scan_window(w, base, m) for w in lang}
    images = {s: seed_image(s, base, m) for s in seeds}
    # Full window scan: maximal forced language (half-open cells) for each digit.
    forced = [0] * base
    breakpoints = 0
    total = base ** (lag + 1)
    for v in range(total):
        word = "".join(str(v // base ** (lag - j) % base) for j in range(lag + 1))
        sc = scans.get(word) or scan_window(word, base, m)
        breakpoints += sc["breakpoints"]
        if len(sc["open_digits"]) == 1:
            forced[sc["open_digits"][0]] += 1
    lang_forced = {w: sc["open_digits"][0] for w, sc in scans.items()
                   if len(sc["open_digits"]) == 1}
    candidates = [target] if target is not None else list(range(base))
    best = max(candidates, key=lambda t: (sum(1 for d in lang_forced.values() if d == t), -t))
    defects = sorted(w for w in lang if lang_forced.get(w) != best)
    closed_ok = all(len(scans[w]["digits"]) == 1 for w in lang)
    half_ok = all(len(scans[w]["half_open_digits"]) == 1 for w in lang)
    scope = "every real x" if half_ok else "every irrational x"
    metrics = {
        "version": VERSION, "base": base, "lag": lag, "multiplier": m,
        "language_size": len(lang), "windows_scanned": total,
        "breakpoints_examined": breakpoints, "forced_windows_by_digit": forced,
        "best_target": best, "language_defects_for_best_target": defects,
        "half_open_cell_forced": half_ok, "closed_cell_forced": closed_ok,
        "scope": scope, "seed_images": images,
        "budget": {"max_windows": MAX_WINDOWS, "max_abs_multiplier": MAX_ABS_MULTIPLIER,
                   "max_lag": MAX_LAG, "max_tasks_per_spec": MAX_TASKS,
                   "cells": "open (W, W+1)/B^n; both endpoint carry states recorded"},
    }
    if not defects:
        entries = []
        for w in lang:
            sts = scans[w]["states"]
            left, mid, right = sts[0], sts[1], sts[-1]
            entries.append({"window": w, "digit": best, "carries": list(mid["carries"]),
                            "left_endpoint": [left["digit"], *left["carries"]],
                            "right_endpoint": [right["digit"], *right["carries"]]})
        witness = {
            "kind": "forcing", "version": VERSION, "base": base, "lag": lag,
            "multiplier": m, "target": best, "seeds": seeds, "language": entries,
            "scope": scope, "half_open_cell_forced": half_ok, "closed_cell_forced": closed_ok,
            "quantifiers": QUANTIFIERS,
            "statement": (f"for N >= {lag}: #{{1<=i<=N-{lag}: d_i({m}x) != {best}}} <= "
                          f"#{{1<=i<=N-{lag}: d_i..d_(i+{lag})(x) not in language}}; "
                          f"so T_{best}({m}x, N) <= D_N + {lag}"),
            "boundary_loss": lag,
        }
        note = "" if closed_ok else f"; scope {scope}, an endpoint carry state differs"
        return {"status": "certified",
                "reason": f"every language window forces digit {best} of {m}x on its cell" + note,
                "witness": witness, "metrics": metrics, "missing": _missing(base, best, m)}
    # Refutation: interior points whose digits rule out every candidate target.
    if target is not None:
        w = defects[0]
        points = [_point(scans[w], _pick(scans[w], {target}))]
    else:
        multi = [w for w in lang if len(scans[w]["open_digits"]) > 1]
        if multi:
            sc = scans[multi[0]]
            first = _pick(sc, set())
            points = [_point(sc, first), _point(sc, _pick(sc, {first["digit"]}))]
        else:
            a, b = lang[0], next(w for w in lang if lang_forced[w] != lang_forced[lang[0]])
            points = [_point(scans[a], _pick(scans[a], set())),
                      _point(scans[b], _pick(scans[b], set()))]
    witness = {"kind": "refutation", "version": VERSION, "base": base, "lag": lag,
               "multiplier": m, "target": target, "seeds": seeds, "points": points}
    return {"status": "rejected",
            "reason": (("no common digit" if target is None else f"requested digit {target} is not forced")
                       + f" on the {len(lang)} language windows; "
                       f"first defect {defects[0]}"),
            "witness": witness, "metrics": metrics, "missing": []}
