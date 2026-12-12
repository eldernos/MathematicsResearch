#!/usr/bin/env python3
"""Exact Phase 60 Wave II logarithm exchange, with the sealed Hail packet as input."""

import ast
import json
import sys
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from math import gcd, isqrt, lcm, prod
from pathlib import Path


LOG_SCALE = 1 << 21
PACKET_HASH = "0630a959f74fb9d3bfb6fa3ad6277faaae5bb6244a00bc792475e6c3b8fa84b0"
MULTIPLIERS = (1, 3)
HALF = F(1, 2)


def require(condition, context):
    if not condition:
        raise ValueError(context)


def audit(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Assert, ast.Div)):
            raise ValueError(type(node).__name__)
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ('float', 'complex'):
            raise ValueError('inexact literal')
        if isinstance(node, ast.Name) and node.id in ('float', 'complex'):
            raise ValueError('inexact name')
        if isinstance(node, ast.Attribute) and node.attr in ('float', 'complex'):
            raise ValueError('inexact attribute')


def self_audit():
    audit(Path(__file__).read_bytes())
    for bad in ('1.0', '1j', 'float(1)', 'complex(1)', 'a.float(1)',
                'a.complex(1)', '1 / 2', 'x /= 2', 'assert True'):
        try:
            audit(bad)
        except ValueError:
            continue
        raise ValueError(('AST accepted', bad))


def emit(*values):
    sys.stdout.buffer.write((' '.join(map(str, values)) + '\n').encode('ascii'))


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def frac(x):
    return x - floor(x)


def nearest(x):
    return floor(x + F(1, 2))


def affine(interval, scale, shift=0):
    return interval[0] * scale + shift, interval[1] * scale + shift


def add(left, right):
    return left[0] + right[0], left[1] + right[1]


def subtract(left, right):
    return left[0] - right[1], left[1] - right[0]


def interval_floor(interval, context):
    lower, upper = interval
    first, last = floor(lower), ceil(upper) - 1
    require(lower < upper and first == last, (context, first % 4, last % 4))
    return first


def cantor_interval(core, digits):
    source = interval_floor(affine(core, 3 * 4**digits), 'Cantor source prefix')
    target = 0
    for index in range(digits - 1, -1, -1):
        digit = (source >> (2 * index)) % 4
        target = 4 * target + (1 if digit < 2 else 2)
    return F(3 * target + 1, 3 * 4**digits), F(3 * target + 2, 3 * 4**digits)


def build_heads(terminal):
    head, core, denominator = F(0), F(0), 1
    next_core = 3
    rows = {}
    for i in range(1, terminal + 1):
        head *= 2
        core *= 2
        if i == next_core:
            core += F(1, i)
            next_core *= 3
        else:
            head += F(1, i)
            denominator = lcm(denominator, i)
        if i % 2 == 0:
            rows[i] = head, core, denominator
    return rows


def ba_lift(q, logarithm):
    entry = q + 1
    grid = lcm(*range(1, (entry + 2) // 3 + 1))
    while gcd(grid, 210) > 1:
        grid //= gcd(grid, 210)
    if grid == 1:
        return F(0)
    prime_product = 9 * prod(p for p in range(entry + 1, 3 * q)
                             if all(p % d for d in range(2, isqrt(p) + 1)))
    selected = interval_floor(affine(logarithm, grid << entry, F(1, 2)), 'BA-268 entry')
    z = prime_product * (-selected * pow(prime_product, -1, grid) % grid)
    require((z + selected) % grid == 0 and z % prime_product == 0, 'BA-268 CRT')
    return F(z, grid << entry)


@cache
def log2_integer(value):
    exponent = value.bit_length() - 1
    power = 1 << exponent
    if value == power:
        return exponent * LOG_SCALE, exponent * LOG_SCALE
    ln_lower, ln_upper = small_log(F(value - power, value + power))
    two_lower, two_upper = small_log(F(1, 3))
    lower = exponent * LOG_SCALE + floor(ln_lower * F(LOG_SCALE * two_upper.denominator, two_upper.numerator))
    upper = exponent * LOG_SCALE + ceil(ln_upper * F(LOG_SCALE * two_lower.denominator, two_lower.numerator))
    return lower, upper


@cache
def small_log(v):
    power, total = v, F(0)
    for j in range(16):
        total += power * F(2, 2 * j + 1)
        power *= v * v
    tail_denominator = 33 * (1 - v * v)
    return total, total + 2 * power * F(tail_denominator.denominator, tail_denominator.numerator)


def log_linear(terms, size):
    lower = upper = 0
    for value, coefficient in terms:
        if coefficient == 0:
            continue
        low, high = log2_integer(value)
        if coefficient < 0:
            low, high = high, low
        lower += coefficient * low
        upper += coefficient * high
    return lower // size, -(-upper // size)


def power_product(values):
    return prod(value**value for value in values if value)


def entropy(table):
    columns = [sum(table[c][label] for c in range(4)) for label in range(4)]
    cells = [cell for row in table for cell in row]
    size, hits = sum(columns), sum(table[k][k] for k in range(4))
    misses = size - hits
    require(power_product(columns) * power_product((hits, misses))
            <= power_product(cells) * size**size * 3**misses, 'exact Fano comparison')
    conditional = [(col, col) for col in columns] + [(cell, -cell) for cell in cells]
    surplus = log_linear(conditional + [(3, -size)], size)
    fano = log_linear([(size, size), (hits, -hits), (misses, -misses), (3, misses)], size)
    require(surplus[1] - surplus[0] <= 5 and fano[1] - fano[0] <= 5, 'entropy precision')
    collision = F(0)
    character_energy = F(0)
    for label, column in enumerate(columns):
        if not column:
            continue
        counts = [table[c][label] for c in range(4)]
        collision += F(sum(cell**2 for cell in counts), size * column)
        real, imag, parity = fourier(counts)
        character_energy += F(2 * (real**2 + imag**2) + parity**2, size * column)
    require(4 * collision == 1 + character_energy, 'conditional Fourier energy')
    if collision <= F(5, 16):
        require(surplus[0] > 0, 'strict collision threshold')
    return hits, surplus, fano, collision


def fourier(counts):
    a, b, c, d = counts
    coefficients = (a - c, b - d, a + c - b - d)
    real, imag, parity = coefficients
    inverse = (2 * real + parity, 2 * imag - parity, -2 * real + parity, -2 * imag - parity)
    require(inverse == tuple(4 * count - sum(counts) for count in counts), 'Fourier inversion')
    return coefficients


def solve_linear(matrix):
    for j in range(len(matrix)):
        pivot = next(i for i in range(j, len(matrix)) if matrix[i][j])
        matrix[j], matrix[pivot] = matrix[pivot], matrix[j]
        entry = matrix[j][j]
        matrix[j] = [value * F(entry.denominator, entry.numerator) for value in matrix[j]]
        for i, row in enumerate(matrix):
            if i != j and row[j]:
                matrix[i] = [a - row[j] * b for a, b in zip(row, matrix[j])]
    return [row[-1] for row in matrix]


def ordinary_bounds(bits):
    # Floor every positive ordinary Taylor summand on a common dyadic grid.
    low = sum((1 << (bits - k)) // k for k in range(1, bits + 1))
    return F(low, 1 << bits), F(low + bits + 1, 1 << bits)



def digit(value):
    return floor(4 * value) % 4


def read_packet(path):
    data = path.read_bytes()
    require(sha256(data).hexdigest() == PACKET_HASH, "Hail packet digest")
    stages = json.loads(data)["stages"]
    result = {}
    separated = [0, 0]
    false_hits = []
    for stage in stages:
        entry = stage["result"]
        q, rows = entry["q"], entry["rows"]
        require([r["i"] for r in rows] == list(range(q + 1, 3*q, 2)), "complete packet")
        for row in rows:
            require(row["i"] == 2 * row["n"], "binary shift")
            mask = sum((c == l) << j for j, (c, l) in enumerate(zip(row["C_shifts"], row["L_shifts"])))
            require(mask == row["match_mask"], "genuine mask")
            for k, flag in enumerate(row["separated"]):
                separated[k] += flag
                if flag:
                    require(any(mask & (1 << j) and mask & (1 << h)
                                for j in range(9) for h in range(j) if (j-h) % 3),
                            "two matches in distinct classes modulo three")
            if row["short"] == row["L"] != row["C"]:
                false_hits.append((q, row["i"]))
        result[q] = rows
    require(sorted(result) == [9, 27, 81, 243, 729, 2187] and separated == [1989, 1765],
            "sealed coverage")
    require(false_hits == [(243, 422), (2187, 5168)], "full false-short ledger")
    emit("Hail rows=3276 separated", separated, "two-shift misses=0 false-short", false_hits)
    return result


def match_indices(u, v):
    return [j for j in range(9) if digit(3 * (v + F(j, 9))) == digit(u - v - F(j, 9))]


def geometry():
    # At exact separation s put the ideal g=u/4, at offset B=s/4 from a quarter.
    for s in (F(1, 5), F(4, 17)):
        u, b, spacing = s * F(1, 3), s * F(1, 4), F(1, 36)
        # Put a projected grid point just to the left of the strict match interval.
        v = u * F(1, 4) - b * F(1, 3) - F(1, 1000)
        indices = match_indices(u, v)
        require(len(indices) == 2 and (indices[0] - indices[1]) % 3, "sharp multiplicity")
        for k in (1, 2):
            margin = b - 3 * k * spacing * F(1, 4)
            require(margin > 0 and F(1, 4) - 2 * margin >= 3 * k * spacing, "clearance")
            # A point at each endpoint realizes equality in the k-th best clearance.
            v = u * F(1, 4) - (b-margin) * F(1, 3)
            margins = []
            for j in match_indices(u, v):
                g = v + F(j, 9)
                offsets = (frac(12*g) * F(1, 4), frac(4*(u-g)) * F(1, 4))
                margins.append(min(*offsets, *(F(1, 4)-x for x in offsets)))
            require(sorted(margins, reverse=True)[k-1] == margin, "sharp clearance witness")
            emit("separation", s, "k", k, "sharp common digit clearance", margin)
        emit("two-match witness u,v,j", u, u*F(1, 4)-b*F(1, 3)-F(1, 1000), indices)
    require(digit(F(1, 6)-F(1, 100)) == digit(F(1, 6)+F(1, 100)) and
            nearest(3*(F(1, 6)-F(1, 100))) != nearest(3*(F(1, 6)+F(1, 100))),
            "one dyadic digit does not settle a tripled half boundary")
    require([nearest(F(j, 2)) for j in (-3, -1, 1, 3)] == [-1, 0, 1, 2], "signed half-up")


def rounded_word(candidate, e, i):
    return (candidate + (1 << (e-i))) // (2 << (e-i))


def early_replacement():
    q, i = 27, 28
    w, e = 2*(5*q//8), 3*q-1
    t = e + lcm(*range(1,e+1)).bit_length() + 4
    f = sum(F(2,(2*k+1)*3**(2*k+1)) for k in range((t+3)//3))
    heads = build_heads(e)
    y,g,_ = heads[i]
    core = g*F(1,1 << i)
    broad = (f-core-F(2,(3*q) << (3*q)), f-core+F(1,1 << t))
    grid = q << (w+2)
    require(floor(grid*broad[0]) == floor(grid*broad[1]), "early counterexample grid")
    for b in MULTIPLIERS:
        true = interval_floor(affine(broad,b << i,HALF),"early true round")
        require(true == nearest(b*y)+1,"settled W row with a replacement")
        emit("counterexample q=27 i=28 b",b,"raw/true residues",nearest(b*y)%4,true%4)


def terminal(interval, e):
    return interval_floor(affine(interval, 4 << e), "terminal digit word")


def digits_at(word, e, i):
    return (word >> (e-i)) % 4


def histogram(word):
    return tuple(word.count(k) for k in range(4))


def sample(q, name, region, data):
    tables = [[[0] * 4 for _ in range(4)] for _ in range(9)]
    for r in data:
        for j in range(9):
            tables[j][r["c"][j]][r["l"][j]] += 1
    metrics = [entropy(table) for table in tables]
    hits = [m[0] for m in metrics]
    raw = [histogram([r["raw"][k] for r in data[1:]]) for k in range(2)]
    restored = [histogram([r["restored"][k] for r in data[1:]]) for k in range(2)]
    emit(q, name, region, "rows", len(data), "hits", hits, "raw", raw, "restored", restored,
         "entry raw/restored", data[0]["raw"], data[0]["restored"])
    emit("native C by L", tables[0], "H-log2(3) / 2^-21", metrics[0][1],
         "Fano / 2^-21", metrics[0][2], "K", metrics[0][3])
    if region == "W":
        emit("shift H-log2(3) / 2^-21", [m[1] for m in metrics])
        for b in range(2):
            shifted = [histogram([r["shift_raw"][b][j] for r in data[1:]]) for j in range(9)]
            require(shifted[0] == raw[b], "shifted raw origin")
            emit("raw", MULTIPLIERS[b], "all nine", shifted)
    if name == "literal":
        require(metrics[0][1][0] > 0, "literal positive entropy excess on tested samples")
    elif name == "third":
        require(hits[0] == hits[6] == 0 and hits[3] == len(data), "one-third shifts")
        if region == "B":
            require(all(hits[j] == 2*q//9 for j in (1, 2, 4, 5, 7, 8)), "one-third full law")
    elif name == "coupled":
        require(hits[0] == 0, "digit-coupled native avoidance")
    elif region == "W":
        require(hits == [0]*9 and all(hist[0] == len(data)-1 for hist in restored),
                "BA protected window")


def verify_entries(q, rows, heads):
    by_shift = {r["i"]: r for r in rows}
    if q == 243:
        require([by_shift[i]["l"][0] for i in (246,248,250)] == [3,3,0] and
                [by_shift[i]["c"][0] for i in (246,248,250)] == [2,0,3], "243 guarded block")
        return
    expected = [(738,57280,20,"030","5f88ba5666355fb8567ef6486d796ca37e51dc9fc7ee9db059f04f29b62dddff"),
                (900,69440,28,"001","3feef299042650db1d3c6f71b05de8363171c131ea45ea52e7f47d51dc2c960d")]
    for i, residue, quotient, word, digest in expected:
        y, _, den = heads[i]
        num = den * y
        require(num.denominator == 1 and den == lcm(*range(1, i+1))//3, "unwrapped E")
        encoded = sha256(str(num.numerator).encode("ascii")).hexdigest()
        k, w = divmod(num.numerator, 124416)
        require((w,k%64,encoded) == (residue,quotient,digest), "entry absolute digest/seed")
        block = [by_shift[j] for j in range(i,i+12,2)]
        require([r["l"][0] for r in block] == [3,3,0,2,1,0], "guarded common label")
        require("".join(str(r["c"][0]) for r in block[:3]) == word ==
                "".join(str(digit(heads[j][0])) for j in range(i,i+6,2)), "placed word")
        emit("entry", i, "J sha256", encoded, "seed", w, "quotient mod64", k%64, "word", word,
             "raw/restored at entry", block[0]["raw"], block[0]["restored"])
    drift = sum(F(1 << (162-k),738+k) for k in range(1,163))
    require(heads[900][0] == 4**81 * heads[738][0] + drift, "unwrapped shared origin")

def verify_packet(q, sealed):
    i0, e, w = q+1, 3*q-1, 2*(5*q//8)
    shifts = list(range(i0,e+1,2))
    size = shifts.index(w)+1
    den_all = lcm(*range(1,e+1))
    t = e + den_all.bit_length() + 4
    m = (t+3)//3
    f = sum(F(2,(2*k+1)*3**(2*k+1)) for k in range(m))
    log = ordinary_bounds(2*t+32)
    err = F(1,1 << t)
    require(f < log[0] < log[1] < f+err, "one atanh prefix")
    heads = build_heads(e)
    core_head = heads[e][1] * F(1,1 << e)
    tail_bound = F(2,(3*q) << (3*q))
    core_lower = core_head + tail_bound*HALF
    core = (core_lower, core_lower + F(2,(9*q) << (9*q)))
    broad = (f-core_head-tail_bound, f+err-core_head)
    fine = subtract(log,core)
    common = q << (w+2)
    require((common*core_head).denominator == 1 and common**3*(err+tail_bound)**2 < 1,
            "common smooth denominator margin")
    require(floor(common*broad[0]) == floor(common*broad[1]), "full smooth grid agreement on W")
    # An independent read of J_e subtracts the ordinary tail through t.
    tail = sum(F(1,k << (k-e)) for k in range(e+1,t+1))
    y, _, den = heads[e]
    last_num = nearest(den*((1 << e)*(f-core_head)-tail))
    require(last_num == den*y and den*(1 << e)*err < F(1,16), "terminal atanh J_e")
    if q == 729:
        for ell in (738,900):
            head,_,den_ell = heads[ell]
            tail_ell = tail*F(1,1 << (e-ell)) + sum(F(1,k << (k-ell)) for k in range(ell+1,e+1))
            anchor = den_ell*((1 << ell)*(f-core_head)-tail_ell)
            require(-F(1,16) < anchor-den_ell*head < F(1,16*(t+1)) and nearest(anchor)==den_ell*head,
                    "direct unwrapped atanh rounding at paired entries")
    backward = F(last_num,den)
    for i in range(e,i0-1,-1):
        if i % 2 == 0:
            require(backward == heads[i][0], "backward absolute numerator")
        backward = (backward-F(1,i))*HALF  # no core index in [q+1,e]
    lift = ba_lift(q,log)
    require(lift > 0, "nontrivial protected lift")
    cantor = cantor_interval(core,e//2+48)
    origins = {"literal": (F(0),F(0)), "BA": (lift,lift),
               "third": subtract(affine(core,4,F(1,3)),log),
               "coupled": subtract(add(affine(core,4),cantor),log)}
    # Independent total and remainder enclosures avoid subtracting two approximations to S.
    remainders = {"literal": fine, "BA": affine(fine,1,lift),
                  "third": affine(core,3,F(1,3)), "coupled": add(affine(core,3),cantor)}
    translations = [F(j,9) for j in range(9)]
    labels = [terminal(affine(core,3,3*r),e) for r in translations]
    emit("packet", q, "binary i0,w,e", i0,w,e, "N window/packet", size, q, "t,m", t,m)
    for name, delta in origins.items():
        rem = remainders[name]
        words = [terminal(affine(rem,1,-r),e) for r in translations]
        data = []
        for k,(i,seal) in enumerate(zip(shifts,sealed)):
            scale = 1 << i
            y,g,den = heads[i]
            c = [digits_at(word,e,i) for word in words]
            l = [digits_at(word,e,i) for word in labels]
            require(l == seal["L_shifts"] and l[0] == digit(F(-3*pow(4,k,q),q)), "same clock")
            # Use the actual translated origin, preserving the short Taylor tail.
            if delta[0] == delta[1]:
                base = y+scale*delta[0]
                raw = [[nearest(b*(base-scale*r))%4 for r in translations] for b in MULTIPLIERS]
                restored = [nearest(b*(base+g))%4 for b in MULTIPLIERS]
            else:
                base = affine(delta,scale,y)
                raw = [[interval_floor(affine(base,b,HALF-b*scale*r),"control raw")%4
                        for r in translations] for b in MULTIPLIERS]
                restored = [interval_floor(affine(base,b,HALF+b*g),"control restored")%4
                            for b in MULTIPLIERS]
            row = dict(i=i,c=c,l=l,shift_raw=raw,raw=[v[0] for v in raw],restored=restored)
            data.append(row)
            if name == "literal":
                require(c == seal["C_shifts"] and digit(y) == seal["short"] and
                        restored == [seal["rounded"][str(b)] for b in MULTIPLIERS], "Hail same-row words")
                sep = []
                for num,d in ((1,5),(4,17)):
                    cell = interval_floor(affine(log,3*d*scale),"separation")%d
                    sep.append(num <= cell < d-num)
                require(sep == seal["separated"], "Hail same-row lags")
                raw_num = den*y
                require(raw_num.denominator == 1 and all(row["raw"][h] ==
                        ((2*b*raw_num.numerator+den)%(8*den))//(2*den)
                        for h,b in enumerate(MULTIPLIERS)), "half-up lattice residues")
            elif name in ("BA","third"):
                key = "BA268_original" if name == "BA" else "one_third"
                require(c[0] == seal[key], "same Hail control")
            if name == "BA":
                require((den*scale*lift).denominator == 1 and den*scale*lift >= 1,
                        "BA changes the absolute numerator")
            if k < size and name in ("third","coupled"):
                require(delta[1] < 0 or delta[0] > 0, "unadjusted origin rejects control")
        for region,sample_rows in (("W",data[:size]),("B",data)):
            sample(q,name,region,sample_rows)
        if name != "literal":
            continue
        verify_entries(q,data,heads)
        for j,r in enumerate(translations):
            end_digits = [floor((4 << e)*(x-r)) for x in broad]
            for i,row in zip(shifts[:size],data):
                require(all(digits_at(a,e,i) == row["c"][j] for a in end_digits), "W quarter endpoints")
            for h,b in enumerate(MULTIPLIERS):
                lo,hi = affine(broad,b << (e+1),-(b << (e+1))*r)
                left,right = floor(lo),ceil(hi)-1
                require(0 <= right-left <= 1, "coarse rounded bracket")
                exact = interval_floor(affine(rem,b << (e+1),-(b << (e+1))*r),"rounded terminal")
                require(left <= exact <= right, "genuine common candidate")
                ambiguous, changed = [], []
                for i,row in zip(shifts,data):
                    a,z = rounded_word(left,e,i),rounded_word(right,e,i)
                    true = rounded_word(exact,e,i)
                    short = nearest(b*(heads[i][0]-(1 << i)*r))
                    if a != z:
                        ambiguous.append(i)
                    if true != short:
                        require(true == short+1,"rounding replacement direction")
                        changed.append(i)
                    require(short%4 == row["shift_raw"][h][j], "shift raw comparison")
                require(len(ambiguous)<=1 and all(i>w for i in ambiguous),"zero early rounded ambiguity")
                if j == 0:
                    emit(q,"native b",b,"ambiguous B",ambiguous,"true minus raw changes B",changed,
                         "changes W",[i for i in changed if i<=w])
                elif any(i0<i<=w for i in changed):
                    emit(q,"shift",j,"b",b,"internal W replacements",[i for i in changed if i0<i<=w])


def digit_cdf(digits, denominator, low, high):
    # Distribution of (a+V')/4 with equal weights and support [low,high].
    interior = [k for k in range(floor(low*denominator),ceil(high*denominator)+1)
                if low < F(k,denominator) < high]
    matrix = []
    for k in interior:
        images = [4*k-denominator*a for a in digits]
        matrix.append([F(len(digits)*(k==j)-images.count(j)) for j in interior]
                      + [F(sum(z >= high*denominator for z in images))])
    vals = dict(zip(interior,solve_linear(matrix)))
    @cache
    def cdf(x):
        if x <= low:
            return F(0)
        if x >= high:
            return F(1)
        k = x*denominator
        if k.denominator == 1:
            return vals[int(k)]
        require((72*x).denominator == 1,"CDF dyadic refinement of ninth grid")
        return sum(cdf(4*x-a) for a in digits)*F(1,len(digits))
    require(all(len(digits)*cdf(F(k,denominator)) ==
                sum(cdf(F(4*k,denominator)-a) for a in digits) for k in interior),"CDF equations")
    return cdf


def cyclic_affine(start, step):
    # Each state has one unresolved child. Sum a finite prefix and any geometric cycle.
    seen = {}
    x, total, weight = start, F(0), F(1)
    while x not in seen:
        seen[x] = total, weight
        value, factor, child = step(x)
        total += weight*value
        weight *= factor
        if not weight:
            return total
        x = child
    base, old_weight = seen[x]
    return base + F(total-base,1-F(weight,old_weight))


def cantor_controls():
    inc = (1,2,4,5)
    cdf = digit_cdf(inc,9,F(1,3),F(5,3))
    require(cdf(F(1)) == HALF, "coupled carry")
    for b,expected in zip(MULTIPLIERS,((3,12,21,12),(13,12,11,12))):
        masses = [F(0)]*4
        for a in range(8*b):
            masses[a%4] += cdf(F(2*a+1,8*b))-cdf(F(2*a-1,8*b))
        require([x*48 for x in masses] == list(expected), "coupled limiting raw vector")
        emit("coupled raw",b,[str(x) for x in masses])
    total_cdf = digit_cdf((3,7,14,18),1,F(1),F(6))
    for b, expected in zip(MULTIPLIERS,((23,20,17,20),(29,20,11,20))):
        masses = [F(0)]*4
        for digit_cell in range(64):
            for k in range(3):
                left = F(3*(2*digit_cell-1),8*b)-4*k
                right = F(3*(2*digit_cell+1),8*b)-4*k
                masses[digit_cell%4] += (total_cdf(right)-total_cdf(left))*F(1,3)
        require([80*x for x in masses] == list(expected), "coupled total restored law")
        emit("coupled restored",b,[str(x) for x in masses])
    def joint_step(state):
        x,z = state
        if x <= 0 or z <= F(1,3):
            return 0,0,None
        if x >= 1:
            return cdf(z),0,None
        if z >= F(5,3):
            return x,0,None
        d = floor(4*x)
        return (sum(cdf(4*z-a) for a in inc[:d])*F(1,4),F(1,4),(4*x-d,4*z-inc[d]))
    @cache
    def joint(x,z):
        return cyclic_affine((x,z),joint_step)
    def stop_step(x):
        if x <= F(1,3):
            return 0,0,None
        if x >= F(2,3):
            return x-HALF,0,None
        a,b = 4*x-1,4*x-2
        if a >= F(2,3):
            return (a-HALF)*F(1,8),F(1,8),b
        return 0,F(1,8),a
    @cache
    def stop(x):
        return cyclic_affine(x,stop_step)
    coupled, fair = [], []
    for j in range(9):
        coupled_mass = fair_mass = F(0)
        for n in range(3):
            r = F((4**n*j)%9,9)
            # Label digit at t+3r, remainder at V-r. Intersect lifted half-open cells.
            for a in range(floor(12*r),ceil(4+12*r)):
                x0,x1 = F(a,4)-3*r,F(a+1,4)-3*r
                for k in range(-4,8):
                    if k%4 != a%4:
                        continue
                    z0,z1 = F(k,4)+r,F(k+1,4)+r
                    coupled_mass += joint(x1,z1)-joint(x0,z1)-joint(x1,z0)+joint(x0,z0)
            center = frac(4*r)
            for z in (center-1,center,center+1):
                fair_mass += 4*(stop(z+F(1,4))-2*stop(z)+stop(z-F(1,4)))
        coupled.append(coupled_mass*F(1,3))
        fair.append(fair_mass*F(1,3))
    for j in range(9):
        ix = 0 if j==0 else (1 if j%3 else 2)
        require(coupled[j]==(0,F(3,14),F(1,3))[ix] and fair[j]==(0,F(205,864),F(5,12))[ix],
                "Cantor shifted laws")
    emit("coupled all nine", [str(x) for x in coupled])
    emit("fair all nine", [str(x) for x in fair])
    # Exact native increment probabilities in the fair product law.
    prob_one = 4*stop(HALF)
    law = (prob_one,1-2*prob_one,prob_one)
    require(law == (F(1,4),HALF,F(1,4)), "fair conditional law")
    emit("fair native off-diagonal increments", [str(x) for x in law], "entropy=3/2")


def main():
    self_audit()
    path = Path(sys.argv[1]) if len(sys.argv)>1 else (
        Path(__file__).resolve().parents[1].joinpath("notes/phase60/manifests/p60-ln2-same-rows-results.json"))
    packets = read_packet(path)
    geometry()
    early_replacement()
    cantor_controls()
    for q in (243,729):
        verify_packet(q,packets[q])


if __name__ == "__main__":
    main()
