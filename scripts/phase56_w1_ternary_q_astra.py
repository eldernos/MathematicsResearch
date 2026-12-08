"""Exact carry counts and quadratic-prefix residue tests in base three."""

import ast
from fractions import Fraction
from itertools import product
from math import isqrt
from pathlib import Path
import sys


def check(condition, label):
    if not condition:
        raise ValueError(label)


def audit(source):
    forbidden = {"float", "complex", "eval", "exec", "pow", "__import__"}
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Div, ast.Assert)):
            raise ValueError("division or assertion")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in forbidden:
            raise ValueError("inexact literal")
        if isinstance(node, ast.Name) and node.id in forbidden:
            raise ValueError("forbidden name")
        if isinstance(node, ast.Attribute) and node.attr in forbidden:
            raise ValueError("forbidden attribute")
        if isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(node.op, ast.Pow):
            rhs = node.right if isinstance(node, ast.BinOp) else node.value
            check(isinstance(rhs, ast.Constant) and type(rhs.value) is int and rhs.value >= 0,
                  "unguarded exponent")


def syntax_checks():
    audit(Path(__file__).read_bytes())
    cases = ("x=1.0", "x=1j", "x=float(0)", "x=complex(1)", "x=1/2",
             "x/=2", "assert 0", "x=3**-1", "x=pow(3,-1)")
    for case in cases:
        try:
            audit(case)
        except ValueError:
            continue
        raise ValueError("missed syntax mutation")
    return len(cases)


def base_three(word):
    value = 0
    for digit in word:
        value = 3 * value + digit
    return value


def powers(limit):
    result = [1]
    for _ in range(limit):
        result.append(3 * result[-1])
    return result


def exhaustive_carries():
    end = 2187
    cases = odd = tight = 0
    for word in product(range(3), repeat=7):
        for terminal in (0, 1):
            # The two rational test tails 1/4 and 3/4 realize each boundary bit.
            den = 4 * end
            num = 4 * base_three(word) + 1 + 2 * terminal
            initial = 2 * num // den
            previous = initial
            up = down = middle = 0
            for digit in word:
                num *= 3
                carry = 2 * (num % den) // den
                out = (2 * num // den) % 3
                check(num // den % 3 == digit and out == 2*digit + carry - 3*previous,
                      "direct floor digit")
                check((out == 1) == (previous != carry), "flip equivalence")
                if out == 1:
                    check(digit == 2 * previous, "flip letter")
                    up += int(previous == 0)
                    down += int(previous == 1)
                middle += int(out == 1)
                previous = carry
            check(previous == terminal, "terminal carry")
            check(2*up == middle + terminal - initial, "up count")
            check(2*down == middle + initial - terminal, "down count")
            smaller = min(word.count(0), word.count(2))
            check(smaller >= middle // 2, "prefix bound")
            tight += int(smaller == middle // 2)
            odd += middle % 2
            cases += 1
    check(cases == 4374, "all seven-digit cylinders")
    return cases, odd, tight


def floor_root(b, c, q):
    return (isqrt((b*b - 4*c) * q*q) - b*q) // 2


def floors_from_last(last, depth):
    values = [last]
    for _ in range(depth):
        values.append(values[-1] // 3)
    return values[::-1]


def in_arc(num, den):
    return 52*den <= 100*(num % den) <= 73*den


def quadratic(name, b, c, pows, limits):
    depth = limits[-1]
    delta = b*b - 4*c
    p = floors_from_last(floor_root(b, c, pows[depth]), depth)
    double = floors_from_last(floor_root(b, c, 2*pows[depth]), depth)
    nearest = []
    balanced = [0]
    digits = [0]
    sites = []
    norms = []
    for i in range(depth + 1):
        q = pows[i]
        carry = double[i] - 2*p[i]
        check(carry in (0, 1), "carry range")
        a = p[i] + carry
        nearest.append(a)
        norm = a*a + b*q*a + c*q*q
        norms.append(norm)
        check((2*p[i] + b*q)**2 < delta*q*q < (2*p[i] + 2 + b*q)**2,
              "ordinary root bracket")
        check((2*a - 1 + b*q)**2 < delta*q*q < (2*a + 1 + b*q)**2,
              "centered root bracket")
        check((norm > 0) == bool(carry), "signed norm")
        if i:
            d = p[i] - 3*p[i-1]
            t = a - 3*nearest[i-1]
            check(double[i] % 3 == 2*d + carry - 3*(double[i-1] % 2), "companion")
            check((d == 1) == (t*norm < 0), "one at a signed cut")
            digits.append(d)
            balanced.append(t)
            if t:
                sites.append(i)
    for i, j in zip(sites, sites[1:]):
        check((digits[i] == 1) == (balanced[i] == balanced[j]), "successor signs")
        gap = pows[j-i]
        expected = 2 if balanced[i] == balanced[j] else 1
        check((norms[j]-1) % (3*gap) == expected*gap, "prefix congruence")
    flags = {}
    missed = []
    for i, j, k, last in zip(sites, sites[1:], sites[2:], sites[3:]):
        q = pows[i]
        v = pows[j-i] * abs(norms[i])
        high = (2*v)**2 >= delta*(2*q + 1)**2
        low = (6*v)**2 <= delta*(4*q - 3)**2
        if high:
            check(balanced[j] == balanced[k] and digits[j] == 1, "high band")
        elif digits[j] == 1:
            check(k-j >= i, "missed high flag requires a long gap")
            missed.append(i)
        if low:
            check(k == j+1 and balanced[j] == -balanced[k] == -balanced[last]
                  and digits[k] == 1, "low band")
        flags[i] = (last, int(high), int(low), j if high else k if low else 0)
    check(all(third > 2*first for first, third in zip(missed, missed[2:])),
          "at most two misses per dyadic interval")
    lines = []
    for limit in limits:
        complete = [row for row in flags.values() if row[0] <= limit]
        high = sum(row[1] for row in complete)
        low = sum(row[2] for row in complete)
        hits = len({row[3] for row in complete if row[3]})
        ones = digits[1:limit+1].count(1)
        check(0 <= ones-high <= 3 + 2*limit.bit_length(), "prefix high-count bound")
        if limit == 512 and name in ("sqrt2", "phi"):
            expected = (338, 160, 61, 160) if name == "sqrt2" else (353, 189, 55, 189)
            check((len(complete), high, low, hits) == expected, "Phase 55 control")
        lines.append(f"{name} {limit} {ones} {len(complete)} "
                     f"{high} {low} {hits}")
    lines.append(f"{name} missed high starts through {depth}: {missed}")
    if name == "phi":
        checks = witnesses = 0
        for n in range(1, (depth-2)//2 + 1):
            q = pows[n]
            m = 2*n
            # Ordinary cuts of t=phi-1 and positive conjugate derivative sqrt(5).
            pn, pm = p[n]-q, p[m]-q*q
            block = pm - q*pn
            check(0 <= block < q and pm*pm % (q*q) ==
                  (2*q*pn*block + block*block) % (q*q), "two-cut square")
            # Evaluate 2*P*u+u^2 at upper and lower rational enclosures of u.
            # The claimed integer part is q^2-P^2-pm-1, since t^2=1-t.
            # Enclose t with an independent integer square root and adapt at ties.
            scale = q*q*16
            expected = q*q - pn*pn - pm - 1
            while True:
                left = floor_root(1, -1, scale*q) - scale*pn
                lower = 2*pn*left*scale + left*left
                upper = 2*pn*(left+1)*scale + (left+1)**2
                if lower // (scale*scale) == (upper-1) // (scale*scale):
                    break
                scale *= 3
            check(lower // (scale*scale) == expected, "full mixed term")
            checks += 1
            if digits[m:m+2] == [2, 0] and in_arc(pm*pm, q*q):
                check(digits[m+2] == 1 and m in flags and any(flags[m][1:3]),
                      "actual arc forces a norm flag")
                witnesses += 1
        lines.append(f"phi two-cut identities {checks} arc fires {witnesses}")
    return lines


def dictionaries():
    den = 1000000
    num = 1236068
    # 0 < num/den - (sqrt(5)-1) < 1/10^7.
    check((10*(num+den)-1)**2 < 5*(10*den)**2 < (10*(num+den))**2,
          "quadratic slope enclosure")
    error_opp = Fraction(2*19682, 4782969) + Fraction(19682, 10000000)
    error_m10 = error_opp + Fraction(19682*19682, 3**24)
    check(error_opp < Fraction(1, 80) and error_m10 < Fraction(1, 80) and
          Fraction(21, 100) - Fraction(2, 80) > Fraction(18, 100),
          "translated arc tolerance")
    result = []
    minima = []
    q = 4782969
    p = floor_root(1, -1, q)
    for first in (0, 2):
        words = [base_three(w) for w in product((0, 2), repeat=9)
                 if w[0] == first and w[-1] == 2 and
                 all(a != b or b != c for a, b, c in zip(w, w[1:], w[2:]))]
        residues = sorted(num*w % den for w in words)
        gaps = [b-a for a, b in zip(residues, residues[1:]+[den+residues[0]])]
        check(min(gaps) > 0 and max(gaps) < 90000, "circle cover")
        result.append((len(words), max(gaps)))
        counts = []
        for core in product((0, 2), repeat=5):
            baseline = (243*p + base_three(core))*19683
            counts.append(sum(in_arc((baseline+w)**2, q*q) for w in words))
        check(min(counts) >= 2, "grafts at genuine depth 14")
        minima.append(min(counts))
    check(result == [(28, 75400), (27, 85144)], "dictionary control")
    return result, minima


def alternating_control(pows, depth):
    # Same initial nearest integer, first sign and zero-gap schedule as Phase 55.
    signs = [0] * (depth + 4)
    pos = 0
    step = 0
    while pos < depth + 2:
        pos += 1 + step.bit_count() % 2
        signs[pos] = 1 if step % 2 == 0 else -1
        step += 1
    a = [1]
    for s in signs[1:pos+1]:
        a.append(3*a[-1] + s)
    p = [0] * pos
    next_sign = signs[pos]
    for i in range(pos-1, -1, -1):
        p[i] = a[i] - int(next_sign < 0)
        next_sign = signs[i] or next_sign
    digits = [0] + [p[i]-3*p[i-1] for i in range(1, pos)]
    check(all(d in (0, 2) for d in digits), "aperiodic control avoids one")
    sites = [i for i in range(1, pos) if signs[i]]
    for i, j in zip(sites, sites[1:]):
        gap = pows[j-i]
        q = pows[j]
        for b, c in ((-1, -1), (0, -5), (0, -2), (0, -8)):
            norm = a[j]*a[j] + b*q*a[j] + c*q*q
            check((norm-1) % (3*gap) == gap, "control satisfies local residue")
    excluded = []
    for n in range(14, (depth-2)//2 + 1):
        m = 2*n
        if digits[m:m+2] == [2, 0] and in_arc(p[m]*p[m], pows[m]):
            check(digits[m+2] != 1, "control violates actual-root implication")
            excluded.append(n)
    check(bool(excluded), "concrete separating witness")
    n = excluded[0]
    m = 2*n
    return (f"alternating control rejected cuts {len(excluded)} first n {n} "
            f"digits {''.join(map(str, digits[m:m+3]))} "
            f"square residue {p[m]**2 % pows[m]}/{pows[m]}")


def main():
    mutations = syntax_checks()
    cover, minima = dictionaries()
    lines = [f"AST mutations {mutations}",
             f"seven trits (cases, odd flips, tight) {exhaustive_carries()}",
             f"nine-trit dictionaries (size, max gap / 1000000) {cover}",
             f"depth 14: 32 cores, minimum excluded suffixes per dictionary {minima}",
             "root N ones complete high low distinct"]
    limits = (128, 512, 2048, 4096)
    pows = powers(limits[-1]+4)
    for name, b, c in (("phi", -1, -1), ("sqrt5", 0, -5),
                       ("sqrt2", 0, -2), ("sqrt8", 0, -8)):
        lines.extend(quadratic(name, b, c, pows, limits))
    lines.append(alternating_control(pows, limits[-1]))
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
