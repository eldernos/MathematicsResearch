#!/usr/bin/env python3
"""Phase 84 D: exact checks for the initialized ternary Stoneham note.

Only integers and exact fractions are used.  Every check raises SystemExit
on failure, so the script behaves identically under ``python -O``.
"""
from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb


def check(test, label):
    if not test:
        raise SystemExit("FAILED: " + label)


def floor_log3(x):
    """Largest e >= 0 with 3**e <= x, for an integer x >= 1."""
    lo, hi = 0, x.bit_length() + 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if 3**mid <= x:
            lo = mid
        else:
            hi = mid
    return lo


def center(x, m):
    return (x + m // 2) % m - m // 2


def bal_weight(b):
    """Number of nonzero digits of b in balanced ternary."""
    w = 0
    while b:
        d = center(b, 3)
        b = (b - d) // 3
        w += d != 0
    return w


def nearest(num, den):
    """Nearest integer to num/den for den > 0 (ties never occur here)."""
    return (2 * num + den) // (2 * den)


# ---------------------------------------------------------------- set-up --
TOP = 10
Q = {i: 2**(3**i) for i in range(1, TOP + 1)}
r = {i: i + floor_log3(Q[i]) for i in Q}
L = {i: r[i + 1] - r[i] for i in range(1, TOP)}
m = {i: r[i] - i for i in Q}            # start exponent of section i
CAP = {i: L[i] // 64 for i in L}

for i in L:
    check(3**r[i] <= 3**i * Q[i] < 3**(r[i] + 1), "floor cut")
    check(Q[i]**2 < 3**L[i] < 9 * Q[i]**2, "Q^2 < 3^L < 9 Q^2")
    check(r[i] >= i, "nonnegative start exponent")


def orbit(q, steps, start, cap=None):
    """Centered x3 orbit of start modulo q.

    Returns (code, weight, end, zero_prefix).  With cap given, stop as soon
    as the weight exceeds cap and return weight cap+1 (code and end are then
    None)."""
    y = center(start, q)
    code = w = 0
    zeros = None
    for j in range(steps):
        nxt = center(3 * y, q)
        d = (3 * y - nxt) // q
        if d and zeros is None:
            zeros = j
        code = 3 * code + d
        w += d != 0
        y = nxt
        if cap is not None and w > cap:
            return None, cap + 1, None, zeros
    if zeros is None:
        zeros = steps
    return code, w, y, zeros


# --------------------------------------------- 1. the initialized sections --
A, R, START, CODE, W, END = {}, {}, {}, {}, {}, {}
total = Fraction(0)
for i in range(1, TOP):
    A[i] = 1 if i == 1 else 1 + 3 * Q[i - 1]**2 * A[i - 1]
    total += Fraction(1, 3**i * Q[i])
    check(total == Fraction(A[i], 3**i * Q[i]), "numerator recursion")
    check(A[i] % 8 == 1, "numerator class modulo eight")
    R[i] = pow(3, m[i], Q[i]) * A[i] % Q[i]
    check(Fraction(R[i], Q[i]) == (3**r[i] * total) % 1, "prescribed phase")
    START[i] = center(R[i], Q[i])
    CODE[i], W[i], END[i], _ = orbit(Q[i], L[i], R[i])
    check(3**L[i] * START[i] == Q[i] * CODE[i] + END[i], "section code")
    check(2 * abs(CODE[i]) < 3**L[i] and bal_weight(CODE[i]) == W[i],
          "balanced section word")
    # 3-adic (backward) form of the same word.
    t3 = 3**L[i]
    check(CODE[i] == center(-END[i] * pow(Q[i], -1, t3), t3),
          "3-adic backward code")
print("lengths", *[L[i] for i in L])
print("weights", *[W[i] for i in L])
print("caps floor(L/64)", *[CAP[i] for i in L])

# centered seam carries versus ordinary concatenation carries
Z, KAPPA = {}, {}
for i in range(1, TOP - 1):
    lift = Q[i]**2 * END[i] + 3**m[i + 1]
    z = (lift - START[i + 1]) // Q[i + 1]
    check(lift - z * Q[i + 1] == START[i + 1] and z in (0, 1), "seam carry")
    Z[i] = z
    M_i = r[i + 1] - i
    kappa = (3**m[i + 1] * A[i + 1]) // Q[i + 1] - (3**M_i * A[i]) // Q[i]
    check(kappa in (0, 1), "ordinary carry range")
    check(kappa == int((END[i] % Q[i]) * Q[i]**2 + 3**m[i + 1] >= Q[i + 1]),
          "ordinary carry formula")
    KAPPA[i] = kappa
diff = [i for i in Z if Z[i] != KAPPA[i]]
check(diff, "a centered carry differs from the ordinary carry")
print("centered carries z", *Z.values())
print("ordinary carries kappa", *KAPPA.values())
print("levels with z != kappa", *diff)

# double-section code identity and the carry cost
shifts = []
for i in range(1, TOP - 1):
    lam2 = L[i] + L[i + 1]
    y2 = center(pow(3, r[i] - i - 1, Q[i + 1]) * A[i + 1], Q[i + 1])
    B2 = nearest(3**lam2 * y2, Q[i + 1])
    check(2 * abs(B2) < 3**lam2, "double code range")
    check(B2 == 3**L[i + 1] * (CODE[i] + Z[i]) + CODE[i + 1],
          "double code = shifted (B_i + z_i) + B_{i+1}")
    hi = bal_weight(CODE[i] + Z[i])
    check(bal_weight(B2) == hi + W[i + 1], "double code weight split")
    check(abs(hi - W[i]) <= 1, "carry costs at most one")
    shifts.append(hi - W[i])
print("double-code weight shifts wt(B_i+z_i)-W_i", *shifts)
lip = Counter()
half = (3**9 - 1) // 2
for b in range(-half, half):
    d = bal_weight(b + 1) - bal_weight(b)
    check(abs(d) == 1, "balanced weight changes by exactly one")
    check(bal_weight(b) % 2 == b % 2, "balanced weight parity")
    lip[d] += 1
print(f"weight step on {2 * half} integers: -1 x {lip[-1]}, +1 x {lip[1]}")

# -------------------------------------------------- 2. hostile controls --
print("control: shifted starts (t=0) and depth-t free antecedents")
for k in range(5, TOP):
    n = 3**k
    check(R[k] % 8 in (1, 3), "true start in the cycle of 3")
    check(pow(3, 2**(n - 3), Q[k]) != 1 and pow(3, 2**(n - 2), Q[k]) == 1,
          "order of 3 modulo Q_k")
    row = []
    for t in (0, 1, 2):
        mod = 8 if t == 0 else 8 * Q[k] // Q[k - t]
        u = R[k] % mod
        check(u % 8 == R[k] % 8, "same class modulo eight")
        _, wu, _, z0 = orbit(Q[k], L[k], u)
        bound = floor_log3(Q[k]) - 3 if t == 0 else floor_log3(Q[k - t]) - 4
        check(z0 >= bound, "zero prefix of the shifted start")
        check(wu > CAP[k], "complete section of the shifted start is heavy")
        row.append(f"t={t}:zeros={z0},W={wu}")
    print(f"  k={k} L={L[k]} actual W={W[k]}", *row)
# the depth-t family is exactly R_k + (8 Q_k/Q_{k-t}) Z, checked by
# perturbing an earlier numerator and replaying every later update
for k, t in ((4, 1), (5, 1), (5, 2), (6, 2), (6, 3)):
    for v in (1, 2, 5, 11):
        a = A[k - t] + 8 * v
        for j in range(k - t, k):
            a = 1 + 3 * Q[j]**2 * a
        new = pow(3, m[k], Q[k]) * a % Q[k]
        step = 8 * v * pow(3, r[k] - k + t, Q[k]) * (Q[k] // Q[k - t])
        check((new - R[k] - step) % Q[k] == 0, "depth-t perturbation")
print("control: depth-t perturbation identity on 5 (k,t) pairs x 4 values")


def grid_lists(k, i, cap, actual):
    """Phase 83 F1 inverse test on the grid A_{k-1} = 1+8v, independently
    re-implemented.  Returns the set of v recovered at >= need offsets."""
    G = Q[k - 1] // 8
    s = floor_log3(G) + 1
    T, N = 3**s, Q[i]
    U = N // G
    t = L[i] // s
    w = cap // t
    need = t - cap // (w + 1)
    check(T // 3 < G < T and need >= 1, "block parameters")
    base = 1                                 # A^0 path with A^0_{k-1} = 1
    for j in range(k - 1, i):
        base = 1 + 3 * Q[j]**2 * base
    words = [sum(e * 3**p for e, p in zip(signs, places))
             for size in range(w + 1)
             for places in combinations(range(s), size)
             for signs in product((-1, 1), repeat=size)]
    hits = Counter()
    for a in range(0, t * s, s):
        f = pow(3, r[i] + a - i, N) * base % N
        gamma = pow(3, r[i] + a - k + 1, G)
        ginv = pow(gamma, -1, G)
        TU = T * U
        found = set()
        for c in words:
            D = N * c - T * f
            h = nearest(D, TU)
            if 2 * abs(D - h * TU) < N:
                found.add(h * ginv % G)
        y = center(pow(3, a, N) * R[i], N)
        c_true = nearest(T * y, N)
        D = N * c_true - T * f
        h = nearest(D, TU)
        check(2 * abs(D - h * TU) < N and h * ginv % G == actual,
              "true block decodes to the prescribed antecedent")
        check((actual in found) == (bal_weight(c_true) <= w),
              "membership of the true block")
        hits.update(found)
    return {v for v, c in hits.items() if c >= need}, (s, t, w, need)


print("control: Phase 83 F1 lists, independent implementation")
for k in range(3, 7):
    actual = (A[k - 1] % Q[k - 1] - 1) // 8
    check(1 + 8 * actual == A[k - 1] % Q[k - 1], "prescribed antecedent")
    pools = []
    for i in (k, k + 1):
        pool, data = grid_lists(k, i, CAP[i], actual)
        pools.append(pool)
        print(f"  k={k} i={i} (s,t,w,need)={data} survivors={len(pool)}")
    check(not (pools[0] & pools[1]), "true-cap intersection empty")
k = 3
vstar = (A[2] - 1) // 8
check(vstar == 24, "initialized seed at k=3")
relaxed = [grid_lists(3, i, W[i], vstar)[0] for i in (3, 4)]
joint = relaxed[0] & relaxed[1]
check(vstar in joint and len(joint) == 64, "relaxed-cap survivor")
pairs = {}
for v in range(64):
    a3 = 1 + 3 * Q[2]**2 * (1 + 8 * v)
    a4 = 1 + 3 * Q[3]**2 * a3
    pairs[v] = (orbit(Q[3], L[3], pow(3, m[3], Q[3]) * a3)[1],
                orbit(Q[4], L[4], pow(3, m[4], Q[4]) * a4)[1])
check(pairs[vstar] == (W[3], W[4]), "seed weights on the grid")
dominated = [v for v in pairs if pairs[v][0] <= W[3] and pairs[v][1] <= W[4]]
check(len(dominated) == 15 and vstar in dominated, "full-cap hits")
ratio = {v: max(Fraction(pairs[v][0], L[3]), Fraction(pairs[v][1], L[4]))
         for v in pairs}
rank = 1 + sum(ratio[v] < ratio[vstar] for v in pairs)
best = min(pairs, key=lambda v: (ratio[v], v))
print(f"  relaxed caps ({W[3]},{W[4]}): seed v*={vstar} kept, joint={len(joint)}"
      f", full-weight hits={len(dominated)}")
print(f"  seed rank by two-level max ratio: {rank} of 64; lightest v={best} "
      f"weights={pairs[best]} ratio={ratio[best]}")

# ------------------------------- 3. the numerator-free coset criterion --


def coset_pred(k, B):
    """Return e' if |Q_k B - 3^M - 3^L Q_{k-1}^2 e'| < Q_k/2, else None."""
    M = m[k] + L[k]
    mod = 3**L[k] * Q[k - 1]**2
    num = Q[k] * B - 3**M
    e = nearest(num, mod)
    return e if 2 * abs(num - e * mod) < Q[k] else None


def coset_start(k, e):
    return (3**m[k] + Q[k - 1]**2 * e) % Q[k]


def words(length, wmax):
    for size in range(wmax + 1):
        for places in combinations(range(length), size):
            for signs in product((-1, 1), repeat=size):
                yield sum(e * 3**p for e, p in zip(signs, places))


for k in range(2, TOP):
    check(END[k - 1] % Q[k - 1] ==
          pow(3, m[k] + 1, Q[k - 1]) * A[k - 1] % Q[k - 1],
          "actual seed coordinate e = 3^(m_k+1) A_{k-1}")
print("coset criterion: equivalence on full cosets")
for k, wmax in ((2, 6), (3, 3)):
    G = Q[k - 1]
    code_of, weight_of = {}, {}
    for e in range(G):
        c, w, _, _ = orbit(Q[k], L[k], coset_start(k, e))
        code_of[e], weight_of[e] = c, w
        ep = coset_pred(k, c)
        check(ep is not None and ep % G == e, "code satisfies the criterion")
    check(len(set(code_of.values())) == G, "distinct coset codes")
    decoded = {}
    for B in words(L[k], wmax):
        ep = coset_pred(k, B)
        if ep is not None:
            check(code_of[ep % G] == B, "criterion recovers the true code")
            decoded[ep % G] = B
    light = {e for e in range(G) if weight_of[e] <= wmax}
    check(set(decoded) == light, "light set equals decoded set")
    lo = min(range(G), key=lambda e: (weight_of[e], e))
    ek = END[k - 1] % G
    check(weight_of[ek] == W[k], "actual seed on the coset")
    print(f"  k={k} coset size={G} words<= {wmax} light={len(light)} "
          f"min W={weight_of[lo]} at e={lo}; actual e={ek} W={W[k]}")


def block_candidates(k, cap):
    """Full-coset block decoding for section k: every coset point with
    W_k <= cap is returned (pigeonhole over t disjoint blocks)."""
    G = Q[k - 1]
    s = floor_log3(G) + 1
    T, N = 3**s, Q[k]
    U = N // G
    t = L[k] // s
    w = cap // t
    need = t - cap // (w + 1)
    check(T // 3 < G < T and need >= 1, "coset block parameters")
    ws = list(words(s, w))
    hits = Counter()
    ek = END[k - 1] % G
    for a in range(0, t * s, s):
        f = pow(3, m[k] + a, N)
        gamma = pow(3, a, G)
        ginv = pow(gamma, -1, G)
        TU = T * U
        found = set()
        for c in ws:
            D = N * c - T * f
            h = nearest(D, TU)
            if 2 * abs(D - h * TU) < N:
                found.add(h * ginv % G)
        y = center(pow(3, a, N) * R[k], N)
        D = N * nearest(T * y, N) - T * f
        h = nearest(D, TU)
        check(2 * abs(D - h * TU) < N and h * ginv % G == ek,
              "actual block decodes to the actual end remainder")
        hits.update(found)
    return [e for e, c in hits.items() if c >= need], (s, t, w, need)


print("coset criterion: certificates at caps floor(L_k/64) on full cosets")
for k in (2, 3):
    check(CAP[k] == 0 and coset_pred(k, 0) is None, "zero word excluded")
    print(f"  k={k} cap=0 no light point")
k = 4
check(CAP[4] == 1, "cap at k=4")
check(all(coset_pred(4, B) is None for B in words(L[4], 1)),
      "k=4 weight<=1 words")
cand, data = block_candidates(4, 1)
ws4 = sorted(orbit(Q[4], L[4], coset_start(4, e))[1] for e in cand)
check(all(x > 1 for x in ws4), "k=4 block certificate")
print(f"  k=4 cap=1 words={2 * L[4] + 1} no hit; blocks {data} candidates="
      f"{len(cand)} min W={ws4[0] if ws4 else '-'}")
# k=5: meet in the middle over two halves of weight <= 2, then blocks
k = 5
check(CAP[5] == 4, "cap at k=5")
modM = 3**L[5] * Q[4]**2
halves = list(words(L[5], 2))
vals = sorted((Q[5] * b % modM, b) for b in halves)
keys = [v for v, _ in vals]
target = 3**(m[5] + L[5]) % modM
hits5 = set()
for b2 in halves:
    c = (target - Q[5] * b2) % modM
    lo_v, hi_v = c - Q[5] // 2, c + Q[5] // 2
    spans = [(lo_v, hi_v)]
    if lo_v < 0:
        spans = [(0, hi_v), (lo_v + modM, modM - 1)]
    elif hi_v >= modM:
        spans = [(lo_v, modM - 1), (0, hi_v - modM)]
    for a, b in spans:
        for idx in range(bisect_left(keys, a), bisect_right(keys, b)):
            B = center(vals[idx][1] + b2, 3**L[5])
            if coset_pred(5, B) is not None:
                hits5.add(B)
light5 = [B for B in hits5 if bal_weight(B) <= 4]
check(not light5, "k=5 meet-in-the-middle certificate")
cand, data = block_candidates(5, 4)
ws5 = sorted(orbit(Q[5], L[5], coset_start(5, e))[1] for e in cand)
check(all(x > 4 for x in ws5), "k=5 block certificate")
print(f"  k=5 cap=4 halves={len(halves)} criterion hits={len(hits5)} light=0;"
      f" blocks {data} candidates={len(cand)} min W={ws5[0] if ws5 else '-'}")
k = 6
check(CAP[6] == 14, "cap at k=6")
cand, data = block_candidates(6, 14)
probe = 60
ws6 = [orbit(Q[6], L[6], coset_start(6, e), cap=probe)[1] for e in cand]
check(all(x > 14 for x in ws6), "k=6 block certificate")
check(min(ws6) > probe, "k=6 candidates heavier than the probe")
print(f"  k=6 cap=14 blocks {data} candidates={len(cand)} every candidate "
      f"W>{probe}; every coset point has W>=15")

print("coset criterion: weight <= 1 excluded at every tested level")
for k in range(2, 9):
    check(all(coset_pred(k, B) is None for B in words(L[k], 1)),
          "weight <= 1 on the full coset")
print("  k=2..8 checked;", "2L+1 words each")

# ---------------------------------------- 4. the discrete-logarithm form --
PREC = 3**7 + 8
mod2 = 2**(PREC + 3)
log9 = 0
j = 1
while 3 * j - ((j & -j).bit_length() - 1) < PREC + 3 + 8:
    v = (j & -j).bit_length() - 1
    term = 2**(3 * j - v) * pow(j >> v, -1, mod2)
    log9 = (log9 + (term if j % 2 else -term)) % mod2
    j += 1
check(log9 % 8 == 0, "v_2(log 9) >= 3")
lam = (log9 // 8) % 2**PREC
check(lam % 2 == 1, "lambda is a unit")
print("lambda = Log(9)/8 (2-adic) mod 2^16 =", lam % 2**16)
U_ = {}
for i in range(1, 8):
    n = 3**i
    linv = pow(lam, -1, Q[i])
    u = 3 * linv * A[i] % Q[i]
    U_[i + 1] = u
    b = (Q[i]**2 // 8) * u
    check(pow(9, b, Q[i + 1]) == A[i + 1] % Q[i + 1],
          "A_{i+1} = 9^((Q_i^2/8) 3 A_i/lambda)")
    Pi = m[i + 1] + 2 * b
    check(pow(3, Pi, Q[i + 1]) == R[i + 1], "section start is 3^Pi")
    if i >= 2:
        check(u == (3 * linv + 3 * 2**(2 * 3**(i - 1)) * U_[i]) % Q[i],
              "affine position recurrence")
    tests = range(Q[i]) if i <= 2 else [(7919 * x * x + 104729 * x + 1) %
                                        Q[i] for x in range(64)]
    images = set()
    for e in tests:
        ue = linv * pow(3, -m[i + 1], Q[i]) * e % Q[i]
        images.add(ue)
        check(pow(3, m[i + 1] + (Q[i]**2 // 4) * ue, Q[i + 1]) ==
              coset_start(i + 1, e), "coset = progression of positions")
    if i <= 2:
        check(len(images) == Q[i], "position map is a bijection")
print("discrete-log identities checked for sections 2..8")

# ------------------------------------------- 5. counting is not emptiness --
print("uniform-model exponents (heuristic only)")
for k in range(4, TOP):
    S = sum(comb(L[k], j) * 2**j for j in range(CAP[k] + 1))
    gap = floor_log3(3**L[k] // (S * Q[k - 1]))
    print(f"  k={k} log3(#sparse words)>={floor_log3(S)} "
          f"log3(coset)>={floor_log3(Q[k - 1])} log3(1/expected)>={gap}")
    check(S > 1 and gap > 0, "counting bound exceeds one, model mean below one")
print("all checks passed")
