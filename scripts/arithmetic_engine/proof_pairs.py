"""Finite pair certificates for the odd logarithm terms 2/(m 3^m).

The stage has a chosen prime 5 <= p <= R. All counts here refer to
that prime, without requiring it to be the largest possible choice.
M = 2^k and the menu remain implicit even in the exact replay.
"""

from fractions import Fraction
from math import gcd, isqrt, lcm

VERSION = "proof_pairs/2"
FIELDS = ("R", "p", "b", "h", "k", "u", "v", "period")
LIMITS = (2**32, 2**32, 2**32, 2**32, 2**256, 97**192, 97**192)
MISSING = [
    "Uniform cancellation for all pairs and Gram/Markov are paper deductions.",
    "Selection, tail control and the Weyl limit require a separate proof.",
]


def _task(t):
    if type(t) is not dict or set(t) != set(FIELDS):
        raise ValueError("pair task fields")
    for key, cap in zip(FIELDS, LIMITS):
        if type(t[key]) is not int or not 1 <= t[key] <= cap:
            raise ValueError("pair task integer outside budget: " + key)
    if type(t["period"]) is not str or t["period"] not in ("pair", "common"):
        raise ValueError("period must be pair or common")
    return {key: t[key] for key in FIELDS}


def domain(spec):
    if type(spec) is not dict or set(spec) != {"tasks"}:
        raise ValueError("expected a list of pair tasks")
    rows = spec["tasks"]
    if type(rows) is not list or not 1 <= len(rows) <= 32:
        raise ValueError("expected 1 to 32 pair tasks")
    keys = [tuple(_task(t).values()) for t in rows]
    if len(set(keys)) != len(keys):
        raise ValueError("duplicate pair")
    return [dict(zip(FIELDS, key)) for key in sorted(keys)]


def _vp(n, p):
    value = 0
    while n % p == 0:
        n //= p
        value += 1
    return value


def _unit(n, b):
    while (g := gcd(n, b)) > 1:
        n //= g
    return n


def _factors(n):
    j = 2
    while j*j <= n:
        if j > 65536:
            raise ValueError("cofactor outside bounded trial division")
        if n % j == 0:
            yield j
            while n % j == 0:
                n //= j
        j += 1
    if n > 1:
        yield n


def _phi(n):
    for f in _factors(n):
        n -= n // f
    return n


def _small(R, p, b, h, k, u, v, a, w, order):
    """Compute both fractional heads directly, without the difference lemma."""
    power = p**(8*R)

    def head(t):
        s = _unit(t, b)
        den = power * s
        # M clears every b-smooth factor. Divide it out by inversion
        # modulo den, where both that factor and 3 are units.
        phi = (power // p) * (p-1) * _phi(s)
        mul = pow(b, pow(2, k, phi), den)
        num = 2*h * mul * pow(t // s, -1, den) * pow(3, -power*t, den)
        return Fraction(num % den, den)

    diff = head(u) - head(v)
    q = diff.denominator
    if q != p**a * w:
        raise ValueError("direct denominator mismatch")
    ow = _phi(w)
    for f in _factors(ow):
        while ow % f == 0 and pow(b, ow // f, w) == 1:
            ow //= f
    period = lcm(order, ow)
    shift = period // p
    return dict(numerator_mod_q=diff.numerator % q, denominator=q, order_w=ow,
                period=period, shift=shift, multiplier=pow(b, shift, q),
                unfinished=pow(2, k, period))


def _aggregate(R, p, B):
    # One input, base, frequency, dyadic interval and segment per event.
    intervals = 16 * (4**R - R*R)
    bases = (p-1) // 3
    events = intervals * bases * R**3
    gram = (1 + Fraction(B-1, p**(4*R))) / B
    union = events * R*R * gram
    coarse = Fraction(2800 * R**6 * 4**R, 25**R)
    if not union <= coarse < Fraction(1, 16):
        raise ValueError("stage budget")
    return dict(menu_size=B, intervals=intervals, bases=bases, inputs=R,
                frequencies=R, segments=R, events=events, normalization="M",
                gram=list(gram.as_integer_ratio()), union=list(union.as_integer_ratio()),
                coarse=list(coarse.as_integer_ratio()),
                quantifier="each fixed next choice", actual_deletions=1,
                simultaneous_next=False, scope="each fixed history and each fixed next choice")


def _second(task):
    """Actual second stage. [c,p,n] denotes c*p^n, never expanded."""
    R, p, b, h, k, u, v, _ = task.values()
    if v > 2**128:
        raise ValueError("second-stage entry exceeds 128-bit power cap")
    unit = _unit(u*v, b)
    primes = list(_factors(unit))
    if primes and primes[-1] > 2**32:
        raise ValueError("cofactor prime exceeds 32-bit replay cap")
    phi = _phi(unit)
    delta = pow(p, 8*R, phi) * (v-u) % phi
    w = unit // gcd(unit, 2*h*(v*pow(3, delta, unit)-u))
    d = p-1
    for f in _factors(p-1):
        while d % f == 0 and pow(b, d // f, p) == 1:
            d //= f
    residue = pow(b, d, p**9)-1
    if not residue:
        raise ValueError("lift exceeds bounded second-stage replay")
    e = _vp(residue, p)
    loss, freq = _vp(v-u, p), _vp(h, p)
    a = 8*R-loss-freq
    events = 16*((p-1) // 3)*R**3
    stage = dict(menu_size="1+floor((p^(2R)-1)/(6p(p-1)))",
                 events=[events, "4^R-R^2"], gram=[7, p, 2-2*R],
                 coarse=[2800*R**6, "4/25", R], normalization="M",
                 quantifier="each fixed next choice", actual_deletions=1,
                simultaneous_next=False, scope="each fixed history and each fixed next choice")
    return dict(kind="odd-log-pair-symbolic", version=VERSION, task=task,
                terms=[[u,p,8*R], [v,p,8*R]], difference_vp=loss, frequency_vp=freq,
                a=a, w=w, q=[w,p,a], unit_primes=primes, order_p=d, lift=e,
                order_pa=[d,p,a-e], order_w_max=w, dominant_prime=p,
                period_max=[d*w,p,a-e], shift_rule="lcm(order_pa,order_w)/p",
                shift_max=[d*w,p,a-e-1], unfinished_lt=[d*w,p,a-e],
                inner_product_max=[1,p,-4*R], exact=None, stage=stage)


def _build(task):
    R, p, b, h, k, u, v, mode = task.values()
    if not (32 <= R <= 96 or R == 2**32):
        raise ValueError("supported R is 32..96 or 2^32")
    if not 5 <= p <= R or any(p % i == 0 for i in range(2, isqrt(p)+1)):
        raise ValueError("need R >= 32 and a prime in [5,R]")
    if b % p == 0:
        raise ValueError("base shares the active prime")
    if b % 3 or b >= p or h > R:
        raise ValueError("require 3 dividing b, b < p and h <= R")
    if k < 16*R*R or k.bit_length() > 4+2*R:
        raise ValueError("interval outside stage")
    if mode != "pair":
        raise ValueError("no common period budget proved across the menu")
    step = 6*p*(p-1)
    if gcd(u*v, 6*p) != 1:
        raise ValueError("nonunit menu cofactor")
    if not u < v or (u-1) % step or (v-1) % step:
        raise ValueError("need two ordered distinct menu entries")
    if R == 2**32:
        return _second(task)
    if v > p**(2*R):
        raise ValueError("entry above menu endpoint")
    B = 1 + (p**(2*R)-1) // step
    power = p**(8*R)
    loss, freq = _vp(v-u, p), _vp(h, p)
    a = 8*R - loss - freq
    # First remove all base factors. The bracket then loses a unit
    # 3^(p^(8R) u), leaving an exponent difference modulo the cofactor.
    unit = _unit(u*v, b)
    bracket = v * pow(3, power*(v-u), unit) - u
    w = unit // gcd(unit, 2*h*bracket)
    d = next(j for j in range(1, p) if pow(b, j, p) == 1)
    e = _vp(b**d-1, p)
    order = d * p**(a-e)
    cap = order*w
    if not (5*R < a <= 8*R and a-e > 4*R and cap <= p**(12*R)):
        raise ValueError("dominance or period bound")
    exact = None
    if R <= 40 and unit <= 16_000_000:
        exact = _small(R, p, b, h, k, u, v, a, w, order)
    return dict(kind="odd-log-pair", version=VERSION, task=task,
                terms=[power*u, power*v], difference_vp=loss, frequency_vp=freq,
                a=a, w=w, q=p**a*w, order_p=d, lift=e, order_pa=order,
                order_w_max=w, dominant_prime=p, period_max=cap,
                shift_rule="lcm(order_pa,order_w)/p", shift_max=cap // p,
                unfinished_max=cap-1, inner_product_max=[1, p**(4*R)],
                exact=exact, stage=_aggregate(R, p, B))


def evaluate(task):
    try:
        witness = _build(_task(task))
    except ValueError as exc:
        return dict(status="rejected", reason=str(exc), witness=None,
                    metrics={}, missing=[str(exc)])
    metrics = {field: witness[field] for field in ("a", "w", "period_max", "stage")}
    metrics["direct_replay"] = witness["exact"] is not None
    return dict(status="certified", witness=witness, metrics=metrics,
                reason="Pair-specific cancellation and finite stage bounds",
                missing=MISSING.copy())
