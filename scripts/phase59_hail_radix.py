"""Exact multiplier transfer and signed quadratic carry diagnostics."""

from collections import deque
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path


BASES = (2, 3, 4, 5, 8, 10)
LEADINGS = (3, 5, 6, 7, 9, 10, 11, 13, 15, 17, 19, 21, 25, 27, 35, 49, 63)
TRANSFER_DEPTH = 256
CARRY_DEPTH = 8192
STAGES = tuple(f"{kind}:{b}" for kind in ("transfer", "carry") for b in BASES)
PARAMETERS = {"bases": list(BASES), "leading_coefficients": list(LEADINGS),
              "transfer_depth": TRANSFER_DEPTH, "carry_depth": CARRY_DEPTH,
              "bounded_multiplier_scan": 4096, "control_exponents": [5, 20, 100, 500]}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def digits(n, b):
    if n == 0:
        return [0]
    out = []
    while n:
        n, d = divmod(n, b)
        out.append(d)
    return out[::-1]


def weight(n, b):
    return sum(d != 0 for d in digits(n, b))


def multiplier_weight(k, b):
    return max(weight(k*d, b) for d in range(1, b))


def smooth_split(a, b):
    core, t = a, 0
    while gcd(core, b) > 1:
        core //= gcd(core, b)
        t += 1
    return core, t


def simultaneous_weight_search(core, b, powers, cap):
    """Solve W_b(k) <= cap on positive multiples of the coprime core."""
    zero = (0,)*(b-1)
    start = (0, 0, zero, zero)
    queue = deque([(start, 0, 1)])
    seen = {start}
    while queue:
        state, value, place = queue.popleft()
        residue, exponent, carries, counts = state
        if counts[0] and residue == 0 and all(
                count+(carry != 0) <= cap for count, carry in zip(counts, carries, strict=True)):
            check(value % core == 0 and multiplier_weight(value, b) <= cap,
                  "accepting simultaneous carry state")
            return value, len(seen)
        # Keep a real place value even after reducing the exponent modulo the period.
        for digit in range(b):
            products = [d*digit+carry for d, carry in enumerate(carries, 1)]
            new_counts = tuple(count+(product % b != 0) for count, product in
                               zip(counts, products, strict=True))
            if max(new_counts) > cap:
                continue
            new_state = ((residue+digit*powers[exponent]) % core,
                         (exponent+1) % len(powers), tuple(product//b for product in products),
                         new_counts)
            if new_state in seen:
                continue
            seen.add(new_state)
            queue.append((new_state, value+digit*place, place*b))
    return None, len(seen)


def minimum_weight(a, b):
    # The objective is max over d=1..b-1, so a one-digit multiplier always
    # has weight 1 only when a power of b itself is a multiple of a.
    # Independently minimize the ordinary nonzero-digit count by residue BFS.
    core, t = smooth_split(a, b)
    powers = [1 % core]
    nxt = b % core
    while nxt != powers[0]:
        powers.append(nxt)
        nxt = nxt*b % core
    generators = {}
    for e, power in enumerate(powers):
        for d in range(1, b):
            generators.setdefault(d*power % core, (e, d))
    queue = deque([(0, ())])
    seen = {0}
    word = None
    while word is None:
        residue, path = queue.popleft()
        for g, term in generators.items():
            nxt = (residue+g) % core
            if nxt == 0:
                word = (*path, term)
                break
            if nxt not in seen:
                seen.add(nxt)
                queue.append((nxt, (*path, term)))
    witness = 0
    positions = set()
    for e, d in word:
        while e in positions:
            e += len(powers)
        positions.add(e)
        witness += d*b**e
    check(witness % core == 0 and weight(witness, b) == len(word), "residue BFS witness")
    exact_multiple = [None, None]
    exact_shifted = [None, None]
    best_multiple = (multiplier_weight(witness*b**t, b), witness*b**t)
    best_shifted = (multiplier_weight(witness, b), witness)
    for k in range(1, PARAMETERS["bounded_multiplier_scan"]+1):
        if k % core:
            continue
        score = multiplier_weight(k, b)
        if exact_shifted[0] is None or score < exact_shifted[0]:
            exact_shifted = [score, k]
        if k % a == 0 and (exact_multiple[0] is None or score < exact_multiple[0]):
            exact_multiple = [score, k]
        best_shifted = min(best_shifted, (score, k))
        if k % a == 0:
            best_multiple = min(best_multiple, (score, k))
    # W_b(k) = 1 requires k to be a single digit times a radix power.
    # Testing the digit b-1 then forces that single digit to be 1.
    lower = max(len(word), 2 if core > 1 else 1)
    tested_caps = []
    for cap in range(lower, best_shifted[0]):
        ideal, visited = simultaneous_weight_search(core, b, powers, cap)
        tested_caps.append({"cap": cap, "states_seen": visited, "witness": ideal})
        if ideal is not None:
            best_shifted = (cap, ideal)
            best_multiple = (cap, ideal*b**t)
            break
    else:
        cap = best_shifted[0]
        if best_multiple[0] != cap:
            best_multiple = (cap, best_shifted[1]*b**t)
    check(best_shifted[0] == best_multiple[0] and best_multiple[1] % a == 0,
          "one optimum after smooth scaling")
    return {"core": core, "smooth_shift": t, "ordinary_minimum": len(word),
            "ordinary_minimum_multiple": witness*b**t,
            "bounded_W_min": exact_multiple, "bounded_shifted_W_min": exact_shifted,
            "W_bounds": [cap, cap], "W_witness": best_multiple[1],
            "shifted_W_bounds": [cap, cap], "shifted_W_witness": best_shifted[1],
            "period": len(powers), "carry_search": tested_caps}


def prefixes(a, linear, constant, base, depth, scale=1):
    disc = linear*linear-4*a*constant
    check(disc > 0 and isqrt(disc)**2 != disc, "real and irreducible")
    power = scale*base**depth
    rad = isqrt(disc*power*power)
    deepest = ((rad-linear*power)//(2*a), (-rad-1-linear*power)//(2*a))
    data = []
    for p in deepest:
        row = [p]
        for _ in range(depth):
            row.append(row[-1]//base)
        data.append(row[::-1])
    return data


def stream(p, b):
    out = [right-b*left for left, right in zip(p, p[1:])]
    check(all(0 <= d < b for d in out), "greedy digits")
    return out


def cumulative(word):
    out = [0]
    for digit in word:
        out.append(out[-1]+(digit != 0))
    return out


def max_carry_weight(k, b):
    # The smallest integer with j occupied columns is 11...1 in base b.
    repunit, j = 0, 0
    while b*repunit+1 < k:
        repunit = b*repunit+1
        j += 1
    return j


def family(a):
    for j in (-3, -1, 0, 2):
        # a(y-j)^2+(y-j)-1 has roots on both sides of j.
        yield (a, 1-2*a*j, a*j*j-j-1)
    yield (a, a+1, -2)


def phase58_constant(b):
    if b % 2 == 0:
        return 3*b-2, 2*(b-1)
    d = b**3-2*(b-1)**2-1
    return b*b+d, (b-1)*(2*b+3)//2+d


def paid_prefix_pair(b, polynomial, original, k, w, t0, l):
    reflected = [-i-1 for i in original[1]]
    counts = [cumulative(stream(p, b)) for p in (original[0], reflected)]
    t = next(i for i in range(t0, TRANSFER_DEPTH+1) if
             w*min(prefix[i] for prefix in counts) > l)
    scale = k*b**t
    a, linear, constant = polynomial
    monic = prefixes(1, linear*(scale//a), constant*scale*(scale//a), b, TRANSFER_DEPTH-t)
    output = cumulative(stream(monic[0], b))
    check(output == cumulative(stream([-i-1 for i in monic[1]], b)),
          "simultaneous larger and reflected-smaller output counts")
    shifts, analytic = [], 0
    kn, kd = phase58_constant(b)
    for prefix in counts:
        delta = w*prefix[t]-l
        min_gap = None
        for n, exact_output in enumerate(output):
            # Apply the multiplier to b**t times the original root, at cut n.
            gap = w*prefix[n+t]-(exact_output+delta)
            check(gap >= 0, "paid-prefix D1 inequality")
            min_gap = gap if min_gap is None else min(min_gap, gap)
            f_squared_numerator = 23*kn*n
            f_squared_denominator = 20*kd
            if exact_output**2*f_squared_denominator > f_squared_numerator:
                check(w*prefix[n+t] > delta and
                      (w*prefix[n+t]-delta)**2*f_squared_denominator > f_squared_numerator,
                      "strict D1 implication with the exact 23/20 threshold")
                analytic += 1
        shifts.append({"delta": delta, "minimum_gap_against_exact_count": min_gap})
    return {"polynomial": list(polynomial), "k": k, "W": w, "minimum_shift": t0,
            "paid_shift": t, "L_b": l, "pair": shifts, "paired_cuts": len(output),
            "strict_23_over_20_checks": analytic}


def transfer(b):
    records = []
    for a in LEADINGS:
        optimization = minimum_weight(a, b)
        selected = {a, optimization["W_witness"], optimization["shifted_W_witness"],
                    optimization["core"]}
        rows, pairs = [], []
        for polynomial in family(a):
            if gcd(gcd(*polynomial[:2]), polynomial[2]) != 1:
                continue
            disc = polynomial[1]**2-4*a*polynomial[2]
            if isqrt(disc)**2 == disc:
                continue
            original = prefixes(*polynomial, b, TRANSFER_DEPTH)
            for k in sorted(selected):
                t = 0
                while k*b**t % a:
                    t += 1
                scale = k*b**t
                check(scale % a == 0 and (t == 0 or k*b**(t-1) % a != 0),
                      "least valid prefix shift")
                w = multiplier_weight(k, b)
                l = max_carry_weight(k, b)
                pairs.append(paid_prefix_pair(b, polynomial, original, k, w, t, l))
                multiplied = prefixes(*polynomial, b, TRANSFER_DEPTH, k)
                monic = prefixes(1, polynomial[1]*(scale//a), polynomial[2]*scale*(scale//a),
                                 b, TRANSFER_DEPTH-t)
                output_words = [stream(p, b) for p in monic]
                check(all(u+v == b-1 for u, v in zip(*output_words, strict=True)),
                      "scaled conjugate complement at common cuts")
                for orientation, (p, kp, mp) in enumerate(zip(original, multiplied, monic, strict=True)):
                    x, y, f = (cumulative(stream(p, b)), cumulative(stream(kp, b)),
                               cumulative(stream(mp, b)))
                    for n in range(t, TRANSFER_DEPTH+1):
                        carry = kp[n]-k*p[n]
                        check(0 <= carry < k, "truncated multiplication carry")
                        check(kp[n] == mp[n-t] and f[n-t]+y[t] == y[n],
                              "monic scale and exact prefix deletion")
                        check(y[n] <= w*x[n]+weight(carry, b), "local sum-of-digits bound")
                    rows.append({"polynomial": list(polynomial), "orientation": orientation,
                                 "integer_part": p[0], "k": k, "t": t, "W": w, "L_b": l,
                                 "prefix_input_count": x[t], "prefix_product_count": y[t],
                                 "cuts": TRANSFER_DEPTH-t+1,
                                 "output_count_at_end": f[-1]})
        records.append({"a": a, "multiplier": optimization, "rows": rows, "paid_pairs": pairs})
    return {"base": b, "leadings": records}


def signed_carry(b, polynomial, depth, orientation):
    pre = prefixes(*polynomial, b, depth)[orientation]
    word = stream(pre, b)
    integer = pre[0]
    _, linear, constant = polynomial
    signed_linear = linear+2*integer
    carry = -(integer*integer+linear*integer+constant)
    slots = (depth*(b-1)**2).bit_length()+1
    packed = 0
    for digit in reversed(word):
        packed = (packed << slots)+digit
    packed_square = packed*packed
    mask = (1 << slots)-1
    carries = [carry]
    counts = cumulative(word)
    zeros = [0] if carry == 0 else []
    negative = [0] if carry < 0 else []
    for m, digit in enumerate(word, 1):
        column = (packed_square >> (slots*(m-2))) & mask if m >= 2 else 0
        if m <= 48 or m in (depth//2, depth) or carry == 0:
            direct = sum(word[j-1]*word[m-j-1] for j in range(1, m))
            check(column == direct, "independent direct convolution")
        carry = b*carry-column-signed_linear*digit
        check(-abs(signed_linear) <= carry <= (b-1)*counts[m]+b+abs(signed_linear),
              "signed carry envelope")
        if carry <= 0:
            (zeros if carry == 0 else negative).append(m)
        carries.append(carry)
    run = longest = 0
    for index, cut in enumerate(zeros):
        if index == 0 or cut != zeros[index-1]+1:
            run = 1
        else:
            run += 1
        longest = max(longest, run)
    return {"polynomial": list(polynomial), "integer_part": integer, "linear": signed_linear,
            "initial_carry": carries[0], "zero_cuts": zeros, "negative_cuts": negative,
            "max_zero_run": longest, "nonzero_digit_count": counts[-1],
            "min_carry": min(carries), "max_carry": max(carries), "carry_prefix": carries[:49]}


def carry_audit(b):
    fixed = {}
    for name, polynomial in (("sqrt2", (1, 0, -2)), ("phi", (1, -1, -1))):
        fixed[name] = {"smaller_opposite": signed_carry(b, polynomial, CARRY_DEPTH, 1),
                       "larger_positive": signed_carry(b, polynomial, CARRY_DEPTH, 0)}
        check(fixed[name]["larger_positive"]["min_carry"] >= 1, "direct orientation positivity")
    controls = []
    for m in PARAMETERS["control_exponents"]:
        result = signed_carry(b, (1, -b**m, 1), 2*m-1, 1)
        check(result["zero_cuts"] == list(range(m, 2*m)) and
              result["nonzero_digit_count"] == 1, "BA-271 exact zero stretch")
        controls.append({"m": m, "result": result})
    return {"base": b, "fixed": fixed, "varying_BA_271": controls}


def compute(stage):
    kind, value = stage.split(":")
    return transfer(int(value)) if kind == "transfer" else carry_audit(int(value))


if __name__ == "__main__":
    worker = run_path(str(Path(__file__).with_name("phase59_hail_worker.py")))
    print(worker["canon"](worker["audit_only"](Path(__file__))))
