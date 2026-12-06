#!/usr/bin/env python3
"""Phase 52 Wave I, lane W1-W1 (Campaign VII, Protected Wildcard #1, Sonnet): exact verifier for
"sieve-indicator binary numbers", the Fermat-free binary number, and the universal adjacent-bit repulsion.

Companion to notes/phase52/w1-w1-wildcard-sonnet.md.  Exact integers and fractions.Fraction only:
no float or complex literal, no true division, no math import, no `assert` statement (an embedded AST
audit enforces this).  Every check goes through require(...), a function that raises, so it stays active
under `python -O`.  Output is ASCII, written as bytes with LF line endings, so it is byte-identical under
`python -I -B` and `python -I -B -O` and across platforms.

Objects.  B = (b_1, b_2, ...) is a set of pairwise coprime integers >= 2 with sum 1/b_i < infinity.  The
B-free set is S_B = {n >= 1 : b_i does not divide n for all i}.  The sieve number is xi_B = sum_{n in S_B} 2^-n;
its binary digits are d_n = [n in S_B].  The Fermat sieve is F_j = 2^(2^j) + 1, j >= 0.

  S0  AST audit.
  S1  Fermat arithmetic: prod_{j<k} F_j = 2^(2^k) - 1, prod (F_j - 1) = 2^(2^k - 1), the exact finite density
      prod_{j<k} (1 - 1/F_j) = 1/2 + 1/(2 (2^(2^k) - 1)), pairwise coprimality, F_j - 2 = prod_{i<j} F_i.
  S2  Brute-force digits of the Fermat-free number up to 2^20: the proved effective bounds
      |#ones(N) - N/2| <= 2^J and |#11(N) - N kappa| < 3^J' + 3 for EVERY N <= 2^20; exact contrast identity.
  S3  Thue-Morse link: finite polynomial identities, kappa = (1/2) prod_{j>=0} (1 - 2^(-2^j)) = 1 - 2 tau_TM.
  S4  Word law: the inclusion-exclusion formula against exact period counts for the truncated sieves
      (J = 2, 3, 4), then rigorous enclosures of the word frequencies of the infinite Fermat sieve for all
      words of length <= 16: marginals, forbidden words, language criterion, closed forms in Q + Q kappa.
  S5  Lag law: P(d_n = d_{n+h} = 1) = kappa prod_{F_j | h} (F_j - 1)/(F_j - 2).
  S6  Universal repulsion: (1 - 2/b) < (1 - 1/b)^2 and the exact defect formula for density-1/2 sieves.
  S7  Enclosure of the exact asymptotic interval discrepancy D_infinity of the Fermat-free number from level-16 cylinders.
  S8  Squarefree sieve (b = p^2): Euler-product enclosures, brute force to 10^6, forbidden word 1111, law.
  S9  Greedy construction of density-1/2 sieves with arbitrarily large smallest element.

The final count is the number of finite checks executed; they are not logically independent.  Finite digit
computations are finite measurements; the proved statements are the paper proofs of the note.
"""
import ast
import hashlib
import sys
from fractions import Fraction

LINES = []
CHECKS = [0]
GROUPS = {}


def emit(text):
    LINES.append(text)
    sys.stdout.buffer.write((text + "\n").encode("ascii"))


def require(cond, name):
    """Count a passed check; raise (also under python -O) when it fails."""
    if not cond:
        raise RuntimeError("FAILED: " + name)
    CHECKS[0] += 1
    group = name.split(":")[0]
    GROUPS[group] = GROUPS.get(group, 0) + 1


def audit_source():
    """Self audit: no float/complex literal, no assert, no true division, restricted imports."""
    with open(__file__, "r", encoding="utf-8") as handle:
        src = handle.read()
    tree = ast.parse(src)
    allowed = {"ast", "hashlib", "sys", "fractions"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise SystemExit("float/complex literal found")
        if isinstance(node, ast.Assert):
            raise SystemExit("assert statement found")
        if isinstance(node, ast.Div):
            raise SystemExit("true division found")
        if isinstance(node, ast.Name) and node.id in ("float", "complex", "math", "random"):
            raise SystemExit("forbidden name " + node.id)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed:
                    raise SystemExit("forbidden import " + alias.name)
        if isinstance(node, ast.ImportFrom) and node.module not in allowed:
            raise SystemExit("forbidden import-from " + str(node.module))
    require(True, "S0: source has no float, complex, assert, true division or foreign import")


# ------------------------------------------------------------------------------------------- utilities
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def isqrt(n):
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y


def fermat(j):
    return (1 << (1 << j)) + 1


def _fmt_scaled(scaled, digits):
    neg = scaled < 0
    a = -scaled if neg else scaled
    s = str(a).rjust(digits + 1, "0")
    return ("-" if neg else "") + s[:-digits] + "." + s[-digits:]


def dec_lo(fr, digits=12):
    """Directed decimal floor (<= fr) to the given number of digits (exact integer arithmetic)."""
    scale = 10 ** digits
    scaled = (fr.numerator * scale) // fr.denominator
    return _fmt_scaled(scaled, digits)


def dec_hi(fr, digits=12):
    """Directed decimal ceiling (>= fr) to the given number of digits (exact integer arithmetic)."""
    scale = 10 ** digits
    scaled = -((-fr.numerator * scale) // fr.denominator)
    return _fmt_scaled(scaled, digits)


def dec(fr, digits=12):
    """Directed decimal floor (<= fr) to the given number of digits."""
    return dec_lo(fr, digits)


def tm(n):
    return bin(n).count("1") & 1


def primes_upto(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[0] = 0
    flags[1] = 0
    for i in range(2, isqrt(limit) + 1):
        if flags[i]:
            for m in range(i * i, limit + 1, i):
                flags[m] = 0
    return [i for i in range(2, limit + 1) if flags[i]]


MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)


def is_prime(n):
    """Deterministic Miller-Rabin, valid for n < 3.3 * 10^24."""
    if n < 2:
        return False
    for p in MR_BASES:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in MR_BASES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        composite = True
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                composite = False
                break
        if composite:
            return False
    return True


def next_prime(x, limit):
    n = x + 1
    while n <= limit:
        if is_prime(n):
            return n
        n += 1
    return None


def rho_count(mask, length, modulus):
    """Number of distinct residues mod `modulus` of the positions i in 1..length with bit i-1 set in `mask`."""
    seen = set()
    for i in range(length):
        if (mask >> i) & 1:
            seen.add((i + 1) % modulus)
    return len(seen)


def popcount(x):
    return bin(x).count("1")


def mobius_pair(K, length):
    """Superset Mobius transform.  Returns (E, O): E[m] = sum over A >= m with |A - m| even of K[A], O[m] odd."""
    E = list(K)
    O = [0] * len(K)
    for b in range(length):
        bit = 1 << b
        for m in range(len(K)):
            if not (m & bit):
                e0 = E[m]
                o0 = O[m]
                E[m] = e0 + O[m | bit]
                O[m] = o0 + E[m | bit]
    return E, O


def mask_to_index(mask, length):
    """Dyadic order: the first digit is the most significant bit of the word index."""
    idx = 0
    for i in range(1, length + 1):
        if (mask >> (i - 1)) & 1:
            idx |= 1 << (length - i)
    return idx


def reorder(values, length):
    out = [0] * (1 << length)
    for mask in range(1 << length):
        out[mask_to_index(mask, length)] = values[mask]
    return out


def dev_bound(flo, fhi, length, scale, upper):
    """Rigorous bound (scaled) for D^(L) = max over dyadic intervals I of level L of |nu(I) - |I||.
    upper=False returns a lower bound for D^(L), upper=True an upper bound, from word-frequency enclosures."""
    n = 1 << length
    c = scale >> length
    pos = fhi if upper else flo
    neg = flo if upper else fhi
    best = -scale
    arg = (0, 0, "+")
    p_pos = 0
    p_neg = 0
    min_b = 0
    min_b_idx = 0
    max_a = 0
    max_a_idx = 0
    for v in range(1, n + 1):
        p_pos += pos[v - 1]
        p_neg += neg[v - 1]
        a_val = p_pos - v * c
        b_val = p_neg - v * c
        cand1 = a_val - min_b
        if cand1 > best:
            best = cand1
            arg = (min_b_idx, v, "+")
        cand2 = max_a - b_val
        if cand2 > best:
            best = cand2
            arg = (max_a_idx, v, "-")
        if b_val < min_b:
            min_b = b_val
            min_b_idx = v
        if a_val > max_a:
            max_a = a_val
            max_a_idx = v
    return best, arg


# ------------------------------------------------------------------------------------------- S1
def section_s1():
    emit("== S1  Fermat arithmetic ==")
    for k in range(0, 13):
        prod = 1
        prod_m1 = 1
        for j in range(k):
            prod *= fermat(j)
            prod_m1 *= fermat(j) - 1
        top = (1 << k)
        require(prod == (1 << top) - 1, "S1: prod_{j<k} F_j = 2^(2^k) - 1, k=" + str(k))
        require(prod_m1 == 1 << (top - 1), "S1: prod_{j<k} (F_j - 1) = 2^(2^k - 1), k=" + str(k))
        density = Fraction(prod_m1, prod)
        require(density - Fraction(1, 2) == Fraction(1, 2 * ((1 << top) - 1)),
                "S1: prod_{j<k}(1 - 1/F_j) = 1/2 + 1/(2(2^(2^k)-1)), k=" + str(k))
    for i in range(0, 11):
        for j in range(i + 1, 11):
            require(gcd(fermat(i), fermat(j)) == 1, "S1: F_i, F_j coprime, " + str((i, j)))
    for j in range(1, 13):
        prod = 1
        for i in range(j):
            prod *= fermat(i)
        require(fermat(j) - 2 == prod, "S1: F_j - 2 = prod_{i<j} F_i, j=" + str(j))
    for j in range(1, 16):
        require(fermat(j + 1) >= 2 * fermat(j), "S1: F_{j+1} >= 2 F_j (tail sum <= 2/F_K for K>=1), j=" + str(j))
    emit("  F_j pairwise coprime (j<=10); prod_{j<k}(1-1/F_j) - 1/2 = 1/(2(2^(2^k)-1)) exactly for k<=12")


# ------------------------------------------------------------------------------------------- Fermat sieve constants
SB = 1100
SC = 1 << SB


def kappa_partial(k):
    r = Fraction(1)
    for j in range(k):
        f = fermat(j)
        r *= Fraction(f - 2, f)
    return r


def kappa_enclosure(k):
    hi = kappa_partial(k)
    lo = hi * (1 - Fraction(4, fermat(k)))
    return lo, hi


def kappa_scaled():
    lo, hi = kappa_enclosure(10)
    return (lo.numerator * SC) // lo.denominator, (hi.numerator * SC) // hi.denominator + 1


# ------------------------------------------------------------------------------------------- S2
def section_s2():
    emit("== S2  Brute-force digits of the Fermat-free number, effective bounds for every N <= 2^20 ==")
    nm = 1 << 20
    free = bytearray([1]) * (nm + 3)
    free[0] = 0
    for j in range(0, 6):
        f = fermat(j)
        if f <= nm + 2:
            for m in range(f, nm + 3, f):
                free[m] = 0
    ones = [0] * (nm + 1)
    pairs = [0] * (nm + 1)
    for n in range(1, nm + 1):
        ones[n] = ones[n - 1] + free[n]
        pairs[n] = pairs[n - 1] + (free[n] & free[n + 1])
    klo, khi = kappa_scaled()
    thresholds = [fermat(j) for j in range(0, 6)]
    bad1 = 0
    bad2 = 0
    worst1 = 0
    worst2 = 0
    for n in range(1, nm + 1):
        j1 = 0
        while thresholds[j1] <= n:
            j1 += 1
        j2 = 0
        while thresholds[j2] <= n + 1:
            j2 += 1
        d1 = abs(2 * ones[n] - n)
        if d1 > (2 << j1):
            bad1 += 1
        if d1 * 1000 > worst1 * 1000 and d1 > worst1:
            worst1 = d1
        slack = (3 ** j2) + 3
        c = pairs[n] * SC
        if c <= n * khi - slack * SC or c >= n * klo + slack * SC:
            bad2 += 1
        w2 = (c - n * klo) if c > n * klo else (n * khi - c if c < n * khi else 0)
        if w2 > worst2:
            worst2 = w2
    require(bad1 == 0, "S2: |#ones(N) - N/2| <= 2^J for every N<=2^20 (J least with F_J > N)")
    require(bad2 == 0, "S2: |#11(N) - N kappa| < 3^J' + 3 for every N<=2^20 (J' least with F_J' > N+1)")
    emit("  every N in [1, 2^20] satisfies both effective bounds; max |2 ones(N) - N| = " + str(worst1))
    # exact contrast identity at selected N
    gk_lo = 4 * klo - SC
    gk_hi = 4 * khi - SC
    for n in (1 << 10, 1 << 14, 1 << 18, 1 << 20, 100003, 777777):
        c_n = 0
        for i in range(1, n + 1):
            c_n += 1 if free[i] == free[i + 1] else -1
        ident = n - 4 * ones[n] + 2 * free[1] - 2 * free[n + 1] + 4 * pairs[n]
        require(c_n == ident, "S2: C_N = N - 4 ones + 2 d_1 - 2 d_{N+1} + 4 pairs, N=" + str(n))
        j1 = 0
        while thresholds[j1] <= n:
            j1 += 1
        j2 = 0
        while thresholds[j2] <= n + 1:
            j2 += 1
        bound = 4 * (1 << j1) + 4 * ((3 ** j2) + 3) + 2
        require(c_n * SC > n * gk_hi - bound * SC and c_n * SC < n * gk_lo + bound * SC,
                "S2: |C_N - N Gamma| < 4 2^J + 4(3^J'+3) + 2, N=" + str(n))
        emit("  N=" + str(n) + ": C_N/N = " + dec_lo(Fraction(c_n, n), 6) + "   (Gamma in [" + dec_lo(Fraction(gk_lo, SC), 6) + ", " + dec_hi(Fraction(gk_hi, SC), 6) + "])")
    # ones frequency table
    for n in (1 << 8, 1 << 12, 1 << 16, 1 << 20):
        emit("  N=" + str(n) + ": #ones = " + str(ones[n]) + ", 2 ones - N = " + str(2 * ones[n] - n)
             + ", #11 = " + str(pairs[n]) + ", #11/N = " + dec(Fraction(pairs[n], n), 6))
    return free


# ------------------------------------------------------------------------------------------- S3
def section_s3():
    emit("== S3  Thue-Morse link ==")
    for k in range(0, 9):
        # prod_{j<k} (1 - y^(2^j)) = sum_{n<2^k} (-1)^{t(n)} y^n, as integer polynomials in y
        poly = [1]
        for j in range(k):
            step = 1 << j
            new = [0] * (len(poly) + step)
            for i, c in enumerate(poly):
                new[i] += c
                new[i + step] -= c
            poly = new
        want = [1 - 2 * tm(n) for n in range(1 << k)]
        require(poly == want, "S3: prod_{j<k}(1 - y^(2^j)) = sum (-1)^t(n) y^n as polynomials, k=" + str(k))
        poly2 = [1]
        for j in range(k):
            step = 1 << j
            new = [0] * (len(poly2) + step)
            for i, c in enumerate(poly2):
                new[i] += c
                new[i + step] += c
            poly2 = new
        require(poly2 == [1] * (1 << k), "S3: prod_{j<k}(1 + y^(2^j)) = sum_{n<2^k} y^n as polynomials, k=" + str(k))
    y = Fraction(1, 2)
    for k in range(0, 11):
        total = Fraction(0)
        for n in range(1 << k):
            total += Fraction(1 - 2 * tm(n), 1 << n)
        lhs = kappa_partial(k)
        den = 1 - Fraction(1, 1 << (1 << k))
        rhs = (1 - y) * total * Fraction(den.denominator, den.numerator)
        require(lhs == rhs, "S3: prod_{j<k}(F_j-2)/F_j = (1-y) sum_{n<2^k}(-1)^t(n) y^n / (1 - y^(2^k)), k=" + str(k))
    # numeric consistency of kappa with 1 - 2 tau
    lo8, hi8 = kappa_enclosure(8)
    lo9, hi9 = kappa_enclosure(9)
    kk = 400
    tau_lo = Fraction(0)
    for n in range(kk):
        tau_lo += Fraction(tm(n), 1 << (n + 1))
    tau_hi = tau_lo + Fraction(1, 1 << kk)
    tm_lo = 1 - 2 * tau_hi
    tm_hi = 1 - 2 * tau_lo
    require(max(lo8, tm_lo) <= min(hi8, tm_hi), "S3: enclosure of kappa meets enclosure of 1 - 2 tau_TM")
    require(max(lo9, tm_lo) <= min(hi9, tm_hi), "S3: finer enclosure of kappa meets enclosure of 1 - 2 tau_TM")
    require(hi8 - lo8 < Fraction(1, 1 << 250), "S3: kappa enclosure (k=8) has width < 2^-250")
    require(hi9 - lo9 < Fraction(1, 1 << 500), "S3: kappa enclosure (k=9) has width < 2^-500")
    p_lo = 2 * lo9
    p_hi = 2 * hi9
    gamma_lo = 4 * lo9 - 1
    gamma_hi = 4 * hi9 - 1
    require(gamma_hi < 0, "S3: Gamma = 4 kappa - 1 is negative")
    # Gamma + 1 = prod_{j>=1} (1 - 2^(-2^j)):  4 kappa = prod_{j>=0} (1 - (F_j-1)^-2)
    prod = Fraction(1)
    for j in range(0, 9):
        prod *= 1 - Fraction(1, (fermat(j) - 1) ** 2)
    lo_prod = prod * (1 - Fraction(1, (fermat(9) - 1) - 1))
    require(lo_prod <= 4 * hi9 and 4 * lo9 <= prod, "S3: 4 kappa = prod_{j>=0}(1 - (F_j - 1)^-2) = prod_{j>=1}(1 - 2^(-2^j))")
    emit("  P_TM := prod_{j>=0}(1 - 2^(-2^j)) in [" + dec_lo(p_lo, 30) + ", " + dec_hi(p_hi, 30) + "]")
    emit("  kappa = P_TM/2 = 1 - 2 tau_TM in [" + dec_lo(lo9, 30) + ", " + dec_hi(hi9, 30) + "]")
    emit("  Gamma = 4 kappa - 1 = 3 - 8 tau_TM in [" + dec_lo(gamma_lo, 30) + ", " + dec_hi(gamma_hi, 30) + "]")
    emit("  tau_TM (Thue-Morse constant) in [" + dec_lo(tau_lo, 30) + ", " + dec_hi(tau_hi, 30) + "]")


# ------------------------------------------------------------------------------------------- S4
def tail_enclosures(mmax, kt):
    """Pi_m = prod_{j>=2} (1 - m/F_j), enclosed using F_j for 2 <= j < kt exactly and 2/F_kt for the tail."""
    lo = []
    hi = []
    for m in range(mmax + 1):
        part = Fraction(1)
        for j in range(2, kt):
            f = fermat(j)
            part *= Fraction(f - m, f)
        hi.append(part)
        lo.append(part * (1 - Fraction(2 * m, fermat(kt))))
    return lo, hi


PI_LO, PI_HI = tail_enclosures(16, 10)


def fermat_law(length):
    """Word-frequency enclosures (scaled by SC) of the infinite Fermat sieve, by dyadic word index.  length <= 16."""
    size = 1 << length
    k_lo = [0] * size
    k_hi = [0] * size
    for mask in range(size):
        r3 = rho_count(mask, length, 3)
        r5 = rho_count(mask, length, 5)
        m = popcount(mask)
        head = (3 - r3) * (5 - r5)
        if head == 0:
            continue
        base_lo = Fraction(head, 15) * PI_LO[m]
        base_hi = Fraction(head, 15) * PI_HI[m]
        k_lo[mask] = (base_lo.numerator * SC) // base_lo.denominator
        k_hi[mask] = (base_hi.numerator * SC) // base_hi.denominator + 1
    e_l, o_l = mobius_pair(k_lo, length)
    e_h, o_h = mobius_pair(k_hi, length)
    f_lo = [e_l[i] - o_h[i] for i in range(size)]
    f_hi = [e_h[i] - o_l[i] for i in range(size)]
    return reorder(f_lo, length), reorder(f_hi, length), k_lo, k_hi


def exact_truncated_words(j_count, length):
    """Exact word frequencies of the truncated sieve (F_0..F_{J-1}) via inclusion-exclusion, as Fractions by index."""
    fs = [fermat(j) for j in range(j_count)]
    size = 1 << length
    kk = [Fraction(0)] * size
    for mask in range(size):
        v = Fraction(1)
        for f in fs:
            v *= Fraction(f - rho_count(mask, length, f), f)
        kk[mask] = v
    e, o = mobius_pair(kk, length)
    return reorder([e[i] - o[i] for i in range(size)], length)


def direct_truncated_words(j_count, length):
    fs = [fermat(j) for j in range(j_count)]
    period = 1
    for f in fs:
        period *= f
    s = [1 if all(n % f for f in fs) else 0 for n in range(period + length + 2)]
    tally = [0] * (1 << length)
    for n0 in range(period):
        idx = 0
        for i in range(1, length + 1):
            idx = (idx << 1) | s[n0 + i]
        tally[idx] += 1
    return period, tally


def window_counts(free, n_last, length):
    """Counts of the 2^length words starting at positions 1..n_last of the digit array (first digit = MSB)."""
    mask = (1 << length) - 1
    counts = [0] * (1 << length)
    idx = 0
    for i in range(1, length + 1):
        idx = (idx << 1) | free[i]
    counts[idx] += 1
    for n in range(2, n_last + 1):
        idx = ((idx << 1) | free[n + length - 1]) & mask
        counts[idx] += 1
    return counts


def section_s4(free):
    emit("== S4  Word law of the Fermat sieve ==")
    for (j_count, length) in ((2, 8), (3, 8), (4, 6)):
        exact = exact_truncated_words(j_count, length)
        period, tally = direct_truncated_words(j_count, length)
        ok = True
        for idx in range(1 << length):
            if exact[idx] * period != tally[idx]:
                ok = False
        require(ok, "S4: inclusion-exclusion word law = exact period count, J=" + str(j_count) + ", L<=" + str(length))
        require(sum(exact) == 1, "S4: truncated word frequencies sum to 1, J=" + str(j_count))
        emit("  truncated sieve J=" + str(j_count) + " (period " + str(period) + "): all " + str(1 << length) + " words of length " + str(length)
             + " match the inclusion-exclusion formula exactly")
    # infinite sieve, L = 2 and 3 with closed forms
    lo2, hi2, _, _ = fermat_law(2)
    klo, khi = kappa_scaled()
    # words 00,01,10,11 -> indices 0,1,2,3
    require(lo2[3] <= khi and hi2[3] >= klo, "S4: f(11) encloses kappa")
    half = SC >> 1
    require(lo2[0] <= khi and hi2[0] >= klo, "S4: f(00) encloses kappa")
    require(lo2[1] <= half - klo + 8 and hi2[1] >= half - khi - 8, "S4: f(01) encloses 1/2 - kappa")
    require(lo2[2] <= half - klo + 8 and hi2[2] >= half - khi - 8, "S4: f(10) encloses 1/2 - kappa")
    emit("  2-blocks: f(00)=f(11)=kappa=" + dec(Fraction(klo, SC), 15) + "..., f(01)=f(10)=1/2-kappa=" + dec(Fraction(half - khi, SC), 15) + "...")
    lo3, hi3, _, _ = fermat_law(3)
    names3 = ["000", "001", "010", "011", "100", "101", "110", "111"]
    # closed forms (coefficients of 1 and kappa)
    closed = {"000": (-half, 3), "001": (half, -2), "010": (half, -2), "011": (0, 1),
              "100": (half, -2), "101": (0, 1), "110": (0, 1), "111": (0, 0)}
    for idx, nm in enumerate(names3):
        a_const, a_kap = closed[nm]
        c_lo = a_const + (a_kap * klo if a_kap >= 0 else a_kap * khi)
        c_hi = a_const + (a_kap * khi if a_kap >= 0 else a_kap * klo)
        require(lo3[idx] <= c_hi + 64 and hi3[idx] >= c_lo - 64, "S4: 3-block " + nm + " matches its closed form in Q + Q kappa")
    require(lo3[7] == 0 and hi3[7] == 0, "S4: f(111) = 0 exactly (every 3 consecutive integers contain a multiple of 3)")
    require(lo3[2] <= half - 2 * klo + 16 and hi3[2] >= half - 2 * khi - 16, "S4: f(010) = 1/2 - 2 kappa")
    emit("  3-blocks (closed forms, kappa = " + dec(Fraction(klo, SC), 12) + "):")
    labels = {"000": "3k-1/2", "001": "1/2-2k", "010": "1/2-2k", "011": "k", "100": "1/2-2k", "101": "k", "110": "k", "111": "0"}
    for idx, nm in enumerate(names3):
        emit("    f(" + nm + ") = " + labels[nm].ljust(7) + " in [" + dec_lo(Fraction(lo3[idx], SC), 12) + ", " + dec_hi(Fraction(hi3[idx], SC), 12) + "]")
    # full law, length 16
    length = 16
    f_lo, f_hi, k_lo, k_hi = fermat_law(length)
    total_lo = sum(f_lo)
    total_hi = sum(f_hi)
    require(total_lo <= SC <= total_hi, "S4: the 2^16 word frequencies of length 16 sum to 1 (enclosure contains 1)")
    require(total_hi - total_lo < (1 << 300), "S4: total enclosure width < 2^-800")
    # marginal: sum of f over words starting with 1 equals K[{1}] = 1/2
    s1_lo = sum(f_lo[i] for i in range(1 << (length - 1), 1 << length))
    s1_hi = sum(f_hi[i] for i in range(1 << (length - 1), 1 << length))
    half = SC >> 1
    require(s1_lo <= half <= s1_hi, "S4: P(d_1 = 1) = 1/2 from the length-16 law")
    # language criterion
    admissible_by_formula = 0
    admissible_by_criterion = 0
    agree = True
    counts = []
    for ln in range(1, 17):
        shift = length - ln
        # words of length ln are prefixes: aggregate enclosures
        pass
    # criterion check at length 16 and counts for each L through the 16-law prefix aggregation
    for ln in range(1, 17):
        block = 1 << (length - ln)
        n_form = 0
        n_crit = 0
        for w in range(1 << ln):
            lo_sum = sum(f_lo[w * block:(w + 1) * block])
            hi_sum = sum(f_hi[w * block:(w + 1) * block])
            # mask of ones for this word (position i <-> bit i-1; first digit is the MSB of w)
            mask = 0
            for i in range(1, ln + 1):
                if (w >> (ln - i)) & 1:
                    mask |= 1 << (i - 1)
            crit = (rho_count(mask, ln, 3) < 3) and (rho_count(mask, ln, 5) < 5)
            form = lo_sum > 0
            if form:
                n_form += 1
            if crit:
                n_crit += 1
            if form != crit:
                agree = False
            if (not crit) and hi_sum > 0:
                agree = False
        counts.append((ln, n_form))
        if n_form != n_crit:
            agree = False
    require(agree, "S4: positive frequency <=> ones do not cover Z/3 or Z/5 (words of length <= 16); forbidden words have frequency exactly 0")
    emit("  admissible words (positive frequency) by length L: " + " ".join(str(ln) + ":" + str(c) for ln, c in counts))
    emit("  (a word is admissible iff its ones avoid a residue class mod 3 and a residue class mod 5; 111 is the shortest forbidden word)")
    # finite measurement: windows of the actual digits up to 2^20 against the law (sanity of the formula only)
    n_last = (1 << 20) - 16
    counts = window_counts(free, n_last, 16)
    for ln in (4, 8):
        block = 1 << (length - ln)
        worst = Fraction(0)
        for w in range(1 << ln):
            obs = sum(counts[w * block:(w + 1) * block])
            lo_sum = Fraction(sum(f_lo[w * block:(w + 1) * block]), SC)
            hi_sum = Fraction(sum(f_hi[w * block:(w + 1) * block]), SC)
            frac = Fraction(obs, n_last)
            dist = Fraction(0)
            if frac > hi_sum:
                dist = frac - hi_sum
            if frac < lo_sum:
                dist = lo_sum - frac
            if dist > worst:
                worst = dist
        require(worst < Fraction(3, 1000), "S4: finite measurement, max deviation of word frequencies (L=" + str(ln) + ") from the law < 0.003")
        emit("  finite measurement L=" + str(ln) + " over 2^20 - 16 sampled starts: max |observed - law| <= " + dec_hi(worst, 6))
    return f_lo, f_hi


# ------------------------------------------------------------------------------------------- S5
def section_s5():
    emit("== S5  Lag law ==")
    fs3 = [fermat(j) for j in range(3)]
    period = 255
    s = [1 if all(n % f for f in fs3) else 0 for n in range(2 * period + 80)]
    for h in range(1, 61):
        cnt = 0
        for n in range(period):
            cnt += s[n] * s[n + h]
        exact = Fraction(1)
        for f in fs3:
            rho = 1 if h % f == 0 else 2
            exact *= Fraction(f - rho, f)
        require(Fraction(cnt, period) == exact, "S5: truncated lag-" + str(h) + " pair law equals exact period count")
    lo, hi = kappa_enclosure(8)
    for h in range(1, 61):
        full = Fraction(1)
        corr = Fraction(1)
        for j in range(8):
            f = fermat(j)
            rho = 1 if h % f == 0 else 2
            full *= Fraction(f - rho, f)
            if h % f == 0:
                corr *= Fraction(f - 1, f - 2)
        require(full == kappa_partial(8) * corr, "S5: P_8(h) = kappa_8 prod_{F_j | h} (F_j-1)/(F_j-2), h=" + str(h))
    signs = []
    for h in range(1, 201):
        corr = Fraction(1)
        for j in range(30):
            f = fermat(j)
            if f > h:
                break
            if h % f == 0:
                corr *= Fraction(f - 1, f - 2)
        p_lo = lo * corr
        p_hi = hi * corr
        if h % 3 == 0:
            require(p_lo > Fraction(1, 4), "S5: lag h divisible by 3 has P(h) > 1/4, h=" + str(h))
            signs.append("+")
        else:
            require(p_hi < Fraction(1, 4), "S5: lag h not divisible by 3 has P(h) < 1/4, h=" + str(h))
            signs.append("-")
    # for every set D of Fermat indices j>=1, kappa prod_{j in D} (F_j-1)/(F_j-2) < 1/4 (it tends to 1/4 as D grows):
    # kappa prod_D = (1/3) prod_{j in D}(1-1/F_j) prod_{j>=1, j not in D}(1-2/F_j) <= the same product truncated at j<12
    for dmask in range(1 << 7):
        upper = Fraction(1, 3)
        for j in range(1, 12):
            f = fermat(j)
            if j <= 7 and (dmask >> (j - 1)) & 1:
                upper *= Fraction(f - 1, f)
            else:
                upper *= Fraction(f - 2, f)
        require(upper < Fraction(1, 4), "S5: kappa prod_{j in D}(F_j-1)/(F_j-2) < 1/4 for D subset of {1..7}, mask=" + str(dmask))
    full = Fraction(1, 3)
    for j in range(1, 12):
        f = fermat(j)
        full *= Fraction(f - 1, f)
    require(full - Fraction(1, 4) == Fraction(1, 4) * Fraction(1, (1 << 4096) - 1),
            "S5: (1/3) prod_{j=1}^{11}(1 - 1/F_j) = 1/4 + (1/4)/(2^4096 - 1): the supremum over D is 1/4, not attained")
    emit("  sign of P(1,1 at lag h) - 1/4 for h=1..30: " + "".join(signs[:30]))
    emit("  certified for h<=200: P(h) > 1/4 exactly when 3 divides h; sup over Fermat-divisor patterns with 3 not dividing h is 1/4 and is not attained")


# ------------------------------------------------------------------------------------------- S6
def section_s6():
    emit("== S6  Universal adjacent repulsion ==")
    for b in range(2, 3001):
        require((b - 1) * (b - 1) - b * (b - 2) == 1, "S6: (1-1/b)^2 - (1-2/b) = 1/b^2, b=" + str(b))
    emit("  (1 - 1/b)^2 - (1 - 2/b) = 1/b^2 > 0 for every b >= 2 (checked b<=3000)")
    # exact defect formula for finite density-1/2 sieves {3,4}: P1 = 1/2, P11 = 1/6, Gamma = -1/3
    p1 = Fraction(2, 3) * Fraction(3, 4)
    p11 = Fraction(1, 3) * Fraction(1, 2)
    require(p1 == Fraction(1, 2), "S6: {3,4} has density exactly 1/2")
    require(4 * p11 - 1 == -Fraction(1, 3), "S6: Gamma({3,4}) = 4 P11 - 1 = -1/3")
    require(Fraction(3, 4) * Fraction(8, 9) == Fraction(2, 3), "S6: prod (1-(b-1)^-2) over {3,4} = 2/3 = 1 + Gamma")
    # general identity P11 = P1^2 prod (1 - (b-1)^-2) for several finite pairwise coprime B
    for bs in ((3, 4), (3, 5, 7), (5, 7, 9, 11), (2, 3), (4, 9, 25), (7, 11, 13, 17, 19)):
        pp1 = Fraction(1)
        pp11 = Fraction(1)
        pr = Fraction(1)
        for b in bs:
            pp1 *= Fraction(b - 1, b)
            pp11 *= Fraction(b - 2, b)
            pr *= 1 - Fraction(1, (b - 1) ** 2)
        require(pp11 == pp1 * pp1 * pr, "S6: P11 = P1^2 prod(1-(b-1)^-2) for B=" + str(bs))
        require(pp11 < pp1 * pp1, "S6: P11 < P1^2 for B=" + str(bs))
        gamma = 1 - 4 * pp1 + 4 * pp11
        require(gamma < (1 - 2 * pp1) ** 2, "S6: Gamma < (1-2 P1)^2 for B=" + str(bs))
    emit("  P11 = P1^2 prod(1 - (b-1)^-2) < P1^2 verified on six test sieves; Gamma < (1 - 2 P1)^2 always")
    # sign sieves e(n) = prod_b (1 - 2 [b | n]) with digit (1 - e)/2: mean prod(1 - 2/b), lag-1 correlation prod(1 - 4/b)
    for bs in ((2,), (2, 3), (2, 3, 5), (3, 4, 5), (4, 3, 5, 7), (2, 5, 9, 7), (6, 5, 7)):
        m = 1
        for b in bs:
            m *= b
        sum_e = 0
        sum_ee = 0
        for n in range(m):
            e0 = 1
            e1 = 1
            for b in bs:
                if n % b == 0:
                    e0 = -e0
                if (n + 1) % b == 0:
                    e1 = -e1
            sum_e += e0
            sum_ee += e0 * e1
        mean = Fraction(1)
        corr = Fraction(1)
        for b in bs:
            mean *= Fraction(b - 2, b)
            corr *= Fraction(b - 4, b)
        require(Fraction(sum_e, m) == mean, "S6: sign-sieve mean = prod(1 - 2/b) for B=" + str(bs))
        require(Fraction(sum_ee, m) == corr, "S6: sign-sieve lag-1 correlation = prod(1 - 4/b) for B=" + str(bs))
    require(gcd(2, 4) == 2, "S6: the moduli vanishing in the mean (b=2) and in the lag-1 correlation (b=4) are not coprime")
    for b in range(2, 200):
        require((b - 2 == 0) == (b == 2) and (b - 4 == 0) == (b == 4), "S6: b-2 and b-4 vanish only at b=2 and b=4, b=" + str(b))
    emit("  sign sieves: mean = prod(1-2/b) vanishes only if 2 in B, lag-1 correlation = prod(1-4/b) only if 4 in B; 2 and 4 are not coprime")


# ------------------------------------------------------------------------------------------- S7
def section_s7(f_lo, f_hi, free):
    emit("== S7  Interval discrepancy from dyadic cylinders of length 16 ==")
    best, arg = dev_bound(f_lo, f_hi, 16, SC, False)
    best_up, arg_up = dev_bound(f_lo, f_hi, 16, SC, True)
    val = Fraction(best, SC)
    klo, khi = kappa_scaled()
    base = Fraction(1, 2) - 2 * Fraction(khi, SC)
    require(val >= base, "S7: the length-16 bound is at least 1/2 - 2 kappa (the interval [1/4,3/4))")
    require(best_up - best < SC >> 500, "S7: lower and upper enclosures of D^(16) agree to 2^-500")
    require(val > Fraction(27, 100), "S7: liminf D_N >= 0.27 for the Fermat-free number")
    d_inf_hi = Fraction(best_up, SC) + Fraction(1, 1 << 15)
    require(d_inf_hi < Fraction(271, 1000), "S7: limsup D_N <= D^(16) + 2^-15 < 0.271")
    emit("  1/2 - 2 kappa = (8 tau_TM - 3)/2 = " + dec_lo(base, 12))
    emit("  D^(16) (max deviation over dyadic intervals of level 16) in [" + dec_lo(val, 9) + ", " + dec_hi(Fraction(best_up, SC), 9) + "]")
    emit("  attained on [" + str(arg[0]) + "/65536, " + str(arg[1]) + "/65536) sign " + arg[2])
    emit("  liminf D_N >= " + dec_lo(val, 9) + " and limsup D_N <= " + dec_hi(d_inf_hi, 9) + " (outer-approximation by level-16 cylinders costs 2^-15)")
    counts = window_counts(free, (1 << 20) - 16, 16)
    obs = sum(counts[arg[0]:arg[1]])
    frac = Fraction(obs, (1 << 20) - 16)
    nu_lo = Fraction(sum(f_lo[arg[0]:arg[1]]), SC)
    nu_hi = Fraction(sum(f_hi[arg[0]:arg[1]]), SC)
    require(abs(frac - nu_lo) < Fraction(3, 1000), "S7: finite measurement, frequency of the extremal dyadic interval within 0.003 of the law")
    emit("  extremal interval: nu in [" + dec_lo(nu_lo, 9) + ", " + dec_hi(nu_hi, 9) + "], length " + dec_lo(Fraction(arg[1] - arg[0], 65536), 9)
         + ", observed over 2^20 - 16 sampled starts " + dec_lo(frac, 6))
    lo12, hi12 = coarsen(f_lo, f_hi, 16, 12)
    best12, arg12 = dev_bound(lo12, hi12, 12, SC, False)
    require(best12 <= best_up, "S7: D^(12) <= D^(16) (monotone in the level)")
    emit("  D^(12) >= " + dec_lo(Fraction(best12, SC), 9) + " on [" + str(arg12[0]) + "/4096, " + str(arg12[1]) + "/4096)")
    # words of length 16: largest cylinder mass (atoms bound)
    top = max(f_hi)
    emit("  largest level-16 cylinder mass <= " + dec_hi(Fraction(top, SC), 9))


def coarsen(f_lo, f_hi, length, new_length):
    block = 1 << (length - new_length)
    lo = []
    hi = []
    for w in range(1 << new_length):
        lo.append(sum(f_lo[w * block:(w + 1) * block]))
        hi.append(sum(f_hi[w * block:(w + 1) * block]))
    return lo, hi


# ------------------------------------------------------------------------------------------- S8
def section_s8():
    emit("== S8  Squarefree sieve (b = p^2) ==")
    plim = 300000
    primes = primes_upto(plim)
    sc = 1 << 160
    lo1 = sc
    hi1 = sc
    lo2 = sc
    hi2 = sc
    for p in primes:
        q = p * p
        lo1 = lo1 * (q - 1) // q
        hi1 = (hi1 * (q - 1) + q - 1) // q
        lo2 = lo2 * (q - 2) // q
        hi2 = (hi2 * (q - 2) + q - 1) // q
    # tails: prod_{p>plim}(1 - m/p^2) >= 1 - m/plim
    p1_lo = lo1 - (lo1 // plim) - 2
    p1_hi = hi1
    a_lo = lo2 - 2 * (lo2 // plim) - 2
    a_hi = hi2
    emit("  P(1) = prod_p (1 - p^-2) = 1/zeta(2) = 6/pi^2 in [" + dec_lo(Fraction(p1_lo, sc), 8) + ", " + dec_hi(Fraction(p1_hi, sc), 8) + "]")
    emit("  P(11) = A = prod_p (1 - 2 p^-2) in [" + dec_lo(Fraction(a_lo, sc), 8) + ", " + dec_hi(Fraction(a_hi, sc), 8) + "]")
    require(p1_lo > Fraction(6079, 10000) * sc and p1_hi < Fraction(6080, 10000) * sc, "S8: 0.6079 < prod(1-p^-2) < 0.6080")
    require(a_lo > Fraction(3226, 10000) * sc and a_hi < Fraction(3227, 10000) * sc, "S8: 0.3226 < prod(1-2p^-2) < 0.3227")
    require(a_hi * sc < p1_lo * p1_lo, "S8: P(11) < P(1)^2 for the squarefree sieve (universal repulsion)")
    g_lo = sc - 4 * p1_hi + 4 * a_lo
    g_hi = sc - 4 * p1_lo + 4 * a_hi
    require(g_hi < 0, "S8: Gamma_sqf = 1 - 4 P1 + 4 A < 0")
    emit("  contrast Gamma_sqf = 1 - 24/pi^2 + 4A in [" + dec_lo(Fraction(g_lo, sc), 6) + ", " + dec_hi(Fraction(g_hi, sc), 6) + "]")
    # brute force to 10^6
    nmax = 1000000
    sf = bytearray([1]) * (nmax + 3)
    sf[0] = 0
    for p in primes:
        q = p * p
        if q > nmax + 2:
            break
        for m in range(q, nmax + 3, q):
            sf[m] = 0
    ones = [0] * (nmax + 1)
    pairs = [0] * (nmax + 1)
    for n in range(1, nmax + 1):
        ones[n] = ones[n - 1] + sf[n]
        pairs[n] = pairs[n - 1] + (sf[n] & sf[n + 1])
    bad = 0
    for n in range(1, nmax + 1):
        r = isqrt(n)
        slack = 2 * r + 4
        c = ones[n] * sc
        if c <= n * p1_hi - slack * sc or c >= n * p1_lo + slack * sc:
            bad += 1
    require(bad == 0, "S8: |#sqf(N) - N 6/pi^2| <= 2 floor(sqrt N) + 4 for every N <= 10^6")
    # classical identity #sqf(N) = sum_{d<=sqrt N} mu(d) floor(N/d^2)
    mu = [1] * 1001
    for p in primes:
        if p > 1000:
            break
        for m in range(p, 1001, p):
            mu[m] = -mu[m]
        for m in range(p * p, 1001, p * p):
            mu[m] = 0
    for n in (1000, 99999, 1000000):
        total = 0
        for d in range(1, isqrt(n) + 1):
            total += mu[d] * (n // (d * d))
        require(total == ones[n], "S8: #sqf(N) = sum_{d<=sqrt N} mu(d) floor(N/d^2), N=" + str(n))
    # forbidden word 1111 and first occurrences
    has1111 = False
    for n in range(1, nmax - 2):
        if sf[n] and sf[n + 1] and sf[n + 2] and sf[n + 3]:
            has1111 = True
            break
    require(not has1111, "S8: the word 1111 never occurs among the first 10^6 squarefree indicators (a multiple of 4 is in every window)")
    emit("  N=10^6: #sqf = " + str(ones[nmax]) + ", #11 = " + str(pairs[nmax]) + ", #11/N = " + dec_lo(Fraction(pairs[nmax], nmax), 6)
         + ", #sqf/N = " + dec_lo(Fraction(ones[nmax], nmax), 6))
    c_meas = 0
    for n in range(1, nmax + 1):
        c_meas += 1 if sf[n] == sf[n + 1] else -1
    emit("  N=10^6: C_N/N = " + dec_lo(Fraction(c_meas, nmax), 6) + " (finite measurement of the contrast; Gamma_sqf enclosure above)")
    require(c_meas * sc > nmax * g_hi - 3 * isqrt(nmax) * 1000 * sc and c_meas * sc < nmax * g_lo + 3 * isqrt(nmax) * 1000 * sc,
            "S8: finite measurement C_N/N within 3 sqrt(N)*1000/N of Gamma_sqf (sanity only)")
    require(abs(pairs[nmax] * 1000 - nmax * 323) < nmax * 2, "S8: finite measurement #11/N within 0.002 of 0.323 (sanity only)")
    # law for lengths <= 8:  K(A) = (1 - rho_4(A)/4) prod_{p>=3} (1 - |A|/p^2),  p=3 has p^2 = 9 > L
    pi_lo = []
    pi_hi = []
    for m in range(9):
        lo = sc
        hi = sc
        for p in primes:
            if p == 2:
                continue
            q = p * p
            lo = lo * (q - m) // q
            hi = (hi * (q - m) + q - 1) // q
        pi_lo.append(lo - ((m * lo + plim - 1) // plim) - 1)
        pi_hi.append(hi)
    length = 8
    size = 1 << length
    k_lo = [0] * size
    k_hi = [0] * size
    for mask in range(size):
        r4 = rho_count(mask, length, 4)
        m = popcount(mask)
        if r4 == 4:
            continue
        k_lo[mask] = (4 - r4) * pi_lo[m] // 4
        k_hi[mask] = ((4 - r4) * pi_hi[m] + 3) // 4
    e_l, o_l = mobius_pair(k_lo, length)
    e_h, o_h = mobius_pair(k_hi, length)
    f_lo = reorder([e_l[i] - o_h[i] for i in range(size)], length)
    f_hi = reorder([e_h[i] - o_l[i] for i in range(size)], length)
    require(sum(f_lo) <= sc <= sum(f_hi), "S8: squarefree word frequencies of length 8 sum to 1")
    require(f_lo[255] == 0 and f_hi[255] == 0, "S8: f(11111111) = 0 exactly")
    require(f_lo[15] == 0 and f_hi[15] == 0, "S8: f(00001111) = 0 exactly")
    # forbidden words of length 8: exactly the words whose ones cover all four residues mod 4 (zero frequency exactly)
    forb_ok = True
    n_crit = 0
    n_cert = 0
    for w in range(256):
        mask = 0
        for i in range(1, 9):
            if (w >> (8 - i)) & 1:
                mask |= 1 << (i - 1)
        crit = rho_count(mask, 8, 4) < 4
        if crit:
            n_crit += 1
            if f_hi[w] <= 0:
                forb_ok = False
            if f_lo[w] > 0:
                n_cert += 1
        else:
            if f_lo[w] != 0 or f_hi[w] != 0:
                forb_ok = False
    require(forb_ok, "S8: words of length 8 whose ones cover Z/4 have frequency exactly 0; all others have upper enclosure > 0")
    contiguous = True
    for w in range(256):
        bits = [(w >> (7 - i)) & 1 for i in range(8)]
        has = False
        for i in range(5):
            if bits[i] and bits[i + 1] and bits[i + 2] and bits[i + 3]:
                has = True
        if has and f_hi[w] != 0:
            contiguous = False
    require(contiguous, "S8: every length-8 word containing 1111 has frequency exactly 0")
    emit("  length 8: " + str(n_crit) + " admissible words (ones miss a residue class mod 4); " + str(n_cert)
         + " certified positive by the enclosure (the rest have frequencies below the prime-tail resolution)")
    # 2-block and 3-block laws
    blo = [0] * 4
    bhi = [0] * 4
    block = 1 << 6
    for w in range(4):
        blo[w] = sum(f_lo[w * block:(w + 1) * block])
        bhi[w] = sum(f_hi[w * block:(w + 1) * block])
    emit("  2-block truncated lower bounds: f(00)>=" + dec_lo(Fraction(blo[0], sc), 6) + " f(01)>=" + dec_lo(Fraction(blo[1], sc), 6)
         + " f(10)>=" + dec_lo(Fraction(blo[2], sc), 6) + " f(11)>=" + dec_lo(Fraction(blo[3], sc), 6))
    require(blo[3] <= a_hi and bhi[3] >= a_lo, "S8: f(11) from the length-8 law agrees with A")
    best, arg = dev_bound(f_lo, f_hi, 8, sc, False)
    emit("  liminf D_N >= " + dec_lo(Fraction(best, sc), 8) + " (dyadic cylinders of length 8, interval [" + str(arg[0]) + "/256, " + str(arg[1]) + "/256))")
    require(best > sc // 20, "S8: liminf D_N >= 0.05 for the squarefree number")


# ------------------------------------------------------------------------------------------- S9
def greedy_sieve(m_min, limit):
    """Greedy: b_{k+1} = least prime > max(b_k, m_min - 1, 1/e_k), e_{k+1} = (e_k - 1/b)/(1 - 1/b), target density 1/2."""
    e = Fraction(1, 2)
    bs = []
    prev = m_min - 1
    es = [e]
    while True:
        thr = max(prev, e.denominator // e.numerator)
        if thr >= limit:
            break
        b = next_prime(thr, limit)
        if b is None:
            break
        require(Fraction(1, b) < e, "S9: b > 1/e_k keeps the residual positive, b=" + str(b))
        e = (e - Fraction(1, b)) * Fraction(b, b - 1)
        bs.append(b)
        es.append(e)
        prev = b
        if len(bs) >= 120:
            break
    return bs, es


def section_s9():
    emit("== S9  Greedy density-1/2 sieves with arbitrarily large smallest element ==")
    limit = 10 ** 23
    for m_min in (3, 5, 11, 31, 101, 1009):
        bs, es = greedy_sieve(m_min, limit)
        require(bs[0] >= m_min, "S9: smallest element >= " + str(m_min))
        prod = Fraction(1)
        prod_g = Fraction(1)
        for b in bs:
            prod *= Fraction(b - 1, b)
            prod_g *= 1 - Fraction(1, (b - 1) ** 2)
        # exact: prod (1-1/b_i) = (1/2) / (1 - e_k)
        require(prod * (1 - es[-1]) == Fraction(1, 2), "S9: prod_{i<=k}(1 - 1/b_i) = (1/2)/(1 - e_k) exactly, m=" + str(m_min))
        for i in range(1, len(es)):
            require(0 < es[i] and es[i] < es[i - 1], "S9: residual e_k positive and decreasing, m=" + str(m_min) + ", k=" + str(i))
        for i in range(1, len(bs)):
            require(bs[i] > bs[i - 1] and bs[i] <= limit and is_prime(bs[i]), "S9: b_k are strictly increasing primes <= 10^23, m=" + str(m_min))
        last = bs[-1]
        gamma_hi = prod_g - 1
        gamma_lo = prod_g * (1 - Fraction(1, last - 1)) - 1
        require(gamma_hi < 0, "S9: Gamma(B) = prod(1-(b-1)^-2) - 1 < 0, m=" + str(m_min))
        require(gamma_lo > -Fraction(1, m_min - 2), "S9: |Gamma(B)| < sum_{k>=m-1} k^-2 < 1/(m-2), m=" + str(m_min))
        d_exp = 0
        while (es[-1].numerator << (d_exp + 1)) < es[-1].denominator:
            d_exp += 1
        require((es[-1].numerator << d_exp) < es[-1].denominator, "S9: exact residual bound e_k < 2^-" + str(d_exp) + ", m=" + str(m_min))
        shown = ",".join(str(b) for b in bs[:9])
        emit("  m=" + str(m_min).ljust(5) + " steps=" + str(len(bs)).ljust(3) + " B = {" + shown + ("..." if len(bs) > 9 else "") + "}  Gamma in ["
             + dec_lo(gamma_lo, 8) + ", " + dec_hi(gamma_hi, 8) + "]  e_k < 2^-" + str(d_exp))
    emit("  (m = 3 reproduces the Fermat primes 3, 5, 17, 257, 65537, then the greedy continues with 4294967311 > 2^32)")


# ------------------------------------------------------------------------------------------- main
def main():
    audit_source()
    section_s1()
    free = section_s2()
    section_s3()
    f_lo, f_hi = section_s4(free)
    section_s5()
    section_s6()
    section_s7(f_lo, f_hi, free)
    section_s8()
    section_s9()
    emit("== SUMMARY ==")
    for g in sorted(GROUPS):
        emit("  " + g + ": " + str(GROUPS[g]) + " checks")
    emit("ALL CHECKS PASSED: " + str(CHECKS[0]))
    body = "".join(line + "\n" for line in LINES)
    digest = hashlib.sha256(body.encode("ascii")).hexdigest()
    emit("RECEIPT sha256(stdout-before-receipt)=" + digest + " lines=" + str(len(LINES)))


main()
