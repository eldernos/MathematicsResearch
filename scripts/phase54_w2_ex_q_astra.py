"""Replay Phase 54 Wave II Fourier rows, including the existing Lean mesh convention."""

import ast
import json
import sys
from fractions import Fraction as Q
from functools import cache
from hashlib import sha256
from math import factorial, isqrt
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT.joinpath("notes", "phase54", "manifests", "q-jensen-shell-hail-spec.json")
P = 10**12
S = 10**10
PI = Q(3141592653589793, 10**15)
PI_HI = PI + Q(1, 10**15)
EPS = Q(1, 10**6)
TRIG = Q(100, P)


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def ipow(base, exponent):
    check(type(exponent) is int and exponent >= 0, "power exponent")
    return pow(base, exponent)


def audit(tree):
    allowed = {"ast": None, "json": None, "sys": None, "fractions": {"Fraction"},
               "functools": {"cache"}, "hashlib": {"sha256"}, "math": {"factorial", "isqrt"},
               "pathlib": {"Path"}}
    forbidden = {"float", "complex", "eval", "exec", "compile", "__import__", "__debug__",
                 "__truediv__", "__rtruediv__", "__pow__", "__rpow__", "round", "getattr",
                 "globals", "locals", "builtins", "__builtins__", "setattr", "delattr"}
    power_calls = []
    for n in ast.walk(tree):
        check(not isinstance(n, (ast.Div, ast.Assert)), "division or assert")
        if isinstance(n, ast.Constant):
            check(type(n.value).__name__ not in forbidden, "inexact literal")
        if isinstance(n, (ast.Name, ast.Attribute)):
            name = n.id if isinstance(n, ast.Name) else n.attr
            check(name not in forbidden, "forbidden name " + name)
            if name == "pow":
                power_calls.append(n)
        if isinstance(n, (ast.BinOp, ast.AugAssign)) and isinstance(n.op, ast.Pow):
            exp = n.right if isinstance(n, ast.BinOp) else n.value
            check(isinstance(exp, ast.Constant) and type(exp.value) is int and exp.value >= 0,
                  "only literal nonnegative exponents in **")
        if isinstance(n, ast.Import):
            check(all(x.name in allowed and allowed[x.name] is None and x.asname is None
                      for x in n.names), "module import")
        if isinstance(n, ast.ImportFrom):
            check(n.level == 0 and n.module in allowed and allowed[n.module] is not None and
                  all(x.name in allowed[n.module] and x.asname in (None, "Q") for x in n.names),
                  "symbol import")
    helpers = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "ipow"]
    check(len(helpers) == len(power_calls) == 1 and
          isinstance(helpers[0].body[-1], ast.Return) and
          helpers[0].body[-1].value.func is power_calls[0], "unguarded pow")


def ceil(x):
    return -((-x)//1)


def micros(x):
    return ceil(10**6*x)


def calibrate():
    def atan(b, n):
        low = sum(Q(1 if j % 2 == 0 else -1, (2*j+1)*ipow(b, 2*j+1)) for j in range(2*n))
        return low, low + Q(1, (4*n+1)*ipow(b, 4*n+1))
    a, b = atan(5, 12)
    c, d = atan(239, 5)
    check(PI < 16*a-4*d < 16*b-4*c < PI_HI and PI_HI**2 < 10, "Machin")
    check(Q(8, 5)**24*P < factorial(24), "Taylor remainder")


@cache
def cosine(i, den):
    j = i % (2*den)
    j = min(j, 2*den-j)
    if j > den//2:
        return -cosine(den-j, den)
    x = (PI*j*P)//den
    total = term = P
    for k in range(1, 12):
        term = (-term*x*x)//((2*k-1)*(2*k)*P**2)
        total += term
    return total


@cache
def sigma(f):
    check(f > 0 and f % 8, "non-even frequency")
    sine = Q(abs(cosine(16-4*f, 32)), P)
    low = (sine-TRIG)*Q(8, f*PI_HI)
    high = (sine+TRIG)*Q(8, f*PI)
    check(0 < low <= high, "sigma modulus")
    return low, high, 4*f + 32*((f//8) % 2)


@cache
def powers(x, q):
    """Enclose a nonnegative rational to a positive rational power."""
    check(x >= 0 and 0 < q <= 1, "power domain")
    if q == 1 or x == 0:
        return x, x
    n, m = q.numerator, q.denominator
    if m & (m-1) == 0:
        lo, hi = (x*P)//1, ceil(x*P)
        for _ in range(m.bit_length()-1):
            lo, hi = isqrt(lo*P), 1+isqrt(hi*P)
        # Round each multiplication outwards during binary exponentiation.
        a = b = P
        while n:
            if n & 1:
                a, b = (a*lo)//P, ceil(Q(b*hi, P))
            lo, hi = (lo*lo)//P, ceil(Q(hi*hi, P))
            n //= 2
        return Q(a, P), Q(b, P)
    target = ipow(x.numerator, n)*ipow(P, m)
    divisor = ipow(x.denominator, n)
    lo, hi = 0, (2+x//1)*P
    while hi-lo > 1:
        mid = (lo+hi)//2
        if divisor*ipow(mid, m) <= target:
            lo = mid
        else:
            hi = mid
    return Q(lo, P), Q(hi, P)


@cache
def wave(f, phase, mesh, extent):
    return tuple(cosine(8*f*i-phase*mesh, 32*mesh) for i in range(mesh*extent+1))


@cache
def jensen(f, d, mesh, extent):
    lo, hi, phase = sigma(f)
    out = []
    # Rationalize the radicand once. Its only variable is a cosine sample.
    base = lo*lo+d*d+2*lo*d*TRIG
    gain = 2*lo*d*Q(1, P)
    for c in wave(f, phase, mesh, extent):
        rad = (base+gain*c)*P**2
        root_hi = Q(1+isqrt(max(0, rad//1)), P)
        out.append(ceil((root_hi+(hi-lo)-lo)*Q(P, d)))
    return tuple(out)


def sample(terms, mesh, extent, d):
    """Return integer sample upper bounds and a uniform interpolation allowance."""
    values = [0]*(extent*mesh+1)
    error = Q(0)
    for (f, phase, convex), (lo, hi) in sorted(terms.items()):
        check(lo <= hi, "coefficient interval")
        z = ((lo+hi)*Q(S, 2))//1
        err_coeff = max(abs(lo-Q(z, S)), abs(hi-Q(z, S)))
        curvature = Q(10*f*f, 128*mesh*mesh)
        if convex:
            check(z >= 0, "convex coefficient sign")
            values_f = jensen(f, d, mesh, extent)
        else:
            values_f = wave(f, phase, mesh, extent)
        # Both the true cosine and the true normalized norm increment have modulus <= 1.
        error += err_coeff + Q(abs(z), S)*(curvature+(0 if convex else TRIG))
        values = [v+z*y for v, y in zip(values, values_f)]
    return values, error


def add(terms, f, angle, lo, hi=None, convex=False):
    if hi is None:
        hi = lo
    key = (f, angle % 64, convex)
    a, b = terms.get(key, (0, 0))
    terms[key] = a+lo, b+hi


def cover(rows):
    sectors = [r[0] for r in rows]
    check(bool(sectors), "empty cover")
    depth = max(map(len, sectors))
    masks = []
    for s in sectors:
        check(all(type(c) is int and 0 <= c < 64 and h in (1, 2, 4, 8, 16)
                  for c, h in s), "sector endpoints")
        masks.append(tuple(sum(1 << (j % 64) for j in range(c-h, c+h)) for c, h in s))

    def count(indices, level):
        check(bool(indices), "missing angular cell")
        if any(len(masks[i]) == level for i in indices):
            check(len(indices) == 1, "overlapping angular interiors")
            return ipow(64, depth-level)
        groups = {}
        for cell in range(64):
            group = tuple(i for i in indices if masks[i][level] & (1 << cell))
            groups[group] = groups.get(group, 0)+1
        return sum(n*count(group, level+1) for group, n in groups.items())

    cells = count(tuple(range(len(rows))), 0)
    check(cells == ipow(64, depth), "angular cell total")
    return depth, cells


def row_bound(row, d, mesh, shells, scale, degree, q, qhi=None, periodic=False, approximate=False,
              tangent=False):
    sector, terms = row
    qhi = q if qhi is None else qhi
    check(0 < q <= qhi <= 1 and 0 < d < 1 and mesh % shells == 0, "row parameters")
    check(not approximate or (shells == 1 and q == 1 and degree == 2), "approximate domain")
    J = Q(0)
    diff, residual = {}, {}
    norm_weight = Q(0)
    lip = size = Q(0)
    for f, kind, ang, raw in terms:
        check(all(type(v) is int for v in (f, kind, ang, raw)) and f > 0 and raw > 0, "term")
        check(not periodic or f % 4 == 0, "integer periodicity")
        w = Q(raw, scale)
        if kind != 5:
            add(diff, f, 0, w if kind in (2, 8) else -w)
        if kind == 0:
            check(f % 8 == 0 and ang == 0, "cap")
            J += w*powers(d, q)[1]
        elif kind in (1, 5):
            check(f % 8 == 0 and f//8 <= len(sector) and q == qhi, "sector term")
            c, half = sector[f//8-1]
            if kind == 5:
                check(abs(c-ang) == 16-half, "half-plane")
                add(residual, f, ang, w)
            else:
                check(ang == c and half < 16, "secant")
                top = powers(d, q)[1]
                J += w*(1-q)*top
                add(residual, f, ang, w*q*top*Q(1, d*(Q(cosine(half, 32), P)-TRIG)))
        elif kind == 8:
            check(f % 8 == 0 and q == qhi == 1, "even lower projection")
            add(residual, f, ang, -w)
        elif kind == 2:
            lo, hi, phase = sigma(f)
            check(abs(ang) <= 12, "lower rotation sign")
            left, right = max(Q(0), lo-d), hi+d
            check(q == qhi or right <= 1, "uniform chord endpoints")
            a, b = powers(left, qhi)[0], powers(right, qhi)[0]
            slope = (b-a)*Q(1, right-left)
            check(slope >= 0, "chord slope")
            J -= w*(a+slope*(lo*(Q(cosine(ang, 32), P)-TRIG)-left))
            add(residual, f, phase-ang, -w*slope)
        else:
            check(kind == 6 and ang == 0 and q == qhi, "Jensen term")
            lo, hi, phase = sigma(f)
            if tangent:
                check(q == 1 and not approximate, "quadratic ablation domain")
                J += w*(hi+d*d*Q(1, 2*lo))
                add(residual, f, phase, w)
                continue
            J += w*powers(hi, q)[1]
            # r^q <= s^q + q s^(q-1)(r-s); bound the signed increment bilaterally.
            low = w*q*powers(lo, q)[0]*Q(1, hi)
            high = w*q*powers(hi, q)[1]*Q(1, lo)
            add(residual, f, 0, low, high, True)
            norm_weight += w
    extent = 2 if periodic else degree
    dv, de = sample(diff, mesh, 1, d)
    rv, re = sample(residual, mesh, extent, d)
    step = mesh//shells
    a = [Q(max(dv[:(j+1)*step+1]), P*S)+de for j in range(shells)]
    # Padding makes the total mass power exactly 1+d, hence the multiplier is fixed.
    gl = powers(1+d, q)[0]*Q(1, 1+d)
    gh = powers(1+d, qhi)[1]*Q(1, 1+d)

    def upper_product(z):
        return (gh if z >= 0 else gl)*z

    avg = upper_product(sum(a)*Q(1, shells))
    if periodic:
        b = upper_product(a[-1])+Q(max(rv), P*S)+re
    else:
        b = max(upper_product(a[min(j, extent*shells-1-j, shells-1)]) +
                Q(max(rv[j*step:(j+1)*step+1]), P*S)+re for j in range(extent*shells))
    if approximate:
        for (f, _, _), (lo, hi) in residual.items():
            weight = max(abs(lo), abs(hi))
            size += weight
            lip += f*weight   # pi/4 < 1
        check(max(0, b)-a[0]+size <= 10**9 and lip <= 10**9, "clamped residual test")
        check(all(2*f <= 10**9 for f, _, _, _ in terms) and 2*(1+d)*Q(1, d) <= 10**9,
              "Jensen comparison test")
    return J+avg+d*max(0, b)+(EPS*(1+norm_weight) if approximate else 0)


@cache
def lean_cos(i):
    # The same integer floors and eight doublings as trigSmall and trigMesh.
    j = i % 2048
    if 512 < j <= 1536:
        return -lean_cos(abs(j-1024))
    if j > 1536:
        j -= 2048
    z = P + (-(314159265358979*j)**2*P)//(2*(10**14*1024*256)**2)
    for _ in range(8):
        z = (2*z*z)//P - P
    return z


def lean_envelope(terms, extent):
    error = sum(abs(w)*(Q(66, 10**6)+Q(10*f*f, 128*256**2)) for f, _, w in terms)
    highest = max(sum(w*lean_cos(f*i-128*h) for f, h, w in terms)
                  for i in range(extent*256+2))
    return ceil(Q(highest, P)+error)


def lean_fields(row):
    sector, terms, receipt = row
    cap, sec, lower = [], [], []
    difference, residual = [], []
    integral = Q(0)
    for f, kind, h, w in terms:
        check(all(type(v) is int for v in (f, kind, h, w)) and 0 < f <= 48 and w > 0,
              "Lean term domain")
        difference.append((f, 0, (1000 if kind == 2 else -1000)*w))
        if kind == 0:
            check(f % 8 == 0 and h == 0, "Lean cap")
            cap.append((f, w))
        elif kind == 1:
            check(f % 8 == 0 and f//8 <= len(sector) and sector[f//8-1] == [h, 8]
                  and h % 16 == 0, "Lean quadrant")
            sec.append((f, h//4, w))
            residual.append((f, h//4, 1415*w))
        else:
            check(kind == 2 and f % 8 and h % 4 == 0, "Lean lower phase")
            angle = f+8*((f//8) % 2)-h//4
            lower.append((f, angle, w))
            residual.append((f, angle, -1000*w))
            numerator = lean_cos(128*(2*f-angle)-512)-lean_cos(-128*angle-512)
            floor_value = Q(4*10**14*numerator, 314159265358979*f*P) - Q(2, 10000)
            check(floor_value >= 0, "Lean quadrature endpoint")
            integral += 1000*w*floor_value
    a, b = max(0, lean_envelope(difference, 1)), max(0, lean_envelope(residual, 2))
    neg = lean_envelope([(f, h, -w) for f, h, w in residual], 2)
    total = sum(1000*w for _, w in cap)
    check(receipt == [a, b, integral//1, total, neg], "Lean envelope fields")
    check(b <= 10**6 and total <= 10**6 and neg <= 1500000 and
          sum(abs(w)*f for f, _, w in residual) <= 10**9, "Lean test budgets")
    check(2*total+b+1500000 <= 4*(a+total+b), "Lean auxiliary error coefficient")
    return cap, sec, lower, a, b, integral//1


def lean_family(name, spec, emit):
    n = 7 if name == "lean7" else 16
    rows, d = spec["rows"], Q(spec["d"])
    check(len(rows) == n and spec["mesh"] == 256 and spec["scale"] == 1000, "Lean family")
    depth, cells = cover(rows)
    check(all(h == 8 and c % 16 == 0 for sec, _, _ in rows for c, h in sec), "quadrant cover")
    # Match the original compactIndex for seven rows. Preserve manifest order for sixteen.
    if n == 7:
        order = [(0,), (2,), (3,), (1, 0), (1, 1), (1, 2), (1, 3)]
        rows = sorted(rows, key=lambda row: order.index(tuple(c//16 for c, _ in row[0])))
    slack = []
    lines = []
    if emit:
        lines.append(f"private def {name}Row : Fin {n} → QuadraticRow")
    for i, row in enumerate(rows):
        caps, sec, lower, a, b, L = lean_fields(row)
        total = row[2][3]
        gap = L-(1+d)*a-d*(total+b)-100
        check(gap > 0, (name, i, "Lean integer slack"))
        slack.append(gap)
        if emit:
            prefix = ",".join(str(c//16) for c, _ in row[0])
            lines.append(f"  | {i} => ⟨{caps}, {sec}, {lower}, {a}, {b}, {L}⟩ -- {prefix}")
    if emit:
        return lines
    return [f"{name} B={1+d} rows={n} mesh=256 cells={cells} depth={depth} "
            f"min_scaled_slack_after_100={min(slack)}"]


def family(name, spec, degree, approximate=False):
    rows, d = spec["rows"], Q(spec["d"])
    check(spec["scale"] == 10000 and spec["mesh"] in (512, 1024), "certificate scales")
    k = spec.get("k", 1)
    check(k == 1, "fixed-degree block length")
    depth, cells = cover(rows)
    values = [row_bound(row, d+(EPS if approximate else 0), spec["mesh"], spec["shells"],
                        spec["scale"], degree, Q(2*k, degree), approximate=approximate)
              for row in rows]
    worst = max(values)
    check(worst < 0, (name, "row", values.index(worst), micros(worst)))
    return (f"{name} B={1+d} rows={len(rows)} mesh={spec['mesh']} H={spec['shells']} "
            f"depth={depth} cells={cells} worst_index={values.index(worst)} upper_micro={micros(worst)}")


def uniform_family(s):
    d, den, start, stop = Q(s["d"]), s["exponent_denominator"], s["first_cell"], s["past_cell"]
    check(Q(start, den) == Q(1, 16) and Q(stop, den) == Q(1, 8) and
          d > Q(2, 15) and s["scale"] == 10000, "uniform exponent coverage or strict reserve")
    values = []
    for j in range(start, stop):
        lo, hi = Q(j, den), Q(j+1, den)
        _, terms = min(s["anchors"], key=lambda a: abs(Q(a[0], 256)-(lo+hi)*Q(1, 2)))
        check(all(t[1] in (0, 2) for t in terms), "uniform power monotonicity")
        values.append(row_bound(((), terms), d, s["mesh"], s["shells"], s["scale"], 2,
                                lo, hi, periodic=True))
    worst = max(values)
    check(worst < 0, ("uniform cell", start+values.index(worst), micros(worst)))
    return (f"uniform h>=16 B_checked={1+d} q=[1/16,1/8] cells={len(values)} "
            f"worst_j={start+values.index(worst)} upper_micro={micros(worst)}")


def reject_number(token):
    raise ValueError("expected integer or quoted rational, got " + token)


def main():
    audit(ast.parse(Path(__file__).read_bytes()))
    calibrate()
    blob = SPEC.read_bytes().replace(b"\r\n", b"\n")
    check(sha256(blob).hexdigest() == SPEC_SHA, "witness manifest SHA-256")
    spec = json.loads(blob, parse_float=reject_number, parse_constant=reject_number)
    check(sys.argv[1:] in ([], ["--lean"]), "arguments")
    emit = bool(sys.argv[1:])
    lines = []
    if not emit:
        check(Q(spec["quadratic"]["d"]) == Q(17, 100) and Q(spec["extended"]["d"]) == Q(29, 200),
              "quadratic threshold")
        lines.append(family("quadratic", spec["quadratic"], 2))
        def diagnostic(index, shells, tangent=False):
            return micros(row_bound(spec["quadratic"]["rows"][index], Q(17, 100), 1024,
                                    shells, 10000, 2, Q(1), tangent=tangent))
        shell_test = tuple(diagnostic(161, h) for h in (1, 8, 16))
        tangent_test = diagnostic(341, 16, True)
        check(shell_test == (465, -1356, -1481) and tangent_test == 19440, "ablations")
        lines.append(f"quadratic row161 upper_micro H=1,8,16 {shell_test}, "
                     f"row341 quadratic_tangent_H16={tangent_test}")
        for h in sorted(map(int, spec["fixed"])):
            lines.append(family(f"h={h}", spec["fixed"][str(h)], h))
        check({3, 5, 7, 11, 13} <= set(map(int, spec["fixed"])), "small residual degrees")
        check(Q(spec["fixed"]["3"]["d"]) == Q(31, 200) and
              all(Q(x["d"]) > Q(2, 15) for x in spec["fixed"].values()), "degree thresholds")
        lines.append(uniform_family(spec["uniform"]))
        lines.append(family("extended", spec["extended"], 2))
        lines.append(family("extended approx eps=1/1000000", spec["extended"], 2, True))
    for name in ("lean7", "lean16"):
        lines.extend(lean_family(name, spec[name], emit))
    if not emit:
        b2 = 1+Q(spec["quadratic"]["d"])
        lines.append(f"binary radical^2={2*b2} basis2={Q(1, 2*b2)} "
                     f"basis3={Q(1, 6*(1+Q(spec['fixed']['3']['d'])))} "
                     f"basis4={Q(1, 24*b2)} uniform_multiplier={Q(15, 17)}")
    sys.stdout.buffer.write(("\n".join(lines)+"\n").encode("utf-8"))


SPEC_SHA = "4d2321d8225e9caa1de2f16379d9c0dd1365c557328c522a3d174e737ae90ff6"

if __name__ == "__main__":
    main()
