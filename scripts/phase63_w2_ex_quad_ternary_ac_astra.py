"""Finite certificate for the Phase 63 A x C initialized-square exchange."""

import ast
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
import sys


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def rejects(action):
    try:
        action()
    except ValueError:
        return
    raise ValueError("inactive rejection path")


def audit(source):
    ban = {"float", "complex", "eval", "exec", "__import__", "compile", "pow",
           "__pow__", "__rpow__", "__ipow__", "__truediv__"}
    for node in ast.walk(ast.parse(source)):
        check(not isinstance(node, (ast.Assert, ast.Div)), "forbidden syntax")
        if isinstance(node, ast.Constant):
            check(type(node.value) in (int, bool, str, bytes, type(None)), "literal")
        for field in ("id", "attr", "name", "asname", "arg", "module"):
            label = getattr(node, field, None)
            if isinstance(label, str):
                check(not ban.intersection(label.split(".")), "forbidden name")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            check(isinstance(node.right, ast.Constant) and type(node.right.value) is int
                  and node.right.value >= 0, "require a nonnegative literal exponent")
        if isinstance(node, ast.AugAssign):
            check(not isinstance(node.op, ast.Pow), "augmented power")


def self_test():
    raw = Path(__file__).read_bytes()
    check(b"\r" not in raw and raw.endswith(b"\n"), "source line endings")
    audit(raw)
    bad = ("0.0", "3e5", "1j", "float(3)", "complex(2)", "1/2", "x/=3",
           "assert True", "eval('0')", "exec('pass')", "__import__('math')",
           "builtins.__import__('x')", "a.float", "from builtins import eval as e",
           "import builtins as complex", "2**-1", "2**(2-3)", "2**k", "a**=-1",
           "pow(2,-1)", "n.__pow__(-1)")
    for fixture in bad:
        rejects(lambda: audit(fixture))
    audit("a=Q(1,2)\nb=7**2//3")
    rejects(lambda: check(False, "failure probe"))
    rejects(lambda: separated([2, 3, 4]))
    rejects(lambda: norm_pair(3, 5, 1, 1, 1, 1, 3, 0))
    return len(bad)


def margins():
    pi_low = 4 * sum(Q(1 if k % 2 == 0 else -1, 2*k+1) for k in range(1024))
    check(Q(25, 8) < pi_low < pi_low + Q(4, 2049) < Q(22, 7), "pi enclosure")
    out = []
    for k, w, terms, loglow, c2, neigh, tau, target in (
        (8, Q(27, 5), 4, Q(5, 3), Q(28, 11), Q(4, 5), Q(11, 10), Q(1, 4)),
        (128, Q(21), 11, Q(3), Q(14, 11), Q(1, 7), Q(1, 2), Q(1, 100)),
    ):
        check((w*w-2*k+1)**2 < 4*k*(k-1), "log argument")
        z = (w-1) * Q(1, w+1)
        term = z
        logsum = 0
        for i in range(terms):
            logsum += 2 * term * Q(1, 2*i+1)
            term *= z*z
        check(logsum > loglow, "log lower bound")
        leading = 8 if k == 8 else 4
        check(Q(leading, 1) <= Q(25, 8)*neigh*neigh*Q(k, 2), "neighborhood")
        lower = c2 * (1 + 2*loglow) * Q(1, 4*k) - Q(2, k)
        cost = target * max(tau*Q(1, 3), Q(neigh, 2*tau))
        check(lower > cost, "strict rectangle margin")
        out.append(lower - cost)
    scale = Q(27, 16)
    check(scale**4 > 8 and 4*Q(8, 5)*scale < 11 and 3*Q(8, 7)*scale < 6,
          "overshoot conversion")
    check(4*scale == Q(27, 4) and Q(2, 3)**5*67**5 < 40**4*9*8, "gate scale")
    check(8*(1 << 16)*4 == 1 << 21 and Q(3, 4*96) == Q(1, 128)
          and Q(3, 4*27) == Q(1, 36), "old and new residuals")
    check(Q(5, 8*27)-Q(8, 5*512)-Q(1, 50) == Q(1, 43200), "narrow test")
    for a in range(1, 65):
        means = []
        for start in range(1, 2*a+1):
            path = []
            current = start
            while current not in path:
                path.append(current)
                nxt = (2*current-1) % (2*a) + 1
                check(2*current-nxt in (0, 2*a), "binary baseline column")
                current = nxt
            cycle = path[path.index(current):]
            means.append(Q(sum(cycle), a*len(cycle)))
        check(0 < min(means) <= 2 and (min(means) == 2) == (a & (a-1) == 0),
              "positive cycle floor")
    return out


def statistics(v):
    r = Counter(x+y for x in v for y in v)
    bad = {s: {x for x in v if s-x in v} for s in r if r[s] > 2}
    degree = Counter(x for fiber in bad.values() for x in fiber)
    return sum(len(f)-2 for f in bad.values()), degree, bad


def rectangles(v, detail):
    excess, degree, bad = statistics(v)
    starts = {}
    for x, y in combinations(sorted(v), 2):
        starts.setdefault(y-x, []).append(x)
    loss = sum(max(0, len(f)-2) for f in starts.values())
    wedges = sum(d*(d-1)//2 for d in degree.values())
    check(sum(degree.values()) <= 2*excess+len(v), "incident mass")
    check(3*loss <= wedges, "reciprocal rectangle inequality")
    if detail:
        encoded = set()
        lhs = rhs = 0
        for h, f in starts.items():
            a = len(f)
            for u, w in combinations(f, 2):
                d = w-u
                b = len(starts[d])
                check(u in starts[d] and u+h in starts[d], "transpose")
                check(b >= 2 and a >= 2, "sides")
                lhs += Q(a-2, b-1)
                for x in f:
                    if x in (u, w):
                        continue
                    s, t = x+u+h, x+w+h
                    key = (s, t, x, x+h)
                    check(key not in encoded and {x, x+h} <= bad[s] & bad[t],
                          "rectangle injection")
                    encoded.add(key)
        for s, t in combinations(sorted(bad), 2):
            count = len(bad[s] & bad[t])
            if count >= 2:
                b = len(starts[t-s])
                check(count <= b, "dual codegree")
                rhs += Q(count*(count-1), 2*(b-1))
        check(3*loss <= 2*lhs <= 2*rhs <= wedges, "weighted count")
    return loss


def close_pairs(v, width):
    return sum(y-x <= width for x, y in combinations(sorted(v), 2))


def deletion(v, width, tau):
    original, _, _ = statistics(v)
    neighbors = max((sum(abs(x-y) <= width for y in v) for x in v), default=0)
    w = set(v)
    while True:
        remaining, deg, _ = statistics(w)
        if max(deg.values(), default=0) <= tau:
            break
        w.remove(max(deg, key=lambda x: (deg[x], x)))
    removed = len(v)-len(w)
    check(2*tau*removed <= original-remaining+2*len(v), "deletion loss")
    extra = rectangles(w, False)
    check(close_pairs(v, width) <= 2*width+extra+removed*neighbors, "restore pairs")
    check(6*extra <= tau*(2*remaining+len(w)), "retained cost")
    return removed


def finite_sets():
    rich = removed = 0
    for mask in range(1 << 11):
        v = {i+1 for i in range(11) if mask & (1 << i)}
        rich += int(rectangles(v, True) > 0)
        removed += deletion(v, 3, 1+mask % 5)
    check(rich > 0 and removed > 0, "nonvacuous finite sets")
    return rich, removed


def separated(values):
    n = len(values)
    check(len({a+b for i, a in enumerate(values) for b in values[i:]}) == n*(n+1)//2,
          "nonpermutation sum collision")


def norm_pair(radix, delta, fi, fj, linear, h, qj, word):
    check(word > 0 and abs(fj-h*h*fi) == abs(word*(h*linear+word)), "norm transport")
    g = gcd(fi, fj)
    g0 = g // gcd(g, word)
    check(gcd(radix, g) == 1 and (h*linear+word) % g0 == 0, "linear divisor")
    check((delta*qj*qj-word*word) % g0 == 0, "discriminant divisor")
    return g


def norm_window(radix, delta, p, q, f, linear, indices, ell, wrap=False):
    scores = []
    bins = []
    for i in indices:
        val = f[i] % (8*q[i]) if wrap else f[i]
        bins.append(q[ell]*val // q[i])
    separated(bins)
    for i, j in combinations(indices, 2):
        h = q[j-i]
        word = p[j]-h*p[i]
        g = norm_pair(radix, delta, f[i], f[j], linear[i], h, q[j], word)
        scores.append((g, i, j))
    count = len(indices)
    excess = statistics(set(indices))[0]
    check(excess > 0 and rectangles(set(indices), False) > 0, "positional collisions")
    return count, excess, max(scores)


def powers(base, n):
    q = [1]
    for _ in range(n):
        q.append(q[-1]*base)
    return q


def convolution(d):
    raw = bytearray(2*len(d))
    raw[::2] = bytes(d)
    check(len(d) < 1 << 16, "packed column overflow")
    square = (int.from_bytes(raw, "little")**2).to_bytes(4*len(d), "little")
    r = [int.from_bytes(square[j:j+2], "little") for j in range(0, 2*len(d), 2)]
    for i in [*range(257), len(d)//2, len(d)-1]:
        check(r[i] == sum(d[j]*d[i-j] for j in range(1, i)), "packed square")
    return r


def binary(h, c):
    limit = 32896
    end = limit+80
    delta = h*h-4*c
    scale = 1 << end
    a = (h*scale-isqrt(delta*scale*scale)-1)//2
    x = isqrt(2*scale*scale) if h == 4 else (scale+isqrt(5*scale*scale))//2
    check(a + x == 2*scale-1, "complement floors")
    d = [0] + [int(v) for v in format(a, f"0{end}b")]
    y = [0] + [1-v for v in d[1:]]
    r, ry = convolution(d), convolution(y)
    occ = [i for i in range(1, end+1) if d[i]]
    check(occ[-1] > limit, "successor guard")
    s = ordinary = tail = prefix = 0
    t, u, norm, lin = [-c], 1, c, -h
    sig, energy, excess = [0], [0], [0]
    early_p, early_f, early_lin = [0], [c], [-h]
    ordinary_excess = ordinary_pairs = 0
    for i in range(1, end+1):
        bit = d[i]
        s += bit
        ordinary += y[i]
        tail = 4*tail+bit*(4*prefix+1)-(r[i] << i)
        prefix = 2*prefix+bit
        norm, lin = 4*norm+bit*(2*lin+1), 2*lin+2*bit
        check(norm > 0 > norm+lin+1, "root bracket")
        t.append(2*t[-1]-r[i]+h*bit)
        check(-h < t[i] < s and (t[i] << i) == tail-norm, "initialized reflected square")
        u = 2*u-ry[i]-(h-2)*y[i]
        check(0 < u <= ordinary+h and r[i]+i-1-2*(s-bit) == ry[i], "positive branch")
        ordinary_pairs += ry[i]
        ordinary_excess += max(0, ry[i]-2)
        sig.append(i if r[i] else sig[-1])
        energy.append(energy[-1]+(r[i]-2)**2)
        excess.append(excess[-1]+max(0, r[i]-2))
        if i <= 256:
            early_p.append(prefix)
            early_f.append(norm)
            early_lin.append(lin)
    check(ordinary_excess <= 2*(ordinary_pairs-2*end)+20*(ordinary+1),
          "positive excess bound")
    zeros = [i for i in range(1, limit+1) if t[i] == 0]
    check(zeros == ([1, 4, 6, 9, 10] if h == 4 else [5, 12, 21]), "zero list")
    for i, j in combinations(zeros, 2):
        balance = 0
        for m in range(i+1, j+1):
            balance = 2*balance+h*d[m]-r[m]
            check(balance == t[m], "zero transport")
        check(balance == 0, "end balance")
    for word in (d, y):
        v = {i for i in range(1, 129) if word[i]}
        check(rectangles(v, False) > 0 and deletion(v, 16, 4) > 0, "root deletion")
    # Test the shift witnesses also away from passes. No passing overlap
    # occurs in this scan, so checking only selected overlaps would be vacuous.
    first = occ[0]
    witness_keys = set()
    for j in range(1, 257):
        if r[j] < 3:
            continue
        b, e = [i for i in range(1, j//2+1) if d[i] and d[j-i]][:2]
        key = (e-b, b, j-e)
        check(key not in witness_keys and sum(key) == j and b < j-e, "overlap injection")
        witness_keys.add(key)
        tau = next(i for i in range(j+1, end+1) if r[i])
        for x0 in (b, e, j-b, j-e):
            check(not any(d[x0+1:x0+tau-j]), "overlap clearance")
    check(any(t[j] == 0 and r[j] >= 4 for j in range(1, 257)), "zero with overlap")
    lengths = Counter()
    passes, rows = [], []
    candidates = tested = 0
    used = set()
    last = column_prefix = 0
    for p, right in zip(occ, occ[1:]):
        if p > limit:
            break
        lengths[right-p] += 1
        cutoff = right-3
        if cutoff < p:
            continue
        tested += 1
        start = max(p, sig[cutoff])
        run = [m for m in range(p, cutoff+1) if not t[m]]
        check(run == (list(range(start, cutoff+1)) if not t[cutoff] else []), "zero run")
        if run:
            passes.append((p, right, start))
        if p <= first or cutoff < p+first:
            continue
        ap = a >> (end-p)
        dp = ap*ap-(h*ap << p)+(c << (2*p))
        check(dp > 0 and dp % 2 == 1, "primitive norm")
        for j in range(p+first, cutoff+1):
            if not r[j]:
                continue
            candidates += 1
            check(j < 2*p, "positive old-square range")
            # Accumulate L_j independently of T. No new digit can enter it.
            for m in range(last+1, j+1):
                column_prefix = 2*column_prefix+r[m]
            last = j
            w = ap*ap-(column_prefix << (2*p-j))
            if p <= 256:
                brute = sum(1 << (2*p-b-e) for b in range(1, p+1) if d[b]
                            for e in range(1, p+1) if d[e] and b+e > j)
                check(w == brute, "direct old-square tail")
            check(w-dp == t[j] << (2*p-j), "row identity")
            if w != dp:
                continue
            check(run and j == start and r[j] == 2*t[j-1], "unique selected column")
            if r[j] == 2:
                key = ("diagonal", (j-1)//2)
                check(j % 2 and d[key[1]], "diagonal witness")
            else:
                b, e = [i for i in range(1, j//2+1) if d[i] and d[j-i]][:2]
                key = ("overlap", e-b, b, j-e)
                check(r[j] >= 4 and sum(key[1:]) == j, "shift witness")
            check(key not in used, "witness reused")
            used.add(key)
            tau = next(i for i in range(j+1, right+first+1) if r[i])
            check(right-2 <= tau <= right+first, "clearance")
            rows.append((p, right, j, tau, excess[j]-excess[p-1]))
    check(passes == ([(1, 4, 1)] if h == 4 else [(3, 8, 5)]), "passing gaps")
    check(len(rows) == int(h == 3), "selected count")
    # Even a truncated support through the guard contains both images for each gap pair.
    repeated = sum(n*(n-1) for n in lengths.values())
    check(repeated <= 2*sum(max(0, v-2) for v in r[:2*limit+1])+len(occ),
          "multiplicity charge")
    terminal = screened = pos = 0
    admitted = Counter()
    for n in range(2, limit+1, 2):
        while occ[pos] <= n:
            admitted[occ[pos+1]-occ[pos]] += 1
            pos += 1
        weight = 0
        for p, right, j in passes:
            b = max(0, min(n, right-3)-j+1)
            terminal += int(b > 0 and n < right)
            weight += b
        if 16384 <= n <= 16512 or 32768 <= n <= 32896:
            check(weight == 1 and (100*weight)**10 > n and
                  50*energy[n//2] >= 87*(n//2), "frozen cut")
            screened += 1
        for p, right, j, tau, cost in rows:
            if j <= n:
                b = min(n, right-3)-j+1
                check(0 <= min(n+1, tau)-j-b <= first+2, "clipped charge")
                md = admitted[right-p]
                low = md-1 < (1 << 21)*b and cost < 32*b and (512*b)**4 > n
                check(low and (100*b)**10 > n, "finite reduced row")
    check(terminal > 0 and screened == 130, "terminal and split coverage")
    q = powers(2, 256)
    ii = [i for i in occ if 64 <= i <= 256]
    sample = norm_window(2, delta, early_p, q, early_f, early_lin, ii, 64)
    zero_edge = next(i for i in ii if i < 256 and not d[i+1])
    check(early_f[zero_edge+1] == 4*early_f[zero_edge] > 4, "same anchor")
    return (s, ordinary, tested, candidates, passes, len(rows), screened,
            len(witness_keys), sample, zero_edge)


def trits(number, width):
    ans = [0]*(width+1)
    for i in range(width, 0, -1):
        number, ans[i] = divmod(number, 3)
    check(number == 1, "integer cell")
    return ans


def ternary_word(b, n):
    q = powers(3, n)[-1]
    return trits(isqrt(2*q*q) if b == 0 else (q+isqrt(5*q*q))//2, n)


def trial_words():
    phi = ternary_word(-1, 8)+[0]*6
    yield "periodic", -1, phi+[0, 2]*121, ()
    blocks = ("02022", "02222")
    sparse = phi+[2, 2]
    for m, local, mask in ((42, "02202", 103), (148, "02220", 54), (360, "02000", 13)):
        sparse.extend(map(int, (blocks[0]*m)[:m-len(sparse)]+local))
        sparse.extend(map(int, (blocks[0]*m)[:max(0, 2*m-39-len(sparse))]))
        for k in range(7, -1, -1):
            sparse.extend(map(int, blocks[(mask >> k) & 1]))
        sparse.extend([0, 2, 0, 2, 2, 2])
    yield "sparse", -1, sparse, (42, 148, 360)
    trial = ternary_word(0, 8)+[0]*8
    for i in range(17, 551):
        bit = sha256(str(i).encode("ascii")).digest()[0] & 1
        trial.append(2*(i % 25 if i % 25 < 2 else bit))
    # W1-C2's actual prescriptions, in absolute positions.
    masks = ((156, "022200", "00000222020000"), (181, "022000", "00000020000000"),
             (207, "022200", "00000202000000"), (231, "020000", "00002200220000"),
             (256, "022000", "00000202020000"))
    for m, early, late in masks:
        trial[m:m+6] = map(int, early)
        trial[2*m-9:2*m+5] = map(int, late)
    yield "mesh", 0, trial, tuple(t[0] for t in masks)


def rounded(p, q, delta, i, n):
    a = q[2*i-n]
    w = p[n]-q[n-i]*p[i]
    early, late = p[i+4]-81*p[i], p[n+4]-81*p[n]
    rad = (81*w+late)*81*a
    offset = (p[i]**2 % a)*6561-early**2
    denom = 6561*a
    root = delta*rad*rad
    k = (isqrt(root)+offset)//denom
    # For phi, 36 does not divide the denominator. Compare after scaling.
    factor = 36 if delta == 5 else 27
    lo = (k*denom-offset)*factor+denom
    hi = ((k+1)*denom-offset)*factor-denom
    return (lo > 0 and root*factor*factor < lo*lo) or hi < 0 or root*factor*factor > hi*hi


def outer_run(d, p, q, b, c, anchor, reflected, genuine):
    if reflected:
        b, c = -4-b, c-4-2*b

    def floor_at(i):
        return 2*q[i]-1-p[i] if reflected else p[i]

    def norm_at(i):
        a = floor_at(i)
        return c*q[i]*q[i]-b*a*q[i]-a*a

    linear = 2*floor_at(anchor)+b*q[anchor]
    t = [norm_at(anchor)]
    e = [0]
    pairs = excess = s = 0
    for i in range(anchor+1, len(d)):
        if d[i] == 1:
            break
        k = i-anchor
        e.append(int(d[i] == (0 if reflected else 2)))
        s += e[k]
        r = sum(e[j]*e[k-j] for j in range(1, k))
        pairs += r
        excess += max(0, r-2)
        t.append(3*t[-1]-2*linear*e[k]-4*r)
        v = floor_at(i)-q[k]*floor_at(anchor)
        check(v == 2*sum(e[j]*q[k-j] for j in range(1, k+1)), "outer word")
        check(norm_at(i) == q[k]*q[k]*t[0]-q[k]*linear*v-v*v, "outer shift")
        check(t[k] % 4 != 0, "forbidden zero carry")
        if genuine:
            check(-abs(linear) <= t[k] <= abs(linear)+2*s+4, "ternary walls")
    n = len(t)-1
    base = [(v-1) % 4+1 for v in t]
    u = [(v-w)//4 for v, w in zip(t, base)]
    check(sum(base[:-1]) >= 2*n-s-1 and max(base) <= 3, "baseline")
    check(2*sum(t[:-1]) == 4*pairs+2*linear*s+t[-1]-t[0], "total carry")
    cost = 6*sum(max(v, 0) for v in u[:-1])+2*sum(max(-v, 0) for v in u[1:])
    check(2*excess <= cost+abs(linear)*s, "outer excess")
    return n


def ternary(label, b, d, checkpoints):
    c = 2+b
    delta = b*b+4*c
    genuine = label in ("phi", "sqrt2")
    end = len(d)-1
    q = powers(3, end)
    p = [1]
    for v in d[1:]:
        p.append(3*p[-1]+v)
    f = [c*h*h-b*h*a-a*a for h, a in zip(q, p)]
    linear = [2*a+b*h for a, h in zip(p, q)]
    ok = [0 < a < v+1 for a, v in zip(f, linear)]
    check(all(ok[:9]), "anchor bracket")
    if genuine:
        check(all(ok), "genuine bracket")
    else:
        check(set(d[9:]) == {0, 2} and not any(ok[16:]), "trial separation")
    t = f[0]
    count = 0
    bins = []
    for i in range(end+1):
        if i:
            r = sum(d[j]*d[i-j] for j in range(1, i))
            t = 3*t-linear[0]*d[i]-r
        old = sum(d[j]*q[i-j]*(p[i] % q[j]) for j in range(1, i+1))
        check(f[i] == q[i]*t-old and linear[i]**2+4*f[i] == delta*q[i]**2,
              "ternary old square")
        mag = q[64]
        cut_bin = f[i]*mag // q[i]
        check(cut_bin == mag*t+((-old*mag)//q[i]), "unwrapped bin")
        check(cut_bin % (8*mag) == (mag*(t % 8)+((-old*mag)//q[i])) % (8*mag),
              "residue bin")
        if genuine:
            check(0 <= cut_bin < 3*mag, "genuine range")
            if i < end:
                middle = 3*linear[i]+1 < 9*f[i] < 6*linear[i]+4
                check(middle == (d[i+1] == 1), "middle trit")
                count += int(middle)
        if 64 <= i <= 256:
            bins.append(cut_bin)
    separated(bins)
    if genuine:
        check(count > 0, "middle trit sample")
        runs = [outer_run(d, p, q, b, c, m, sign, True)
                for m in range(end) for sign in (False, True)]
    else:
        runs = [outer_run(d, p, q, b, c, 8, sign, False) for sign in (False, True)]
        check(runs == [end-8]*2, "formal run length")
        check(all(f[i] > 8*q[i] for i in range(64, 257)), "residue loses integer")
        if label == "mesh":
            separated([v % (8*q[64]) for v in bins])
        for m in checkpoints:
            check(d[m+1] == 2 and not any(ok[i] for i in (m, m+1, 2*m))
                  and all(rounded(p, q, delta, i, 2*m) for i in (m, m+1)),
                  "simultaneous trial passes")
    indices = [i for i in range(64, 257) if d[i] == 2]
    sample = norm_window(3, delta, p, q, f, linear, indices, 64, label == "mesh")
    check(deletion(set(indices), 16, 4) > 0, "post-2 deletion")
    failure = None if genuine else ok.index(False)
    return count, max(runs), failure, checkpoints, sample


def main():
    fixtures = self_test()
    lines = [f"AST={fixtures} active=3 margins={margins()}",
             f"subsets=2048 rich,removed={finite_sets()}"]
    for h, c in ((4, 2), (3, 1)):
        lines.append(f"binary H={h} {binary(h, c)}")
    for label, b in (("sqrt2", 0), ("phi", -1)):
        lines.append(f"ternary {label} {ternary(label, b, ternary_word(b, 384), ())}")
    for label, b, digits, checkpoints in trial_words():
        lines.append(f"trial {label} {ternary(label, b, digits, checkpoints)}")
    sys.stdout.buffer.write(("\n".join(lines)+"\n").encode("ascii"))


if __name__ == "__main__":
    main()
