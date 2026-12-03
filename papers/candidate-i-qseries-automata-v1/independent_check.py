"""Independent exact cross-check of the headline examples of the Candidate I manuscript.
Uses only integers and Fractions. Does not import the Phase 41 verifiers."""
from fractions import Fraction as F
from itertools import product
from math import gcd

# ---------- 1. brute-force digits of phi(-2^-M) * a/(2^M-1) ----------
def digits_phi(M, a, nbits, extra=64):
    d = (1 << M) - 1
    K = nbits + extra
    # Y = a/d * (1 + 2 sum (-1)^n 2^{-M n^2}); scale by 2^K, truncate sums at M n^2 <= K+M
    S = 1 << K  # n=0 term: 1 * 2^K
    n = 1
    while M * n * n <= K + M:
        S += 2 * (-1) ** n * ((1 << K) >> (M * n * n)) if M * n * n <= K else 0
        n += 1
    # a*S/d then fractional part
    num = a * S
    val = num // d  # floor(2^K * Y)
    frac = val % (1 << K)
    bits = bin(frac)[2:].zfill(K)[:nbits]
    return bits

def word_freq(bits, L):
    cnt = {}
    for i in range(len(bits) - L + 1):
        w = bits[i:i + L]
        cnt[w] = cnt.get(w, 0) + 1
    tot = len(bits) - L + 1
    return {w: F(c, tot) for w, c in sorted(cnt.items())}, tot

for (M, a, label) in [(4, 3, "phi(-2^-4)/5"), (4, 1, "phi(-2^-4)/15")]:
    d = (1 << M) - 1
    g = gcd(a, d)
    bits = digits_phi(M, a, 200000)
    print(label)
    for L in (1, 2, 3, 4):
        fr, tot = word_freq(bits, L)
        mx = max(abs(float(fr.get(format(w, '0%db' % L), 0)) - 2.0 ** -L) for w in range(2 ** L))
        # Edge-noise filter 5e-3 (not 1e-3): at each of the ~223 jumps 4n^2 <= 200000 of phi(-2^-4)/5 the digit
        # window crosses a transition, so words such as 010 and 101 occur ~223/200000 ~ 1.1e-3 of the time even
        # though their limiting frequency is 0. A filter of 1e-3 would miss them.
        zero = [format(w, '0%db' % L) for w in range(2 ** L) if format(w, '0%db' % L) not in fr or float(fr[format(w, '0%db' % L)]) < 5e-3]
        print("  L=%d max|f-2^-L|=%.5f  near-zero words: %s" % (L, mx, zero))

# ---------- 2. exact limit law via sites, joint 5/9 and 9/16 ----------
def gen_pent_exps(count):
    ex = []
    n = 0
    while len(ex) < count:
        if n == 0:
            ex.append((0, n, '+'))
        else:
            ex.append((n * (3 * n - 1) // 2, n, '-'))
            ex.append((n * (3 * n + 1) // 2, n, '+'))
        n += 1
    return ex[:count]

def sign_E(n, br):   # Euler: both branches (-1)^n
    return (-1) ** n
def sign_V(n, br):   # V = sum (-1)^n q^{P+} - sum (-1)^n q^{P-}
    return (-1) ** n if br == '+' else -(-1) ** n
def sign_U(n, br):   # U = sum q^{P+} - sum q^{P-}
    return 1 if br == '+' else -1

def joint_law(coefA, coefB, derivA, derivB, b, dA, dB, rows=240):
    """both series on the pentagonal exponent grid. Returns dict (siteA,siteB)->weight and the grids."""
    ex = gen_pent_exps(2 * rows + 2)
    oA = 1
    while pow(b, oA, dA) != 1 % dA: oA += 1
    oB = 1
    while pow(b, oB, dB) != 1 % dB: oB += 1
    O = oA * oB // gcd(oA, oB)
    inv = lambda x, m: pow(x, -1, m) if m > 1 else 0
    HA = HB = 0
    records = []
    for j in range(len(ex) - 1):
        e, n, br = ex[j]
        cA = coefA(n, br) * (e if derivA else 1)
        cB = coefB(n, br) * (e if derivB else 1)
        HA = (HA + cA * (inv(b, dA) ** e if dA > 1 else 0)) % dA if dA > 1 else 0
        HB = (HB + cB * (inv(b, dB) ** e if dB > 1 else 0)) % dB if dB > 1 else 0
        e2, n2, br2 = ex[j + 1]
        sA = coefA(n2, br2) * (e2 if derivA else 1)
        sB = coefB(n2, br2) * (e2 if derivB else 1)
        gap = e2 - e
        records.append((HA, HB, 1 if sA > 0 else -1, 1 if sB > 0 else -1, n, gap))
    return records, O

def sites_joint(records, O, b, dA, dB, rowlo, rowhi):
    W = {}
    tot = 0
    for (HA, HB, sA, sB, n, gap) in records:
        if not (rowlo <= n < rowhi): continue
        for u in range(O):
            va = (pow(b, u, dA) * HA) % dA if dA > 1 else 0
            vb = (pow(b, u, dB) * HB) % dB if dB > 1 else 0
            siteA = dA if (va == 0 and sA < 0) else va
            siteB = dB if (vb == 0 and sB < 0) else vb
            # weight: gap grows linearly in n; use gap normalised by n for exact limit shares
            w = F(gap, 1)
            W[(siteA, siteB)] = W.get((siteA, siteB), 0) + w
            tot += w
    return {k: v / tot for k, v in W.items()}

def rect_disc(W, dA, dB):
    best = F(0)
    for a in range(dA + 1):
        for z in range(a, dA + 1):
            for c in range(dB + 1):
                for e in range(c, dB + 1):
                    closed = sum(v for (i, j), v in W.items() if a <= i <= z and c <= j <= e)
                    opened = sum(v for (i, j), v in W.items() if a < i < z and c < j < e)
                    area = F((z - a) * (e - c), dA * dB)
                    best = max(best, closed - area, area - opened)
    return best

# 5/9 pair: (D E / 3, V / 3) at q = 1/2. Use many rows; row weights approach linear shares, so
# normalise with n-scaled gaps: weight = gap / n  (gaps are 2n+1 or n+1 ~ 2n, n).
b = 2
recs, O = joint_law(sign_E, sign_V, True, False, b, 3, 3, rows=240)
# use a window of rows covering several full closing periods (12 rows) and weight gap/n -> 2 or 1 asymptotically
recs2 = [(HA, HB, sA, sB, n, F(2) if gap == 2 * n + 1 else F(1)) for (HA, HB, sA, sB, n, gap) in recs if n >= 8]
# periodic window: rows 24..71 (4 periods of 12)
W = sites_joint([(HA, HB, sA, sB, n, g) for (HA, HB, sA, sB, n, g) in recs2], O, b, 3, 3, 24, 72)
print("DE/3 , V/3 joint site grid x72:")
for i in range(4):
    print("  ", [int(W.get((i, j), 0) * 72) if (W.get((i, j), 0) * 72).denominator == 1 else float(W.get((i, j), 0) * 72) for j in range(4)])
print("rect discrepancy", rect_disc(W, 3, 3))

# 9/16 pair: (Psi(q^3,q)/3 , U/3) at q=1/2.  Triangular side: separate row system, product-given-clock law.
def tri_law(b, d, rows=48):
    inv = pow(b, -1, d)
    H = 0
    recs = []
    for r in range(rows):
        t = r * (r + 1) // 2
        H = (H + (-1) ** r * pow(inv, t, d)) % d
        sgn = (-1) ** (r + 1)
        recs.append((r, H, sgn))
    return recs
def single_law(recs, b, d, o, rowlo, rowhi, weight):
    W = {}; tot = 0
    for (r, H, sgn, *rest) in recs:
        if not (rowlo <= r < rowhi): continue
        for u in range(o):
            v = (pow(b, u, d) * H) % d
            site = d if (v == 0 and sgn < 0) else v
            w = weight(r, *rest)
            W[site] = W.get(site, 0) + F(w)
            tot += w
    return {k: v / tot for k, v in W.items()}
o3 = 2
lawT = {}
for u in range(2):
    lawT[u] = single_law(tri_law(2, 3), 2, 3, o3, 12, 36, lambda r: 1)  # period 4 rows; windows 24 rows
# conditional on clock u
def cond_law_tri(u):
    W = {}; tot = 0
    for (r, H, sgn) in tri_law(2, 3, 60):
        if not (24 <= r < 48): continue
        v = (pow(2, u, 3) * H) % 3
        site = 3 if (v == 0 and sgn < 0) else v
        W[site] = W.get(site, 0) + 1; tot += 1
    return {k: F(v, tot) for k, v in W.items()}
def cond_law_pent(u):
    ex = gen_pent_exps(2 * 80 + 2)
    inv = pow(2, -1, 3)
    H = 0; W = {}; tot = F(0)
    for j in range(len(ex) - 1):
        e, n, br = ex[j]
        H = (H + sign_U(n, br) * pow(inv, e, 3)) % 3
        e2, n2, br2 = ex[j + 1]
        sgn = sign_U(n2, br2)
        gap = e2 - e
        if not (24 <= n < 48): continue
        v = (pow(2, u, 3) * H) % 3
        site = 3 if (v == 0 and sgn < 0) else v
        w = F(2) if gap == 2 * n + 1 else F(1)
        W[site] = W.get(site, 0) + w; tot += w
    return {k: v / tot for k, v in W.items()}
J = {}
for u in range(2):
    A = cond_law_tri(u); B = cond_law_pent(u)
    for i, x in A.items():
        for j, y in B.items():
            J[(i, j)] = J.get((i, j), 0) + x * y / 2
print("triangular marginal clock0:", {k: str(v) for k, v in cond_law_tri(0).items()}, "pentagonal clock0:", {k: str(v) for k, v in cond_law_pent(0).items()})
# binary pair masses: word of site s at length 1: 1 if s>= 3/2 i.e. floor(2*s/3) with s=3 -> 1
bit = lambda s, d: min(1, (2 * s) // d)
pm = {}
for (i, j), w in J.items():
    pm[(bit(i, 3), bit(j, 3))] = pm.get((bit(i, 3), bit(j, 3)), 0) + w
print("binary joint pair masses 00,01,10,11:", [str(pm.get(k, 0)) for k in product((0, 1), repeat=2)])
print("rect discrepancy (9/16 expected):", rect_disc(J, 3, 3))

# ---------- 3. extreme interval discrepancy from site weights, and sharp-denominator brute force ----------
def arc_disc(w, d):
    best=F(0)
    for i in range(d):
        for h in range(1,d+1):
            m=sum(w[(i+j)%d] for j in range(h))
            best=max(best,m-F(h-1,d))
    return best
# order3 d=15 :
w=[F(0)]*15
for s in (1,2,4,7,8,11,13,14): w[s]=F(1,8)
print("phi(-2^-4)/15 D =",arc_disc(w,15))
w=[F(0)]*5
for s in (1,2,3,4): w[s]=F(1,4)
print("phi(-2^-4)/5 D =",arc_disc(w,5))
# sharp d=b^k-1
for b,k in ((2,2),(2,3),(3,2)):
    d=b**k-1
    w=[F(1,d+1)]*d; w[0]=F(2,d+1)
    print("sharp",b,k,"D=",arc_disc(w,d), F(2,d+1))
# brute force sharp example digits
def sharp_digits(b,k,nd):
    d=b**k-1
    o=k
    K=nd+200
    from math import isqrt
    S=0
    n=0
    while o*n*n<=K:
        c=-d if n%(d+1)==0 else 1
        S+=c*((b**K)//(b**(o*n*n)))  # floor, fine given margin
        n+=1
    val=S//d
    frac=val%(b**K)
    ds=[]
    x=frac
    s=[]
    for i in range(K):
        pass
    # digits via integer division
    digs=[]
    q=b**K
    x=frac
    for i in range(nd):
        q//=b
        digs.append(x//q); x%=q
    return digs
for b,k in ((2,2),(2,3),(3,2)):
    digs=sharp_digits(b,k,40000)
    from collections import Counter
    for L in (k,k+1):
        c=Counter(tuple(digs[i:i+L]) for i in range(len(digs)-L+1))
        tot=len(digs)-L+1
        words=b**L
        zero=sum(1 for v in range(words) if c.get(tuple((v//b**(L-1-j))%b for j in range(L)),0)/tot<2e-3)
        dev=max(abs(c.get(tuple((v//b**(L-1-j))%b for j in range(L)),0)/tot-1/words) for v in range(words))
        print("sharp b=%d k=%d L=%d maxdev=%.4f nearzero_words=%d of %d"%(b,k,L,dev,zero,words))
