"""Exact finite controls for Phase 81 F. Sample inputs are declared below."""

from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as Q
from math import comb, factorial, isqrt, prod
from sys import stdout


ORDERS = range(7)
PADES = (1, 2, 4, 8, 12)
ROOT_DIGITS = 28
PARAMETERS = ((), (Q(1, 3),), (Q(-1), Q(2, 7)), (Q(1, 3), Q(-5, 7), Q(0), Q(1, 5)))
RESIDUES = {
    (2, False): ((0, (1,)), (1, (1, 1))),
    (2, True): ((0, (1,)), (0, (1,))),
    (3, False): ((0, (1, 0, 1)), (-1, (2, 2)), (0, (0, 1, 2))),
    (3, True): ((0, (1, 0, 2)), (-1, (2, 2)), (-1, (2, 2))),
}


def need(condition, context):
    if not condition:
        raise ArithmeticError(context)


def emit(line):
    stdout.buffer.write((line + "\n").encode("ascii"))


def interval(lo, hi):
    need(lo <= hi, "interval order")
    endpoints = []
    for value, rounding in ((lo, ROUND_FLOOR), (hi, ROUND_CEILING)):
        with localcontext() as context:
            context.prec = 10
            context.rounding = rounding
            endpoints.append(format(Decimal(value.numerator) / Decimal(value.denominator), "E"))
    return "[" + ", ".join(endpoints) + "]"


def a(n):
    return Q(2**n, (2*n+1) * comb(2*n, n)) if n >= 0 else Q(0)


def fall(n, j):
    return prod(n-i for i in range(j))


def odd(j):
    return prod(2*i+1 for i in range(j))


def row(n, j):
    return Q(odd(j), fall(n, j))


def ratio_polynomial(n, k, r):
    return sum(Q(comb(k, j), 2**j) * row(n, j) for j in range(min(k, r)+1))


def finite_transfer():
    wallis = [a(n) for n in range(65)]
    for n in range(65):
        for j in range(n+1):
            centered = sum(comb(j, k)*(-2)**(j-k)*wallis[n-k] for k in range(j+1))
            need(centered == wallis[n]*row(n, j), ("centered identity", n, j))
            need(wallis[n-j] == wallis[n]*2**j*ratio_polynomial(n, j, j), ("ordinary identity", n, j))
    for n in (1024, 4096):
        diagonal = 1/(2**n*a(n))
        need(diagonal >= isqrt(n), "diagonal growth")
        for r in ORDERS:
            need(2*fall(n, r) >= n**r, "sparse uniform factorial bound")
            correction = ratio_polynomial(n, n, r)
            # For k > n on the powers of 4, sum k^(-1/2) = 1/sqrt(n).
            omitted = Q(2*(r+1), isqrt(n))
            scaled = (diagonal - correction)/isqrt(n) - omitted
            need(scaled > Q(1, 2), ("sparse endpoint", r, n))
        emit(f"transfer n={n}: sparse scaled residual lower bound > 1/2 at r=0..6")
    emit("transfer: exact centered and ordinary identities for 0 <= j <= n <= 64")


def sequences(parameters, limit):
    exp = [Q((-1)**n, factorial(n)) for n in range(limit+1)]
    wallis = [a(n) for n in range(limit+1)]
    poly = [Q(0)] * (limit+1)
    h = []
    for j, t in enumerate(parameters):
        for k in range(j+1):
            term = t * comb(j,k) * (-2)**(j-k)
            poly[k] -= term
            poly[k+1] += term
    need(sum(poly) == 0, "endpoint polynomial")
    for n in range(limit+1):
        rhs = exp[n]
        if n >= 1:
            rhs += (n-2)*h[n-1]
        if n >= 2:
            rhs += h[n-2]
        h.append(rhs/(2*n+1))
        need(h[n] == sum(exp[j]*wallis[n-j] for j in range(n+1)), ("h recurrence", n))
    c = [h[n]+sum(poly[j]*wallis[n-j] for j in range(n+1)) for n in range(limit+1)]
    for n in range(limit+1):
        need(c[n] == sum((poly[j]+exp[j])*wallis[n-j] for j in range(n+1)), ("deformation", n))
    for j in range(len(parameters)):
        t = parameters[j] + (parameters[j-1] if j else 0)
        need(sum(poly[k]*comb(k,j)*2**(k-j) for k in range(j,limit+1)) == t, ("rational jet", j))
    return h, c


def valuation(x, p):
    if not x:
        return float("inf")
    numerator, denominator = x.numerator, x.denominator
    power = 0
    while numerator % p == 0:
        numerator //= p
        power += 1
    while denominator % p == 0:
        denominator //= p
        power -= 1
    return power


def interpolate(p, rho, partial, stop):
    coeff = [Q(0)]*stop
    falling = [1]
    cumulative = Q(0)
    for j in range(stop):
        cumulative += a(j)
        d = cumulative if partial else a(j)
        for i, coefficient in enumerate(falling):
            coeff[i] += (-1)**j*d*coefficient
        falling = [(rho-j)*x+p*y for x,y in zip(falling+[0], [0]+falling)]
    return coeff


def polynomial_mod(coeff, modulus):
    return [x.numerator*pow(x.denominator, -1, modulus) % modulus for x in coeff]


def evaluate(coeff, x, modulus):
    result = 0
    for term in reversed(coeff):
        result = (result*x+term) % modulus
    return result


def lift_roots(coeff, p, digits):
    roots, base = [0], 1
    for _ in range(digits):
        modulus = base*p
        roots = [x for root in roots for x in range(root, modulus, base) if evaluate(coeff, x, modulus) == 0]
        base = modulus
    return roots


def prime_controls(h, sums):
    for (p, partial), rows in RESIDUES.items():
        seq = sums if partial else h
        for rho, (scale, expected) in enumerate(rows):
            first = interpolate(p, rho, partial, 18)
            need(polynomial_mod([x*Q(p)**(-scale) for x in first], p)
                 == list(expected)+[0]*(len(first)-len(expected)), ("residue polynomial", p, partial, rho))
            q = ROOT_DIGITS+10
            need(p**(q-ROOT_DIGITS-1) > 2*p*(q+1)-1, "interpolation tail precision")
            coeff = interpolate(p, rho, partial, p*q)
            coeff = polynomial_mod([x*Q(p)**(-scale) for x in coeff], p**ROOT_DIGITS)
            roots = lift_roots(coeff, p, ROOT_DIGITS)
            first_roots = [m for m in range(p) if evaluate(expected, m, p) == 0]
            derivative = [j*x for j, x in enumerate(expected) if j]
            need(all(evaluate(derivative, m, p) != 0 for m in first_roots), "simple root")
            need(sorted(root % p for root in roots) == first_roots, "simple root lifts")
            for n in range(rho, len(seq), p):
                m = (n-rho)//p
                fact = (-1)**n*factorial(n)*seq[n]*Q(p)**(-scale)
                need(evaluate(coeff, m, p**ROOT_DIGITS) == polynomial_mod([fact], p**ROOT_DIGITS)[0],
                     ("interpolation evaluation", p, partial, n))
            label = "S" if partial else "h"
            emit(f"p={p} {label} residue={rho}: scale={scale} unit polynomial={expected} roots mod {p}^{ROOT_DIGITS}={roots}")


def reference():
    upper = sum(Q((-1)**j, factorial(j)) for j in range(121))
    lower = upper - Q(1, factorial(121))
    wallis = sum(a(n) for n in range(513))
    return lower**2, upper**2, 2*lower*wallis, 2*upper*(wallis + Q(1, 2**512))


def pade(c, m):
    matrix = [[c[n-j] for j in range(1,m+1)] + [-c[n]] for n in range(m+1,2*m+1)]
    for j in range(m):
        pivot = next((i for i in range(j,m) if matrix[i][j]), None)
        need(pivot is not None, ("Pade uniqueness", m, j))
        matrix[j], matrix[pivot] = matrix[pivot], matrix[j]
        matrix[j] = [x/matrix[j][j] for x in matrix[j]]
        for i in range(m):
            if i != j:
                matrix[i] = [x-matrix[i][j]*y for x,y in zip(matrix[i],matrix[j])]
    den = [Q(1)] + [matrix[i][-1] for i in range(m)]
    product = [sum(den[j]*c[n-j] for j in range(min(n,m)+1)) for n in range(2*m+1)]
    need(not any(product[m+1:]), "Pade exact matching")
    need(sum(den) != 0, ("Pade pole at endpoint", m))
    return 2*sum(product[:m+1])/sum(den)


def error_line(label, value, bounds):
    lo, hi = bounds[0]-value, bounds[1]-value
    need(lo*hi > 0, ("signed error certified", label))
    least, greatest = sorted((abs(lo), abs(hi)))
    q = value.denominator
    emit(f"  {label} q={q} target-minus-value={interval(lo,hi)} q*abs={interval(q*least,q*greatest)}")
    return q*least, q*greatest


def main():
    finite_transfer()
    el, eu, lo, hi = reference()
    need(1 < lo < hi < 2, "doubled endpoint")
    emit(f"pi/e reference={interval(lo,hi)}")
    for parameters in PARAMETERS:
        h, c = sequences(parameters, 96)
        total = Q(0)
        sums = []
        for term in c:
            total += term
            sums.append(total)
        if not parameters:
            prime_controls(h, sums)
        emit(f"t={[str(t) for t in parameters]}")
        n = 96
        r = max(0,len(parameters)-1)
        exp_factor = sum((-1)**j*row(n,j)/factorial(j) for j in range(r+1))
        shift = sum(row(n,j)*(parameters[j]+(parameters[j-1] if j else 0)) for j in range(len(parameters)))
        low, high = sorted((shift+exp_factor*el, shift+exp_factor*eu))
        actual = c[n]/a(n)
        need(max(abs(actual-low), abs(actual-high))*n**(r+1) < 100, "scaled analytic remainder sample")
        emit(f"  n={n} r={r} scaled residual={interval(n**(r+1)*(actual-high), n**(r+1)*(actual-low))}")
        d = prod(t.denominator for t in parameters)
        for n in range(12,97):
            if valuation(factorial(n),2) > valuation(d,2):
                need(valuation(sums[n].denominator,2) == valuation(factorial(n),2), ("fixed 2 denominator", n))
        for m in PADES:
            _, taylor_upper = error_line(f"Taylor(2m={2*m})", 2*sums[2*m], (lo, hi))
            pade_lower, _ = error_line(f"Pade({m},{m})", pade(c,m), (lo, hi))
            need(pade_lower > max(1,taylor_upper), ("reduced-error comparison", parameters, m))
    emit("PASS finite Phase 81 F controls")


if __name__ == "__main__":
    main()
