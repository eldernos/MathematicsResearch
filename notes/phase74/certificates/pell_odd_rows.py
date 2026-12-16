"""Exact integer checks for the odd-row / doubled-row Pell parity scheme (notes/phase74/Results.md, section 1).

All quantities are exact integers. No floating point enters any pass/fail test.
Notation (matches Results.md, section 1):
  p_n + q_n*sqrt2 = (1+sqrt2)^n,  P_n = p_n*q_n,  A_n = p_n^2 + 2*q_n^2,
  jj(n) = floor(log_3 P_n),  c_n = jj(n)-3,  c'_n = jj(2n)-3,
  F(i)  = floor(3^i * 2*sqrt2) = isqrt(8*9^i),
  trit(i) = F(i+1) - 3F(i)  (fractional ternary digit of 2*sqrt2 in position i+1).
Usage: python3 -I -B -S pell_odd_rows.py N   (N = largest odd base row)
"""
import sys
from math import isqrt

N = int(sys.argv[1]) if len(sys.argv) > 1 else 401
ROWS = 2 * N + 2

p = [1, 1]
q = [0, 1]
for n in range(2, ROWS + 1):
    p.append(p[-1] + 2 * q[-1])
    q.append(p[-2] + q[-1])
P = [p[n] * q[n] for n in range(ROWS + 1)]
A = [p[n] ** 2 + 2 * q[n] ** 2 for n in range(ROWS + 1)]


def jj(x):
    j = max(0, int(x.bit_length() / 1.584962500721156) - 2)
    while 3 ** (j + 1) <= x:
        j += 1
    while 3 ** j > x:
        j -= 1
    return j


J = [None] + [jj(P[n]) for n in range(1, ROWS + 1)]
MAXI = max(J[1:]) + 8
F = [isqrt(8 * 9 ** i) for i in range(MAXI + 1)]
trit = [F[i + 1] - 3 * F[i] for i in range(MAXI)]

fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)


# --- Algebraic identities -------------------------------------------------
for n in range(1, ROWS + 1):
    check(p[n] ** 2 - 2 * q[n] ** 2 == (-1) ** n, f"norm {n}")
    check(A[n] ** 2 == 8 * P[n] ** 2 + 1, f"A^2 {n}")
    check((P[n] % 2 == 1) == (n % 2 == 1), f"P parity {n}")
    check((P[n] % 3 != 0) == (n % 2 == 1), f"P mod 3 {n}")
for n in range(1, N + 1):
    check(p[2 * n] == A[n] and q[2 * n] == 2 * P[n], f"doubling {n}")
    check(P[2 * n] ** 2 == 32 * P[n] ** 4 + 4 * P[n] ** 2, f"P2n^2 {n}")

# --- Exact floor lemma: floor(s*sqrt8) = s*A/P when s<=A and P does not divide sA
floor_tests = 0
FLOOR_ROWS = min(ROWS, 402)
for m in range(2, FLOOR_ROWS + 1):
    for i in range(0, MAXI + 1):
        s = 3 ** i
        if s > A[m]:
            break
        if (s * A[m]) % P[m] == 0:
            continue
        floor_tests += 1
        check(F[i] == (s * A[m]) // P[m], f"floor lemma m={m} i={i}")
        if m % 2 == 1:
            r = (s * A[m]) % P[m]
            check(F[i] % 2 == (1 + r) % 2, f"odd parity m={m} i={i}")

# negative control: parity formula on even rows (P even)
even_fail = even_tot = 0
for m in range(2, FLOOR_ROWS + 1, 2):
    for i in range(0, J[m] + 1):
        s = 3 ** i
        r = (s * A[m]) % P[m]
        if r == 0:
            continue
        even_tot += 1
        even_fail += F[i] % 2 != (1 + r) % 2

# --- Odd base rows n and their doubles ---------------------------------------
dens = {1: 0, 2: 0, 3: 0}
dis = {1: 0, 2: 0, 3: 0}
exc222 = 0        # single-modulus prediction at c' wrong (one-sided)
exc222_bad = 0    # exception not of 22x type -> would falsify the claim
wrongk_hits = 0
phase_fail_n = phase_fail_2n = 0
phase_fail_n_not000 = phase_fail_2n_not_high = 0
odd_rows = 0
first_dis = {}
for n in range(3, N + 1, 2):
    odd_rows += 1
    j1, j2 = J[n], J[2 * n]
    k = j2 - 2 * j1
    check(k in (1, 2, 3), f"k range {n}")
    X = 32 * P[n] ** 4 + 4 * P[n] ** 2
    check(3 ** (4 * j1 + 2 * k) <= X < 3 ** (4 * j1 + 2 * k + 2), f"update criterion {n}")
    dens[k] += 1
    c, c2 = j1 - 3, j2 - 3
    check(c2 == 2 * c + k + 3, f"cut update {n}")
    M = P[n]
    R1 = (3 ** c * A[n]) % M
    R2 = (3 ** c2 * A[n]) % M
    check(F[c] % 2 == (1 + R1) % 2, f"exact parity at c, n={n}")
    check(R2 == (3 ** (k + 3) * A[n] * R1 * R1) % M, f"quadratic update {n}")
    for kk in (1, 2, 3):
        if kk != k and R2 == (3 ** (kk + 3) * A[n] * R1 * R1) % M:
            wrongk_hits += 1
    # single-modulus prediction at c'
    G = (3 ** c2 * A[n]) // M
    check(G - F[c2] in (0, 1), f"one-sided {n}")
    if G != F[c2]:
        exc222 += 1
        # exception => fract(3^c' 2sqrt2) > 1 - eta', check digits c'+1,c'+2 are 2 and c'+3 >= 1
        if not (trit[c2] == 2 and trit[c2 + 1] == 2 and trit[c2 + 2] >= 1):
            exc222_bad += 1
    # exact recovery at c' from the odd row 2n-1
    m = 2 * n - 1
    check(3 ** c2 <= P[m] and P[m] % 2 == 1 and P[m] % 3 != 0, f"row 2n-1 admissible {n}")
    Rm = (3 ** c2 * A[m]) % P[m]
    check(F[c2] % 2 == (1 + Rm) % 2, f"exact parity at c' via 2n-1, n={n}")
    # Phase-72 first-order phases: phase_n = 3^c p_n mod q_n over q_n (q_n odd, 3 nmid q_n)
    check(q[n] % 2 == 1 and q[n] % 3 != 0, f"q odd/coprime {n}")
    ph = (3 ** c * p[n]) % q[n]
    pred = (2 * ph) // q[n]
    s = 3 ** c
    if pred != F[c] % 2:
        phase_fail_n += 1
        check(R1 < s, f"phase failure criterion n={n}")
        if not (trit[c] == 0 and trit[c + 1] == 0 and trit[c + 2] == 0):
            phase_fail_n_not000 += 1
    else:
        check(not (R1 < s), f"phase non-failure criterion n={n}")
    # doubled row: modulus q_{2n} = 2 P_n (odd part coprime to 3)
    ph2 = (3 ** c2 * p[2 * n]) % q[2 * n]
    pred2 = (2 * ph2) // q[2 * n]
    check(pred2 == (1 + R2) % 2, f"doubled phase = 1+R2, n={n}")
    if pred2 != F[c2] % 2:
        phase_fail_2n += 1
    # parity disagreement => a 1 in [c, c')
    if F[c] % 2 != F[c2] % 2:
        dis[k] += 1
        first_dis.setdefault(k, n)
        check(any(trit[i] == 1 for i in range(c, c2)), f"flip witness {n}")
    # converse direction of flip: number of 1s in [c,c') has parity of disagreement
    ones = sum(1 for i in range(c, c2) if trit[i] == 1)
    check((ones % 2 == 1) == (F[c] % 2 != F[c2] % 2), f"ones parity {n}")

# --- Negative control: residue-level density of the parity flip for a fixed modulus
small = []
for n in (3, 5, 7, 9):
    M = P[n]
    k = J[2 * n] - 2 * J[n]
    flips = tot = 0
    for x in range(M):
        from math import gcd
        if gcd(x, M) != 1:
            continue
        tot += 1
        y = (3 ** (k + 3) * A[n] * x * x) % M
        flips += (x % 2) != (y % 2)
    small.append((n, M, k, flips, tot))

print("N_odd_base_max", N, "odd_rows", odd_rows)
print("identity_and_criterion_failures", len(fails))
for f in fails[:10]:
    print("  FAIL", f)
print("floor_lemma_tests", floor_tests, "rows<=", FLOOR_ROWS)
print("even_row_parity_control fail/total", even_fail, even_tot)
print("S_k counts among odd rows", dens)
print("parity disagreements by k", dis, "first", first_dis)
print("single_modulus_222_exceptions", exc222, "bad", exc222_bad)
print("wrong_k_coincidences", wrongk_hits)
print("phase_fail_n", phase_fail_n, "not_000", phase_fail_n_not000, "phase_fail_2n", phase_fail_2n)
print("fixed_modulus_flip_density (n,M,k,flips,units)", small)

if fails:
    raise SystemExit(1)
