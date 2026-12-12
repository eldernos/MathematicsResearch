#!/usr/bin/env python3
"""Phase 50 Lane W1-C: exact replay for pi (BC-08; OB-05..OB-09).

Only int and fractions.Fraction are used.  There are no floats, and every check
goes through need(), which raises RuntimeError, so stdout is byte-identical
under `python -B` and `python -B -O`.

  S1  BBP rows: closed form, 2-integrality, 2-adic root of the row numerator
  S2  hexadecimal heads H_n, minimal lattice E_n, prime bands, head digits
  S3  tail window W_n=(ell_n,u_n) from signed local defects; Machin chain
  S4  exact window theorem (sharp), explicit linear length, controls
  S5  gauge lemma, rigidity, lattice entry stages of the pair group
  S6  local residue laws and valuations
  S7  decimal pair: independent pi digits, band scan, witnesses, equivalence
  S8  translated (gauge) pairs: finite avoiding-orbit test
  S9  approximation exponents; Chudnovsky chain (reciprocal type)
"""

import sys
from fractions import Fraction as Q
from math import gcd, lcm, isqrt

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

NROW = 2000          # S1 rows
NH = 600             # S2 heads
CUT = 262144         # decimal band scan (same cutoff as Phase 33)
NS = 1200            # S7 general scan with exact rationals
PREC = CUT + 90      # decimal places of pi
GUARD = 12


def need(condition, message):
    if not condition:
        raise RuntimeError(message)


def out(line=""):
    print(line)


def floor_q(x):
    return x.numerator // x.denominator


def frac_q(x):
    return x - floor_q(x)


def val(n, p):
    """p-adic valuation of a nonzero integer (small valuations)."""
    count = 0
    while n % p == 0:
        n //= p
        count += 1
    return count


def val2(n):
    return (n & -n).bit_length() - 1


def val_chunk(n, p):
    """p-adic valuation of a nonzero big integer, dividing by a 60-bit power of p at a time."""
    if p == 2:
        return val2(n)
    chunk = 1
    power = p
    while power * p < (1 << 60):
        power *= p
        chunk += 1
    total = 0
    while n % power == 0:
        n //= power
        total += chunk
    while n % p == 0:
        n //= p
        total += 1
    return total


def sieve(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[0:2] = b"\x00\x00"
    i = 2
    while i * i <= limit:
        if flags[i]:
            flags[i * i::i] = bytearray(len(flags[i * i::i]))
        i += 1
    return [i for i in range(limit + 1) if flags[i]]


def milli(a, b):
    return 1000 * a // b


def dec(x, places):
    """Truncated decimal string of a nonnegative Fraction (no floats)."""
    scaled = floor_q(x * 10**places)
    text = str(scaled).rjust(places + 1, "0")
    return text[:-places] + "." + text[-places:]


# ---------------------------------------------------------------------------
# S1 BBP rows
# ---------------------------------------------------------------------------

def row_num(k):
    return 120 * k * k + 151 * k + 47


def row_den_full(k):
    return (8 * k + 1) * (2 * k + 1) * (8 * k + 5) * (4 * k + 3)


def a_row(k):
    return Q(row_num(k), row_den_full(k))


def row_lcm(k):
    return lcm(8 * k + 1, 8 * k + 5, 2 * k + 1, 4 * k + 3)


def hensel_root(bits):
    """The 2-adic integer root of 120k^2+151k+47, modulo 2^bits."""
    kappa = 1
    for e in range(1, bits):
        if row_num(kappa) % (1 << (e + 1)) != 0:
            kappa += 1 << e
    need(row_num(kappa) % (1 << bits) == 0, "Hensel root")
    return kappa % (1 << bits)


def section1():
    out("S1 BBP rows")
    for k in range(NROW + 1):
        direct = Q(4, 8 * k + 1) - Q(2, 8 * k + 4) - Q(1, 8 * k + 5) - Q(1, 8 * k + 6)
        need(direct == a_row(k), f"row closed form at {k}")
        need(a_row(k).denominator % 2 == 1, f"2-integrality at {k}")
        need((a_row(k) * row_lcm(k)).denominator == 1, f"row lattice at {k}")
    out(f"S1.1 a_k=(120k^2+151k+47)/((8k+1)(2k+1)(8k+5)(4k+3)) has odd denominator dividing L_k=lcm(8k+1,8k+5,2k+1,4k+3): k=0..{NROW} OK")
    need(all(a_row(j) > a_row(j + 1) for j in range(1, 3001)), "rows decrease on 1..3001")
    bits = 64
    kappa = hensel_root(bits)
    best = (0, 0)
    for k in range(NROW + 1):
        vf = val(row_num(k), 2)
        residue = (k - kappa) % (1 << bits)
        vr = val2(residue) if residue else bits
        need(vf == vr, f"v2(a_k)=v2(k-kappa) at {k}")
        if vf > best[0]:
            best = (vf, k)
    out(f"S1.2 v_2(a_k)=v_2(k-kappa) for k=0..{NROW}, kappa in Z_2 the root of 120k^2+151k+47 (kappa mod 2^16 = {kappa % 65536}); max v_2(a_k) = {best[0]} at k={best[1]}")


# ---------------------------------------------------------------------------
# pi digits (independent Machin enclosure)
# ---------------------------------------------------------------------------

def arccot_split(x, lo, hi):
    """N/D = sum_{j=lo}^{hi-1} (-1)^(j-lo) / ((2j+1) x^(2(j-lo))), D = x^(2(hi-lo))*Q."""
    if hi - lo == 1:
        return x * x, x * x * (2 * lo + 1), 2 * lo + 1
    mid = (lo + hi) // 2
    n1, d1, q1 = arccot_split(x, lo, mid)
    n2, d2, q2 = arccot_split(x, mid, hi)
    sign = -1 if (mid - lo) % 2 else 1
    return n1 * d2 + sign * n2 * q1, d1 * d2, q1 * q2


def even_terms(x, places):
    """An even N with x^(2N+1) >= 10^(places+5), by integer logarithm bounds."""
    lower_log2 = {5: (23219, 10000), 239: (79, 10)}[x]
    need_exp = ((places + 5) * 33220 * lower_log2[1]) // (10000 * lower_log2[0]) + 2
    count = (need_exp - 1) // 2 + 1
    if count % 2:
        count += 1
    need(x ** (2 * count + 1) >= 10 ** (places + 5), "term count")
    return count


PI_STR = ""
DIG = ""
PREFIX_PLACES = 0


def compute_pi():
    global PI_STR, DIG, PREFIX_PLACES
    n5, d5, _ = arccot_split(5, 0, even_terms(5, PREC))
    n239, d239, _ = arccot_split(239, 0, even_terms(239, PREC))
    top = 16 * n5 * 239 * d239 - 4 * n239 * 5 * d5
    mid = (10**PREC * top) // (5 * 239 * d5 * d239)
    # truncation errors total below 17*10^-5 units: pi*10^PREC lies in (mid-1, mid+2)
    low = (mid - 1) // 10**GUARD
    need(low == (mid + 2) // 10**GUARD, "pi digits certified")
    PREFIX_PLACES = PREC - GUARD
    PI_STR = str(low)
    need(PI_STR.startswith("31415926535897932384626433832795"), "pi digits sanity")
    need(len(PI_STR) == PREFIX_PLACES + 1, "pi digit count")
    DIG = PI_STR[1:]


def pi_enclosure(places):
    """Rational enclosure (lo, hi) of pi from the first `places` decimals."""
    prefix = int(PI_STR[:places + 1])
    return Q(prefix, 10**places), Q(prefix + 1, 10**places)


# ---------------------------------------------------------------------------
# S2 heads, lattice, prime bands
# ---------------------------------------------------------------------------

E = []
H = []


def build_heads():
    cur = 1
    for n in range(NH + 1):
        cur = lcm(cur, row_lcm(n))
        E.append(cur)
    H.append(a_row(0))
    for n in range(1, NH + 1):
        H.append(16 * H[-1] + a_row(n))


def section2():
    out("S2 hexadecimal heads and the minimal lattice")
    cur = 1
    for n in range(NH + 1):
        cur = lcm(cur, a_row(n).denominator)
        need(cur == E[n], f"E_n is the lcm of the reduced row denominators at {n}")
        need((H[n] * E[n]).denominator == 1, f"head lattice at {n}")
        if n >= 1:
            need(H[n] == 16 * H[n - 1] + a_row(n), f"recurrence at {n}")
    for n in (0, 5, 40, 200, NH):
        direct = sum(Q(16**(n - k)) * a_row(k) for k in range(n + 1))
        need(direct == H[n], f"direct head sum at {n}")
    out(f"S2.1 H_(n+1)=16 H_n+a_(n+1) and H_n in E_n^-1 Z with E_n=lcm_(k<=n) den(a_k) (so E_n is the minimal row lattice): n=0..{NH} OK")
    slack = []
    for n in (16, 64, 200, 400, NH):
        need(E[n] % H[n].denominator == 0, "den(H_n) divides E_n")
        ratio = E[n] // H[n].denominator
        slack.append(ratio.bit_length() - 1 if ratio > 1 else 0)
    out("S2.2 log2(E_n/den(H_n)) at n=16,64,200,400,600: " + ",".join(str(s) for s in slack) + " (heads are essentially primitive in the lattice)")
    primes = sieve(8 * NH + 10)
    for n in range(NH + 1):
        for p in primes:
            if p == 2:
                continue
            want = (p % 4 == 1 and p <= 8 * n + 5) or (p % 4 == 3 and p <= 4 * n + 3)
            need(want == (E[n] % p == 0), f"prime band at n={n}, p={p}")
    out(f"S2.3 rad(E_n)= product of the primes p=1 (mod 4), p<=8n+5 and p=3 (mod 4), p<=4n+3; E_n is odd: n=0..{NH} OK")
    rows = []
    for n in (16, 32, 64, 128, 200, 400, NH):
        b1 = b2 = b3 = 1
        for p in primes:
            if p == 2 or p > 8 * n + 5:
                continue
            if p <= 2 * n + 1:
                b1 *= p
            elif p % 4 == 1:
                b2 *= p
            elif p <= 4 * n + 3:
                b3 *= p
        total = b1 * b2 * b3
        rows.append((n, milli(E[n].bit_length(), n), milli(b1.bit_length(), total.bit_length()),
                     milli(b2.bit_length(), total.bit_length()), milli(b3.bit_length(), total.bit_length())))
    out("S2.4 1000*bits(E_n)/n, and shares (primes <=2n+1 | 1 mod 4 in (2n+1,8n+5] | 3 mod 4 in (2n+1,4n+3]) as thousandths of bits(rad E_n):")
    for r in rows:
        out(f"     n={r[0]:>3}: {r[1]:>5}   {r[2]:>4} {r[3]:>4} {r[4]:>4}")
    out("     asymptotic input (PNT in progressions mod 4): 8656 = 6/log 2 and shares 333 : 500 : 167")


# ---------------------------------------------------------------------------
# S3 tail window by signed local defects; Machin chain
# ---------------------------------------------------------------------------

def ell(k):
    return Q(225, (120 * k + 218)**2)


def upper(k):
    return Q(1, (8 * k + 9)**2)


def pmul(p, q):
    result = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            result[i + j] += a * b
    return result


def padd(p, q):
    result = [0] * max(len(p), len(q))
    for i, a in enumerate(p):
        result[i] += a
    for i, a in enumerate(q):
        result[i] += a
    return result


def pscale(p, s):
    return [a * s for a in p]


def ppow(p, e):
    result = [1]
    for _ in range(e):
        result = pmul(result, p)
    return result


def pshift(p, c):
    result = [0]
    power = [1]
    base = [c, 1]
    for a in p:
        result = padd(result, pscale(power, a))
        power = pmul(power, base)
    return result


def peval(p, x):
    total = 0
    for a in reversed(p):
        total = total * x + a
    return total


def trim(p):
    while len(p) > 1 and p[-1] == 0:
        p = p[:-1]
    return p


def lin(a, b):
    return [b, a]


def defect_polynomials():
    """Numerators of delta^u_j = 16u_j-a_(j+1)-u_(j+1) and delta^l_j = 16l_j-a_(j+1)-l_(j+1)."""
    den_a1 = pmul(pmul(lin(8, 9), lin(2, 3)), pmul(lin(8, 13), lin(4, 7)))
    num_a1 = pshift([47, 151, 120], 1)
    rest = pmul(pmul(lin(2, 3), lin(8, 13)), lin(4, 7))
    c1, c2 = lin(8, 9), lin(8, 17)
    den_u = pmul(pmul(ppow(c1, 2), ppow(c2, 2)), rest)
    t1 = pscale(pmul(ppow(c2, 2), rest), 16)
    t3 = pmul(ppow(c1, 2), rest)
    t2 = pmul(num_a1, pmul(c1, ppow(c2, 2)))
    num_u = trim(padd(padd(t1, pscale(t3, -1)), pscale(t2, -1)))
    d1, d2 = lin(120, 218), lin(120, 338)
    den_l = pmul(pmul(ppow(d1, 2), ppow(d2, 2)), den_a1)
    s1 = pscale(pmul(ppow(d2, 2), den_a1), 16 * 225)
    s3 = pscale(pmul(ppow(d1, 2), den_a1), 225)
    s2 = pmul(num_a1, pmul(ppow(d1, 2), ppow(d2, 2)))
    num_l = trim(padd(padd(s1, pscale(s3, -1)), pscale(s2, -1)))
    return num_u, den_u, num_l, den_l


NUM_U, DEN_U, NUM_L, DEN_L = defect_polynomials()


def delta_u(j):
    return Q(peval(NUM_U, j), peval(DEN_U, j))


def delta_l(j):
    return Q(peval(NUM_L, j), peval(DEN_L, j))


def tail_series(k, terms):
    """Enclosure of T_k = sum_{h>=1} 16^-h a_(k+h): `terms` terms plus the proven window at the end."""
    part = Q(0)
    for h in range(1, terms + 1):
        part += a_row(k + h) / 16**h
    scale = Q(1, 16**terms)
    return part + scale * ell(k + terms), part + scale * upper(k + terms)


def machin_terms(x, count):
    return sum(Q((-1)**j, (2 * j + 1) * x**(2 * j + 1)) for j in range(count))


def machin_b(k):
    return 16 * machin_terms(5, 2 * k) - 4 * machin_terms(239, 2 * k)


def machin_iota(k):
    return (16 * (Q(1, (4 * k + 1) * 5**(4 * k + 1)) - Q(1, (4 * k + 3) * 5**(4 * k + 3)))
            - 4 * (Q(1, (4 * k + 1) * 239**(4 * k + 1)) - Q(1, (4 * k + 3) * 239**(4 * k + 3))))


def machin_lattice(k):
    cur = 1
    for j in range(2 * k):
        cur = lcm(cur, 5**(2 * j + 1) * (2 * j + 1), 239**(2 * j + 1) * (2 * j + 1))
    return cur


def machin_alt(x, k, terms):
    part = Q(0)
    for h in range(terms):
        part += Q((-1)**h, (4 * k + 1 + 2 * h) * x**(2 * h))
    nxt = Q((-1)**terms, (4 * k + 1 + 2 * terms) * x**(2 * terms))
    a, b = part, part + nxt
    return (a, b) if a <= b else (b, a)


def machin_x_enclosure(k, terms=30):
    """Enclosure of X_k = 625^k (pi-B_k) = (1/5)[16 S_5 - 4 (5/239)^(4k+1) S_239]."""
    s5_lo, s5_hi = machin_alt(5, k, terms)
    s2_lo, s2_hi = machin_alt(239, k, terms)
    if k < 20:
        tiny = Q(5, 239)**(4 * k + 1)
        c_lo, c_hi = 4 * tiny * s2_lo, 4 * tiny * s2_hi
    else:
        c_lo, c_hi = Q(0), Q(4, 2**405)
    return (16 * s5_lo - c_hi) / 5, (16 * s5_hi - c_lo) / 5


def section3():
    out("S3 tail window T_n=16^n pi-H_n in W_n=(ell_n,u_n), ell_n=(8n+218/15)^-2, u_n=(8n+9)^-2")
    need(NUM_U == [413121, 916871, 760328, 279360, 38400], "numerator of delta^u")
    need(all(c > 0 for c in NUM_U), "delta^u coefficients positive")
    need(NUM_L == [-742288956708, -1861825797976, -1832192318880, -881707708800, -206839872000, -18869760000],
         "numerator of delta^l")
    need(all(c < 0 for c in NUM_L), "delta^l coefficients negative")
    for j in range(0, 400):
        du = 16 * upper(j) - a_row(j + 1) - upper(j + 1)
        dl = 16 * ell(j) - a_row(j + 1) - ell(j + 1)
        need(du == delta_u(j) and du > 0, f"delta^u identity at {j}")
        need(dl == delta_l(j) and dl < 0, f"delta^l identity at {j}")
    out("S3.1 delta^u_j = N_u(j)/[(8j+9)^2(8j+17)^2(2j+3)(8j+13)(4j+7)] with N_u=38400j^4+279360j^3+760328j^2+916871j+413121 (all coefficients >0);")
    out("     delta^l_j = N_l(j)/[(120j+218)^2(120j+338)^2(8j+9)(2j+3)(8j+13)(4j+7)] with N_l=-(18869760000j^5+206839872000j^4+881707708800j^3+1832192318880j^2+1861825797976j+742288956708) (all <0);")
    out("     N_u, N_l recomputed by exact polynomial arithmetic and matched to 16u_j-a_(j+1)-u_(j+1), 16l_j-a_(j+1)-l_(j+1) at j=0..399: delta^u>0>delta^l for every integer j>=0")
    lo, hi = pi_enclosure(1100)
    worst_u = Q(1)
    worst_l = Q(1)
    for k in range(0, 401):
        t_lo, t_hi = 16**k * lo - H[k], 16**k * hi - H[k]
        need(ell(k) < t_lo and t_hi < upper(k), f"window at {k}")
        s_lo, s_hi = tail_series(k, 120)
        need(max(t_lo, s_lo) < min(t_hi, s_hi), f"BBP identity versus series at {k}")
        margin_u = upper(k) - t_hi
        margin_l = t_lo - ell(k)
        need(margin_u >= delta_u(k) / 16 and margin_l >= -delta_l(k) / 16, f"margin bound at {k}")
        worst_u = min(worst_u, (delta_u(k) / 16) / margin_u)
        worst_l = min(worst_l, (-delta_l(k) / 16) / margin_l)
    out(f"S3.2 independent check (pi from the Machin enclosure) 16^k pi-H_k in (ell_k,u_k) and margins >= delta/16, k=0..400 OK; smallest ratio (delta/16)/margin in thousandths: upper {milli(worst_u.numerator, worst_u.denominator)}, lower {milli(worst_l.numerator, worst_l.denominator)}")
    for k in range(0, 60):
        t_lo, t_hi = tail_series(k, 140)
        sum_u = sum(delta_u(k + h) / 16**(h + 1) for h in range(140))
        sum_l = sum(-delta_l(k + h) / 16**(h + 1) for h in range(140))
        tail_bound = Q(1, 16**140) * upper(k + 140)
        need(sum_u <= upper(k) - t_lo and upper(k) - t_hi <= sum_u + tail_bound, f"upper margin series at {k}")
        need(sum_l <= t_hi - ell(k) and t_lo - ell(k) <= sum_l + tail_bound, f"lower margin series at {k}")
    out("S3.3 u_k-T_k = sum_(h>=0) 16^-(h+1) delta^u_(k+h) and T_k-ell_k = sum_(h>=0) 16^-(h+1)(-delta^l_(k+h)) confirmed to 140 terms for k<60")
    for k in range(1, 61):
        direct = machin_b(k)
        total = machin_b(1)
        for j in range(1, k):
            total += machin_iota(j)
        need(direct == total, f"Machin increments at {k}")
        lat = machin_lattice(k)
        need((direct * lat).denominator == 1 and lat % 2 == 1, f"Machin lattice at {k}")
    c239 = Q(4, 239) * Q(5, 239)**4
    for k in range(1, 81):
        x_lo, x_hi = machin_x_enclosure(k)
        need((Q(40, 13) - c239) / (4 * k + 1) < x_lo and x_hi < Q(10, 13 * k), f"Machin window of Phase 33 at {k}")
    out("S3.4 Machin chain: B_(k+1)-B_k = iota_k exactly; B_k in L_k^-1 Z with L_k odd (k<=60); 625^k(pi-B_k) in ((40/13-(4/239)(5/239)^4)/(4k+1), 10/(13k)) (k<=80)")


# ---------------------------------------------------------------------------
# S4 exact window theorem
# ---------------------------------------------------------------------------

def width_fraction(k):
    """u_k - ell_k = num/den with integer num, den."""
    num = (120 * k + 218)**2 - 225 * (8 * k + 9)**2
    den = (8 * k + 9)**2 * (120 * k + 218)**2
    return num, den


def window_exact(n):
    """Largest L with 16^L < E_n (u_(n+L) - ell_(n+L))."""
    length = 0
    while True:
        num, den = width_fraction(n + length + 1)
        if 16**(length + 1) * den < E[n] * num:
            length += 1
        else:
            return length


def window_nair(n):
    """Explicit length from E_n >= 2^(2n+1)/(2n+1)^2 (Nair lcm(1..2n+1) >= 2^(2n+1), primes 2 and 3 dropped)
    and u_K-ell_K >= 1/(4000 K^3) for K=n+L<=3n/2."""
    bound = 13500 * n**3 * (2 * n + 1)**2
    return (2 * n + 1 - bound.bit_length()) // 4


def tail_enclosure_pi(n):
    lo, hi = pi_enclosure(1100)
    return 16**n * lo - H[n], 16**n * hi - H[n]


def head_chain(y, n, start, steps):
    """Largest L<=steps such that the exact chain from the lattice head `start` at n is admissible for y on [n,n+L]."""
    head = start
    for k in range(n, n + steps + 1):
        if k > n:
            head = 16 * head + a_row(k)
        err = 16**k * y - head
        if not (ell(k) < err < upper(k)):
            return k - n - 1
    return steps


def best_window(y, n, steps):
    t_lo, t_hi = tail_enclosure_pi(n)
    c = 16**n * y - (t_lo + t_hi) / 2
    base = Q(floor_q(c * E[n]), E[n])
    return max(head_chain(y, n, base, steps), head_chain(y, n, base + Q(1, E[n]), steps))


def hex_digits_of(y, count):
    digits = []
    x = y
    for _ in range(count):
        x *= 16
        d = floor_q(x)
        digits.append(d)
        x -= d
    return digits


def section4():
    out("S4 exact window theorem for the BBP head chain")
    for k in range(0, 800):
        need(delta_u(k) > 0 and delta_l(k) < 0, "delta signs")
    lengths = [window_exact(n) for n in range(0, NH + 1)]
    for n in range(1, NH + 1):
        need(lengths[n] >= lengths[n - 1], "window length monotone in n")
    out("S4.1 L(n)=max{L: 16^L < E_n(u_(n+L)-ell_(n+L))}; every real y admits an admissible exact chain on [n,n+L] iff L<=L(n) (Paper proof; two-sided because (u-T)+(T-ell)=u-ell):")
    for n in (4, 8, 16, 32, 48, 64, 96, 128, 200, 400, NH):
        out(f"     n={n:>3}: L(n)={lengths[n]:>5}   bits(E_n)/4={E[n].bit_length() // 4:>5}   1000 L(n)/n={milli(lengths[n], n):>5}")
    out("     asymptotic input (PNT mod 4): L(n) = (6+o(1)) n/log 16 = 2.164 n")
    for kk in range(1, 3000):
        num, den = width_fraction(kk)
        need(4000 * kk**3 * num >= den, f"width bound at {kk}")
        need(num == 19920 * kk + 29299, f"width numerator identity at {kk}")
    for n in range(0, NH + 1):
        loss = 1
        for p in (2, 3):
            power = 1
            while power * p <= 2 * n + 1:
                power *= p
            loss *= power
        need(loss <= (2 * n + 1)**2, "lost 2- and 3-parts")
        if n >= 3:
            odd_part = 1
            for p in sieve(2 * n + 1):
                if p >= 5:
                    power = p
                    while power * p <= 2 * n + 1:
                        power *= p
                    need(E[n] % power == 0, f"p^e divides E_n at n={n}, p={p}")
                    odd_part *= power
            need(odd_part * loss == lcm(*range(1, 2 * n + 2)), "lcm decomposition")
            need(E[n] * (2 * n + 1)**2 >= 2**(2 * n + 1), f"E_n lower bound at n={n}")
    first = next(n for n in range(7, NH + 1) if window_nair(n) >= 1)
    for n in range(first, NH + 1):
        need(0 <= window_nair(n) <= min(lengths[n], n // 2), f"Nair-based length at {n}")
    out(f"S4.2 explicit length (External input: Nair lcm(1..m)>=2^m, m>=7): E_n >= 2^(2n+1)/(2n+1)^2 (every p^e<=2n+1 with p>=5 divides E_n; checked n<={NH}) and "
        f"u_K-ell_K=(19920K+29299)/((8K+9)^2(120K+218)^2) >= 1/(4000K^3) give L_N(n)=floor((2n+1-bitlen(13500 n^3 (2n+1)^2))/4) <= min(L(n), n/2); first n with L_N>=1: {first}; "
        f"L_N(100,300,600)={window_nair(100)},{window_nair(300)},{window_nair(600)}; checked for every n in [{first},{NH}]")
    controls = []
    for d in range(16):
        controls.append(Q((d + 1) % 16, 15))
        controls.append(Q(((d + 2) % 16) * 16 + (d + 9) % 16, 255))
    for index, y in enumerate(controls):
        need(index // 2 not in hex_digits_of(y, 60), "avoider really avoids its digit")
    root2 = Q(isqrt(2 * 10**2400), 10**1200)
    root3 = Q(isqrt(3 * 10**2400), 10**1200)
    golden = (1 + Q(isqrt(5 * 10**2400), 10**1200)) / 2
    typical = (frac_q(root2), frac_q(root3), frac_q(golden))
    ns = (16, 32, 64, 96, 128)
    tested = 0
    excess = []
    for n in ns:
        length = lengths[n]
        for y in controls:
            need(best_window(y, n, length + 14) >= length, f"avoider admissible on the exact window at n={n}")
            tested += 1
        for y in typical:
            profile = best_window(y, n, length + 14)
            need(profile >= length, f"typical real admissible at n={n}")
            excess.append(profile - length)
            tested += 1
    out(f"S4.3 positive controls at n=16,32,64,96,128: 32 hexadecimal digit-avoiders (each digit avoided by a constant and by an alternating period-2 real) and sqrt2, sqrt3, golden ratio: "
        f"all {tested} (real,n) pairs admissible on [n,n+L(n)]; excess of best chain over L(n) for the three typical reals at the five n: {excess}")
    lo_pi, hi_pi = pi_enclosure(1100)
    for n in ns:
        for k in range(n, min(NH, n + 2 * lengths[n] + 30) + 1):
            need(ell(k) < 16**k * lo_pi - H[k] and 16**k * hi_pi - H[k] < upper(k), "pi chain stays admissible")
    out("     the true heads H_k of pi stay admissible for every checked k up to n+2L(n)+30 (the chain of pi is unbounded)")
    gaps = []
    for n in ns:
        length = lengths[n]
        k_end = n + length + 1
        mu_star = lam = None
        for k in range(n, k_end + 1):
            t_lo, t_hi = tail_enclosure_pi(k)
            t_mid = (t_lo + t_hi) / 2
            m_u = (upper(k) - t_mid) / 16**(k - n)
            m_l = (t_mid - ell(k)) / 16**(k - n)
            mu_star = m_u if mu_star is None else min(mu_star, m_u)
            lam = m_l if lam is None else min(lam, m_l)
        gap = Q(1, E[n]) - mu_star - lam
        need(gap > 0, "positive gap at L+1")
        eps = mu_star + gap / 2
        t_lo, t_hi = tail_enclosure_pi(n)
        y_star = (H[n] + (t_lo + t_hi) / 2 + eps) / 16**n
        need(best_window(y_star, n, length + 14) == length, f"worst-case real exits exactly after L(n) at n={n}")
        gaps.append(floor_q(gap * E[n] * 1000))
    out(f"S4.4 sharpness: for n=16,32,64,96,128 a real y* with coset parameter inside the gap has best exact chain of length exactly L(n) (it fails at L(n)+1); gap as thousandths of 1/E_n: {gaps}")
    return lengths


# ---------------------------------------------------------------------------
# S5 gauge lemma, rigidity, lattice entry stages
# ---------------------------------------------------------------------------

def multiplicative_order(a, modulus):
    value = a % modulus
    order = 1
    while value != 1:
        value = value * a % modulus
        order += 1
    return order


def section5():
    out("S5 gauge lemma and rigidity")
    ds = (3, 5, 7, 9, 11, 13, 15, 17, 21, 23, 25, 27, 31)
    chains = 0
    flips = 0
    unchanged = 0
    for n in range(10, 41, 3):
        for d in ds:
            need(E[n] % d == 0, f"odd d={d} divides E_{n}")
            for c in (1, 2):
                rho = Q(c, d)
                head = H[n] + rho
                for k in range(n, n + 201):
                    if k > n:
                        head = 16 * head + a_row(k)
                    need(head == H[k] + 16**(k - n) * rho, "head shift 16^(k-n) rho")
                    need((head * E[k]).denominator == 1, "shifted head in E_k^-1 Z")
                    need(frac_q(16**(k - n) * rho) != 0, "offset never vanishes")
                    if floor_q(16 * frac_q(H[k])) != floor_q(16 * frac_q(head)):
                        flips += 1
                    else:
                        unchanged += 1
                chains += 1
    need(all(frac_q(16**j * Q(3)) == 0 for j in range(5)), "integer rho leaves every phase fixed")
    orders = ",".join(str(multiplicative_order(16, d)) for d in ds)
    out(f"S5.1 gauge lemma: rho=c/d (c=1,2; d|E_n odd), n=10,13,..,40, 201 indices each: {chains} chains; H^rho_k=H_k+16^(k-n)rho satisfies the recurrence, lies in E_k^-1 Z, "
        f"and 16^k y-H^rho_k = T_k for y=pi+16^-n rho; the offset {{16^(k-n) rho}} never vanishes; ord_d(16) for d=3,5,7,9,11,13,15,17,21,23,25,27,31: {orders}")
    out(f"     hexadecimal head digit of H^rho_k differs from that of H_k in {flips} cases and agrees in {unchanged} (finite counts; no avoidance claim)")
    entry_bbp = 0
    entry_machin = 0
    count = 0
    for d in range(3, 52, 2):
        if d % 5 == 0:
            continue
        first_n = next(n for n in range(0, NH + 1) if E[n] % d == 0)
        first_k = next(k for k in range(1, 40) if machin_lattice(k) % d == 0)
        entry_bbp = max(entry_bbp, first_n)
        entry_machin = max(entry_machin, first_k)
        need(first_n <= (d - 1) // 2 and 4 * first_k - 1 >= min(d, 4 * first_k - 1), "entry stage")
        count += 1
    out(f"S5.2 lattice entry: every odd d<=51 with 5 not dividing d ({count} values) divides E_n from n<={entry_bbp} and the Machin lattice L_k from k<={entry_machin}; "
        "every odd denominator is therefore eventually admissible for both chains, while dyadic translations are never Machin-admissible (L_k is odd) and are absorbed by 16^(k-n)")


# ---------------------------------------------------------------------------
# S6 local residue laws and valuations
# ---------------------------------------------------------------------------

def mod_p(value, p):
    need(value.denominator % p != 0, "p-integral")
    return value.numerator * pow(value.denominator, -1, p) % p


def section6():
    out("S6 local residue laws and valuations")
    primes = [p for p in sieve(400) if p >= 5]
    checked = 0
    for p in primes:
        if p % 8 == 1:
            first, const, nxt = (p - 1) // 8, 4, (p - 1) // 2
        elif p % 8 == 5:
            first, const, nxt = (p - 5) // 8, -1, (p - 1) // 2
        elif p % 8 == 3:
            first, const, nxt = (p - 3) // 4, None, (3 * p - 1) // 8
        else:
            first, const, nxt = (p - 3) // 4, None, (3 * p - 5) // 8
        for n in range(0, min(first, NH + 1)):
            need(H[n].denominator % p != 0, "no pole before the first index")
        for n in range(first, min(nxt, NH + 1)):
            value = mod_p(p * H[n], p)
            if const is None:
                target = (-pow(2, -1, p) * pow(16, n - first, p)) % p
            else:
                target = const * pow(16, n - first, p) % p
            need(value == target, f"first-pole law at p={p}, n={n}")
            checked += 1
    out(f"S6.1 BBP first-pole law: p H_n = 4*16^(n-(p-1)/8) (p=1 mod 8), -16^(n-(p-5)/8) (p=5 mod 8), -(1/2)16^(n-(p-3)/4) (p=3 mod 4) mod p on [first pole, second pole), "
        f"second pole (p-1)/2, (p-1)/2, (3p-1)/8 [p=3 mod 8], (3p-5)/8 [p=7 mod 8]; primes 5<=p<=397: {checked} (p,n) pairs OK, no earlier pole")
    chi = {1: 1, 3: -1}
    checked = 0
    for k in range(2, 121):
        bk = machin_b(k)
        for p in sieve(4 * k - 1):
            if p in (2, 5, 239) or 3 * p <= 4 * k - 1:
                continue
            target = chi[p % 4] * (16 * pow(5, -1, p) - 4 * pow(239, -1, p)) % p
            need(mod_p(p * bk, p) == target, f"Machin top band at k={k}, p={p}")
            checked += 1
    out(f"S6.2 Machin top-band law: p B_k = chi_-4(p) (16/5-4/239) mod p for (4k-1)/3 < p <= 4k-1, p not in {{5,239}}; k=2..120: {checked} (k,p) pairs OK")
    a_sum = Q(0)
    run_min = None
    strict = simple = other = anyway = 0
    for m in range(1, 1201):
        j = m - 1
        e_j = val(row_num(j), 2)
        v_j = -4 * j + e_j
        a_sum += a_row(j) / 16**j
        if m >= 2:
            actual = val2(a_sum.numerator) - val2(a_sum.denominator)
            if v_j < run_min:
                need(actual == v_j, f"v2(A_m) at {m}")
                strict += 1
            else:
                need(e_j >= 4, f"v_2(m-1-kappa)<=3 forces strict minimality at {m}")
                other += 1
                if actual == v_j:
                    anyway += 1
            if e_j <= 3:
                simple += 1
        run_min = v_j if run_min is None else min(run_min, v_j)
    out(f"S6.3 v_2(A_m) = -4(m-1)+v_2(m-1-kappa) at every stage 2..1200 where the last term's 2-adic valuation is strictly below all earlier terms (ultrametric): {strict} of {strict + other} stages, "
        f"including all {simple} stages with v_2(m-1-kappa)<=3 (the sufficient condition); exact equality verified at each; at the other {other} stages no claim is made (equality holds anyway at {anyway})")
    strict5 = excluded5 = loose5 = 0
    for k in range(1, 400):
        if (4 * k - 3) % 25 == 0:
            excluded5 += 1
            continue
        last = -(4 * k - 1) - val(4 * k - 1, 5)
        earlier5 = min(-(2 * j + 1) - val(2 * j + 1, 5) for j in range(2 * k - 1))
        earlier239 = min(-val(2 * j + 1, 5) for j in range(2 * k))
        if last < earlier5 and last < earlier239:
            b = machin_b(k)
            need(val(b.numerator, 5) - val(b.denominator, 5) == last, f"v5(B_k) at {k}")
            strict5 += 1
        else:
            loose5 += 1
    out(f"S6.4 v_5(B_k) = -(4k-1)-v_5(4k-1) at every k<400 where the last 5-part term has valuation strictly below all earlier terms of both arctangent sums: {strict5} values of k; "
        f"{excluded5} values with 25 | 4k-3 are excluded and {loose5} others fail the strictness test; exact equality verified at each of the {strict5}")


# ---------------------------------------------------------------------------
# S7 decimal pair
# ---------------------------------------------------------------------------

W_BITS = 160
SCALE = 96
P1 = Q(40, 13) - Q(4, 239) * Q(5, 239)**4


def norm(lo, hi, e):
    shift = hi.bit_length() - W_BITS
    if shift > 0:
        lo >>= shift
        hi = -((-hi) >> shift)
        e += shift
    return lo, hi, e


def le_shifted(x, sh, y):
    """x*2^sh <= y."""
    return (x << sh) <= y if sh >= 0 else x <= (y << -sh)


def gt_shifted(x, sh, y):
    return (x << sh) > y if sh >= 0 else x > (y << -sh)


def band_scan():
    """Certified ordered-band shifts 0.7<=r_B<r_A<=0.8 on the two clocks."""
    lo10, hi10, e10 = 1, 1, 0
    m, k = 1, 1
    lo5, hi5, e5 = 625, 625, 0
    p1, q1 = P1.numerator, P1.denominator
    band = []
    near = 0
    for n in range(1, CUT + 1):
        lo10, hi10, e10 = norm(lo10 * 10, hi10 * 10, e10)
        while True:
            target = 4 * m * m
            if le_shifted(hi10, e10 - 4 * m, target):
                break
            if gt_shifted(lo10, e10 - 4 * m, target):
                m += 1
                continue
            if 10**n <= 4 * m * m * (1 << (4 * m)):
                break
            m += 1
        lo1, hi1, e1 = norm(lo10 * 10, hi10 * 10, e10)
        while True:
            if (hi1 << max(0, e1 - e5)) <= (13 * k * lo5) << max(0, e5 - e1):
                break
            if (lo1 << max(0, e1 - e5)) > (13 * k * hi5) << max(0, e5 - e1):
                k += 1
                lo5, hi5, e5 = norm(lo5 * 625, hi5 * 625, e5)
                continue
            if 10**(n + 1) <= 13 * k * 625**k:
                break
            k += 1
            lo5, hi5, e5 = norm(lo5 * 625, hi5 * 625, e5)
        sh = e10 - 4 * m
        num = (lo10 * 3600) << SCALE
        den = (120 * m + 98)**2
        if sh >= 0:
            num <<= sh
        else:
            den <<= -sh
        al = num // den
        num = (hi10 * 16) << SCALE
        den = (8 * m + 1)**2
        if sh >= 0:
            num <<= sh
        else:
            den <<= -sh
        ah = -((-num) // den)
        sh2 = e10 - e5
        num = (lo10 * p1) << SCALE
        den = hi5 * q1 * (4 * k + 1)
        if sh2 >= 0:
            num <<= sh2
        else:
            den <<= -sh2
        bl = num // den
        num = (hi10 * 10) << SCALE
        den = lo5 * 13 * k
        if sh2 >= 0:
            num <<= sh2
        else:
            den <<= -sh2
        bh = -((-num) // den)
        if bl * 10 >= 7 << SCALE and bh < al and ah * 10 <= 8 << SCALE:
            band.append((n, m, k))
        elif bh * 10 >= 7 << SCALE and bl <= ah and al * 10 <= 8 << SCALE:
            near += 1
    return band, near


TAIL_TERMS = 40


def tail_a_enclosure(m):
    """Enclosure of 16^m R^A_m = sum_(h>=0) 16^-h a_(m+h)."""
    part = Q(0)
    for h in range(TAIL_TERMS):
        part += a_row(m + h) / 16**h
    scale = Q(1, 16**(TAIL_TERMS - 1))
    return part + scale * ell(m + TAIL_TERMS - 1), part + scale * upper(m + TAIL_TERMS - 1)


def rho_enclosure(n, m, bits=256):
    x = (10**n) << bits
    return Q(x >> (4 * m), 1 << bits), Q(-((-x) >> (4 * m)), 1 << bits)


def beta_enclosure(n, k, bits=256):
    x = (10**n) << bits
    d = 625**k
    return Q(x // d, 1 << bits), Q(-((-x) // d), 1 << bits)


def r_a_tight(n, m):
    s_lo, s_hi = tail_a_enclosure(m)
    r_lo, r_hi = rho_enclosure(n, m)
    return r_lo * s_lo, r_hi * s_hi


def r_b_tight(n, k):
    x_lo, x_hi = machin_x_enclosure(k)
    b_lo, b_hi = beta_enclosure(n, k)
    return b_lo * x_lo, b_hi * x_hi


def exact_bbp(m):
    """Unreduced N/D with N/D = A_m = sum_(k<m) 16^-k a_k."""
    def rec(lo, hi):
        if hi - lo == 1:
            return 16 * row_num(lo), 16 * row_den_full(lo), row_den_full(lo)
        mid = (lo + hi) // 2
        n1, d1, q1 = rec(lo, mid)
        n2, d2, q2 = rec(mid, hi)
        return n1 * d2 + n2 * q1, d1 * d2, q1 * q2
    n, d, _ = rec(0, m)
    return n, d


def exact_machin(k):
    """Unreduced N/D with N/D = B_k (2k terms in each arctangent)."""
    n5, d5, _ = arccot_split(5, 0, 2 * k)
    n239, d239, _ = arccot_split(239, 0, 2 * k)
    return 16 * n5 * 239 * d239 - 4 * n239 * 5 * d5, 5 * 239 * d5 * d239


def phase_of(n, width):
    value = int(DIG[n:n + width])
    return Q(value, 10**width), Q(value + 1, 10**width)


def general_scan():
    """Exact floors for all n<=NS; equivalence with the tail/phase description; digit certificates."""
    m, k = 1, 1
    a_m = a_row(0)
    b_k = machin_b(1)
    disagreements = 0
    undecided = 0
    cells = [0] * 10
    first = [None] * 10
    for n in range(1, NS + 1):
        while 10**n > 4 * m * m * 16**m:
            a_m += a_row(m) / 16**m
            m += 1
        while 10**(n + 1) > 13 * k * 625**k:
            b_k += machin_iota(k)
            k += 1
        w = int(PI_STR[:n + 1])
        f_a = (10**n * a_m.numerator) // a_m.denominator
        f_b = (10**n * b_k.numerator) // b_k.denominator
        fa, fb = w - f_a, w - f_b
        need(fa in (0, 1) and fb in (0, 1), f"errors in (0,1) at n={n}")
        y_lo, y_hi = phase_of(n, 40)
        ra_lo, ra_hi = r_a_tight(n, m)
        rb_lo, rb_hi = r_b_tight(n, k)
        for flag, r_lo, r_hi in ((fa, ra_lo, ra_hi), (fb, rb_lo, rb_hi)):
            if y_hi <= r_lo:
                need(flag == 1, f"[y<r]=1 predicted at n={n}")
            elif y_lo >= r_hi:
                need(flag == 0, f"[y<r]=0 predicted at n={n}")
            else:
                undecided += 1
        if fa != fb:
            disagreements += 1
            low_r = min(ra_lo, rb_lo)
            high_r = max(ra_hi, rb_hi)
            cell = floor_q(low_r * 10)
            if high_r * 10 <= cell + 1:
                need(0 <= cell <= 9 and DIG[n] == str(cell), f"certified digit at n={n}")
                cells[cell] += 1
                if first[cell] is None:
                    first[cell] = n + 1
    return disagreements, undecided, cells, first


WITNESS_TARGET = [(15985, 13268, 5716), (24932, 20698, 8916), (60482, 50221, 21631)]


def band_tight(band):
    data = []
    disagree = []
    for n, m, k in band:
        ra = r_a_tight(n, m)
        rb = r_b_tight(n, k)
        y = phase_of(n, 30)
        need(rb[1] < ra[0], f"ordered band at n={n}")
        hit = rb[1] <= y[0] and y[1] <= ra[0]
        miss = y[1] <= rb[0] or y[0] >= ra[1]
        need(hit or miss, f"band flag decided at n={n}")
        data.append((n, m, k, ra, rb, y))
        if hit:
            disagree.append((n, m, k))
    return data, disagree


def exact_witnesses(data, disagree):
    out(f"S7.4 tight enclosures (width below 10^-30) at the {len(data)} band shifts; certified disagreements r_B<=y_n<r_A at {[(d[0], d[1], d[2]) for d in disagree]}")
    need(disagree == WITNESS_TARGET, "witnesses agree with Phase 33")
    out("     equals the Phase 33 triple (n,m,k)=(15985,13268,5716), (24932,20698,8916), (60482,50221,21631); independent code")
    for n, m, k in WITNESS_TARGET:
        need(10**n <= 4 * m * m * 16**m and 10**n > 4 * (m - 1)**2 * 16**(m - 1), "A schedule minimal")
        need(10**(n + 1) <= 13 * k * 625**k and 10**(n + 1) > 13 * (k - 1) * 625**(k - 1), "B schedule minimal")
        n_a, d_a = exact_bbp(m)
        n_b, d_b = exact_machin(k)
        f_a = (10**n * n_a) // d_a
        f_b = (10**n * n_b) // d_b
        w = int(PI_STR[:n + 1])
        need(f_b - f_a == 1 and f_b == w, f"floor disagreement at n={n}")
        need(DIG[n] == "7", f"digit 7 at position {n + 1}")
        part_a = Q((10**n * n_a - f_a * d_a) * 10**30 // d_a, 10**30)
        part_b = Q((10**n * n_b - f_b * d_b) * 10**30 // d_b, 10**30)
        y_lo, y_hi = phase_of(n, 30)
        y_mid = (y_lo + y_hi) / 2
        r_a = 1 + y_mid - part_a
        r_b = y_mid - part_b
        need(Q(7, 10) <= r_b < r_a <= Q(8, 10), "exact witness in band")
        diff = n_b * d_a - n_a * d_b
        v2 = val2(diff) - val2(d_a * d_b)
        v5 = val_chunk(diff, 5) - val_chunk(d_a, 5) - val_chunk(d_b, 5)
        pred2 = -4 * (m - 1) + val(row_num(m - 1), 2)
        pred5 = -(4 * k - 1) - val(4 * k - 1, 5)
        need(v2 == pred2, f"v2 pair formula at n={n}")
        need(v5 == pred5, f"v5 pair formula at n={n}")
        out(f"     n={n}: exact floors differ by 1, digits {n + 1}..{n + 12} of pi = {DIG[n:n + 12]}; r_B={dec(r_b, 10)}, r_A={dec(r_a, 10)}; "
            f"v_2(B_k-A_m)={v2}, v_5(B_k-A_m)={v5} (formulas {pred2}, {pred5}); unreduced denominator bits {d_a.bit_length()},{d_b.bit_length()}")


def small_band_exact(data):
    checked = 0
    below = 0
    above = 0
    for n, m, k, ra, rb, y in data:
        if n > 20000 or (n, m, k) in WITNESS_TARGET:
            continue
        n_a, d_a = exact_bbp(m)
        n_b, d_b = exact_machin(k)
        w = int(PI_STR[:n + 1])
        f_a = (10**n * n_a) // d_a
        f_b = (10**n * n_b) // d_b
        need(f_a == f_b, f"equal floors at non-disagreeing band shift n={n}")
        if y[1] <= rb[0]:
            need(f_a == w - 1, f"both floors one below floor(10^n pi) when y_n<r_B at n={n}")
            below += 1
        else:
            need(y[0] >= ra[1] and f_a == w, f"both floors equal floor(10^n pi) when y_n>=r_A at n={n}")
            above += 1
        checked += 1
    out(f"S7.5 every other band shift with n<=20000 ({checked} shifts): the two exact floors coincide; both equal floor(10^n pi)-1 when y_n<r_B ({below} shifts) and floor(10^n pi) when y_n>=r_A ({above} shifts), as predicted")


# ---------------------------------------------------------------------------
# S8 translated pairs
# ---------------------------------------------------------------------------

DEN_LIST = [3, 7, 9, 11, 13, 17, 19, 21, 23, 27, 29, 31, 33, 37, 39, 41, 43, 47, 49, 51]


def translated_exact_check(data):
    n, m, k = WITNESS_TARGET[0]
    n_a, d_a = exact_bbp(m)
    n_b, d_b = exact_machin(k)
    entry = [e for e in data if e[0] == n][0]
    ra, rb, y = entry[3], entry[4], entry[5]
    still = 0
    sigmas = ((1, 3), (2, 3), (1, 7), (3, 7), (5, 9), (4, 11), (6, 13), (2, 17), (7, 19), (9, 23), (11, 29), (17, 31), (20, 37), (13, 41), (30, 47))
    for c, d in sigmas:
        fa = (10**n * (n_a * d + c * d_a)) // (d_a * d)
        fb = (10**n * (n_b * d + c * d_b)) // (d_b * d)
        shift = Q(c * pow(10, n, d) % d, d)
        lo = y[0] + shift
        hi = y[1] + shift
        if lo >= 1:
            lo -= 1
            hi -= 1
        hit = rb[1] <= lo and hi <= ra[0]
        miss = hi <= rb[0] or lo >= ra[1]
        need(hit or miss, "translated flag decided")
        need((fa != fb) == hit, f"translated floors at sigma={c}/{d}")
        still += 1 if hit else 0
    out(f"S8.1 exact translated floors floor(10^n(A_m+sigma)) vs floor(10^n(B_k+sigma)) at n={n}, {len(sigmas)} sigma=c/d: all match the predicted flag [r_B<=y_sigma<r_A] ({still} still disagree); the exact difference 10^n(B_k-A_m) is the same for every sigma")


def section8(data):
    out("S8 translated pairs pi+sigma (the same rational translation applied to both chains)")
    sigmas = [(c, d) for d in DEN_LIST for c in range(1, d) if gcd(c, d) == 1]
    base = []
    for n, m, k, ra, rb, y in data:
        base.append(1 if (rb[1] <= y[0] and y[1] <= ra[0]) else 0)
    hist = {}
    undecided = flips = unchanged = 0
    persist = [0, 0, 0]
    zero = []
    for c, d in sigmas:
        hits = 0
        for i, (n, m, k, ra, rb, y) in enumerate(data):
            shift = Q(c * pow(10, n, d) % d, d)
            lo = y[0] + shift
            hi = y[1] + shift
            if lo >= 1:
                lo -= 1
                hi -= 1
            elif hi > 1:
                undecided += 1
                continue
            if rb[1] <= lo and hi <= ra[0]:
                flag = 1
            elif hi <= rb[0] or lo >= ra[1]:
                flag = 0
            else:
                undecided += 1
                continue
            hits += flag
            if flag != base[i]:
                flips += 1
            else:
                unchanged += 1
            if flag == 1:
                for w, target in enumerate(WITNESS_TARGET):
                    if n == target[0]:
                        persist[w] += 1
        hist[hits] = hist.get(hits, 0) + 1
        if hits == 0:
            zero.append((d, c))
    zero.sort()
    out(f"S8.2 {len(sigmas)} translates sigma=c/d (d odd, 5 not dividing d, 3<=d<=51, gcd(c,d)=1, 0<c<d) on the {len(data)} band shifts; sigma=0 has {sum(base)} certified disagreements")
    out(f"     histogram of certified disagreements per sigma (count: number of sigma) = {sorted(hist.items())}; boundary-undecided evaluations: {undecided}")
    out(f"     flag changes relative to sigma=0: {flips}; unchanged: {unchanged}; the three actual witnesses survive translation for {persist[0]}, {persist[1]}, {persist[2]} of {len(sigmas)} sigma")
    out(f"     translates with no certified disagreement at any band shift through {CUT}: {len(zero)}; first by (d,c): {zero[:6]}")
    return len(sigmas), len(zero)


# ---------------------------------------------------------------------------
# hexadecimal head digits versus the true digits
# ---------------------------------------------------------------------------

def section_hex():
    out("S2b hexadecimal head digits versus the digits of pi")
    places = 1100
    pi_int = int(PI_STR[:places + 1])
    z = [(16**j * pi_int) // 10**places for j in range(0, NH + 3)]
    z_hi = [(16**j * (pi_int + 1)) // 10**places for j in range(0, NH + 3)]
    need(z == z_hi and z[0] == 3, "hexadecimal digits certified")
    hexd = [z[j] - 16 * z[j - 1] for j in range(1, NH + 3)]
    need(hexd[:6] == [2, 4, 3, 15, 6, 10], "pi = 3.243F6A...")
    carries = []
    for n in range(0, NH + 1):
        x = frac_q(H[n])
        t_lo, t_hi = tail_enclosure_pi(n)
        d_lo = floor_q(16 * frac_q(x + t_lo))
        d_hi = floor_q(16 * frac_q(x + t_hi))
        need(d_lo == d_hi == hexd[n], f"{{16^n pi}}={{x_n+T_n}} gives digit n+1 at n={n}")
        if floor_q(16 * x) != hexd[n]:
            carries.append(n)
    counts = [0] * 16
    for j in range(NH + 2):
        counts[hexd[j]] += 1
    out(f"S2b.1 {{16^n pi}} = {{H_n}}+T_n exactly gives hex digit n+1 for n=0..{NH}; the head digit floor(16{{H_n}}) differs from it only at the carry shifts {carries}")
    out(f"S2b.2 finite measurement only: counts of hex digits 0..15 among the first {NH + 2} hex digits of pi: {counts}")


# ---------------------------------------------------------------------------
# S9 exponents, Chudnovsky chain
# ---------------------------------------------------------------------------

_FACT = [1]


def fact(n):
    while len(_FACT) <= n:
        _FACT.append(_FACT[-1] * len(_FACT))
    return _FACT[n]


def chud_term(kk):
    return Q((-1)**kk * fact(6 * kk) * (13591409 + 545140134 * kk), fact(3 * kk) * fact(kk)**3 * 640320**(3 * kk))


def section9():
    out("S9 approximation exponents and the reciprocal chain")
    lo, hi = pi_enclosure(1100)
    rows = []
    a_sum = Q(0)
    wanted = {50, 150, 300}
    for m in range(1, 301):
        a_sum += a_row(m - 1) / 16**(m - 1)
        if m in wanted:
            err = lo - a_sum
            need(err > 0, "A_m below pi")
            inv = 1 / err
            rows.append(milli(inv.numerator.bit_length() - inv.denominator.bit_length(), a_sum.denominator.bit_length()))
    out("S9.1 BBP prefix A_m: 1000*log(1/|pi-A_m|)/log(den A_m) at m=50,150,300: " + ",".join(str(r) for r in rows) + " (about 316; exponent <1)")
    rows = []
    for k in (20, 40, 80):
        b = machin_b(k)
        err = lo - b
        need(err > 0, "B_k below pi")
        inv = 1 / err
        rows.append(milli(inv.numerator.bit_length() - inv.denominator.bit_length(), b.denominator.bit_length()))
    out("S9.2 Machin B_k: the same ratio at k=20,40,80: " + ",".join(str(r) for r in rows) + " (about 200; exponent <1)")
    s_j = Q(0)
    root = Q(isqrt(10005 * 10**1400), 10**700)
    digits_ok = []
    for kk in range(0, 31):
        s_j += chud_term(kk)
        if kk in (4, 9, 19, 29):
            diff = abs(426880 * root / s_j - lo)
            digits = 0
            while digits < 600 and diff * 10**digits < 1:
                digits += 1
            digits_ok.append(digits)
    den = s_j.denominator
    for p in (2, 3, 5, 23, 29):
        while den % p == 0:
            den //= p
    need(den == 1, "Chudnovsky partial sums are {2,3,5,23,29}-integral")
    need(digits_ok[-1] >= 400, "Chudnovsky agreement")
    out(f"S9.3 Chudnovsky: pi = 426880 sqrt(10005)/S, S_J has denominators supported on {{2,3,5,23,29}} (J<=30); agreement digits at J=5,10,20,30: {digits_ok} (about 14.18 per term). "
        "The chain is additive in 1/pi up to an algebraic constant, not in pi")


def main():
    compute_pi()
    section1()
    build_heads()
    section2()
    section_hex()
    section3()
    lengths = section4()
    section5()
    section6()
    out("S7 decimal pair: independent digits, band scan, witnesses")
    out(f"S7.1 pi to {PREFIX_PLACES} decimals by exact Machin enclosure (guard {GUARD}); first 30 decimals {DIG[:30]}; decimals {CUT}..{CUT + 19}: {DIG[CUT - 1:CUT + 19]}")
    band, near = band_scan()
    out(f"S7.2 band scan 1<=n<={CUT}: certified ordered band 0.7<=r_B<r_A<=0.8 at {len(band)} shifts; additional candidates left undecided by the enclosures: {near}")
    dis, und, cells, first = general_scan()
    out(f"S7.3 exact floors for every 1<=n<={NS}: floor(10^n pi)-floor(10^n A_m) and the same for B_k lie in {{0,1}} and equal [y_n<r] from the independent tail series "
        f"(undecided by the 40-digit phase: {und}); the two floors disagree at {dis} shifts")
    out(f"     certified digits (both errors inside one decile, disagreement then forces that digit; verified against pi): counts for digits 0..9 = {cells}; first certified position = {first}")
    data, disagree = band_tight(band)
    exact_witnesses(data, disagree)
    small_band_exact(data)
    translated_exact_check(data)
    count, zeros = section8(data)
    section9()
    out("RECEIPT")
    out(f"R1 band shifts through {CUT}: {len(band)}; certified disagreements: {[(d[0], d[1], d[2]) for d in disagree]}")
    out(f"R2 exact window L(n) at n=16,32,64,96,128,200,400,600: {[lengths[n] for n in (16, 32, 64, 96, 128, 200, 400, 600)]}")
    out(f"R3 translates tested: {count}; translates with no band disagreement through {CUT}: {zeros}")
    out("R4 no digit theorem for pi is proved by this script; OB-05..OB-09 keep their statuses")


if __name__ == "__main__":
    main()
