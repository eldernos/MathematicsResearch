#!/usr/bin/env python3
"""Phase 68 / G: exact explicit checks on the initialized Pade rows of e and on the
Phase 67 R4 'order / canonical coincidence' reduction.

Run:  python3 -I -B orders.py [TMAX] [TCERT] [DIG] [PRIME_MAX]
      defaults 1200 300 1400 211        (also run with -O; stdout must be byte-identical)

Only exact integers / Fractions are used.  No floating point decides any statement.
Parts
  A  rows: factorial-sum formulas, parity, gcd, determinant, gcd(Q_t,Q_{t+1})=1
  B  certified c_t = Q_t|Q_t e - E_t| : 1/(2t+2) < c_t < 1/(2t+1), and the exact
     identity c_t = 2/(4t+2+Q_{t-1}/Q_t+ rho_t), rho_t = |Q_{t+1}e-E_{t+1}|/|Q_te-E_t|
  C  Pade-unit primes (full-period certificate) up to PRIME_MAX
  D  canonical-coincidence scan, K-independent form  g^2 c_t < 1/b  (positive weight),
     every base 2..30, 1<=t<=TMAX, via the exact test  b^j - b^i == g Q_t, g<=gmax
  E  Canonical.md theorem (i = iota, r = ord) on every earliest witness of e, bases 2,3,6,7,10
  F  boundary check of the E_b(X,K) count that R4 line 244 may undercount
  G  NEW: primitive-prime / unit-prime necessary filter on admissible j, and its measured power
"""
import sys, math
from fractions import Fraction
from math import gcd, isqrt, factorial

def first_exp(b,q):
    lo,hi=0,q.bit_length()+1
    while hi-lo>1:
        m=(lo+hi)//2
        if b**m>q:
            hi=m
        else:
            lo=m
    return hi

TMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 1200
TCERT = int(sys.argv[2]) if len(sys.argv) > 2 else 300
DIG = int(sys.argv[3]) if len(sys.argv) > 3 else 1400
PMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 211

def check(cond, msg):
    if not cond:
        raise SystemExit("FAILED: " + msg)      # not an assert: survives -O

# ---------------------------------------------------------------- A rows
def rows(n):
    P = [1, 3]; Q = [1, 1]
    for k in range(1, n):
        P.append((4 * k + 2) * P[k] + P[k - 1])
        Q.append((4 * k + 2) * Q[k] + Q[k - 1])
    return P, Q

P, Q = rows(max(TMAX, TCERT) + 3)

def partA():
    for k in range(0, 60):
        fs = [Fraction(factorial(2 * k - i), factorial(i) * factorial(k - i)) for i in range(k + 1)]
        check(sum(fs) == P[k], f"P formula k={k}")
        check(sum((-1) ** i * f for i, f in enumerate(fs)) == Q[k], f"Q formula k={k}")
    for k in range(0, TCERT):
        check(P[k] % 2 == 1 and Q[k] % 2 == 1, f"parity {k}")
        check(gcd(P[k], Q[k]) == 1, f"gcd(P,Q) {k}")
        check(P[k + 1] * Q[k] - P[k] * Q[k + 1] == 2 * (-1) ** k, f"det {k}")
        check(gcd(Q[k], Q[k + 1]) == 1, f"gcd(Q_k,Q_k+1) {k}")
    print(f"A ok: formulas k<60; parity, gcd, determinant 2(-1)^k, gcd(Q_k,Q_k+1)=1 for k<{TCERT}")

# ---------------------------------------------------------------- B certified c_t
def e_enclosure(N):
    A = sum(factorial(N) // factorial(k) for k in range(N + 1))
    F = factorial(N)
    return Fraction(A, F), Fraction(A, F) + Fraction(1, F * N)

def partB():
    N = 1
    while factorial(N) < 10 ** 6 * Q[TCERT + 2] ** 2:
        N += 50
    lo, hi = e_enclosure(N)
    cs = []
    for t in range(1, TCERT):
        # sign (-1)^t of Q_t e - E_t, certified
        a, b_ = Q[t] * lo - P[t], Q[t] * hi - P[t]
        s = (-1) ** t
        check((a > 0 and b_ > 0) if s == 1 else (a < 0 and b_ < 0), f"sign t={t}")
        clo, chi = Q[t] * min(abs(a), abs(b_)), Q[t] * max(abs(a), abs(b_))
        check(Fraction(1, 2 * t + 2) < clo and chi < Fraction(1, 2 * t + 1), f"c_t bounds t={t}")
        cs.append((t, clo, chi))
    # exact identity c_t=2/(4t+2+Q_{t-1}/Q_t+rho_t) <=> Q_{t+1}|Q_te-E_t|+Q_t|Q_{t+1}e-E_{t+1}|=2
    for t in range(1, TCERT - 1):
        a1 = abs(Q[t] * lo - P[t]); a2 = abs(Q[t] * hi - P[t])
        b1 = abs(Q[t + 1] * lo - P[t + 1]); b2 = abs(Q[t + 1] * hi - P[t + 1])
        lo_s = Q[t + 1] * min(a1, a2) + Q[t] * min(b1, b2)
        hi_s = Q[t + 1] * max(a1, a2) + Q[t] * max(b1, b2)
        check(lo_s <= 2 <= hi_s and hi_s - lo_s < Fraction(1, 10 ** 6), f"determinant identity t={t}")
    print(f"B ok: 1/(2t+2)<c_t<1/(2t+1) certified 1<=t<{TCERT}; sum identity =2 enclosed for t<{TCERT-1}")
    print("  c_t sample (rounded rational ends): " + "; ".join(
        f"t={t}: floor(1e5*c)={(clo*100000).__floor__()}" for t, clo, _ in cs[:6]))
    return lo, hi

# ---------------------------------------------------------------- C Pade-unit primes
def primes_upto(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b"\0\0"
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]

def has_zero(l):
    """True iff l | Q_t for some t.  State (k mod l, Q_{k-1}, Q_k); pure periodicity of an invertible
    map means one return to the initial state exhausts the sequence."""
    if l == 2:
        return False                      # Q_t odd
    k, a, b = 1, 1, 1                     # (k, Q_{k-1}, Q_k) at k=1 ; Q_0=Q_1=1
    start = (k % l, a, b)
    if b % l == 0 or a % l == 0:
        return True
    while True:
        a, b = b, ((4 * k + 2) * b + a) % l
        k += 1
        if b == 0:
            return True
        if (k % l, a, b) == start:
            return False

PR = primes_upto(PMAX)
NONUNIT = []; UNIT = []
def partC():
    for l in PR:
        (NONUNIT if has_zero(l) else UNIT).append(l)
    print(f"C ok: primes<= {PMAX}: nonunit {NONUNIT}")
    print(f"  Pade-unit (never divide any Q_t, full-period certificate) : {UNIT}")

# ---------------------------------------------------------------- D coincidence scan
def iota(b, t):
    """least i with (b-supported part of Q_t) | b^i"""
    i = 0
    x = Q[t]
    best = 0
    f = b; ps = []
    d = 2
    bb = b
    while d * d <= bb:
        if bb % d == 0:
            ps.append(d)
            while bb % d == 0:
                bb //= d
        d += 1
    if bb > 1:
        ps.append(bb)
    for l in ps:
        beta = 0; bq = b
        while bq % l == 0:
            bq //= l; beta += 1
        v = 0; y = Q[t]
        while y % l == 0:
            y //= l; v += 1
        best = max(best, -(-v // beta))
    return best

def partD(bases, tmax):
    hits = {}
    near = {}
    for b in bases:
        for t in range(1, tmax + 1):
            q = Q[t]
            i = iota(b, t)
            gmax = isqrt((2 * t + 2) // b + 1)         # g^2 < (2t+2)/b  <=>  positive weight possible
            bi = b ** i
            # smallest j with b^j - b^i >= q
            j = max(i + 1, first_exp(b,q))
            while b ** j - bi < q:
                j += 1
            while j > i + 1 and b ** (j - 1) - bi >= q:
                j -= 1
            while True:
                num = b ** j - bi
                if num > gmax * q:
                    break
                if num % q == 0:
                    g = num // q
                    # exact necessary test for weight >=1 : g^2 c_t < 1/b ; c_t > 1/(2t+2)  =>  need g^2 b < 2t+2
                    hits.setdefault(b, []).append((t, i, j, g, g * g * b < 2 * t + 2))
                j += 1
    return hits

def partD_report(hits, bases, tmax):
    print(f"D scan: bases {bases[0]}..{bases[-1]}, 1<=t<={tmax}: exact solutions of b^j - b^i = g Q_t with g^2 b < 2t+2 (or just g<=gmax)")
    tot = 0
    for b in bases:
        h = hits.get(b, [])
        tot += len(h)
        if h:
            print(f"  b={b}: {[(t, i, j, g) for (t, i, j, g, ok) in h]}")
    print(f"  total candidate coincidences with positive-weight arithmetic room: {tot}; all have t <= "
          f"{max([t for hh in hits.values() for (t, *_ ) in hh] or [0])}")

# ---------------------------------------------------------------- digits of e
def digits_e(b, n, lo):
    """fractional base-b digits d_1..d_n (certified: floor(b^n lo)==floor(b^n hi))."""
    # floor(b^m e) for m<=n computed from the enclosure; check lo,hi agree on floors
    return lo

def e_floor_digits(b, n, lo, hi):
    out = []
    prev = 2
    for m in range(1, n + 1):
        a = (lo * b ** m).__floor__()
        c = (hi * b ** m).__floor__()
        check(a == c, f"digit {m} base {b} not certified")
        out.append(a - b * prev)
        prev = a
    return out

# ---------------------------------------------------------------- E Canonical theorem on e
def ordmod(b, m):
    if m == 1:
        return 1
    x = b % m; k = 1
    while x != 1:
        x = x * b % m; k += 1
    return k

def split_b(Qd, b):
    """Qd = U*V, U supported on primes of b, gcd(V,b)=1"""
    U = 1
    g = gcd(Qd, b)
    while g > 1:
        while Qd % g == 0:
            Qd //= g; U *= g
        g = gcd(Qd, b)
    return U, Qd

def partE(lo, hi):
    out = []
    for b in (2, 3, 6, 7, 10):
        n_dig = DIG
        # digits with margin; need floor(b^m e) for m up to DIG+? use enclosure precision
        d = e_floor_digits(b, n_dig, lo, hi)
        # fractions floor(b^m e)
        fl = [2]
        for m in range(1, n_dig + 1):
            fl.append(fl[-1] * b + d[m - 1])
        Lmax = 260
        jmax = 260
        # M[j] = max_i L(i,j), with an argmax witness set; digits indexed from 1: d[m-1]=d_m
        def L(i, j):
            k = 0
            while j + k < n_dig and d[i + k] == d[j + k] and k < 400:
                k += 1
            return k
        # earliest witness for each n: j(n)=min{j: exists i<j, L>=n}
        Mj = []
        for j in range(1, jmax + 1):
            Mj.append(max(L(i, j) for i in range(0, j)))
        pref = []; cur = 0
        for v in Mj:
            cur = max(cur, v); pref.append(cur)
        cnt = 0
        for n in range(0, min(pref[-1], 60) + 1):
            jn = next(j for j in range(1, jmax + 1) if Mj[j - 1] >= n)
            for i in range(0, jn):
                if L(i, jn) >= n:
                    p = fl[jn] - fl[i]; q = b ** jn - b ** i
                    g = gcd(abs(p), q); Pn, Qn = p // g, q // g
                    U, V = split_b(Qn, b)
                    iota_ = 0
                    while b ** iota_ % U:
                        iota_ += 1
                    r = jn - i
                    check(i == iota_, f"Canonical i b={b} n={n} (i,j)=({i},{jn})")
                    check(r == ordmod(b, V), f"Canonical r b={b} n={n} (i,j)=({i},{jn})")
                    cnt += 1
        out.append((b, cnt))
    print("E ok (Canonical theorem i=iota_b(Q), j-i=ord_V(b) on every earliest witness, lengths n<=60, j<=260): "
          + ", ".join(f"b={b}: {c} witnesses" for b, c in out))

# ---------------------------------------------------------------- F boundary undercount
def partF(lo, hi):
    rep = []
    for b, X, K in ((3, 300, 3), (2, 300, 4), (10, 300, 2)):
        d = e_floor_digits(b, X + K + X + 5, lo, hi) if False else None
        nd = X + K + 400
        d = e_floor_digits(b, nd, lo, hi)
        def L(i, j, cap=X + K + 5):
            k = 0
            while k < cap and d[i + k] == d[j + k]:
                k += 1
            return k
        Mj = [0] * (X + K + 1)
        for j in range(1, X + K + 1):
            Mj[j] = max(L(i, j) for i in range(0, j))
        # j(n) = min j with Mj[j] >= n
        first = {}
        cur = 0
        for j in range(1, X + K + 1):
            while cur < Mj[j] and cur < X + K:
                cur += 1
                first[cur] = j
        first[0] = 1
        worst = (0, None)
        for Xp in range(1, X + 1):
            a = sum(1 for n in range(0, Xp + 1) if first.get(n, 10 ** 9) <= n + K)
            c = sum(1 for n in range(0, Xp + 1) if first.get(n, 10 ** 9) <= min(Xp, n + K))
            if a - c > worst[0]:
                worst = (a - c, Xp)
        rep.append((b, X, K, worst))
    print("F: E_b(X,K)=#{n<=X: j(n)<=n+K}  vs R4-script form (also requiring j(n)<=X):")
    for b, X, K, w in rep:
        print(f"   b={b} K={K}, X'<= {X}: max undercount of the j(n)<=X form = {w[0]} (at X'={w[1]})")

# ---------------------------------------------------------------- G primitive-prime filter
def partG():
    """NEW necessary condition.  Suppose b unit base, positive weight at index t with b^j-1=gQ_t, g^2 b<2t+2.
       (G1) every unit prime l with ord_l(b)|j divides g with full multiplicity, so g >= U_b(j).
       (G2) a prime with ord_l(b)=j satisfies l>=j+1; since t<j we have g<sqrt((2t+2)/b)<=j+1, so such l cannot
            divide g: ALL primitive prime divisors of b^j-1 divide Q_t, hence are non-unit primes.
       Here we measure how much G1/G2 prune j using only the certified unit primes <= PMAX."""
    import math
    # T(j): max t with Q_t <= b^j  (so t < j)
    out = []
    for b in (2, 3, 5, 6, 7, 10):
        # exact T(j) via integers
        Tj = {}
        t = 1
        Jmax = 4000
        for j in range(1, Jmax + 1):
            bj = b ** j
            while t + 1 < len(Q) and Q[t + 1] <= bj:
                t += 1
            Tj[j] = t if Q[1] <= bj else 0
        admissible = 0; killed_by_primitive = 0; surv = []
        total = 0
        for j in range(2, Jmax + 1):
            if Tj[j] >= len(Q) - 3:
                break
            total += 1
            U = 1
            prim_unit = False
            for l in UNIT:
                if b % l == 0:
                    continue
                if pow(b, j, l) == 1:
                    # multiplicity of l in b^j-1
                    v = 0; m = b ** j - 1
                    while m % l == 0:
                        m //= l; v += 1
                    U *= l ** v
                    if ordmod(b, l) == j:
                        prim_unit = True
            ok = U * U * b < 2 * Tj[j] + 2          # G1 (necessary for positive weight)
            if prim_unit:
                killed_by_primitive += 1
            if ok:
                admissible += 1
                surv.append(j)
        out.append((b, total, admissible))
        W = 500
        wins = {}
        for j in surv:
            wins[j // W] = wins.get(j // W, 0) + 1
        wstr = ", ".join(f"[{k*W},{(k+1)*W}):{wins.get(k,0)}" for k in range((total + 1) // W + 1))
        out[-1] = out[-1] + (wstr,)
    print("G: j-admissibility from G1 only (unit primes <= %d): fraction of j<=%d surviving" % (PMAX, min(Jmax, 4000)))
    for b, tot, adm, wstr in out:
        print(f"   b={b}: tested j=2..{tot+1}, survive={adm}; per-500-window survivors {wstr}")


# ---------------------------------------------------------------- H order-lcm filter (multiple-index / gcd structure)
def partH():
    """G3.  Unit base b.  If Q_t | b^j-1 then for every nonunit prime l | Q_t (l not | b): ord_l(b) | j.
       So j is a multiple of m_t = lcm ord_l(b) (l<=PMAX, l | Q_t) and lies in the window
       Q_t <= b^j-1 <= gmax*Q_t  (gmax=isqrt((2t+2)//b+1)).  Count t whose window contains a multiple of m_t."""
    from math import log2
    zero = {l: [t for t in range(0, 2 * l) if Q[t] % l == 0] for l in NONUNIT}
    print("H: zero classes of Q_t mod l (period 2l): " + "; ".join(f"{l}:{zero[l]}" for l in NONUNIT[:6]))
    for l in NONUNIT:
        for t in range(0, TMAX):
            check((Q[t] % l == 0) == ((t % (2 * l)) in zero[l]), f"period 2l fails l={l} t={t}")
    print(f"  periodicity of zero set with period 2l verified for nonunit l<={PMAX}, t<{TMAX}")
    cls = {}
    for l in NONUNIT:
        zs = sorted({t % l for t in range(0, 2 * l) if Q[t] % l == 0})
        check(all((t % l) in zs for t in zero[l]), f"class mismatch l={l}")
        check(all((l - 1 - a) % l in zs for a in zs), f"reflection a <-> l-1-a fails l={l}")
        cls[l] = zs
    print("  zero classes of Q_t mod l are closed under a <-> l-1-a (reflection symmetry t <-> l-1-t verified; class counts vary) for nonunit l<=%d: %s"
          % (PMAX, "; ".join(f"{l}:{cls[l]}" for l in NONUNIT)))
    for b in (2, 3, 5, 10, 6):
        tot = surv = m1 = 0; surv_list = []
        for t in range(3, TMAX):
            q = Q[t]
            gmax = isqrt((2 * t + 2) // b + 1)
            j = max(1, first_exp(b,q))
            while b ** j - 1 < q:
                j += 1
            while j > 1 and b ** (j - 1) - 1 >= q:
                j -= 1
            jlo = j
            while b ** (j + 1) - 1 <= gmax * q:
                j += 1
            jhi = j if b ** j - 1 <= gmax * q else jlo - 1
            m = 1
            for l in NONUNIT:
                if b % l and q % l == 0:
                    o = ordmod(b, l)
                    m = m * o // gcd(m, o)
            tot += 1
            if m == 1:
                m1 += 1
            has = jhi >= jlo and (jhi // m) * m >= jlo
            if has:
                surv += 1; surv_list.append(t)
        print(f"  b={b}: t in [3,{TMAX}): {tot}; no nonunit l<={PMAX} divides Q_t: {m1}; "
              f"order-lcm window test survivors: {surv}  (first few {surv_list[:8]})")

# ---------------------------------------------------------------- main
if __name__ == "__main__":
    partA()
    lo, hi = partB()
    partC()
    bases = list(range(2, 31))
    hits = partD(bases, min(TMAX, 700))
    partD_report(hits, bases, min(TMAX, 700))
    # larger enclosure for digits
    N = 1
    while factorial(N) < 10 ** (DIG + 50):
        N += 50
    lo2, hi2 = e_enclosure(N)
    partE(lo2, hi2)
    partF(lo2, hi2)
    partG()
    partH()
    print("done")
