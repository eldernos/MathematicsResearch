"""Finite exact controls for Frequency.md. No test depends on assert."""
from fractions import Fraction as F
from itertools import product
from math import comb, lcm, prod


def check(value, message):
    if not value:
        raise ArithmeticError(message)


def heads(q, end):
    a, b = 0, 1
    direct = F(0)
    out = {}
    for i in range(1, end + 1, q - 1):
        z = i * q**i
        a, b = a * z + (q - 1) * b, b * z
        direct += F(q - 1, z)
        check(F(a, b) == direct, "Taylor update")
        out[i] = direct
        a, b = direct.numerator, direct.denominator
    return out


def floor(x):
    return x.numerator // x.denominator


def trunc(v):
    return sum(1 << (v - (1 << j)) for j in range(v.bit_length()))


def height(b, r):
    if not r:
        return F(b, b + 1)
    return 1 - F(1, 2*b) + F(b-1, b*(b+1)) * (height(b*b, r-1) - F(1, 2))


D = 2 * (2**16 - 1)
check(height(2, 3) / 2 == F(106, 257), "depth 3")
check(height(2, 4) / 2 == F(27031, 65537), "depth 4")
H = {2: heads(2, 448), 3: heads(3, 255)}
lo = H[2][448]
hi = lo + F(1, 449 * 2**448)
check(H[3][255] < lo < hi < H[3][255] + F(1, 4*257*3**255), "enclosures")
T = 192
k0 = F(trunc(256), 2**256)
k1 = k0 + F(2, 2**512)
offset = floor((k0 - hi)*2**T)
check(offset == floor((k1 - lo)*2**T), "shift ambiguous")
shift = F(offset, 2**T)
for v in (2, 4, 8, 16, 32):
    w = 2*v
    check(trunc(w) - 2**v * trunc(v) == 1, "sparse determinant")
    for z in (F(0), F(1, 2), shift):
        def numerator(n):
            a = D * 2**n
            p = floor((lo + z)*a + F(1, 2))
            check(p == floor((hi + z)*a + F(1, 2)), "rounding ambiguous")
            if z == F(1, 2):
                check(p == floor(lo*a + F(1, 2)) + a//2, "dyadic shift")
            if z == shift:
                check(k1 - F(1, 2**T) < lo + z <= hi + z < k0, "shift sign")
            return p

        p, q = numerator(v), numerator(w)
        for base in (2, 3):
            a, b = H[base][v+1] + z, H[base][w+1] + z
            ev, ew = D*2**v*a - p, D*2**w*b - q
            check(2**v*ev - ew + D*2**w*(b-a) == q - 2**v*p, "linked heads")
            check(ev < D*2**v*(lo+z)-p and ew < D*2**w*(lo+z)-q, "tail signs")
print("Depth 3 and 4, two Taylor enclosures, five sparse pairs, 30 linked head pairs OK")


def integral(s):
    coeff = {0: 1}
    for _ in range(s):
        new = {}
        for i, c in coeff.items():
            for j, f in ((0, 3), (1, -1), (-1, -2)):
                new[i+j] = new.get(i+j, 0) + c*f
        coeff = new
    L = lcm(*range(1, s+1))
    B = L * sum(c*(F(2)**i-1)/i for i, c in coeff.items() if i)
    check(B.denominator == 1 and 0 < coeff[0]*lo + B/L, "integral")
    return L * coeff[0], int(B)


for s in range(1, 13):
    a, b = integral(s)
    c, f = integral(s+1)
    for v in (2, 4, 8, 16, 32):
        Q = D*2**v
        h = 2**v
        p, q = floor(Q*lo + F(1, 2)), floor(Q*h*lo + F(1, 2))
        check(a*(c*q + Q*h*f)-h*c*(a*p+Q*b) == Q*h*(a*f-c*b) + a*c*(q-h*p),
              "cross-order cancellation")
print("Integral orders 1 through 13, 60 cross-order subtractions OK")


def det(matrix):
    rows = [list(map(F, row)) for row in matrix]
    value = F(1)
    for i in range(len(rows)):
        k = next(k for k in range(i, len(rows)) if rows[k][i])
        if k != i:
            rows[k], rows[i] = rows[i], rows[k]
            value *= -1
        value *= rows[i][i]
        for row in rows[i+1:]:
            factor = row[i]/rows[i][i]
            row[i:] = [a-factor*b for a, b in zip(row[i:], rows[i][i:])]
    return value


# Small rectangular index ranges for (9), not the asymptotic simplices.
# Use G_i=t modulo t^2. Compare direct differentiation and integer labels.
indices = [(0, 0), (1, 0), (0, 1)]
Q = [D*2**v for v in (4, 8)]
P = [floor(q*lo + F(1, 2)) for q in Q]
matrix = []
for beta, j, s in product(indices, range(2), range(2)):
    row = []
    for alpha, h in product(indices, range(4)):
        direct = 0
        if alpha == beta:
            direct = comb(h, s)
        elif not any(beta):
            i = alpha.index(1)
            direct = F(j*P[i], Q[i])*comb(h, s) + s
        direct *= 2**(j*h)
        scaled = direct * prod(F(q)**(a-b) for q, a, b in zip(Q, alpha, beta))
        via_labels = 0
        for a in indices:
            if not all(b <= z <= u for b, z, u in zip(beta, a, alpha)):
                continue
            l = s - sum(a) + sum(beta)
            if l >= 0:
                via_labels += 2**(j*h)*comb(h, l)*prod(
                    q**(z-b)*(j*p)**(u-z) for q, p, z, b, u in zip(Q, P, a, beta, alpha))
        check(scaled == via_labels, "label expansion")
        row.append(scaled)
    matrix.append(row)
check(abs(det(matrix)) == 8, "Hermite determinant")
print("144 scaled entries by two routes, absolute determinant 8 OK")

# Clearing (2) really costs D. Use exact d-th powers instead of logs.
for cofactor, d, u in product((1, 6, D), (2, 5, 17), (1, 2, 4, 8)):
    v = d*(u + cofactor.bit_length()) + 3
    for advance in range(u, 6*v+1, u):
        last = (v + advance - u)*d
        needed = cofactor**d << ((d+1)*v)
        if needed > 1 << last:
            check(d*advance < 2*v, "short run")
        else:
            h = (last - (cofactor**d - 1).bit_length()) // (d+1)
            check(v <= h and v+advance < 4*h, "dilation")
            check((cofactor**d << ((d+1)*h)) <= 1 << last
                  < (cofactor**d << ((d+1)*(h+1))), "integer endpoint")
print("36 grids of run lengths, including the denominator loss and endpoint rounding OK")
