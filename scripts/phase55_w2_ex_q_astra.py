"""Exact Wave II replay for quadratic shells, all degrees and the compact table."""

import ast
import json
import runpy
import sys
from fractions import Fraction as Q
from functools import cache
from hashlib import sha256
from math import isqrt
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MAN = ROOT.joinpath("notes")
LEGACY = ROOT.joinpath("scripts", "phase54_w2_ex_q_astra.py")
TARGET = MAN.joinpath("phase55", "manifests", "w2-q-lean-target.json")
EPS = Q(1, 10**6)
UNIT = 32768


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def audit(tree):
    forbidden = {"float", "complex", "eval", "exec", "compile", "__debug__", "__import__",
                 "__truediv__", "__rtruediv__", "__pow__", "__rpow__", "pow", "round",
                 "getattr", "setattr", "globals", "locals", "builtins", "__builtins__"}
    allowed = {"ast", "json", "runpy", "sys", "fractions", "functools", "hashlib", "math", "pathlib"}
    for node in ast.walk(tree):
        check(not isinstance(node, (ast.Div, ast.Assert)), "true division or assert")
        if isinstance(node, ast.Constant):
            check(type(node.value).__name__ not in forbidden, "inexact literal")
        if isinstance(node, (ast.Name, ast.Attribute)):
            name = node.id if isinstance(node, ast.Name) else node.attr
            check(name not in forbidden, "forbidden name " + name)
        if isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(node.op, ast.Pow):
            exp = node.right if isinstance(node, ast.BinOp) else node.value
            check(isinstance(exp, ast.Constant) and type(exp.value) is int and exp.value >= 0,
                  "power requires literal nonnegative integer")
        if isinstance(node, ast.Import):
            check(all(alias.name in allowed for alias in node.names), "import")
        if isinstance(node, ast.ImportFrom):
            check(node.level == 0 and node.module in allowed and
                  all(a.name not in forbidden for a in node.names), "from import")


def reject(token):
    raise ValueError("inexact JSON token " + token)


def pinned(path, digest):
    blob = path.read_bytes().replace(b"\r\n", b"\n")
    check(sha256(blob).hexdigest() == digest, ("input digest", str(path)))
    return blob


def data(blob):
    return json.loads(blob, parse_float=reject, parse_constant=reject)


def ceil(x):
    return -((-x) // 1)


def nearest(x):
    return (x + Q(1, 2)) // 1


def micro(x):
    return ceil(x * 10**6)


def legacy():
    blob = pinned(LEGACY, "d7648ac5598dfaef82cb72d28167a75b45aceb244c049b8e47f236560751ed35")
    old = runpy.run_path(str(LEGACY))
    old["audit"](ast.parse(blob))
    old["calibrate"]()
    return old


@cache
def trig(i, den):
    """A dyadic lookup with absolute error < 1/UNIT (Taylor enclosure upstream)."""
    return nearest(Q(UNIT * OLD["cosine"](i, den), OLD["P"]))


@cache
def modulus(f):
    # Integral of exp(i*pi*f*t/16) on [0,1], for a nonzero non-even mode.
    P, tol = OLD["P"], OLD["TRIG"]
    sine = Q(abs(OLD["cosine"](16-f, 32)), P)
    lo = (sine-tol)*Q(32, f*OLD["PI_HI"])
    hi = (sine+tol)*Q(32, f*OLD["PI"])
    check(0 < lo <= hi, "sinc interval")
    return lo, hi, (2*f+64*((f//32) % 2)) % 128


@cache
def samples(f, phase, mesh, extent):
    return tuple(trig(f*i-phase*(mesh//4), 16*mesh) for i in range(extent*mesh+1))


def envelope(waves, mesh, extent):
    """Wave coefficients are signed integers in units 1/UNIT."""
    grid = [0]*(extent*mesh+1)
    error = Q(0)
    for (f, phase), weight in sorted(waves.items()):
        if weight:
            grid = [x+weight*y for x, y in zip(grid, samples(f, phase, mesh, extent))]
            error += abs(weight)*(Q(1, UNIT)+Q(10*f*f, 2048*mesh*mesh))
    return ceil(Q(max(grid), UNIT)+error), max(grid), ceil(error*UNIT)


def compact(row, mesh, excess):
    section, terms = row
    d = excess+EPS
    A, V = {}, {}
    J = error = Q(0)
    for f, kind, a, w in terms:
        check(all(type(x) is int for x in (f, kind, a, w)) and 0 < f <= 10**9 and w > 0,
              "compact term and projection test budget")
        if kind != 5:
            key = (f, 0)
            A[key] = A.get(key, 0)+w*UNIT*(1 if kind in (2, 8) else -1)
        if kind == 0:
            check(f % 32 == 0 and a == 0, "even cap")
            J += w*d
            continue
        if kind in (1, 5):
            check(f % 32 == 0 and f//32 <= len(section), "sector mode")
            c, h = section[f//32-1]
            if kind == 1:
                check(h < 16 and a == 2*c, "secant")
                # The integrated projection is nonnegative on its assigned sector.
                coef = Q(w, Q(OLD["cosine"](h, 32), OLD["P"])-OLD["TRIG"])
            else:
                check(abs(a-2*c) == 2*(16-h), "half-plane")
                coef = Q(w)
            low = high = coef
            phase = a
        elif kind == 8:
            check(f % 32 == 0, "even lower")
            low = high = Q(-w)
            phase = a
        else:
            lo, hi, angle = modulus(f)
            phase = angle
            if kind == 2:
                cosine_lo = Q(OLD["cosine"](a, 64), OLD["P"])-OLD["TRIG"]
                J -= w*min(lo*cosine_lo, hi*cosine_lo)
                phase -= a
                low = high = Q(-w)
            else:
                check(kind == 7 and a > 0, "non-even tangent radius")
                u = Q(a, 64)
                J += w*(hi*hi+d*d+u*u)*Q(1, 2*u)
                low, high = w*lo*Q(1, u), w*hi*Q(1, u)
        rounded = nearest((low+high)*Q(UNIT, 2))
        error += max(abs(Q(rounded, UNIT)-low), abs(Q(rounded, UNIT)-high))
        key = (f, phase % 128)
        V[key] = V.get(key, 0)+rounded
    top_a, raw_a, err_a = envelope(A, mesh, 1)
    top_v, raw_v, err_v = envelope(V, mesh, 2)
    top_v += ceil(UNIT*error)
    cap = max(0, top_a+top_v)
    size = sum(abs(v) for v in V.values())*Q(1, UNIT)+error
    # Charge the rounding errors in the Lipschitz bound at the largest frequency.
    lip = sum(abs(v)*f for (f, _), v in V.items())*Q(1, UNIT)
    check(Q(cap+abs(top_a), UNIT)+size <= 10**9 and
          lip+max(t[0] for t in terms)*error <= 10**9, "clamped test budget")
    constant = ceil(J*UNIT)
    value = Q(constant+top_a, UNIT)+Q(cap, UNIT)*d+EPS
    fields = [constant, top_a, top_v, raw_a, raw_v, err_a, err_v, ceil(UNIT*error)]
    return value, fields, A, V


def profile(row, d, H):
    """Locate sampled maxima in the certified shell upper envelope at q=1."""
    G = 3072
    diff, residual = {}, {}
    sector, terms = row
    J = Q(0)
    for f, kind, a, raw in terms:
        w = Q(raw, 10000)
        if kind != 5:
            OLD["add"](diff, f, 0, w if kind in (2, 8) else -w)
        if kind == 0:
            J += w*d
        elif kind == 1:
            _, h = sector[f//8-1]
            OLD["add"](residual, f, a, Q(w, Q(OLD["cosine"](h, 32), OLD["P"])-OLD["TRIG"]))
        elif kind in (5, 8):
            OLD["add"](residual, f, a, w if kind == 5 else -w)
        else:
            lo, hi, angle = OLD["sigma"](f)
            if kind == 2:
                J -= w*lo*(Q(OLD["cosine"](a, 32), OLD["P"])-OLD["TRIG"])
                OLD["add"](residual, f, angle-a, -w)
            else:
                check(kind == 6, "unexpected diagnostic kind")
                J += w*hi
                OLD["add"](residual, f, 0, Q(w*lo, hi), Q(w*hi, lo), True)
    dv, de = OLD["sample"](diff, G, 1, d)
    rv, re = OLD["sample"](residual, G, 2, d)
    scale = OLD["P"]*OLD["S"]
    step = G//H
    a_vals = []
    peaks = []
    for j in range(H):
        limit = (j+1)*step
        peak = max(range(limit+1), key=dv.__getitem__)
        peaks.append(peak)
        a_vals.append(de+Q(dv[peak], scale))
    candidates = []
    for j in range(2*H):
        s = min(j, 2*H-1-j)
        t = max(range(j*step, (j+1)*step+1), key=rv.__getitem__)
        candidates.append((a_vals[s]+re+Q(rv[t], scale), j, t, peaks[s]))
    b, j, t, u = max(candidates, key=lambda v: v[0])
    avg = sum(a_vals)*Q(1, H)
    bound = J+avg+d*max(0, b)
    check(bound == OLD["row_bound"](row, d, G, H, 10000, 2, Q(1)), "shell decomposition")
    amounts = {}
    for key, weights in residual.items():
        f, _, convex = key
        v, _ = OLD["sample"]({key: weights}, G, 2, d)
        amounts[f, convex] = amounts.get((f, convex), 0)+v[t]
    dominant = max((k for k in amounts if k[1]), key=lambda k: abs(amounts[k]))
    return (micro(bound), j, t, u, micro(J), micro(avg), micro(d*b),
            dominant[0], micro(Q(amounts[dominant], scale)))


def rectangle_cover(rows):
    """An orthogonal disjointness and volume test, including arbitrary integer arc widths."""
    depth = max(len(row[0]) for row in rows)
    boxes = []
    for sector, *_ in rows:
        check(all(type(c) is int and type(h) is int and 0 <= c < 64 and 1 <= h <= 32
                  for c, h in sector), "box format")
        cells = [frozenset(x % 64 for x in range(c-h, c+h)) for c, h in sector]
        boxes.append(cells+[frozenset(range(64))]*(depth-len(cells)))
    volume = 0
    for i, box in enumerate(boxes):
        size = 1
        for side in box:
            size *= len(side)
        volume += size
        check(all(any(a.isdisjoint(b) for a, b in zip(box, other)) for other in boxes[:i]),
              "overlapping angular boxes")
    check(volume == 1 << (6*depth), "angular volume")
    return depth, volume


def higher(spec):
    b3 = Q(39, 250)
    rows = spec["fixed"]["3"]["rows"]
    rectangle_cover(rows)
    values = [OLD["row_bound"](r, b3, 1024, 32, 10000, 3, Q(2, 3)) for r in rows]
    check(max(values) < 0, "cubic")
    print("cubic B=289/250", len(rows), values.index(max(values)), micro(max(values)))
    d = Q(27, 200)
    for h in (5, 7, 11, 13, 17, 19, 23):
        rows = spec["fixed"][str(min(h, 13))]["rows"]
        rectangle_cover(rows)
        values = [OLD["row_bound"](r, d, 512, 16, 10000, h, Q(2, h)) for r in rows]
        check(max(values) < 0, ("odd degree", h))
        print("fixed B=227/200", h, micro(max(values)))
    terms = spec["uniform"]["anchors"][0][1]
    check(len(terms) == 6 and all(k in (0, 2) and f % 4 == 0 for f, k, _, _ in terms),
          "periodic dictionary")
    den = 8192
    first, past = (Q(den, 30)//1), ceil(Q(2*den, 29))
    bounds = [OLD["row_bound"](([], terms), d, 1024, 32, 10000, 2,
                              Q(j, den), Q(j+1, den), periodic=True) for j in range(first, past)]
    check(max(bounds) < 0 and (first, past) == (273, 565), "uniform coverage")
    print("uniform B=227/200", first, past, first+bounds.index(max(bounds)), micro(max(bounds)))


def frontier(packet, original, repairs):
    for stage, expected in ((2, 1), (3, 168), (4, 253)):
        failures = original["stages"][stage]["exact"]["failures"]
        check(len(failures) == expected, "ranked input")
        if stage == 4:
            continue
        d = Q(original["stages"][stage]["settings"]["d"])
        for entry in failures[:3]:
            i = entry["row"]
            row = original["stages"][stage]["rows"][i]
            G = original["stages"][stage]["settings"]["replay_mesh"]
            H = original["stages"][stage]["settings"]["shells"]
            check(OLD["row_bound"](row, d, G, H, 10000, 2, Q(1)) == Q(entry["upper"]), "input rank")
            at24 = micro(OLD["row_bound"](row, d, 3072, 24, 10000, 2, Q(1)))
            fine = micro(OLD["row_bound"](row, d, 3072, 3072, 10000, 2, Q(1)))
            tangent = micro(OLD["row_bound"](row, d, 3072, 32, 10000, 2, Q(1), tangent=True))
            print("diagnostic", str(d), i, "H24", at24, "H32", profile(row, d, 32),
                  "H3072", fine, "tangent", tangent)
    rows = packet["rows"]
    check(len(rows) == 410 and rows[345] == original["stages"][2]["rows"][346],
          "cross-packet sector and weights")
    check(len(repairs) == 2 and all(r[0][1:] == rows[345][0][1:] for r in repairs) and
          [r[0][0] for r in repairs] == [[13, 1], [15, 1]], "binary angular repair")
    rows = rows[:345]+repairs+rows[346:]
    check(OLD["cover"](rows) == rectangle_cover(rows) == (7, 1 << 42), "repaired cover")
    d = Q(17107, 100000)
    bounds = [OLD["row_bound"](r, d, 3072, 32, 10000, 2, Q(1)) for r in rows]
    check(max(bounds) < 0, "411-leaf certificate")
    print("quadratic B=117107/100000 rows=411 mesh=3072 H=32 worst", bounds.index(max(bounds)),
          micro(max(bounds)), "children", micro(bounds[345]), micro(bounds[346]))


def root_floor(n, b, c, positive=True):
    disc = b*b-4*c
    r = isqrt(disc*n*n)
    p = (-b*n+(r if positive else -r-1))//2
    def norm(a):
        return a*a+b*n*a+c*n*n
    check(norm(p)*norm(p+1) < 0, "quadratic floor")
    return p


def digit_checks():
    bound = 320
    for b, c, positive in ((2, -1, True), (1, -1, True), (-4, 2, False), (-3, 1, False)):
        p = root_floor(1 << bound, b, c, positive)
        digits = [0]+[(p >> (bound-i)) & 1 for i in range(1, bound+1)]
        sites = [i for i in range(1, bound+1) if digits[i]]
        reps = [0]*(bound+1)
        for i in sites:
            for j in sites:
                if i+j <= bound:
                    reps[i+j] += 1
        carry = -c
        counts = [0, 0, 0]
        for n in range(1, 181):
            carry = 2*carry-reps[n]-b*digits[n]
            if n % 2 or carry != 2:
                continue
            m = n//2
            g1, g2 = (next(i-k for i in sites if i > k) for k in (m, n))
            fibers = [sum(digits[i]*digits[n+h-i] for i in range(h, m+1))
                      for h in range(1, m+1)]
            counts[0] += 1
            length = min(2*g1+2, g2+2)
            if positive and length <= m:
                check(0 in fibers[:length], "forced empty mixed fiber")
                counts[1] += 1
            if not positive and g2 <= 2*g1-3:
                length = g2+2+(max(1,sum(digits[:m+1]))-1).bit_length()
                check(max(fibers[:length]) >= 2, "forced repeated mixed fiber")
                counts[2] += 1
        print("binary clean/hole/repeat", b, *counts)
    for b, c in ((0, -2), (-1, -1)):
        disc = b*b-4*c
        scale, prev, prev_floor = 1, (root_floor(2, b, c)+1)//2, root_floor(1, b, c)
        sites, ordinary = [], []
        for i in range(1, 513):
            scale *= 3
            a = (root_floor(2*scale, b, c)+1)//2
            floor = root_floor(scale, b, c)
            ordinary.append(floor-3*prev_floor)
            trit = a-3*prev
            if trit:
                sites.append((i, trit, scale, a*a+b*a*scale+c*scale*scale))
            prev, prev_floor = a, floor
        high = low = 0
        charged = {}
        for earlier, later, after, last in zip(sites, sites[1:], sites[2:], sites[3:]):
            i, _, base, norm = earlier
            j, sj, next_base, _ = later
            k, sk, _, _ = after
            _, sl, _, _ = last
            R2 = Q((next_base//base*norm)**2, disc*base*base)
            err = Q(1, 2*base)
            if R2 >= (1+err)**2:
                high += 1
                check(sj == sk and ordinary[j-1] == 1, "high norm band")
                charged[j] = charged.get(j, 0)+1
            elif R2 <= (Q(2, 3)-err)**2:
                low += 1
                check(k == j+1 and sj == -sk and sk == sl and ordinary[k-1] == 1, "low norm band")
                charged[k] = charged.get(k, 0)+1
        check(charged and max(charged.values()) <= 2, "ternary multiplicity")
        print("ternary cuts/high/low/distinct", b, len(sites)-3, high, low, len(charged))


def selector_cover(rows):
    depth = max(len(r["sector"]) for r in rows)
    active = {(1 << len(rows))-1: 1}
    for j in range(depth):
        masks = {}
        for i in range(64):
            mask = 0
            for k, row in enumerate(rows):
                box = row["sector"]
                if len(box) > j:
                    c, h = box[j]
                    check(0 <= c < 64 and 0 < h <= 32, "angular arc")
                    if (i-c+h) % 64 >= 2*h:
                        continue
                mask |= 1 << k
            masks[mask] = masks.get(mask, 0)+1
        child = {}
        for valid, size in active.items():
            for mask, count in masks.items():
                v = mask & valid
                child[v] = child.get(v, 0)+size*count
        active = child
    check(0 not in active and sum(active.values()) == 1 << (6*depth), "uncovered compact sector")
    return (depth, sum(active.values()), min(x.bit_count() for x in active),
            max(x.bit_count() for x in active))


def compact_replay(spec, table):
    rows = spec["extended"]["rows"]
    check(rectangle_cover(rows) == (3, 262144), "Phase 54 compact geometry")
    for approx in (False, True):
        d = Q(29, 200)+(EPS if approx else 0)
        expected = -596 if approx else -599
        values = [OLD["row_bound"](r, d, 512, 1, 10000, 2, Q(1), approximate=approx) for r in rows]
        check(micro(max(values)) == expected, "Phase 54 compact control")
        print("inherited 18", "approx" if approx else "exact", expected)
    for key in ("baseline", "compact"):
        s = table[key]
        excess = Q(s["B"])-1
        check(excess == (Q(29, 200) if key == "baseline" else Q(3, 20)), "compact threshold")
        check(len(s["rows"]) == (18 if key == "baseline" else 24), "compact row count")
        counts = selector_cover(s["rows"])
        scores = []
        visits = terms = bitmax = 0
        for row in s["rows"]:
            mesh = row["mesh"]
            check(mesh in (32, 64, 128, 256, 512), "compact mesh")
            val, fields, _, _ = compact((row["sector"], row["terms"]), mesh, excess)
            check(fields == row["fields"] and val < 0, ("compact fields and slack", key, len(scores)))
            scores.append(val)
            terms += len(row["terms"])
            visits += 3*mesh+2
            bitmax = max(bitmax, max(t[3].bit_length() for t in row["terms"]))
        print("compact", s["B"], "rows/terms/nodes/weight_bits", len(scores), terms, visits, bitmax,
              "cover", counts, "worst raw upper", str(max(scores)))


def mesh_lean(family, shard=None):
    """Emit the standalone finite spatial check; each rounded cosine is shared."""
    print("import Init\nset_option maxRecDepth 32768\nset_option maxHeartbeats 0")
    space = "Phase55Mesh" if shard is None else "Phase55Mesh"+str(shard)
    print("namespace "+space)
    packed = sum(trig(i, 8192) << (16*i) for i in range(4097))
    print(f"private def packed : Nat := {hex(packed)}")
    print("""private def cs (x : Nat) : Int :=
  let j := x % 16384
  let t := min j (16384-j)
  let n := min t (8192-t)
  let c : Int := Int.ofNat ((packed >>> (16*n)) % 65536)
  if t <= 4096 then c else -c
private def checkGrid (wave : Nat → Int) (start count : Nat) (bound : Int) : Bool :=
  (List.range count).all fun i => wave (i+start) <= bound""")
    for i, row in enumerate(family["rows"]):
        if shard is not None and i % 4 != shard:
            continue
        mesh = row["mesh"]
        value, fields, A, V = compact((row["sector"], row["terms"]), mesh, Q(family["B"])-1)
        check(value < 0 and fields == row["fields"], "Lean export")
        j, a, upper, raw_a, raw_v, err_a, err_v, coef_err = fields
        d = Q(family["B"])-1+EPS
        print(f"theorem bounds{i} : (({raw_a} : Int) + {err_a} ≤ ({a}) * {UNIT}) ∧ "
              f"(({raw_v} : Int) + {err_v} ≤ (({upper}) - {coef_err}) * {UNIT}) ∧ "
              f"(({j} : Int) + ({a})) * {d.denominator} * 1000000 + "
              f"max 0 (({a} : Int) + ({upper})) * {d.numerator} * 1000000 + "
              f"{UNIT} * {d.denominator} < 0 := by decide +kernel")
        for tag, coeffs, length, bound in (("D", A, mesh+1, fields[3]), ("R", V, 2*mesh+1, fields[4])):
            ws = [(f*(512//mesh), ((128-a) % 128)*128, w) for (f, a), w in sorted(coeffs.items()) if w]
            name = tag+str(i)
            expression = " + ".join(f"({w}) * cs ({f}*i+{p})" for f, p, w in ws)
            print(f"private def {name} (i : Nat) : Int := "+(expression or "0"))
            for k in range(0, length, 64):
                print(f"theorem {name}_{k} : checkGrid {name} {k} {min(64, length-k)} ({bound}) = true := by decide +kernel")
    print("end "+space)


def main():
    audit(ast.parse(Path(__file__).read_bytes()))
    for bad in ("x = 0.5", "x = 1j", "float(1)", "complex(0)", "x = 1 / 2", "assert 1",
                "x = 2 ** -1", "x **= -1", "pow(2,-1)"):
        try:
            audit(ast.parse(bad))
        except ValueError:
            continue
        raise ValueError("AST mutation survived")
    global OLD
    OLD = legacy()
    table = data(TARGET.read_bytes())
    args = sys.argv[1:]
    if args and args[0] in ("--lean-baseline", "--lean-compact"):
        check(len(args) == 1 or (len(args) == 2 and args[1] in ("0", "1", "2", "3")), "Lean shard")
        mesh_lean(table[args[0][7:]], int(args[1]) if len(args) == 2 else None)
        return
    check(not args, "arguments")
    spec = data(pinned(OLD["SPEC"], OLD["SPEC_SHA"]))
    directory = MAN.joinpath("phase55", "manifests")
    packet = data(pinned(directory.joinpath("q-near-frontier.json"),
                         "b83cd70c212664535bb344e522081ae73705523d7a7fbcf6f299f144bf2682db"))
    original = data(pinned(directory.joinpath("q-jensen-shell-final.json"),
                           "53e1f703ad215a2fa91988245638f9e4abde071b3aa810edfc539481b8d8a896"))
    frontier(packet, original, table["repair171"])
    check([i for i, _ in table["higher_trials"]] == [305, 298, 105], "high-target trial population")
    for i, trial in table["higher_trials"]:
        check(trial[0] == original["stages"][3]["rows"][i][0], "high-target sector")
        upper = OLD["row_bound"](trial, Q(7, 40), 3072, 32, 10000, 2, Q(1))
        print("alternate dual 7/40", i, micro(upper))
    higher(spec)
    compact_replay(spec, table)
    digit_checks()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    main()
