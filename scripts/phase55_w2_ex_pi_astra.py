"""Exact same-index BBP, companion and short-arc checks for Phase 55 Wave II."""

import ast
from fractions import Fraction as F
from math import gcd, isqrt, lcm
from pathlib import Path
import sys


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def audit():
    tree = ast.parse(Path(__file__).read_bytes())
    blocked = {"float", "complex", "pow", "__pow__", "__truediv__"}
    for node in ast.walk(tree):
        require(not isinstance(node, (ast.Div, ast.Pow, ast.Assert)), "unsafe syntax")
        if isinstance(node, ast.Constant):
            require(type(node.value) in (bool, int, str, bytes), "unsafe literal")
        if isinstance(node, ast.Name):
            require(node.id not in blocked, "unsafe name")
        if isinstance(node, ast.Attribute):
            require(node.attr not in blocked, "unsafe attribute")


def floor(x):
    return x.numerator // x.denominator


def norm(x):
    t = x % 1
    return min(t, 1 - t)


def radix(n):
    require(n >= 0, "negative hexadecimal position")
    return 1 << (4 * n)


def native(i):
    return F(4, 8*i+1) - F(2, 8*i+4) - F(1, 8*i+5) - F(1, 8*i+6)


def euler(i):
    return F(2, 4*i+1) + F(1, 2*i+1) + F(1, 4*i+3)


def bellard(i):
    rows = ((-32, 4, 1), (-1, 4, 3), (256, 10, 1), (-64, 10, 3),
            (-4, 10, 5), (-4, 10, 7), (1, 10, 9))
    return sum(F(w, 64*(a*i+c)) for w, a, c in rows)


def signed(i):
    return 1 - 2*(i % 2)


def abs_boxes(n):
    """Three absolute enclosures for pi, cut near bit 4n."""
    h = sum(F(native(i), radix(i)) for i in range(n+1))
    j = sum(F(signed(i)*euler(i), 1 << (2*i)) for i in range(2*n+1))
    k = 2*n // 5
    s = sum(F(signed(i)*bellard(i), 1 << (10*i)) for i in range(k+1))
    err = F(362, 64*1023*(4*k+5)*(1 << (10*k)))
    return ((h, h + F(1, radix(n)*(8*n+9)*(8*n+9))),
            (j - F(euler(2*n+1), 4*radix(n)), j), (s-err, s+err))


def prefix_heads(count):
    native_heads, euler_heads, bellard_heads, moduli = [], [], [], []
    h = j = s = F(0)
    modulus = 1
    for n in range(count):
        a = native(n)
        h = 16*h + a
        j = 16*j + euler(2*n)
        if n:
            j -= 4*euler(2*n-1)
        k, rem = divmod(4*n, 10)
        s *= 16
        if n == 0 or 4*(n-1) // 10 != k:
            s += signed(k)*(1 << rem)*bellard(k)
        modulus = lcm(modulus, a.denominator)
        native_heads.append(h)
        euler_heads.append(j)
        bellard_heads.append(s)
        moduli.append(modulus)
    return native_heads, euler_heads, bellard_heads, moduli


def prime(p):
    return p >= 2 and all(p % j for j in range(2, isqrt(p)+1))


def pole_agrees(value, residue, p):
    diff = p*value - residue
    return diff.denominator % p != 0 and diff.numerator % p == 0


def bellard_pole(t, p):
    index, last = divmod(p, 10)
    if index > 4*t // 10:
        return F(0)
    weight = {1: 256, 3: -64, 7: -4, 9: 1}[last]
    return F(weight*signed(index)*(1 << (4*t-10*index)), 64)


def linked_heads(count, lower, upper):
    native_heads, euler_heads, bellard_heads, moduli = prefix_heads(count)
    prime_count = boundary_poles = reduced_count = 0
    for n, head in enumerate(bellard_heads):
        k, rem = divmod(4*n, 10)
        err = F(362*(1 << rem), 64*1023*(4*k+5))
        require(head-err < radix(n)*lower < radix(n)*upper < head+err, "Bellard head")
    grid = 1 << 32
    lower_scores, upper_scores = [], []
    for h in range(1, count):
        mult = radix(h)-1
        total_lo = total_hi = 0
        for n in range(count-h):
            scale = radix(n)*mult
            diff = native_heads[n+h]-native_heads[n]
            alt = euler_heads[n+h]-euler_heads[n]
            err = F(1, (8*n+9)*(8*n+9))
            require(diff-err < scale*lower < scale*upper < diff, "native head")
            require(alt < scale*lower < scale*upper <
                    alt + F(euler(2*n+1)-euler(2*(n+h)+1), 4), "Euler head")
            score = floor(grid*norm(diff))
            total_lo += score
            total_hi += score+1
            if h not in (5, 11):
                continue
            q = 11 if h == 5 else 23
            c = sum(radix(h-j)*native(n+j) for j in range(1, h+1))
            modulus = moduli[n]
            numerator = native_heads[n]*modulus
            require(numerator.denominator == 1 and mult*native_heads[n]+c == diff,
                    "native recurrence")
            if modulus % q == 0:
                reduced = numerator.numerator % (modulus // q)
                require((F(mult*reduced, modulus)+c-diff).denominator == 1,
                        "reduced head")
                reduced_count += 1
            bell_diff = bellard_heads[n+h]-bellard_heads[n]
            for i in range(1, n+1):
                p = 8*i+1
                if 4*(n+h)+3 >= p or not prime(p):
                    continue
                unit = mult*radix(n-i)
                br = bellard_pole(n+h, p)-bellard_pole(n, p)
                require(pole_agrees(diff, 4*unit, p) and pole_agrees(alt, 2*unit, p)
                        and pole_agrees(bell_diff, br, p), "three-formula pole")
                require(pole_agrees(diff-bell_diff, 4*unit-br, p), "difference pole")
                boundary_poles += int(br != 0)
                prime_count += 1
        lower_scores.append(total_lo)
        upper_scores.append(total_hi)
    winner = max(range(count-1), key=lower_scores.__getitem__)
    require(all(i == winner or upper_scores[i] < lower_scores[winner]
                for i in range(count-1)), "unresolved R maximum")
    return prime_count, boundary_poles, reduced_count, winner+1, F(lower_scores[winner], count*grid)


def phase_bins(box, count, grid):
    lower, upper = box
    vals = []
    for n in range(count):
        a = floor(grid*radix(n)*lower)
        require(a == floor(grid*radix(n)*upper), "unresolved phase")
        vals.append(a % grid)
    return vals


def discrepancy_certificate(values, grid):
    """Enumerate every cyclic consecutive block, including singleton/full-mass."""
    count = len(values)
    order = sorted(range(count), key=values.__getitem__)
    require(len(set(values)) == count, "phase order")
    candidates = []
    for rank, i in enumerate(order):
        for size in range(1, count+1):
            j = order[(rank+size-1) % count]
            span = (values[j]-values[i]) % grid
            candidates.append((size*grid-count*span, size, i, j))
    candidates.sort(reverse=True)
    best, size, i, j = candidates[0]
    require(best-candidates[1][0] > 2*count, "unresolved maximizing arc")
    # Independent one-sided empirical CDF extrema on the certified grid.
    deviations = [k*grid-count*values[idx] for k, idx in enumerate(order)]
    require(best == grid+max(deviations)-min(deviations), "CDF disagreement")
    return size, i, j, F(best-count, count*grid), F(best+count, count*grid)


def companion_rows(values, grid, lower, upper):
    lines = []
    for h in (5, 11):
        totals = [F(0) for _ in range(3)]
        centered = F(0)
        hit_counts = [0, 0, 0]
        for n in range(len(values)-h):
            mult = radix(n)*(radix(h)-1)
            offset = F(mult, 9) % 1
            require(offset == F(1, 3), "translation phase")
            z = F(values[n+h]-values[n], grid)
            for i, (c, t) in enumerate(((1, 0), (9, 0), (1, offset))):
                d = norm(c*z+t)
                direct = norm(c*mult*lower+t)
                require(abs(d-direct)+c*mult*(upper-lower) < F(c, grid),
                        "independent phase enclosure")
                err = F(c, grid)
                totals[i] += max(0, d-err)
                require(abs(d-F(1, 8)) > err, "unresolved threshold")
                hit_counts[i] += int(d > F(1, 8))
            e = norm(z+offset)
            guaranteed = abs(e-norm(offset))
            centered += max(0, guaranteed-F(1, grid))
            require(norm(9*e) == norm(9*z) and norm(9*z) <= 9*norm(z)
                    and norm(9*z) <= 9*guaranteed <= 9*norm(z), "companion return")
        bounds = [floor(10000*t*F(1, len(values))) for t in totals]
        returned = floor(10000*centered*F(1, len(values)))
        lines.append(f"h={h} hits={hit_counts} mean_lower_1e4={bounds} additive_return_1e4={returned}")
    return lines


def models_and_geometry(lower, upper):
    # A common dyadic correction places a rational translate arbitrarily near 0.
    denominator = radix(135)
    t = F(-floor(lower*denominator), denominator)
    require(0 <= lower+t < upper+t < F(1, radix(110)), "free origin")
    # A terminating origin strictly inside the certified joint pi enclosure.
    prec = 16
    while upper-lower <= F(4, prec):
        prec *= 16
    origin = F(floor(lower*prec)+1, prec)
    spike = 1
    while radix(spike) <= 4*prec:
        spike *= 2
    require(lower < origin and origin+F(2, radix(spike)) < upper, "sparse origin")
    # The reflected partner has identical unsigned companion data at every lag.
    for m in range(1, 25):
        for k in range(m):
            z = F(k, m)
            for h in (1, 3, 5, 11, 55):
                a = radix(h)-1
                e = norm(a*(z+F(1, 9)))
                require(min(norm(e-F(a, 9)), norm(-e-F(a, 9))) ==
                        abs(e-norm(F(a, 9))), "companion inverse")
                reflected = -z-F(2, 9)
                require(norm(9*a*z) == norm(9*a*reflected)
                        and e == norm(a*(reflected+F(1, 9))), "reflection")
    for q in (9, 11, 23, 99, 207, 253):
        images = {tuple((radix(h)-1)*j % q for h in (5, 11)) for j in range(q)}
        require(len(images) == q // gcd(q, 15), "joint cofactor")
    # Exhaust the finite predecessor-block implication on small rational orbits.
    trials = 0
    for b in (2, 3, 4, 16):
        for m in range(2, 15):
            for k in range(m):
                points = [k]
                for _ in range(23):
                    points.append(b*points[-1] % m)
                for h in (1, 5, 11):
                    power = 1
                    for _ in range(h):
                        power *= b
                    ds = [min(v, m-v) for v in
                          ((points[j+h]-points[j]) % m for j in range(24-h))]
                    for start in set(points):
                        inside = [(v-start) % m < 1 for v in points]
                        if not any(inside[j] and inside[j+h] for j in range(24-h)):
                            continue
                        # An arc of length 1/(2m) selects this single grid point.
                        for j, d in enumerate(ds):
                            for back in range(min(j, 3)+1):
                                scale = 1
                                for _ in range(back):
                                    scale *= b
                                if 2*d > power*scale:
                                    require(not inside[j-back], "short arc exclusion")
                                    trials += 1
    # Thin arcs containing several points, including wraps, at both target lags.
    m = radix(37)-1
    points = [radix(j) % m for j in range(96)]
    for h in (5, 11):
        hits = 0
        for width in (1 << 56, 1 << 64):
            for start in (0, -width//2, 1):
                inside = [(v-start) % m < width for v in points]
                require(any(inside[j] and inside[j+h] for j in range(96-h)),
                        "missing anchor pair")
                for j in range(96-h):
                    r = (points[j+h]-points[j]) % m
                    d = min(r, m-r)
                    for back in range(min(j, 8)+1):
                        if d > radix(h+back)*width:
                            require(not inside[j-back], "thin arc exclusion")
                            hits += 1
        require(hits > 0, "empty target-lag trials")
        trials += hits
    return trials


def main():
    audit()
    count, grid = 96, 1 << 48
    boxes = abs_boxes(164)
    lower, upper = max(lo for lo, _ in boxes), min(hi for _, hi in boxes)
    require(lower < upper, "disjoint absolute enclosures")
    values = phase_bins(boxes[0], count, grid)
    for box in boxes[1:]:
        require(values == phase_bins(box, count, grid), "three-formula grid")
    # Regroup in base 4096, retaining the partial final block in each residue class.
    h = F(0)
    complete_blocks = F(0)
    for n in range(count):
        h = 16*h + native(n)
        j = n % 3
        partial = sum(radix(j-s)*native(n-j+s) for s in range(j+1))
        grouped = radix(j+1)*complete_blocks + partial
        require(h == grouped, "base-4096 partial block")
        if j == 2:
            complete_blocks = 4096*complete_blocks + partial
    poles, boundary, reduced, lag, mean = linked_heads(count, lower, upper)
    size, i, j, lo, hi = discrepancy_certificate(values, grid)
    trials = models_and_geometry(lower, upper)
    lines = ["Phase 55 Wave II pi | exact arithmetic",
             f"N={count} aligned_bins={count} grid={grid} signed_pairs={count*(count-1)//2}",
             f"reduced_heads={reduced} fresh_pole_triples={poles} Bellard_present={boundary}",
             f"R_argmax={lag} R_lower={mean}",
             *companion_rows(values, grid, lower, upper),
             f"D block={size} first_shift={i} last_shift={j} enclosure=({lo},{hi})",
             f"finite_predecessor_exclusions={trials} free_and_sparse_origins=pass"]
    sys.stdout.buffer.write(("\n".join(lines)+"\n").encode("ascii"))


if __name__ == "__main__":
    main()
