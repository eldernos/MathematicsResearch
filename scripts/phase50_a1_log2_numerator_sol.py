"""Exact finite replay for the Phase 50 A1 note."""

from fractions import Fraction as F
from math import comb, lcm


def check(condition, label):
    if not condition:
        raise RuntimeError(label)


class Quadratic:
    """Arithmetic in Q(sqrt(radicand)), with exact comparisons to zero."""

    def __init__(self, rational, radical=0, radicand=2):
        self.rational = F(rational)
        self.radical = F(radical)
        self.radicand = radicand

    def coerce(self, other):
        if isinstance(other, Quadratic):
            check(other.radicand == self.radicand, 'mixed quadratic fields')
            return other
        return Quadratic(other, radicand=self.radicand)

    def __add__(self, other):
        other = self.coerce(other)
        return Quadratic(self.rational + other.rational,
                         self.radical + other.radical, self.radicand)

    __radd__ = __add__

    def __neg__(self):
        return Quadratic(-self.rational, -self.radical, self.radicand)

    def __sub__(self, other):
        return self + (-self.coerce(other))

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        other = self.coerce(other)
        return Quadratic(self.rational * other.rational
                         + self.radicand * self.radical * other.radical,
                         self.rational * other.radical + self.radical * other.rational,
                         self.radicand)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.coerce(other)
        norm = other.rational**2 - self.radicand * other.radical**2
        return self * Quadratic(other.rational / norm, -other.radical / norm,
                                self.radicand)

    def __eq__(self, other):
        difference = self - other
        return difference.rational == difference.radical == 0

    def __gt__(self, other):
        difference = self - other
        x, y = difference.rational, difference.radical
        if x >= 0 and y >= 0:
            return x > 0 or y > 0
        if x <= 0 and y <= 0:
            return False
        return (x > 0) == (x*x > self.radicand*y*y)


CHEBYSHEV = ((1,), (0, 1), (-1, 0, 2), (0, -3, 0, 4), (1, 0, -8, 0, 8))
HAAR = (1, 0, F(1, 2), 0, F(3, 8))


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i+j] += a*b
    return result


def evaluate(poly, x):
    value = 0
    for coefficient in reversed(poly):
        value = value*x + coefficient
    return value


def expand_cosines(coefficients):
    result = [0] * 5
    for coefficient, polynomial in zip(coefficients, CHEBYSHEV):
        for power, term in enumerate(polynomial):
            result[power] += coefficient * term
    return result


def quadrature(nodes, moments):
    weights = []
    for i, node in enumerate(nodes):
        basis = [1]
        for j, other in enumerate(nodes):
            if j != i:
                basis = multiply(basis, [-other, 1])
        weight = sum(c*m for c, m in zip(basis, moments)) / evaluate(basis, node)
        check(weight > 0, 'quadrature weight')
        weights.append(weight)
    for degree, moment in enumerate(moments):
        powers = [evaluate([0] * degree + [1], node) for node in nodes]
        check(sum(w*p for w, p in zip(weights, powers)) == moment,
              'quadrature moment')
    return weights


def fourier_replay():
    a = Quadratic(0, F(1, 2))
    supplied = multiply([-a, 1], [1, 3, 3, 1])
    coeffs = [F(15, 8) - 5*a/2, (13-15*a)/4, (4-3*a)/2, (3-a)/4, F(1, 8)]
    check(expand_cosines(coeffs) == supplied, 'supplied cosine expansion')
    normalizer = 8*(1-a)
    mean = coeffs[0] / normalizer
    check(mean == 5*(2-2*a)/64, 'supplied mean')
    check(all(c > 0 for c in coeffs), 'supplied coefficient signs')
    check(sum(coeffs[1:]) == normalizer-coeffs[0], 'supplied coefficient sum')
    check(26*mean > 1, 'supplied 1/25 margin')

    b = -a/2
    quartic = multiply(multiply([1, 1], [-a, 1]), multiply([-b, 1], [-b, 1]))
    c0, c1, c2, c3, c4 = [(3-2*a)/16, (3-a)/8, F(5, 16), F(1, 4), F(1, 8)]
    check(expand_cosines([c0, c1, c2, c3, c4]) == quartic, 'optimal cosine expansion')
    height = evaluate(quartic, 1)
    weights = quadrature([Quadratic(-1), b, a, Quadratic(1)], HAAR)
    check(weights[3] * 2*(1-a)*(1-b) == (1-a)/4, 'last Lagrange numerator')
    check(weights[-1] == c0/height, 'optimal quadrature mean')
    check(c0/height == (3-2*a)/(4*(5-a)), 'optimal mean formula')
    radius = c0/(height-c0)
    check(radius == (3-2*a)/(17-2*a), 'uncollapsed radius')
    check(radius > F(1, 10), 'uncollapsed threshold')
    for cosine, bound in [(-a, F(5, 48)), (a, F(1, 8))]:
        difference = c0 / bound - c2 - c3
        square = c1*c1+c4*c4-2*c1*c4*cosine
        check(difference > 0 and difference*difference > square, 'collapsed radius')

    r = Quadratic(-2, 1, radicand=5)
    v = (r+1)/4
    check(r*r+4*r == 1 and v*v+v/2 == F(1, 4), 'golden-ratio identities')
    alt = multiply(multiply([1, 1], [F(-1, 2), 1]), multiply([v, 1], [v, 1]))
    a0 = F(1, 8)+v/2
    a1 = F(3, 8)+v/2+v*v/2
    a2 = F(1, 4)+(v*v+v)/2
    a3 = F(1, 8)+v/2
    a4 = F(1, 8)
    check(expand_cosines([a0, a1, a2, a3, a4]) == alt, 'widened cosine expansion')
    check(a0 == r*(a1-a4+a2+a3), 'sharp radius')
    check(a1-a4 > 0 and a2 > 0 and a3 > 0, 'collapsed coefficient signs')
    check(evaluate(alt, 1) == (1+v)*(1+v), 'widened height')
    nodes = [Quadratic(-1, radicand=5), -v, Quadratic(F(1, 2), radicand=5)]
    weights = quadrature(nodes, [1, -r, (1-r)/2, -r, 3*(1-r)/8])
    for poly, target in zip(CHEBYSHEV, [1, -r, -r, -r, r]):
        check(sum(w*evaluate(poly, u) for w, u in zip(weights, nodes)) == target,
              'avoidance dual cosine moment')
    check((4*F(7, 15)) % 1 == F(13, 15) and (4*F(13, 15)) % 1 == F(7, 15),
          'avoidance dual two-cycle')
    check(evaluate(CHEBYSHEV[2], -v) + evaluate(CHEBYSHEV[3], -v) == 0
          and evaluate(CHEBYSHEV[4], -v) == v, 'two-cycle trigonometric roots')
    check(r > F(23, 100), 'practical digit-0 threshold')
    print('Fourier: supplied expansion, 4- and 3-node cosine quadratures, sharp zero radius')


def shifted_legendre(m):
    return [(-1)**(m-j) * comb(m, j) * comb(m+j, j) for j in range(m+1)]


def log_enclosure(terms):
    lower = sum(F(1, j*2**j) for j in range(1, terms+1))
    return lower, lower+F(1, (terms+1)*2**terms)


def t_bounds(k, log_lo, log_hi, head):
    return 2**k*log_lo-head, 2**k*log_hi-head


def coupled_replay():
    max_k = 160
    lam = Quadratic(3, 2)
    check(lam*lam-1 == Quadratic(0, 4)*lam, 'crossover constant')
    log_lo, log_hi = log_enclosure(600)
    heads, grids = [F(0)], [1]
    columns_u, columns_v, ratios = [1], [F(0)], [F(0)]
    for k in range(1, max_k+1):
        heads.append(2*heads[-1]+F(1, k))
        grids.append(lcm(k, grids[-1]))
        check((grids[k]*heads[k]).denominator == 1, 'Taylor lattice')
    for m in range(1, max_k+2):
        u = sum(comb(m, j)**2*2**j for j in range(m+1))
        v = 2*sum(columns_u[j-1]*columns_u[m-j]*F(1, j) for j in range(1, m+1))
        columns_u.append(u)
        columns_v.append(v)
        ratios.append(v/u)
        if m > 1:
            for column in (columns_u, columns_v):
                check(m*column[m] == 3*(2*m-1)*column[m-1]-(m-1)*column[m-2],
                      'Legendre recurrence')
        poly = shifted_legendre(m)
        evaluation = evaluate(poly, -1)
        quotient_integral = sum(poly[j]*sum(F((-1)**(j-1-h), h+1) for h in range(j))
                                for j in range(1, m+1))
        check(evaluation == (-1)**m*u and (-1)**(m+1)*quotient_integral == v,
              'signed Legendre integral coefficients')
        check(v*columns_u[m-1]-columns_v[m-1]*u == F(2, m), 'Legendre determinant')

    hit_count, wrong_model, cross_tags = 0, 0, 0
    for n in range(2, 81):
        k, m = 2*n, n
        t_lo, t_hi = t_bounds(k, log_lo, log_hi, heads[k])
        check(F(1, k+2) < t_lo < t_hi < F(1, k+1), 'Taylor tail enclosure')
        legendre_lower = ratios[m+1]-ratios[m]
        legendre_upper = F(9, 8)*legendre_lower
        check(0 < ratios[m+2]-ratios[m+1] < legendre_lower/9, 'increment ratio')
        check(0 < legendre_lower < log_lo-ratios[m] < log_hi-ratios[m] < legendre_upper,
              'successive Legendre bracket')
        check(2**k*legendre_upper < F(1, k+2), 'positive matched difference')
        denominator = grids[k]*columns_u[m]
        numerator = 2**k*grids[k]*columns_v[m]-grids[k]*heads[k]*columns_u[m]
        gap = 2**k*ratios[m]-heads[k]
        check(numerator.denominator == 1 and numerator/denominator == gap,
              'matched cross numerator')
        for p in range(n+1, k+1):
            if prime(p) and columns_u[m] % p:
                local = p*gap
                check(local.denominator % p != 0
                      and (local.numerator+local.denominator*pow(2, k-p, p)) % p == 0,
                      'cross numerator prime tag')
                cross_tags += 1
        check(t_lo-2**k*legendre_upper < gap < t_hi-2**k*legendre_lower,
              'matched signed error')
        check(2**k*(ratios[m+1]-ratios[m]) == F(2**(k+1),
              (m+1)*columns_u[m]*columns_u[m+1]), 'matched pair increment')
        for q in (F(1, 12), F(-1, 20), F(1, 8)):
            shifted_head = heads[k]+2**k*q
            fixed_gap = 2**k*ratios[m]-shifted_head
            check(fixed_gap == gap-2**k*q, 'fixed Legendre gauge defect')
            shifted_ratio = (columns_v[m]+q*columns_u[m])/columns_u[m]
            check(2**k*shifted_ratio-shifted_head == gap, 'translated Legendre gauge')
            check((columns_v[m]+q*columns_u[m])*columns_u[m-1]
                  -(columns_v[m-1]+q*columns_u[m-1])*columns_u[m] == F(2, m),
                  'translated Legendre determinant')
            check((2**k*(log_lo+q)-shifted_head, 2**k*(log_hi+q)-shifted_head)
                  == (t_lo, t_hi), 'translated Taylor tail')

        phase, legendre_phase = heads[k] % 1, (2**k*ratios[m]) % 1
        true_lo, true_hi = 2**k*log_lo, 2**k*log_hi
        check(true_lo//1 == true_hi//1, 'unambiguous true phase')
        taylor_hit = n >= 6 and F(1, 32) <= phase < F(1, 4)
        legendre_hit = F(1, 32) <= legendre_phase < F(1, 4)
        if taylor_hit or legendre_hit:
            check(true_hi % 1 < F(1, 3), 'finite fixed-target hit implies gap')
        if taylor_hit:
            hit_count += 1

        # Rational {1,2}-digit control, eventually repeating 12 in base four.
        model = F(2, 5)
        check((2**k*model) % 1 in (F(2, 5), F(3, 5)), 'model avoiding phase')
        if not (ratios[m]+legendre_lower < model < ratios[m]+legendre_upper):
            wrong_model += 1
    check(wrong_model == 79, 'unshifted Legendre excludes periodic avoidance control')

    window_checks = 0
    for start in (24, 32, 48, 64):
        stop = start+12
        for model in (F(2, 5), F(3, 5), F(1, 3), F(2, 3)):
            _, t_hi = t_bounds(start, log_lo, log_hi, heads[start])
            head = F((grids[start]*(2**start*model-t_hi))//1, grids[start])
            for k in range(start, stop+1):
                tail = 2**k*model-head
                check((grids[k]*head).denominator == 1, 'model Taylor lattice')
                check(F(1, k+2) < tail < F(1, k+1)-F(1, (k+2)*(k+3)),
                      'model Taylor window')
                if k % 2 == 0:
                    check(head % 1 > F(1, 4), 'avoiding model head')
                head = 2*head+F(1, k+1)
                window_checks += 1
    print(f'Coupling: 79 aligned pairs, {hit_count} guarded Taylor hits, '
          f'{cross_tags} cross prime tags, {window_checks} model steps')


def prime(p):
    return p >= 2 and all(p % d for d in range(2, p) if d*d <= p)


def ray_seed(j):
    while j % 3 == 0:
        j //= 3
    return j


def remainder_replay():
    prime_checks, split_checks, lag_checks = 0, 0, 0
    log_lo, log_hi = log_enclosure(350)
    head, tail_mass = F(0), F(0)
    for n in range(81):
        k = 2*n
        if n:
            head = 4*head+F(2, k-1)+F(1, k)
        t_lo, t_hi = t_bounds(k, log_lo, log_hi, head)
        tail_mass += t_hi
        check(F(1, k+2) < t_lo < t_hi < F(1, k+1), 'harmonic tail bound')
        check(t_hi-F(1, 2*n+2) < F(1, 2*(n+1)**2), 'signed first-order bound')
        check(tail_mass < sum(F(1, 2*j+1) for j in range(n+1)), 'summed tail bound')
        check(sum(F(1, 2*j+1) for j in range(n+1))
              == sum(F(1, j) for j in range(1, 2*n+3))
              - sum(F(1, 2*j) for j in range(1, n+2)), 'harmonic odd sum')
        lagged, correction = head, F(0)
        for lag in range(1, 5):
            shift = n+lag-1
            innovation = F(2, 2*shift+1)+F(1, 2*shift+2)
            lagged = 4*lagged+innovation
            correction = 4*correction+innovation
            direct = sum(F(2**(k+2*lag-j), j) for j in range(1, k+2*lag+1))
            check(direct == lagged and direct-head == (4**lag-1)*head+correction,
                  'rational differencing')
            check(correction <= F(4**lag-1, 2*n+1), 'lag correction bound')
            lag_checks += 1
        if n < 2:
            continue
        atoms = [F(2**(k-j), j) for j in range(1, k+1)]
        for cutoff in (1, 3, n, k):
            short = sum(atom for j, atom in enumerate(atoms, 1) if ray_seed(j) <= cutoff)
            omitted = sum(atom for j, atom in enumerate(atoms, 1) if ray_seed(j) > cutoff)
            check(short+omitted == head, 'rational short-head defect')
            for p in range(max(5, cutoff+1, n+1), k+1):
                if prime(p):
                    local = p*omitted
                    check(local.denominator % p != 0
                          and (local.numerator-local.denominator*pow(2, k-p, p)) % p == 0,
                          'omitted prime tag')
                    check(omitted.denominator % p == 0, 'omitted prime survives')
                    prime_checks += 1
            split_checks += 1
    print(f'Transfer: 81 tail checks, {split_checks} head splits, '
          f'{prime_checks} prime tags, {lag_checks} lag checks')


if __name__ == '__main__':
    fourier_replay()
    coupled_replay()
    remainder_replay()
