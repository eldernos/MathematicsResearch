"""Exact finite checks for the Phase 53 pi and radix note. Run with -I -B."""

import ast
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, isqrt, lcm
from pathlib import Path
import sys


def require(test, message):
    if not test:
        raise ValueError(message)


def audit():
    tree = ast.parse(Path(__file__).read_bytes())
    for node in ast.walk(tree):
        require(not isinstance(node, (ast.Div, ast.Assert)), "inexact or optional operation")
        if isinstance(node, ast.Constant):
            require(not isinstance(node.value, (float, complex)), "inexact literal")
        if isinstance(node, ast.Call):
            require(getattr(node.func, "id", None) not in ("float", "complex"), "inexact call")


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def coefficient(k):
    return F(120*k*k + 151*k + 47, (8*k+1)*(2*k+1)*(8*k+5)*(4*k+3))


def residue_head(n):
    total = F(0)
    for k in range(n+1):
        for r, sign in ((1, 4), (4, -2), (5, -1), (6, -1)):
            modulus = 8*k+r
            total += F(sign * pow(16, n-k, modulus), modulus)
    return total % 1


def tail(n, look):
    known = sum((F(coefficient(n+i), 16**i) for i in range(1, look+1)), F(0))
    end = n+look
    return (known + F(225, 16**look * (120*end+218)**2),
            known + F(1, 16**look * (8*end+9)**2))


def cells(low, high, radix=16):
    require(low < high, "empty lifted interval")
    return {h % radix for h in range(floor(radix*low), ceil(radix*high))}


def eroded_hit(phase, lo, hi, mask):
    for start in mask:
        if (start-1) % 16 in mask:
            continue
        length = 1
        while (start+length) % 16 in mask:
            length += 1
        left, right = F(start, 16)-lo, F(start+length, 16)-hi
        if ceil(phase-right) <= floor(phase-left):
            return True
    return False


def square_bounds(s):
    # Q_j(z) = (T_j(7)-T_j(8z-1))/(1-z), ascending powers of z.
    prior, current = [], [8]
    t_prior, t = 1, 7
    for _ in range(1, s):
        nxt = [0]*(len(current)+1)
        nxt[0] = 16*t
        for i, value in enumerate(current):
            nxt[i] -= 2*value
            nxt[i+1] += 16*value
        for i, value in enumerate(prior):
            nxt[i] -= value
        prior, current = current, nxt
        t_prior, t = t, 14*t-t_prior
    mass = sum(F(18*c, j*j*comb(2*j, j)) for j, c in enumerate(current, 1))
    return F(mass, t+1), F(mass, t-1)


def raw_square(s):
    terms = [F(18, j*j*comb(2*j, j)) for j in range(1, s+2)]
    lower = sum(terms[:-1])
    return lower, lower + F(4, 3)*terms[-1]


def projected_digit(square, n):
    low, high = square
    scale = 16**(n+1)
    prefix = isqrt(floor(scale*scale*low))
    require(scale*scale*high <= (prefix+1)**2, "square crosses a digit boundary")
    return prefix % 16


def check_pi():
    pairs = list(combinations(range(4), 2))
    masks = [{h for h in range(16) if d in divmod(h, 4)} for d in range(4)]
    exits = [{h for h in range(16) if not set(divmod(h, 4)) <= set(pair)} for pair in pairs]
    require(all(len(m) == 7 for m in masks) and all(len(m) == 12 for m in exits), "masks")
    require(cells(F(15, 16), F(17, 16)) == {15, 0}, "positive wrap")
    require(cells(F(-1, 16), F(1, 16)) == {15, 0}, "negative wrap")
    require(cells(F(15, 16), F(1)) == {15} and cells(F(1), F(17, 16)) == {0}, "open ends")
    require({0, 15} <= exits[3], "cyclic target")
    for lo, hi in ((F(1, 32), F(1, 16)), (F(1, 256), F(33, 256)), tail(0, 0)):
        for j in range(256):
            phase = F(j, 256)
            possible = cells(phase+lo, phase+hi)
            for mask in masks+exits:
                require(eroded_hit(phase, lo, hi, mask) == (possible <= mask), "target erosion")

    independent = raw_square(256)
    sharp = square_bounds(112)
    for s in (1, 2, 3, 8, 19, 37, 64, 112):
        lo, hi = square_bounds(s)
        require(lo < independent[0] < independent[1] < hi, "moment check")
    require(139**125 > 2**474 * 10**125 and 69**2 < 4800, "height exponents")
    head = F(0)
    digits = []
    for n in range(96):
        head = 16*head + coefficient(n)
        phase = residue_head(n)
        require(phase == head % 1, "signed modular head")
        lo, hi = tail(n, 0)
        refined_lo, refined_hi = tail(n, 3)
        require(lo < refined_lo < refined_hi < hi, "nested BBP window")
        require((head+refined_lo)**2 < 16**(2*n)*independent[0]
                and 16**(2*n)*independent[1] < (head+refined_hi)**2, "BBP lift")
        digit = projected_digit(sharp, n)
        require(cells(phase+refined_lo, phase+refined_hi) == {digit}, "joint digit")
        digits.append(digit)
    require(digits[:8] == [2, 4, 3, 15, 6, 10, 8, 8], "known prefix")
    for lag in (1, 3, 9):
        for n in range(96-lag):
            lo, hi = tail(n, lag+3)
            head = residue_head(n)
            word = 0
            for digit in digits[n:n+lag+1]:
                word = 16*word+digit
            require(cells(head+lo, head+hi, 16**(lag+1)) == {word}, "shifted rows")
    return ("hex rows=96; lag-1,3,9 words=275; A hits="
            + ",".join(str(sum(h in m for h in digits)) for m in masks)
            + "; pair exits=" + ",".join(str(sum(h in m for h in digits)) for m in exits))


def check_origins():
    n = 16
    lattice = lcm(*(coefficient(j).denominator for j in range(n+1)))
    modulus = gcd(lattice, 3*5*7*11*13*17)
    q = lattice // modulus
    # Project the signed raw fractions independently at the six CRT factors.
    signed = ((1, 4), (4, -2), (5, -1), (6, -1))
    raw = lcm(*(8*k+r for k in range(n+1) for r, _ in signed))
    multiplier = raw // lattice
    require(multiplier*lattice == raw, "raw lift")
    phase = residue_head(n)
    lo, hi = tail(n, 64)
    phase_lo, phase_hi = phase+lo, phase+hi
    head = sum(16**(n-j)*coefficient(j) for j in range(n+1))
    for prime in (3, 5, 7, 11, 13, 17):
        local_mod = prime*multiplier
        numerator = sum(sign*(raw//(8*k+r))*pow(16, n-k, local_mod)
                        for k in range(n+1) for r, sign in signed) % local_mod
        require(numerator == multiplier*((lattice*head) % prime), "local signed projection")
    pi_lo, pi_hi = F(head+lo, 16**n), F(head+hi, 16**n)
    square_lo, square_hi = square_bounds(16)
    den = ceil(F(2, square_hi-square_lo))
    for word in range(256):
        j = ceil(q*(F(word, 256)-phase_lo))
        u = F(j, q*16**n)
        require(abs(u) <= 1 and (lattice*16**n*u) % modulus == 0, "partial CRT")
        require(cells(phase_lo+F(j, q), phase_hi+F(j, q), 256) == {word}, "translated word")
        y_lo, y_hi = pi_lo+u, pi_hi+u
        v = F(ceil(den*(y_hi*y_hi-square_hi)), den)
        require(square_lo+v <= y_lo*y_lo < y_hi*y_hi <= square_hi+v, "joint origin")
    return f"partial CRT M={modulus}; completions={q}; all 256 words jointly realized"


def check_one_row():
    prescribed = [{h for h in range(16) if d in divmod(h, 4)} for d in range(4)]
    exits = [{h for h in range(16) if not set(divmod(h, 4)) <= set(pair)}
             for pair in combinations(range(4), 2)]
    for q in range(3, 16, 2):
        for mask in prescribed+exits:
            counts = [sum(((i+16*j)//q) % 16 in mask for j in range(q)) for i in range(16)]
            if len(mask) == 7:
                require(max(counts) < q and (min(counts) > 0) == (q >= 5), "seven-symbol grid")
            else:
                require(min(counts) > 0 and (max(counts) < q) == (q >= 7), "pair-exit grid")
    return "one-row CRT odd thresholds: A mixed from 5; all ten masks mixed from 7"


def discrepancy(residues, q):
    ordered = sorted(residues)
    n = len(ordered)
    before = [i*q-n*v for i, v in enumerate(ordered)]
    return F(q+max(before)-min(before), n*q)


def check_descent():
    total = 0
    for b, k in ((2, 2), (2, 3), (3, 2), (4, 2)):
        for q in range(2, 26):
            for a in range(q):
                xs = [a]
                for _ in range(12*k-1):
                    xs.append(b*xs[-1] % q)
                for n in (1, 2, 5, 12):
                    data = xs[:k*n]
                    parent = discrepancy(data[::k], q)
                    cap = F(sum(min(1, b**r*parent) for r in range(k)), k)
                    require(discrepancy(data, q) <= cap, "finite descent")
                    total += 1
    orbit = [43*pow(4, n, 257) % 257 for n in range(8)]
    ratio = F(discrepancy(orbit+[(2*v) % 257 for v in orbit], 257), discrepancy(orbit, 257))
    require(ratio == F(943, 696), "actual orbit ratio")
    return f"descent prefixes={total}; periodic binary/quaternary ratio={ratio}"


def check_statistics():
    for s, t in combinations(range(4), 2):
        delta = t-s
        gap = max(1-F(delta, 3), F(delta, 6))
        for depth in (1, 4, 8):
            values = []
            for bits in product(range(2), repeat=depth):
                x = F(s, 3) + sum(F(delta*v, 4**j) for j, v in enumerate(bits, 1))
                cdf = sum(F(v, 2**j) for j, v in enumerate(bits, 1))
                values.append(cdf-x)
            residual = F(1, 2**depth)-F(delta, 3*4**depth)
            require(max(values)-min(values)+residual == gap, "Cantor oscillation")
    for k in range(1, 10):
        weights = [h.bit_count() for h in range(2**k)]
        require(sum(max(0, c-weights[i-1]) for i, c in enumerate(weights)) == 2**(k-1),
                "weighted digit variation")
    for b in (2, 3, 4):
        for d in range(b):
            weights = [int(h//b == d)+int(h % b == d) for h in range(b*b)]
            variation = sum(max(0, c-weights[i-1]) for i, c in enumerate(weights))
            require(variation == b+1-int(d in (0, b-1)), "two-place digit variation")
    return "two-digit gap optima (spacing 1,2,3)=2/3,1/3,1/2; digit variation passed"


def check_sharpness():
    # Prescribe both signs for five iterates at the six interval-preimage endpoints.
    targets = {}
    for end, sign in ((F(1, 103), -1), (F(1, 101), 1)):
        for r in range(2):
            for i in range(2**r):
                x = F(i+end, 2**r)
                for _ in range(5):
                    z = (4*x) % 1
                    signs = targets.setdefault(z, {})
                    require(signs.setdefault(x, sign) == sign, "incompatible endpoint")
                    x = z
    require(all(len(v) <= 2 and len(set(v.values())) == 1 for v in targets.values()), "fiber size")
    centers = sorted({F(0), F(1), *targets})
    spacing = min(b-a for a, b in zip(centers, centers[1:]))
    m = 1
    while 4**m*spacing <= 6:
        m += 1
    p = m+6
    err = F(2, 4**p-2)
    loss = 2*F(1, 4**5) + F(1, 4**p) + err
    ratio_floor = F(3*(1-loss), 2*(1+err))
    require(ratio_floor > F(149, 100), "quantitative sharpness witness")
    return f"binary sharpness construction: fibers={len(targets)}; p={p}; ratio>149/100"


def check_stoneham():
    count = 0
    for k in (3, 4):
        q = 5**k
        head = sum(F(1, 5**i * 3**(5**i)) for i in range(1, k+1))
        upper = head + F(2, (5*q)*3**(5*q))
        width = 30
        base_six = []
        for pos in range(q-width+1, q+1):
            require(floor(6**pos*head) == ceil(6**pos*upper)-1, "Stoneham tail")
            base_six.append(floor(6**pos*head) % 6)
        for offset in (0, 1):
            for i in range(offset, width-1, 2):
                pos = q-width+i+2
                require(6*base_six[i]+base_six[i+1] == floor(6**pos*head) % 36,
                        "Stoneham aligned readout")
                count += 1
    return f"Stoneham levels=3,4; base-36 pairs across both alignments={count}"


def main():
    audit()
    rows = [check_pi(), check_origins(), check_one_row(), check_descent(), check_statistics(),
            check_sharpness(), check_stoneham()]
    sys.stdout.buffer.write(("\n".join(rows)+"\n").encode("ascii"))


if __name__ == "__main__":
    main()
