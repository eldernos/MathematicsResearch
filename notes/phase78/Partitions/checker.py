#!/usr/bin/env python3
"""Exact checks for notes/phase78/Partitions/README.md (Phase 78, package B).

Standard library only.  All consequential decisions use Python integers and
fractions.Fraction; no floating point enters a decision.  Floats appear only
in printed summaries that are labelled as finite measurements.

Sections (each prints PASS lines; any failure raises SystemExit(1)):
  A  constants of the two-arc steering lemma (Lemma 4.1) and its window
  B  lattice windows: disjointness, one cut per birth, coverage by gap-G chains
  C  steering on a finite prefix with exact rationals, plus negative controls
  D  thin layouts: growing-gap repair (Theorem 6.1), tower blocks, LS-19 layout
  E  repair identity on a truncated toy (independent algebraic check)
  F  hostile example: residues 1 mod 4 give log(2)/2 + arctan(1/3)
  G  arithmetic of Prop. 8.1: two-radius Phase 76 sample space vs restriction count
  (finite arithmetic only; no universal inference is checked or implied)

Every check is an explicit `check(...)` call, never `assert`, so `python3 -O`
runs exactly the same checks.

Replay:  python3 -I -B checker.py > out.txt && diff out.txt expected_output.txt
"""
from fractions import Fraction as Fr
import sys

FAILS = []
WINDOW_CALLS = [0]
WINDOW_START_BAD = []


def check(cond, label):
    if cond:
        print("PASS", label)
    else:
        print("FAIL", label)
        FAILS.append(label)


# ---------------------------------------------------------------- basics
def tower(s):
    t = 1
    for _ in range(s):
        t = 2 ** t
    return t


_TOWERS = [tower(j) for j in range(6)]


def logstar(x):
    """L(x) = min{j : x <= T_j} for real x >= 1 (here x is an int or Fraction)."""
    j = 0
    while x > (_TOWERS[j] if j < 6 else tower(j)):
        j += 1
    return j


def a(m):
    return Fr(2, m * 3 ** m)


def frac(q):
    return q - (q.numerator // q.denominator)


# Window of Lemma 4.1 / Theorem 4.2: birth m serves cut n (digit block size k) iff
#     6/(5*3^k) < 3^n a_m <= 2/9 .
# Integer forms:  3^n a_m > 6/(5 3^k)  <=>  m*3^(m+1) < 5*3^(k+n)
#                 3^n a_m <= 2/9       <=>  9*3^n <= m*3^m
def above_low(m, n, k):
    """m*3^(m+1) < 5*3^(k+n), decided with the exponent difference only."""
    e = m + 1 - k - n
    return m * 3 ** e < 5 if e >= 0 else m < 5 * 3 ** (-e)


def below_high(m, n):
    """9*3^n <= m*3^m, decided with the exponent difference only."""
    e = m - n
    return 9 <= m * 3 ** e if e >= 0 else 9 * 3 ** (-e) <= m


def serves(m, n, k):
    return above_low(m, n, k) and below_high(m, n)


def window(n, k):
    """All odd m serving cut n.  The scan starts at m0 = max(1, n-30) (made odd).
    Since m*3^m increases with m, no odd m < m0 serves n as soon as m0 - 2 fails
    the upper inequality 9*3^n <= m*3^m; this is verified explicitly at every call
    (WINDOW_START_BAD), so the result is the complete window for every n tested."""
    out = []
    m = max(1, n - 30)
    if m % 2 == 0:
        m += 1
    WINDOW_CALLS[0] += 1
    if m >= 3 and below_high(m - 2, n):
        WINDOW_START_BAD.append((n, k))
    # 3^n a_m is decreasing in m, so scan upward until it drops below the window
    while above_low(m, n, k):
        if below_high(m, n):
            out.append(m)
        m += 2
    return out


# ---------------------------------------------------------------- A
def section_A():
    print("== A  constants of the steering lemma")
    # tail of all odd indices beyond m is at most a_m * sum_{i>=1} 9^-i = a_m/8
    geo = sum(Fr(1, 9 ** i) for i in range(1, 200))
    check(geo < Fr(1, 8) and Fr(1, 8) - geo < Fr(1, 9 ** 199), "sum_{i>=1} 9^-i -> 1/8 (partial sums below 1/8)")
    for m in (1, 3, 5, 99, 1001):
        ratio_ok = all(a(m + 2 * i) <= a(m) / 9 ** i for i in range(1, 30))
        check(ratio_ok, f"a_(m+2i) <= a_m 9^-i for m={m}, i<30")
    # actual partitions: w in [a, 9a/8], later classes total T <= a/8
    # model weights (Theorem 7.1): w in [a, 65a/64], later total T <= 65a/512
    worst_T = Fr(65, 512)   # covers both (1/8 = 64/512 <= 65/512)
    worst_W = Fr(9, 8)
    for k in range(3, 13):
        alpha_lo = Fr(6, 5 * 3 ** k)   # strict lower end of 3^n a_m
        alpha_hi = Fr(2, 9)
        vmin = alpha_lo - worst_T * alpha_lo          # Delta - T >= alpha(1 - 65/512)
        vmax = worst_W * alpha_hi + worst_T * alpha_hi
        ok = vmin > Fr(1, 3 ** k) and vmax + Fr(1, 3 ** k) < 1
        check(ok, f"k={k}: separation v in [{float(vmin * 3 ** k):.4f}*3^-k, {float(vmax):.4f}] avoids double hit")
    # negative control: with lower end 1/3^k (constant 1 instead of 6/5) the model separation fails
    k = 6
    v_bad = Fr(1, 3 ** k) * (1 - worst_T)
    check(not (v_bad > Fr(1, 3 ** k)), "negative control: constant 1 in place of 6/5 loses separation under T<=65a/512")
    # one cut per m: window ratio (2/9)/(6/(5 3^k)) = 5*3^k/27 < 3^k
    check(all(Fr(2, 9) / Fr(6, 5 * 3 ** k) < 3 ** k for k in range(3, 30)), "window ratio < 3^k, so each birth serves at most one lattice cut")
    # usable cut forces next cut to a later birth: 3^k * 6/(5*3^k) = 6/5 > 2/9
    check(Fr(6, 5) > Fr(2, 9), "3^k * lower end = 6/5 > 2/9 (selected births increase with the cut)")


# ---------------------------------------------------------------- B
def section_B():
    print("== B  lattice windows")
    # (i) k=6: every window n=6j with n>=N0 contains two consecutive odd integers
    k = 6
    first_bad = None
    min_len = None
    J1 = 520
    windows = {}
    for j in range(1, J1):
        n = k * j
        w = window(n, k)
        windows[j] = w
        cons = any(w[i + 1] - w[i] == 2 for i in range(len(w) - 1))
        if not cons:
            first_bad = j
        min_len = len(w) if min_len is None else min(min_len, len(w))
    check(first_bad is None or first_bad < 3, f"k=6: windows 6j (3<=j<{J1}) each contain two consecutive odd m (last failure j={first_bad})")
    # disjoint and increasing
    flat = []
    for j in range(1, J1):
        flat.extend(windows[j])
    check(flat == sorted(flat) and len(flat) == len(set(flat)), "k=6: windows of distinct cuts are disjoint and ordered")
    # every m in a window serves exactly that cut: recheck neighbours
    ok = True
    for j in range(2, 60):
        for m in windows[j]:
            if serves(m, k * (j - 1), k) or serves(m, k * (j + 1), k):
                ok = False
    check(ok, "k=6: no birth serves two lattice cuts (checked j<60)")
    # (ii) k=G+2: every window contains G/2 consecutive odd integers.  A chain of odd
    # integers with consecutive gaps <= G that skipped r consecutive odds would need a
    # gap >= 2r+2, so r >= G/2 forces the chain to meet the window.
    for G in (2, 4, 6, 8, 10):
        kk = G + 2
        bad = []
        for j in range(1, 420):
            w = window(kk * j, kk)
            run = 1
            best = 1 if w else 0
            for i in range(len(w) - 1):
                run = run + 1 if w[i + 1] - w[i] == 2 else 1
                best = max(best, run)
            if best < G // 2:
                bad.append(j)
        last = max(bad) if bad else None
        check(last is None or last < 4, f"G={G}, k={kk}: windows j in [4,420) contain {G // 2} consecutive odds (last failure j={last})")
        # chains with all gaps exactly G started at each odd residue in [1, G] (the extreme
        # case among chains starting at the beginning); arbitrary delayed chains are covered
        # by the e-gap argument of Corollary 4.3, not by this finite check
        hit = True
        for start in range(1, G + 1, 2):
            chain = set(range(start, 6 * kk * 420, G))
            for j in range(4, 420):
                if not any(m in chain for m in window(kk * j, kk)):
                    hit = False
        check(hit, f"G={G}, k={kk}: every progression of odd integers with difference G started in [1,G] meets every window j in [4,420) (delayed chains: proof only)")


# ---------------------------------------------------------------- C
def steer_prefix(x, N, k, reserved=(1, 3)):
    """Steering of Theorem 4.2 on a toy partition whose classes, restricted to [1,N],
    are singletons (every odd m <= N is a birth).  Returns (decisions, served, ok)."""
    decided = {}
    y0 = Fr(x)
    served = []
    ok = True
    Z = Fr(1, 3 ** k)
    # map birth -> cut it is selected for (least serving birth of each lattice cut)
    sel = {}
    for j in range(1, 10 ** 6):
        n = k * j
        w = window(n, k)
        if not w or w[0] > N:
            if w and w[0] > N:
                break
            continue
        cand = [m for m in w if m not in reserved]
        if cand:
            sel[cand[0]] = n
    for m in range(1, N + 1, 2):
        if m in reserved:
            decided[m] = (m == reserved[0])
        elif m in sel:
            n = sel[m]
            T = a(m) / 8             # all odd indices beyond m
            base = frac(3 ** n * y0)
            Delta = 3 ** n * a(m)
            tlen = 3 ** n * T

            def meets(start):
                # arc [start, start+tlen] mod 1 meets [0, Z) ?
                s = frac(start)
                return s < Z or s + tlen >= 1
            exc_bad = meets(base)
            inc_bad = meets(base + Delta)
            if exc_bad and inc_bad:
                ok = False
            decided[m] = exc_bad      # include iff excluding is bad
            served.append((m, n))
        else:
            decided[m] = False
        if decided[m]:
            y0 += a(m)
    return decided, served, ok, y0


def section_C():
    print("== C  steering on a finite prefix (exact rationals)")
    k = 6
    N = 461
    for x in (Fr(0), Fr(1, 7), Fr(-5, 11)):
        dec, served, ok, yN = steer_prefix(x, N, k)
        check(ok, f"x={x}: no cut had both options bad ({len(served)} steered cuts, births <= {N})")
        # final verification: for every continuation (tail in [0, sum_{m>N} a_m]) the
        # base-3^6 digit at each steered cut is nonzero
        tail = a(N + 2) * Fr(9, 8)
        good = True
        for (m, n) in served:
            s = frac(3 ** n * yN)
            span = 3 ** n * tail
            if s < Fr(1, 3 ** k) or s + span >= 1:
                good = False
        check(good, f"x={x}: digit d_(n/6+1) != 0 in base 729 at all {len(served)} steered cuts, for every continuation")
        inc = [m for m in dec if dec[m]]
        check(1 in inc and 3 not in inc, f"x={x}: union nonempty (class of 1 in) and proper (class of 3 out)")
    # negative control 1: window lower bound needed.  alpha = 3^n a_m < 3^-k: both arcs inside Z.
    k = 6
    m = 41
    n = None
    for nn in range(0, 200):
        al = 3 ** nn * a(m)
        if al < Fr(1, 3 ** k) / 4:
            n = nn
    al = 3 ** n * a(m)
    T = 3 ** n * a(m) / 8
    exc = Fr(0) < Fr(1, 3 ** k) and T < Fr(1, 3 ** k)
    inc = al + T < Fr(1, 3 ** k)
    check(exc and inc, f"negative control: birth m={m} below its window (cut n={n}) leaves both options with digit 0 when y0=0")
    # control 2: a fixed non-adaptive union (births = 1 mod 4) at the same cuts.
    # Finite measurement only: with 77 cuts and digit frequency 1/729 it is uninformative.
    dec, served, ok, yN = steer_prefix(Fr(0), N, 6, reserved=(1, 3))
    y_fixed = sum((a(mm) for mm in range(1, N + 1, 4)), Fr(0))
    zeros = sum(1 for (mm, nn) in served if frac(3 ** nn * y_fixed) < Fr(1, 729))
    print(f"INFO finite measurement: the union of births = 1 mod 4 has {zeros} zero base-729 digits at the {len(served)} cuts")


# ---------------------------------------------------------------- D
def layout_growing_gap(Xmax, marks_by_stage, label_of_group=lambda k: 2 * k + 1):
    """Theorem 6.1 layout on a finite prefix.  marks_by_stage[s] = list of marks of
    stage s for labels 0..len-1 (column l gets the l-th mark of each stage s>=l).
    Residual elements are grouped within each tower range: group k takes the next
    min(max(1,rho), k+1) residual elements of range rho and goes to label j(k).
    Returns (owner, groups, fixture_ok); fixture_ok records the explicit checks
    that every mark is odd and exceeds T_{s+1}, and that j(k) >= k."""
    owner = {}
    cols = {}
    fixture_ok = True
    for s, ms in marks_by_stage.items():
        for l, m in enumerate(ms):
            if not (m > tower(s + 1) and m % 2 == 1):
                fixture_ok = False
            owner[m] = l
            cols.setdefault(l, []).append(m)
    groups = []
    cur = []
    cur_range = None
    k = 0
    for m in range(1, Xmax + 1, 2):
        if m in owner:
            continue
        rho = logstar(m)
        cap = min(max(1, rho), k + 1)
        if cur and (rho != cur_range or len(cur) >= min(max(1, cur_range), k + 1)):
            groups.append(cur)
            k += 1
            cur = []
        cur_range = rho
        cur.append(m)
    if cur:
        groups.append(cur)
    for kk, g in enumerate(groups):
        lab = label_of_group(kk)
        if not lab >= kk:
            fixture_ok = False
        for m in g:
            owner[m] = lab
    return owner, groups, fixture_ok


def thin_ok(owner, Xmax):
    cnt = {}
    for m in range(1, Xmax + 1, 2):
        l = owner[m]
        cnt[l] = cnt.get(l, 0) + 1
        if cnt[l] > max(1, logstar(m)):
            return False, m
    return True, None


def births_of(owner, Xmax):
    seen = set()
    b = []
    for m in range(1, Xmax + 1, 2):
        if owner[m] not in seen:
            seen.add(owner[m])
            b.append(m)
    return b


def usable_density(births, k, jlo, jhi, r_max=4):
    """Usable cuts kj for j in [jlo, jhi); run densities over complete run starts
    j in [jlo, jhi - r] only."""
    bs = set(births)
    U = []
    for j in range(jlo, jhi):
        w = window(k * j, k)
        U.append(any(m in bs for m in w))
    dens = Fr(sum(U), len(U))
    runs = []
    for r in range(1, r_max + 1):
        c = sum(1 for i in range(len(U) - r + 1) if all(U[i:i + r]))
        runs.append(Fr(c, len(U) - r + 1))
    return dens, runs


def section_D():
    print("== D  thin layouts")
    Xmax = 200001
    # hostile marks: consecutive odd integers just above tower(s+1), K_s = s+1.
    # They satisfy the size condition mark > T_{s+1}, one mark per label l <= s per
    # stage, but NOT the arithmetic conditions of the actual Phase 76 marks.
    marks = {0: [3], 1: [5, 7], 2: [17, 19, 21], 3: [65537, 65539, 65541, 65543]}
    owner, groups, fx = layout_growing_gap(Xmax, marks)
    check(fx, "fixture: every mark of stage s is odd and exceeds T_(s+1); group labels j(k) = 2k+1 >= k")
    allodd = all(m in owner for m in range(1, Xmax + 1, 2))
    check(allodd, f"growing-gap layout assigns every odd m <= {Xmax} to a class (coverage; uniqueness by construction of the owner map)")
    ok, where = thin_ok(owner, Xmax)
    check(ok, f"growing-gap layout: count(D_l, X) <= max(1, L(X)) for all X <= {Xmax} (first failure {where})")
    # the class containing 1 needs the max(1, .) at X=1
    check(logstar(1) == 0 and owner[1] is not None, "X=1: L(1)=0, the class of 1 uses the allowance max(1,0)=1")
    births = births_of(owner, Xmax)
    for X in (16, 1000, 65536, 70000, 100000, 200001):
        bX = sum(1 for m in births if m <= X)
        lo = -(-((X + 1) // 2) // max(1, logstar(X)))
        L = logstar(X)
        hi_ok = True
        if L >= 3:
            # full bound of Theorem 6.1(3):  X/(2(L-1)) + log2 X + 2L^2 + 2L + 2, tested
            # with floor(log2 X) = bit_length - 1 <= log2 X, hence a stricter test
            hi = Fr(X, 2 * (L - 1)) + (X.bit_length() - 1) + 2 * L * L + 2 * L + 2
            hi_ok = bX <= hi
        check(bX >= lo and hi_ok, f"X={X}: births {bX} >= ceil(odd(X)/max(1,L)) = {lo}" + (" and within the Theorem 6.1 upper bound" if L >= 3 else ""))
    # gaps in range 5 between consecutive births (finite measurement of structure)
    r5 = [m for m in births if 70000 < m <= Xmax]
    gaps = sorted(set(r5[i + 1] - r5[i] for i in range(len(r5) - 1)))
    check(gaps == [10], f"range 5 (L=5) beyond 70000: consecutive births are exactly 10 = 2L apart (gaps {gaps})")
    # usable-cut density for k=6 and k=12 over cuts inside (70000, Xmax): finite measurement only
    k = 6
    jlo = 70000 // k + 2
    jhi = (Xmax - 40) // k
    dens, runs = usable_density(births, k, jlo, jhi)
    below = all(runs[r] < (1 - Fr(1, 3 ** k)) ** (r + 1) for r in range(4))
    check(below, f"k=6: run densities {[round(float(x), 4) for x in runs]} (r=1..4, complete run starts, cuts 6j with {jlo}<=j<{jhi}) lie below (1-3^-6)^r (finite measurement)")
    # inside one tower range the births are 2L-periodic, so k = 2L+2 makes every cut usable;
    # Theorem 4.2 sees this range only through a limsup over L -> infinity
    k = 12
    dens, runs = usable_density(births, k, 70000 // k + 2, (Xmax - 40) // k)
    check(dens == 1, "k=12=2L+2 inside range L=5: every lattice cut usable (finite range; the limsup hypothesis is decided only as L grows)")
    # contrast: LS-19 layout (one residual element per J-class).  Version 1: residual
    # rank n alone in its own class, i.e. J avoiding the four visible column labels.
    owner19 = {}
    for s, ms in marks.items():
        for l, m in enumerate(ms):
            owner19[m] = ("c", l)
    n = 0
    for m in range(1, Xmax + 1, 2):
        if m not in owner19:
            owner19[m] = ("r", n)
            n += 1
    b19 = births_of(owner19, Xmax)
    dens, runs = usable_density(b19, 6, 70000 // 6 + 2, (Xmax - 40) // 6)
    jl, jh = 70000 // 6 + 2, (Xmax - 40) // 6
    check(dens == 1, f"LS-19 layout, J avoiding the column labels: every cut 6j, {jl}<=j<{jh}, is usable; density {dens}")
    # Version 2: J = {2n+1}, residual rank n merged into label 2n+1 (meets columns 1, 3)
    owner19b = {}
    for s, ms in marks.items():
        for l, m in enumerate(ms):
            owner19b[m] = l
    n = 0
    for m in range(1, Xmax + 1, 2):
        if m not in owner19b:
            owner19b[m] = 2 * n + 1
            n += 1
    b19b = births_of(owner19b, Xmax)
    dens, runs = usable_density(b19b, 6, jl, jh)
    check(dens == 1, f"LS-19 layout, J = odd labels (rank n into label 2n+1): every cut 6j, {jl}<=j<{jh}, is usable; density {dens}")
    # tower-block partition without columns
    ownerT = {}
    older = []
    nxt = 0
    m = 1
    rng = {}
    for mm in range(1, Xmax + 1, 2):
        rng.setdefault(logstar(mm), []).append(mm)
    for rho in sorted(rng):
        elems = rng[rho]
        i = 0
        for c in list(older):
            if i < len(elems):
                ownerT[elems[i]] = c
                i += 1
        size = max(1, rho)
        while i < len(elems):
            c = nxt
            nxt += 1
            for e in elems[i:i + size]:
                ownerT[e] = c
            i += size
            older.append(c)
    ok, where = thin_ok(ownerT, Xmax)
    check(ok, f"tower-block partition: thin through {Xmax} (first failure {where})")
    D0 = sorted(mm for mm in ownerT if ownerT[mm] == ownerT[1])
    check(D0[:5] == [1, 3, 5, 17, 65537], f"tower-block partition: class of 1 begins {D0[:5]} (one new member per range from range 2 on; 65537 = F_4)")


# ---------------------------------------------------------------- E
def section_E():
    print("== E  repair identity on a truncated toy (exact)")
    N = 301
    marks = {0: [3], 1: [5, 7], 2: [17, 19, 21]}
    owner, groups, fx = layout_growing_gap(N, marks)
    check(fx, "fixture (toy): marks odd and above T_(s+1); group labels j(k) >= k")
    labels = sorted(set(owner.values()))
    J = [2 * k + 1 for k in range(len(groups))]
    cols = {}
    for s, ms in marks.items():
        for l, m in enumerate(ms):
            cols.setdefault(l, set()).add(m)

    def U(S):
        return sum((a(m) for m in S), Fr(0))
    D = {l: {m for m in owner if owner[m] == l} for l in labels}
    total = U(range(1, N + 1, 2))
    # pattern eventually constant on J (value a=1 beyond J-index 5), arbitrary elsewhere
    aval = 1

    def c(l):
        if l in J:
            return 1 if J.index(l) >= 5 else (J.index(l) % 2)
        return (l * 7) % 3 - 1
    lhs = sum((c(l) * U(D[l]) for l in labels), Fr(0))
    core = sum(((c(l) - aval) * U(cols.get(l, set())) for l in labels), Fr(0))
    q = sum(((c(J[k]) - aval) * U(groups[k]) for k in range(len(groups)) if k < 5), Fr(0))
    check(lhs == aval * total + core + q, "Sum c_l U(D_l) = a*U(Odd) + Sum (c_l-a) U(col_l) + q, q a finite sum over 5 groups")
    # alternating pattern on J as in README 5.2: c = 1 on j(0), j(2), j(4), ... (even
    # J-indices), 0 on j(1), j(3), ... and 0 off J.  The leftover is a subsum over all
    # even-indexed groups, not a finite correction (finite decomposition check only).
    def calt(l):
        return (1 - J.index(l) % 2) if l in J else 0
    lhs2 = sum((calt(l) * U(D[l]) for l in labels), Fr(0))
    rest = lhs2 - sum((calt(l) * U(cols.get(l, set())) for l in labels), Fr(0))
    contrib = [k for k in range(len(groups)) if calt(J[k])]
    check(rest == sum((U(groups[k]) for k in contrib), Fr(0)) and len(contrib) > 5,
          f"alternating on J (c=1 on even J-indices): residual part is the subsum over {len(contrib)} groups (grows with N)")


# ---------------------------------------------------------------- F
def section_F():
    print("== F  hostile example: residues 1 mod 4")
    # S = sum_{m = 1 mod 4} 2/(m 3^m) ;  claim S = log(2)/2 + arctan(1/3)
    M = 401
    S_lo = sum((a(m) for m in range(1, M + 1, 4)), Fr(0))
    S_hi = S_lo + a(M + 4) * Fr(81, 80)
    # log 2 = sum_{k>=1} 1/(k 2^k) (independent series), tail <= 1/((K+1) 2^K)
    K = 700
    l_lo = sum((Fr(1, kk * 2 ** kk) for kk in range(1, K + 1)), Fr(0))
    l_hi = l_lo + Fr(1, (K + 1) * 2 ** K)
    # arctan(1/3) = sum (-1)^i / ((2i+1) 3^(2i+1)), alternating: partial sums bracket it
    I = 400
    t = [Fr((-1) ** i, (2 * i + 1) * 3 ** (2 * i + 1)) for i in range(I + 2)]
    at_a = sum(t[:I + 1], Fr(0))
    at_b = at_a + t[I + 1]
    at_lo, at_hi = min(at_a, at_b), max(at_a, at_b)
    R_lo = l_lo / 2 + at_lo
    R_hi = l_hi / 2 + at_hi
    overlap = not (S_hi < R_lo or R_hi < S_lo)
    width = max(S_hi, R_hi) - min(S_lo, R_lo)
    check(overlap and width < Fr(1, 10 ** 150), "sum_{m=1 mod 4} 2/(m 3^m) agrees with log(2)/2 + arctan(1/3) to 1e-150 (certified intervals)")
    # negative control: residues 3 mod 4 give log(2)/2 - arctan(1/3), not the same number
    S3 = sum((a(m) for m in range(3, M + 1, 4)), Fr(0))
    check(abs(S3 - (l_lo / 2 - at_lo)) < Fr(1, 10 ** 150) and abs(S3 - S_lo) > Fr(1, 10), "negative control: residues 3 mod 4 give log(2)/2 - arctan(1/3)")


# ---------------------------------------------------------------- G
def section_G():
    print("== G  Prop. 8.1 arithmetic: two-radius sample space vs restriction count")
    # Lean (Phase76Partition.stair): width(s) = min(s+1, stair(s+1)) = s+1, stages from s=0.
    widths = [min(s + 1, (s + 1) + 1) for s in range(2)]
    check(widths == [1, 2], "stair widths at stages 0 and 1 are 1 and 2")
    # stage 0: radius 32, primeAt 0 = 31; |entries(p,R)| = (p^(2R)-1)//(6p(p-1)) + 1 <= p^(2R)
    R0, p0 = 32, 31
    choices0 = (p0 ** (2 * R0) - 1) // (6 * p0 * (p0 - 1)) + 1
    check(choices0 <= p0 ** (2 * R0) < 2 ** 318, "stage 0: |choices(0)| <= 31^64 < 2^318")
    # stage 1: radius 2^32, prime p' with 5 <= p' <= 2^32, |choices(1)| <= p'^(2*2^32) <= 2^(32*2^33).
    # Symbolic: log2|choices(1)| <= 2*2^32*log2(2^32) = 32*2^33 (exact integer, no menu materialized).
    log2_choices1 = 2 * 2 ** 32 * 32
    check(log2_choices1 == 32 * 2 ** 33, "stage 1: log2|choices(1)| <= 2*2^32*32 = 32*2^33 (radius 2^32, p' <= 2^32)")
    # width-K picks are injective K-tuples: at most |choices|^K
    log2_Omega = 318 + widths[1] * log2_choices1
    check(log2_Omega == 549755814206 and log2_Omega < 2 ** 40,
          f"two draws (widths 1, 2): log2|Omega| < 318 + 2*32*2^33 = {log2_Omega} < 2^40")
    # first shell exponent of stage 0: M = 2^(16 R^2) = 2^16384; T_4 < M < 2M < T_5
    e = 16 * R0 * R0
    check(e == 16384 and tower(4) < 2 ** e and e + 1 < 65536 and logstar(tower(4) + 1) == 5,
          "M = 2^16384: T_4 = 65536 < M < 2M <= T_5 = 2^65536, so L(M) = L(2M) = 5")
    # Lemma 3.1: beta(M) >= ceil(ceil(M/2)/5) = ceil(2^16383/5) > 2^16380
    births_lb = -(-(2 ** (e - 1)) // 5)
    check(births_lb > 2 ** 16380, "beta(M) >= ceil(2^16383/5) > 2^16380 for every thin partition")
    # direct comparison of exponents: beta(M) > 2^16380 > 2^40 > log2|Omega|
    check(births_lb > 2 ** 16380 > 2 ** 40 > log2_Omega,
          "log2 #restrictions = beta(M) > 2^16380 > 2^40 > log2|Omega|  (finite arithmetic only)")
    # direct per-restriction charging of the Phase 76 bound: 31^-128 > 2^-640, so
    # 2^beta(2M) * 31^-128 > 2^(beta(M) - 640) > 2^(2^16380 - 640)
    check(p0 ** (4 * R0) < 2 ** 640 and births_lb - 640 > 2 ** 16380 - 640 > 0,
          "2^beta(2M) * 31^-128 > 2^(2^16380 - 640): direct per-restriction charging of Lemma 2 fails (finite arithmetic only)")


def main():
    section_A()
    section_B()
    section_C()
    section_D()
    section_E()
    section_F()
    section_G()
    print("== bookkeeping")
    check(not WINDOW_START_BAD,
          f"window scans: at all {WINDOW_CALLS[0]} calls the index below the scan start fails 9*3^n <= m*3^m (complete windows)")
    if FAILS:
        print("FAILED:", len(FAILS))
        for f in FAILS:
            print("  ", f)
        raise SystemExit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
