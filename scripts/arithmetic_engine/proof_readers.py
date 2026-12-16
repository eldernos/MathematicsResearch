"""Exact, finite readers for a mixed Pell edge and an initialized Euler square."""

VERSION = "readers/2"


def _valid(task):
    if type(task) is not dict or type(task.get("kind")) is not str or type(task.get("n")) is not int:
        return False
    if task["kind"] == "pell":
        return set(task) == {"kind", "n"} and 1 <= task["n"] <= 11000
    return (task["kind"] == "euler" and set(task) == {"kind", "k", "n"}
            and type(task["k"]) is int and 128 <= task["k"] <= 13500
            and 1 <= task["n"] <= 130000)


def domain(spec):
    if (type(spec) is not dict or not spec or set(spec) - {"pell", "euler"}
            or any(type(axis) is not list for axis in spec.values())
            or not 1 <= sum(map(len, spec.values())) <= 32):
        raise ValueError("expected 1 to 32 Pell indices or Euler [k,n] pairs")
    tasks = [dict(kind="pell", n=n) for n in spec.get("pell", [])]
    for pair in spec.get("euler", []):
        if type(pair) is not list or len(pair) != 2:
            raise ValueError("expected an Euler [k,n] pair")
        tasks.append(dict(kind="euler", k=pair[0], n=pair[1]))
    if not all(map(_valid, tasks)):
        raise ValueError("invalid reader index")
    unique = {(t["kind"], t.get("k", 0), t["n"]): t for t in tasks}
    return [unique[key] for key in sorted(unique)]


def _reject(reason, **metrics):
    return dict(status="rejected", witness=None, reason=reason, metrics=metrics, missing=[])


def _lift(M, H, j, s):
    """Compute the canonical CRT lift of a selected start, including its quotient."""
    F, R = divmod(s*H, M)
    B = H//3
    a = 9*R*R % M
    b = 9*s*s // M
    Q, t = divmod(8*M*(9*s*s+a), B)
    V = a + M*t
    K = Q + 9*B*b
    G = K//2
    return dict(j=j, s=hex(s), M=hex(M), H=hex(H), F=hex(F), R=hex(R),
                T=hex(27*s*s), a=hex(a), y=hex((-9*s*s) % B), b=hex(b),
                Q=hex(Q), t=hex(t), V=hex(V), K=hex(K), G=hex(G), kappa=K % 2,
                remainder=hex(3*V + M*H*(1-V % 2)), parity=[F % 2, G % 2])


def _pell(n):
    if n % 12 != 11:
        return _reject("mixed start must be 11 modulo 12")
    p, q = 1, 0
    for _ in range(n):
        p, q = p+2*q, p+q
    M, H = p*q, p*p + 2*q*q
    lo, hi = 0, M.bit_length()
    while lo+1 < hi:
        mid = (lo+hi)//2
        if 3**mid <= M:
            lo = mid
        else:
            hi = mid
    j, s = lo, 3**lo
    if not (81*s**5 <= M**5 and M**50 < 3**41*s**50):
        return _reject("outside the half-open mixed subclock", j=j)
    m, J = 2*M*H, 2*H*H-1
    T = 27*s*s
    L, A = 3*m+J, 8*m+3*J
    if not (T <= m < 3*T and (3*T)**8 * 3**6 <= L**8 < (3*T)**8 * 3**7):
        return _reject("missing length-one transition to a selected start", j=j)
    if not 27*(3*T)**2 <= 2*L*A < 81*(3*T)**2:
        return _reject("right endpoint fails the double update", j=j)
    left = _lift(M, H, j, s)
    right = _lift(L, A, 2*j+4, 3*T)
    digit = int(right["F"], 16) - 3*int(left["G"], 16)
    signs = [1-2*left["parity"][1], 1-2*right["parity"][0]]
    edge = dict(cut=2*j+3, signs=signs, sign=signs[0]*signs[1], trit_2sqrt2=digit)
    return dict(status="certified", witness=dict(left=left, right=right, edge=edge),
                reason="two canonical lifts at one absolute mixed edge", metrics=dict(edge, signs=signs[:]),
                missing=["an upper estimate on the signed sum or arbitrarily late flips"])


def _words(k, J):
    # The displacement from J/2 has sign (-1)^k and magnitude in (7/54, 4/27).
    return (("010", "122"), ("212", "100"))[k % 2][J % 2], ("021", "201")[k % 2]


def _euler(k, n):
    P0, D0, P, D = 1, 1, 3, 1
    for i in range(1, k):
        P0, P = P, (4*i+2)*P+P0
        D0, D = D, (4*i+2)*D+D0
    q = 3**n
    square, den = q*q, D*D
    if not 137*k*den <= 500*square <= 142*k*den:
        return _reject("outside the prescribed square scale", eligible=False)
    J, rem = divmod(2*square*P, D)
    if 2*rem > D:
        J += 1
        rem -= D
    if 100*abs(rem) > D:
        return _reject("initialized square misses the half-integer window", eligible=True)
    b = (q*P+D//2) % D - D//2
    e, twice = _words(k, J)
    readings = dict(e=e, twice_e=twice, first_e=2*n+1+e.index("1"),
                    first_twice_e=2*n+1+twice.index("1"))
    w = dict(k=k, n=n, seed=[[1, 1], [3, 1]], P=hex(P), D=hex(D),
             previous=[hex(P0), hex(D0)], J=hex(J), residual=hex(rem),
             centered=hex(b), readings=readings)
    return dict(status="certified", witness=w, reason="initialized square and first middle trits",
                metrics=dict(eligible=True, J_parity=J % 2, **readings),
                missing=["infinitely many successes at the prescribed powers"])


def evaluate(task):
    if not _valid(task):
        return _reject("invalid reader task")
    if task["kind"] == "pell":
        return _pell(task["n"])
    return _euler(task["k"], task["n"])
