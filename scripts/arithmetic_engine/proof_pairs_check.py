"""Independent, exact replay of one odd-logarithm pair and its stage bounds.

No search imports. For small pairs reduce the original numerator over a
common denominator, prove minimal orders by prime-divisor tests, and check
the shift by CRT. Larger pairs use the odd-prime lifting lemma and the
bound ord_w(b) <= w. Neither branch constructs 2^k or lists the menu.
"""

from math import gcd, isqrt

VERSION = "proof_pairs_check/2"


def _require(condition, message):
    if not condition:
        raise ValueError(message)


def _equal(actual, expected, name):
    """Strict JSON including nested metadata. Never accept True for 1."""
    _require(type(actual) is type(expected), name)
    if type(expected) is dict:
        _require(actual.keys() == expected.keys(), name)
        for key, value in expected.items():
            _equal(actual[key], value, name + "." + key)
    elif type(expected) is list:
        _require(len(actual) == len(expected), name)
        for item, value in zip(actual, expected):
            _equal(item, value, name)
    else:
        _require(actual == expected, name)


def _prime(n):
    return (type(n) is int and 2 <= n <= 2**32 and
            all(n % j for j in range(2, isqrt(n)+1)))


def _parameters(task):
    keys = ("R", "p", "b", "h", "k", "u", "v")
    _require(type(task) is dict and set(task) == {*keys, "period"}, "task fields")
    _require(all(type(task[key]) is int for key in keys), "integer task fields")
    R, p, b, h, k, u, v = (task[key] for key in keys)
    _require((32 <= R <= 96 or R == 2**32) and 5 <= p <= R and _prime(p),
             "stage and prime")
    _require(3 <= b < p and b % 3 == 0 and 1 <= h <= R, "base or frequency")
    _require(16*R**2 <= k <= 2**256 and (R == 2**32 or k < 16 << (2*R)), "dyadic interval")
    _require(type(task["period"]) is str and task["period"] == "pair", "period scope")
    _require(1 <= u < v <= (2**128 if R == 2**32 else p**(2*R)), "menu range")
    stride = 6*p*(p-1)
    _require(u % stride == v % stride == 1 and gcd(u*v, 6*p) == 1, "menu progression")
    # M >= p^(16R) clears each 3^m and the entire b-smooth part of uv.
    _require(p.bit_length() * 16*R <= k, "initial cut")
    return R, p, b, h, k, u, v


def _valuation(n, p):
    power, exponent = p, 0
    while power <= n and n % power == 0:
        exponent += 1
        power *= p
    return exponent


def _minimal_order(b, n, modulus):
    _require(type(n) is int and 1 <= n <= modulus, "order range")
    _require(pow(b, n, modulus) == 1 % modulus, "order congruence")
    remaining = n
    factor = 2
    while remaining > 1:
        if factor*factor > remaining:
            factor = remaining
        if remaining % factor == 0:
            _require(pow(b, n // factor, modulus) != 1, "nonminimal order")
            while remaining % factor == 0:
                remaining //= factor
        factor += 1


def _direct(row, b, h, k, p, power, u, v, pa, w, order):
    _require(type(row) is dict and "order_w" in row, "missing direct replay")
    ow = row["order_w"]
    _minimal_order(b, ow, w)
    P = order * (ow // gcd(order, ow))
    shift = P // p
    # The numerator of 2h b^M (v 3^mv - u 3^mu) over power*uv*3^(mu+mv).
    # Factor out 3^mu, cancel 3^mv, then reduce the residue over D.
    D = power*u*v
    smooth = gcd(D, pow(b, D.bit_length(), D))
    D //= smooth
    bracket = 2*h*(v*pow(3, power*(v-u), D) - u)
    common = gcd(D, bracket)
    q = D // common
    _require(q == pa*w and gcd(q, b) == 1, "actual reduced denominator")
    A = (bracket // common * pow(3, -power*v, q) * pow(smooth, -1, q)
         * pow(b, pow(2, k, P), q)) % q
    _require(gcd(A, q) == 1, "reduced numerator")
    mul = pow(b, shift, q)
    _require(pow(mul, p, q) == 1 and (mul-1) % w == 0 and
             (mul-1) % (pa // p) == 0 and (mul-1) % pa != 0, "CRT shift")
    return dict(numerator_mod_q=A, denominator=q, order_w=ow,
                period=P, shift=shift, multiplier=mul, unfinished=pow(2, k, P))


def _ratio(x, y):
    g = gcd(x, y)
    return [x // g, y // g]


def _bounds(R, p):
    stride = 6*p*(p-1)
    B = (p**(2*R) + stride - 1) // stride
    _require(6*B >= p**(2*R-2), "menu lower bound")
    length = 16*((1 << R)**2 - R**2)
    nb = len(range(3, p, 3))
    count = length * nb * R * R * R
    _require(count <= 16 * 4**R * R**4, "event budget")
    # Diagonal contributes 1/B. Each of B-1 other terms costs at most
    # 1/p^(4R) before division by B. Every segment is normalized by M.
    C = p**(4*R)
    num, den = C+B-1, C*B
    _require(num * p**(2*R-2) <= 7*den and
             7 * 25**R <= 175 * p**(2*R-2), "Gram bound")
    gross = 2800 * R**6 * 4**R
    _require(num * count * R**2 * 25**R <= gross * den and
             16*gross < 25**R and 4*(R+1)**6 < 25*R**6, "union estimate")
    return dict(menu_size=B, intervals=length, bases=nb, inputs=R, frequencies=R,
                segments=R, events=count, normalization="M", gram=_ratio(num, den),
                union=_ratio(num * count * R**2, den), coarse=_ratio(gross, 25**R),
                quantifier="each fixed next choice", actual_deletions=1,
                simultaneous_next=False, scope="each fixed history and each fixed next choice")


def _second(task, witness, R, p, b, h, u, v):
    """Replay exponents only. All products expanded below have bounded size."""
    uv = u*v
    unit = uv // gcd(uv, pow(b, uv.bit_length(), uv))
    primes = witness.get("unit_primes")
    _require(type(primes) is list and len(primes) <= unit.bit_length(), "prime support")
    rest, phi, last = unit, 1, 1
    for f in primes:
        _require(type(f) is int and last < f and rest % f == 0 and _prime(f), "prime factor")
        last = f
        rest //= f
        phi *= f-1
        while rest % f == 0:
            rest //= f
            phi *= f
    _require(rest == 1, "incomplete factorization")
    m = pow(p, 8*R, phi)
    num = 2*h*(v*pow(3, -m*u, unit)-u*pow(3, -m*v, unit))
    w = unit // gcd(unit, num)
    d, e = witness.get("order_p"), witness.get("lift")
    _minimal_order(b, d, p)
    _require(type(e) is int and 1 <= e <= 8 and e < p and
             pow(b, d, p**e) == 1 and pow(b, d, p**(e+1)) != 1, "lift")
    loss, freq = _valuation(v-u, p), _valuation(h, p)
    a = 8*R - loss - freq
    # The stride implies (p-1) divides v-u, giving the bracket valuation.
    # Compare exponents via bit lengths. w <= uv <= 2^256 < p^(4R).
    _require(v.bit_length() <= 2*R and loss < 2*R and freq < R and
             4*R < a-e < 8*R and w.bit_length() <= 4*R and gcd(w, b*p) == 1,
             "symbolic dominance")
    # 1/B <= 6*p^(2-2R), by p^(2R)-1 >= (p-1)*p^(2R-1).
    # The other Gram contribution is <= p^(-4R). The coarse union
    # estimate decreases for R >= 32 by the consecutive-term ratio.
    count = ((p-1) // 3) * R * R * R
    _require(count <= R**4 and 16*2800*32**6*4**32 < 25**32 and
             4*33**6 < 25*32**6, "symbolic event bound")
    stage = dict(menu_size="1+floor((p^(2R)-1)/(6p(p-1)))",
                 events=[16*count, "4^R-R^2"], gram=[7, p, 2-2*R],
                 coarse=[2800*R**6, "4/25", R], normalization="M",
                 quantifier="each fixed next choice", actual_deletions=1,
                simultaneous_next=False, scope="each fixed history and each fixed next choice")
    expected = dict(kind="odd-log-pair-symbolic", version="proof_pairs/2", task=task,
                    terms=[[u,p,8*R], [v,p,8*R]], difference_vp=loss, frequency_vp=freq,
                    a=a, w=w, q=[w,p,a], unit_primes=primes, order_p=d, lift=e,
                    order_pa=[d,p,a-e], order_w_max=w, dominant_prime=p,
                    period_max=[d*w,p,a-e], shift_rule="lcm(order_pa,order_w)/p",
                    shift_max=[d*w,p,a-e-1], unfinished_lt=[d*w,p,a-e],
                    inner_product_max=[1,p,-4*R], exact=None, stage=stage)
    _equal(witness, expected, "symbolic pair")
    return dict(status="verified", evidence="Finite certificate", a=a, w=w,
                period_max=expected["period_max"], direct_replay=False, stage=stage,
                scope="Second-stage pair. Triples denote coefficient times base to exponent.",
                missing=["Uniform inequalities, selection and the limit remain paper deductions."])


def verify(task, witness):
    R, p, b, h, k, u, v = _parameters(task)
    _require(type(witness) is dict, "pair witness")
    if R == 2**32:
        return _second(task, witness, R, p, b, h, u, v)
    power = p**(8*R)
    mu, mv = power*u, power*v
    # Euler's theorem gives equal powers of three modulo power.
    _require((mv-mu) % ((p-1)*(power // p)) == 0, "exponent congruence")
    loss = _valuation(v-u, p)
    frequency = _valuation(h, p)
    a = 8*R - loss - frequency
    _require(loss < 2*R and frequency < R and 5*R < a <= 8*R, "valuation loss")
    # Independently combine both fractional terms modulo uv. Saturate
    # every factor of b without extracting primes or expanding b^M.
    uv = u*v
    residue = 2*h*(v*pow(3, -mu, uv) - u*pow(3, -mv, uv))
    saturation = pow(b, uv.bit_length(), uv)
    w = uv // gcd(uv, residue * saturation)
    _require(gcd(w, b*p) == 1 and w <= p**(4*R), "cofactor")
    d = witness.get("order_p")
    _minimal_order(b, d, p)
    _require((p-1) % d == 0, "order mod p")
    e = _valuation(b**d - 1, p)
    _require(1 <= e < p and a-e > 4*R, "order lift")
    # ord_w <= w < p^(a-e), hence P/p retains all of ord_w.
    # Odd-prime lifting gives v_p(b^(P/p)-1) = a-1.
    pa = p**a
    order = d * p**(a-e)
    cap = order*w
    _require(w < p**(a-e) and cap <= p**(12*R), "dominance and period bound")
    exact = None
    if R <= 40 and uv // gcd(uv, saturation) <= 16_000_000:
        exact = _direct(witness.get("exact"), b, h, k, p, power, u, v, pa, w, order)
        _require(exact["unfinished"] < exact["period"] <= cap, "unfinished period")
    stage = _bounds(R, p)
    expected = dict(kind="odd-log-pair", version="proof_pairs/2", task=task,
                    terms=[mu, mv], difference_vp=loss, frequency_vp=frequency,
                    a=a, w=w, q=pa*w, order_p=d, lift=e, order_pa=order,
                    order_w_max=w, dominant_prime=p, period_max=cap,
                    shift_rule="lcm(order_pa,order_w)/p", shift_max=cap // p,
                    unfinished_max=cap-1, inner_product_max=[1, p**(4*R)],
                    exact=exact, stage=stage)
    _equal(witness, expected, "pair")
    return dict(status="verified", evidence="Finite certificate", a=a, w=w,
                period_max=cap, direct_replay=exact is not None, stage=stage,
                scope="One pair at the specified cut. Stage estimates use uniform paper lemmas.",
                missing=["Selection, tails and the limiting normality argument remain separate."])
