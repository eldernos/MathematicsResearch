"""Exact finite checks for the Phase 52 Stoneham, Euler and pi note."""

import ast
import bisect
import itertools
import math
import sys
from fractions import Fraction as F
from pathlib import Path


def need(condition, description):
    if not condition:
        raise ArithmeticError(description)


def residue(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def padic_log(increment, p, m):
    modulus = p**m
    # For n >= 2, v_p(increment**n / n) >= n/2.
    return sum(residue(F((-1)**(n+1) * increment**n, n), modulus)
               for n in range(1, 2*m+5)) % modulus


def phase_series(p, m, h):
    modulus = p**m
    lam = padic_log(-p if p == 3 else -4, p, m)
    series = []
    for j in range(2*m+5):
        coefficient = residue(F(lam**j, math.factorial(j)), modulus)
        n = j-1
        if p == 3:
            if j == 0:
                continue
            coefficient *= (1 - 5**j) * sum(v * 5**(i*n) for i, v in enumerate(h))
        else:
            coefficient *= -h[0]
        series.append((n, coefficient % modulus))
    return series


def direct_phase(p, m, k, h):
    modulus = p**m
    totient = (p-1)*p**(m-1)
    if p == 2:
        exponent = (pow(3, k, totient)-k-m) % totient
        return h[0] * pow(3, exponent, modulus) % modulus
    total = 0
    for i, weight in enumerate(h):
        q = pow(5, k+i, modulus)
        exponent = pow(5, k+i, totient)
        jump = pow(2, 5*exponent, modulus) - pow(2, exponent, modulus)
        total += weight * jump * pow(q, -1, modulus)
    return total * pow(2, -m, modulus) % modulus


def stoneham_checks():
    points = differences = nonzero = zero = 0
    for p, h in [(3, (1, -2, 3)), (3, (1, -1)), (2, (1,))]:
        base = 5 if p == 3 else 3
        for d in (2, 3, 4):
            s = 12+3*d
            m = (d+1)*s-1
            modulus = p**m
            step = p**s
            ell = padic_log(base*base-1, p, m)
            series = phase_series(p, m, h)
            unit = pow(6//p, -m, modulus)
            for parity, z in itertools.product(range(2), range(9)):
                start = parity+2*z
                x = pow(base, start, modulus)
                monomials = [(n, c*pow(x, n, modulus) % modulus) for n, c in series]
                coeff = []
                for j in range(d+1):
                    derivative = sum(c * n**j for n, c in monomials)
                    factor = residue(F((step*ell)**j, math.factorial(j)), modulus)
                    coeff.append(factor*unit*derivative % modulus)
                for y in (-2, 0, 1, 5, 29):
                    # Negative k is outside the endpoint dictionary. Translate by a full
                    # period to keep these direct modular exponentiations at positive k.
                    k = (start+2*step*y) % (2*modulus) + 2*modulus
                    expected = direct_phase(p, m, k, h)
                    actual = sum(c*y**j for j, c in enumerate(coeff)) % modulus
                    need(actual == expected, "Taylor polynomial vs direct powers")
                    points += 1
                for shifts in [(1,)*d, (p,)+(1,)*(d-1), (step,)*d]:
                    delta = 0
                    for bits in itertools.product(range(2), repeat=d):
                        y = 2 + sum(b*t for b, t in zip(bits, shifts))
                        k = start + 2*step*y
                        delta += (-1)**(d-sum(bits)) * direct_phase(p, m, k, h)
                    predicted = math.factorial(d)*coeff[d]*math.prod(shifts) % modulus
                    need(delta % modulus == predicted, "mixed finite difference")
                    differences += 1
                    nonzero += int(predicted != 0)
                    zero += int(predicted == 0)
    need(points == 810 and differences == 486 and nonzero and zero, "Stoneham coverage")
    return f"Stoneham: {points} polynomial values; {differences} mixed differences ({nonzero} nonzero, {zero} zero)."


def e_interval(index):
    numerator = denominator = 1
    for k in range(1, index+1):
        numerator = k*numerator+1
        denominator *= k
    low = F(numerator, denominator)
    return low, low+F(1, index*denominator)


def e_checks():
    low, high = e_interval(900)
    columns = [(1, 1), (3, 1)]
    for k in range(1, 171):
        columns.append(tuple((4*k+2)*b+a for a, b in zip(columns[-2], columns[-1])))
    cases = candidates = 0
    for k in range(3, 171):
        eprev, dprev = columns[k-1]
        ek, dk = columns[k]
        sign = (-1)**(k-1)
        need(ek*dprev-eprev*dk == 2*sign, "Pade determinant")
        for a, b in itertools.product(range(-9, 10, 2), repeat=2):
            p = (a*ek+b*eprev)//2
            q = (a*dk+b*dprev)//2
            if q <= 0 or q % 2 or p % 2 == 0:
                continue
            cases += 1
            need((2*p, 2*q) == (a*ek+b*eprev, a*dk+b*dprev), "coordinate integrality")
            need((a, b) == (sign*(dprev*p-eprev*q), sign*(ek*q-dk*p)), "inverse coordinates")
            r = F(q, dk)
            bound = F(b*b*dprev, 2*dk) + 2*r*r*F(dk, columns[k+1][1])
            for endpoint in (low, high):
                need(abs(q*(q*endpoint-p) - F(sign*a*b, 2)) < bound, "half-integer enclosure")
            if abs(a*b) == 1:
                candidates += 1
                need(q & (q-1) or q in (4, 32), "excluded half-unit column")
    width = 2048
    first = (low*(1 << width)).__floor__()
    need(first == (high*(1 << width)).__floor__(), "factorial enclosure")
    bits = format(first % (1 << width), f"0{width}b")
    starts = [n for n in range(1, width) if bits[n-1] != bits[n]]
    for n, t, end in zip(starts, starts[1:], starts[2:]):
        q = 1 << n
        near = (q*low+F(1, 2)).__floor__()
        q2 = 1 << t
        near2 = (q2*low+F(1, 2)).__floor__()
        need(near % 2 and near2 % 2, "odd nearest numerators")
        for y in (low, high):
            norm = abs(q*y-near)
            next_norm = abs(q2*y-near2)
            need((1 << (t-n))*norm == 1-next_norm, "consecutive run distances")
            need(F(1, 2 << (end-t)) < next_norm < F(1, 1 << (end-t)), "run bounds")
    shells = 0
    for j in range(3, 10):
        left = bisect.bisect_left(starts, 1 << j)
        right = bisect.bisect_left(starts, 2 << j)
        product = math.prod(F(2*starts[i], starts[i+1]) for i in range(left, right))
        need(product*starts[right] == (1 << (right-left))*starts[left], "dyadic shell identity")
        shells += 1
    return f"Euler: {cases} signed column pairs ({candidates} half-unit candidates); {len(starts)-2} run triples; {shells} shells."


def pi_checks():
    depth = 32
    bbp = F(0)
    squares = F(0)
    for i in range(depth):
        row = sum(F(weight, 8*i+j) for j, weight in [(1, 4), (4, -2), (5, -1), (6, -1)])
        bbp += F(1, 16**i)*row
        j = i+1
        squares += F(18, j*j*math.comb(2*j, j))
    top = bbp + F(5, 16**depth)
    square_top = squares + F(12, 4**depth)
    need(bbp**2 < square_top and squares < top**2, "unshifted joint windows")
    shifts = sorted({F(a, b) for b in range(1, 18) for a in range(-b, b+1) if a})
    pairs = 0
    for u, d in itertools.product(shifts, range(1, 18)):
        # An overlapping square window would require an integer c in this closed interval.
        lower = d*((bbp+u)**2-square_top)
        upper = d*((top+u)**2-squares)
        need(math.ceil(lower) > math.floor(upper), "joint square-translate exclusion")
        a, b = u.as_integer_ratio()
        for c in [math.floor(lower), math.ceil(upper)]:
            rational = F(b*b*c-a*a*d, 2*a*b*d)
            need(2*u*(bbp-rational) == 2*u*bbp+u*u-F(c, d), "linearization")
        pairs += 1
    need(pairs == len(shifts)*17, "joint-window coverage")
    return f"Pi: {len(shifts)} nonzero translates, {pairs} denominator tests covering all square numerators at depth {depth}."


def main():
    syntax = ast.parse(Path(__file__).read_bytes())
    for node in ast.walk(syntax):
        need(not isinstance(node, (ast.Assert, ast.Div)), "forbidden syntax")
        if isinstance(node, ast.Constant):
            need(not isinstance(node.value, (float, complex)), "inexact literal")
    lines = [stoneham_checks(), e_checks(), pi_checks(), "AST: no asserts, true divisions, float or complex literals."]
    sys.stdout.buffer.write(("\n".join(lines)+"\n").encode("ascii"))


if __name__ == "__main__":
    main()
