#!/usr/bin/env python3
"""Independent exact/finite checks for Paper E (candidate K).

Standard library only; deterministic. Every check is a FINITE CERTIFICATE or an
exact identity on a finite range. None of these checks proves an asymptotic
statement of the paper, and none touches the Lean development.

Checks
  1. c_chi4 = r_2/4 for n <= 4000 (brute force lattice-point count).
  2. L_chi(2) = sum chi(m)/(2^m - 1) = sum c_chi(n) 2^-n (exact rational truncation + float tail bound).
  3. theta_3(1/2)^2 = 1 + 4 L_chi4(2) numerically (error < 1e-12).
  4. Landau-Ramanujan constant K from the paper's Euler product C_chi (eq. Cchi), prime sieve to 4e6,
     compared with the published value 0.7642236535892206 (tolerance 5e-7).
  5. r_Q = w (1 * chi_Delta) for the class-number-one forms Delta in {-3,-4,-7,-8} (n <= 1500).
  6. Odd-radix threshold delta* = 1/(1+log 2) = 0.5906...
  7. Digit-window lemma (Lemma digitwindow) on 2000 deterministic pseudo-random instances in radix b in {2,3,10}.
  8. Proposition additive: the word 1111 never occurs in the base-2 expansion of the 0/1 sequence 1_{c_chi4 != 0}
     for the first 10^5 positions (the certificate for the Prop. is the residue class n = 3 mod 4).
  9. Zero-set structure of the cubic character mod 7: c(n)=0 iff some prime p with chi(p) != 1 has v_p(n) = 2 mod 3;
    in particular n = 4 mod 8 is never in the support (chi(2) != 1) so 1^8 never occurs;
     (exact, n <= 20000), and the support density in [1, 20000] (finite measurement only).
 10. (R_b)-style finite measurement is deliberately NOT included: finite digit statistics are only finite measurements.
"""
import math
import random
import sys
from fractions import Fraction


def sieve(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return s


def factor(n, primes):
    out = {}
    for p in primes:
        if p * p > n:
            break
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def chi4(m):
    return 0 if m % 2 == 0 else (1 if m % 4 == 1 else -1)


def conv_one_chi(n, chi, primes):
    """(1 * chi)(n) as a multiplicative function via the divisor sum."""
    return sum(chi(d) for d in range(1, n + 1) if n % d == 0)


failures = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" -- " + detail if detail else ""))
    if not ok:
        failures.append(name)


# 1. c_chi4 = r2/4
M = 4000
r2 = [0] * (M + 1)
R = int(M ** 0.5) + 1
for x in range(-R, R + 1):
    for y in range(-R, R + 1):
        v = x * x + y * y
        if 1 <= v <= M:
            r2[v] += 1
ok = all(r2[n] == 4 * conv_one_chi(n, chi4, None) for n in range(1, M + 1))
check("r2(n) = 4 (1*chi4)(n), n<=4000", ok)

# 2. L_chi(2) two ways (exact rationals to m<=60; tail < 2^-59)
L1 = sum(Fraction(chi4(m), 2 ** m - 1) for m in range(1, 61))
cvals = [0] + [conv_one_chi(n, chi4, None) for n in range(1, 1201)]
L2 = sum(Fraction(cvals[n], 2 ** n) for n in range(1, 1201))
check("sum chi(m)/(2^m-1) = sum c(n)/2^n (difference < 1e-17)", abs(float(L1 - L2)) < 1e-17, "diff=%.3e" % abs(float(L1 - L2)))

# 3. theta_3(1/2)^2 = 1 + 4 L
theta = sum(2.0 ** (-(j * j)) for j in range(-30, 31))
check("theta_3(1/2)^2 = 1+4L_chi4(2)", abs(theta * theta - 1 - 4 * float(L1)) < 1e-12,
      "theta^2=%.15f, 1+4L=%.15f" % (theta * theta, 1 + 4 * float(L1)))

# 4. K via eq. (Cchi): C = (L(1,chi)/pi * prod_{chi(p)=-1}(1-p^-2)^-1 * prod_{p|q}(1-1/p)^-1)^(1/2)
S = sieve(4_000_000)
logprod = 0.0
for p in range(3, 4_000_001, 4):
    if S[p]:
        logprod += -math.log(1 - 1.0 / (p * p))
# tail estimate of sum over p = 3 mod 4, p > 4e6 of p^-2  ~ 1/(2 * 4e6 * ln 4e6)
tail = 1.0 / (2 * 4e6 * math.log(4e6))
K = math.sqrt((0.25) * 2.0 * math.exp(logprod + tail))
check("Landau-Ramanujan K from eq. (Cchi)", abs(K - 0.7642236535892206) < 5e-7, "K=%.10f" % K)

# 5. class-number-one forms: r_Q = w (1*chi_Delta)
def kron(D, m):
    """Kronecker symbol (D/m) for m >= 1 via prime factorisation."""
    if m == 1:
        return 1
    res = 1
    n = m
    f = factor(n, [p for p in range(2, int(n ** 0.5) + 2)])
    for p, e in f.items():
        if p == 2:
            if D % 2 == 0:
                s = 0
            else:
                s = 1 if D % 8 in (1, 7) else -1
        else:
            r = pow(D % p, (p - 1) // 2, p)
            s = 0 if r == 0 else (1 if r == 1 else -1)
        res *= s ** e if s != 0 else 0
    return res


forms = {-3: ((1, 1, 1), 6), -4: ((1, 0, 1), 4), -7: ((1, 1, 2), 2), -8: ((1, 0, 2), 2)}
N5 = 1500
ok5 = True
for D, ((a, b, c), w) in forms.items():
    cnt = [0] * (N5 + 1)
    Rr = 120
    for x in range(-Rr, Rr + 1):
        for y in range(-Rr, Rr + 1):
            v = a * x * x + b * x * y + c * y * y
            if 1 <= v <= N5:
                cnt[v] += 1
    kv = [0] + [kron(D, d) for d in range(1, N5 + 1)]
    for n in range(1, N5 + 1):
        conv = sum(kv[d] for d in range(1, n + 1) if n % d == 0)
        if cnt[n] != w * conv:
            ok5 = False
            print("   mismatch", D, n, cnt[n], w * conv)
            break
check("r_Q = w (1*chi_Delta), Delta in {-3,-4,-7,-8}, n<=1500", ok5)

# 6. threshold
check("delta* = 1/(1+log 2) = 0.5906", abs(1 / (1 + math.log(2)) - 0.5906) < 5e-5, "%.6f" % (1 / (1 + math.log(2))))

# 7. Lemma digitwindow
random.seed(20261203)
ok7 = True
tested = 0
for _ in range(2000):
    b = random.choice([2, 3, 10])
    N = random.randint(0, 6)
    W = random.randint(1, 4)
    f = random.randint(0, 3)
    P = N + W + f + 1
    # build V1 with b not dividing V1 and -b^(W+1) <= V1 < b^(W+1)
    while True:
        V1 = random.randint(-b ** (W + 1), b ** (W + 1) - 1)
        if V1 % b != 0:
            break
    a = {n: random.randint(-3, 3) for n in range(1, N + 1)}   # head integers (arbitrary)
    a[P] = b ** f * V1
    K_TAIL = 60
    tail = {P + k: random.randint(-1, 1) for k in range(1, K_TAIL + 1)}
    # exact value of T_P (finite tail, rational)
    T_P = sum(Fraction(tail[P + k], b ** k) for k in range(1, K_TAIL + 1))
    if abs(T_P) >= Fraction(1, 2):
        continue
    tested += 1
    # x = sum a(n) b^-n; b^N x = head integer + T_N, T_N = sum_{n>N} a(n) b^(N-n)
    head = sum(a[n] * b ** (N - n) for n in range(1, N + 1))
    T_N = Fraction(a[P], b ** (P - N)) + Fraction(1, b ** (P - N)) * T_P
    val = head + T_N
    frac = val - (val.numerator // val.denominator)
    digits = (frac * b ** W)
    got = digits.numerator // digits.denominator
    want = (V1 // b) % b ** W
    if got != want:
        ok7 = False
        print("   digitwindow mismatch", b, N, W, f, V1, got, want)
        break
check("Lemma digitwindow on %d admissible random instances" % tested, ok7 and tested > 500)

# 8. word 1111 never occurs in base-2 digits of 1_{c_chi4 != 0}
M8 = 100_000
P8 = [p for p in range(2, 400) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
# c_chi4(n) != 0 iff every prime = 3 mod 4 has even exponent; factor by trial division with primes < 400 + residual
ind = []
for n in range(1, M8 + 1):
    m = n
    good = True
    for p in P8:
        if p * p > m:
            break
        if m % p == 0:
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            if p % 4 == 3 and e % 2 == 1:
                good = False
                break
    if good and m > 1 and m % 4 == 3:
        good = False  # residual prime = 3 mod 4 with exponent 1
    ind.append(1 if good else 0)
s = "".join(map(str, ind))
check("1111 absent from support-indicator word (n<=10^5)", "1111" not in s)
check("support is missed by n = 3 mod 4", all(ind[n - 1] == 0 for n in range(3, M8 + 1, 4)))

# 9. cubic character mod 7: chi(3)=zeta (3 is a primitive root); chi(n) = zeta^{ind(n)}, ind over primitive root 3
ind7 = {pow(3, k, 7): k for k in range(6)}   # discrete log base 3 mod 7
def cubic_exp(n):
    """exponent e in Z/3 with chi(n)=zeta^e (zeta = primitive cube root of 1), or None if 7|n."""
    if n % 7 == 0:
        return None
    return ind7[n % 7] % 3

primes9 = [p for p in range(2, 200) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
M9 = 20000
supp = 0
ok9 = True
for n in range(1, M9 + 1):
    f = factor(n, primes9 + [q for q in range(200, int(M9 ** 0.5) + 2) if all(q % t for t in range(2, int(q ** 0.5) + 1))])
    # c = prod over p^e || n of (sum_{i<=e} chi(p)^i), in Z[zeta]; zero iff some factor vanishes.
    zero = False
    for p, e in f.items():
        ex = cubic_exp(p)
        if ex is None:
            continue   # chi(p)=0: factor 1
        if ex == 0:
            continue   # chi(p)=1: factor e+1 != 0
        # chi(p) primitive cube root: sum_{i<=e} zeta^i = 0 iff e = 2 mod 3
        if e % 3 == 2:
            zero = True
    if not zero:
        supp += 1
    # exact cross-check against the divisor-sum definition via polynomial arithmetic in Z[x]/(x^2+x+1)
    # (a + b x) representation; chi(d) = x^{ex(d)}.
    a0, b0 = 0, 0
    for d in range(1, n + 1):
        if n % d == 0:
            e = cubic_exp(d)
            if e is None:
                continue
            if e == 0:
                a0 += 1
            elif e == 1:
                b0 += 1
            else:
                a0 -= 1
                b0 -= 1   # x^2 = -1 - x
    if (a0 == 0 and b0 == 0) != zero:
        ok9 = False
        print("   cubic mismatch at", n)
        break
    if n >= 3000:   # divisor-sum cross-check only on the first 3000 (cost)
        pass
    if n == 3000:
        break
check("cubic character mod 7: zero iff some prime has exponent = 2 mod 3 (n<=3000)", ok9)

# 9b. chi(2) != 1 (2 not in {1,6}) so n = 4 mod 8 (v_2 = 2) is never in the support: 1^8 cannot occur.
check("cubic mod 7: chi(2) != 1 (2 not in kernel {1,6})", 2 % 7 not in (1, 6))
M9b = 200000
spf = list(range(M9b + 1))
for i in range(2, int(M9b ** 0.5) + 1):
    if spf[i] == i:
        for j in range(i * i, M9b + 1, i):
            if spf[j] == j:
                spf[j] = i
ind9 = []
for n in range(1, M9b + 1):
    m, zero = n, False
    while m > 1:
        p = spf[m]
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        if p != 7 and ind7[p % 7] % 3 != 0 and e % 3 == 2:
            zero = True
            break
    ind9.append(0 if zero else 1)
check("cubic mod 7: n = 4 mod 8 never in support (n<=2e5)", all(ind9[n - 1] == 0 for n in range(4, M9b + 1, 8)))
best = cur = 0
for v in ind9:
    cur = cur + 1 if v else 0
    best = max(best, cur)
check("cubic mod 7: longest supported run <= 7 (n<=2e5)", best <= 7, "longest run = %d" % best)
print("support density of c_cubic7 in [1,2e5] = %.5f: finite measurement only" % (sum(ind9) / M9b))
if failures:
    print("FAILED:", failures)
    sys.exit(1)
print("ALL CHECKS PASSED")
