#!/usr/bin/env python3
"""Phase 53 W1-Pub (Sonnet): exact conventions and comparison audit for the
unrestricted nonnegative additive 2-basis / h-basis range theorems (GF-474).

Standard library only, integers and Fractions only.  No floats, no true
division, no assert.  Every check goes through `check`, which raises SystemExit,
so `python -I -B` and `python -I -B -O` run identical logic.

Evidence labels used in the printed report:
  Finite certificate  exhaustive or exact-rational computation done here.
  External input      literature constants, quoted (not proved) here.
Nothing here re-verifies the 85-row sector certificate, the weak-limit
argument, or the Lean build.  Those are Paper proof / Kernel-verified items
audited elsewhere.  AI review is not independent human peer review.
"""

import ast
import itertools
import pathlib
import sys
from fractions import Fraction
from math import comb, factorial


def check(condition, message):
    if not condition:
        print("FAIL: " + message)
        raise SystemExit(1)


# ---------------------------------------------------------------- AST audit
BANNED_NAMES = frozenset(
    ["float", "complex", "eval", "exec", "compile", "__import__", "__debug__"]
)
BANNED_ATTRS = frozenset(["__truediv__", "__rtruediv__"])
INEXACT_TYPES = frozenset(["float", "complex"])
ALLOWED_MATH = frozenset(["comb", "factorial"])


def ast_audit(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    counts = {"nodes": 0}
    for node in ast.walk(tree):
        counts["nodes"] += 1
        check(not isinstance(node, ast.Assert), "assert statement present")
        if isinstance(node, ast.BinOp):
            check(not isinstance(node.op, ast.Div), "true division (BinOp)")
            if isinstance(node.op, ast.Pow):
                bad = isinstance(node.right, ast.UnaryOp) and isinstance(
                    node.right.op, ast.USub
                )
                check(not bad, "negative literal exponent")
        if isinstance(node, ast.AugAssign):
            check(not isinstance(node.op, ast.Div), "true division (AugAssign)")
        if isinstance(node, ast.Constant):
            check(
                type(node.value).__name__ not in INEXACT_TYPES,
                "float or complex literal",
            )
        if isinstance(node, ast.Name):
            check(node.id not in BANNED_NAMES, "banned name " + node.id)
        if isinstance(node, ast.Attribute):
            check(node.attr not in BANNED_ATTRS, "banned attribute " + node.attr)
        if isinstance(node, ast.ImportFrom) and node.module == "math":
            for alias in node.names:
                check(alias.name in ALLOWED_MATH, "math import " + alias.name)
        if isinstance(node, ast.Import):
            for alias in node.names:
                check(alias.name != "math", "bare math import")
    return counts["nodes"]


# ------------------------------------------------------- exact formatting
def dec(value, digits):
    """Floor of value to `digits` decimals, as a string, using integers only."""
    value = Fraction(value)
    sign = ""
    if value < 0:
        sign = "-"
        value = -value
    scaled = (value.numerator * 10**digits) // value.denominator
    whole, frac = divmod(scaled, 10**digits)
    return sign + str(whole) + "." + str(frac).zfill(digits)


def fr(text):
    return Fraction(text)


def quot(x, y):
    """Exact quotient of two Fractions without the true-division operator."""
    x = Fraction(x)
    y = Fraction(y)
    return Fraction(x.numerator * y.denominator, x.denominator * y.numerator)


# ------------------------------------------------- additive h-fold sumsets
def hfold(elems, h):
    """Bitmask of the h-fold sumset (repetition allowed; 0 in elems makes it 'at most h')."""
    acc = 1
    for _ in range(h):
        nxt = 0
        for a in elems:
            nxt |= acc << a
        acc = nxt
    return acc


def mask_range(mask):
    """Largest n with bits 0..n all set (-1 if bit 0 is clear)."""
    inv = ~mask
    return (inv & -inv).bit_length() - 2


def max_range_h2(k):
    """Exact n_2(k): max range of a k-set of nonnegative integers with 0 in it.

    Admissible-prefix search: the next element is at most (current range)+1,
    which loses no extremal set (see the note, section 1).  Pruned by the
    count of distinct positive sums plus the number of new pairs.
    """
    if k == 1:
        return 0, (0,)
    s = k - 1
    best = [0, (0, 1)]

    def dfs(elems, sums, cnt):
        n = mask_range(sums)
        if cnt == s:
            if n > best[0]:
                best[0] = n
                best[1] = tuple(elems)
            return
        rem = s - cnt
        have = len(elems)
        bound = bin(sums).count("1") - 1 + rem * have + rem * (rem + 1) // 2
        if bound <= best[0]:
            return
        for a in range(elems[-1] + 1, n + 2):
            nxt = sums | (1 << a) | (1 << (2 * a))
            for x in elems:
                nxt |= 1 << (x + a)
            elems.append(a)
            dfs(elems, nxt, cnt + 1)
            elems.pop()

    dfs([0], 1, 0)
    return best[0], best[1]


def max_range_generic(h, k):
    """Exact n_h(k) by the same admissible-prefix search (small h, k only)."""
    if k == 1:
        return 0, (0,)
    best = [0, (0, 1)]

    def dfs(elems):
        n = mask_range(hfold(elems, h))
        if len(elems) == k:
            if n > best[0]:
                best[0] = n
                best[1] = tuple(elems)
            return
        for a in range(elems[-1] + 1, n + 2):
            elems.append(a)
            dfs(elems)
            elems.pop()

    dfs([0])
    return best[0], best[1]


# ------------------------------------------------------------- constants
C_LEAN = Fraction(50, 111)  # Lean finite_additive_two_basis_111
C_NOTE = Fraction(12500, 28621)  # W1-Q2
C_PAPER = Fraction(1000, 2297)  # W2-Ex-Q
YU_2 = fr("0.4585")
YU_RESTRICTED = fr("0.41983")  # KKR 2018 sec 6.1, attributed (secondary) to Yu 2009 Thm 1.2
KKR_UNRESTRICTED = fr("0.45851")
B2_CANDIDATE_P = Fraction(10899, 10000)
B_LEAN = Fraction(111, 100)
B_NOTE = Fraction(28621, 25000)
B_BY_H = {2: Fraction(2297, 2000), 3: Fraction(57, 50), 4: Fraction(229, 200)}
for _h in range(5, 11):
    B_BY_H[_h] = Fraction(1121, 1000)
# epsilon_h in Yu 2015 as quoted by Faust-Tait v1 Theorem 1.2 (External input)
EPS_FT = {
    2: fr("0.0830"),
    3: fr("0.0724"),
    4: fr("0.0830"),
    5: fr("0.0789"),
    6: fr("0.0830"),
    7: fr("0.0806"),
    8: fr("0.0830"),
    9: fr("0.0813"),
    10: fr("0.0830"),
}
KNOWN_STAMP_N2 = [2, 4, 8, 12, 16, 20, 26, 32, 40, 46, 54]  # s=1..11 stamps (External, recalled)


def main():
    here = pathlib.Path(__file__)
    nodes = ast_audit(here)
    print("AST audit: ok (" + str(nodes) + " nodes)")

    # ---- 1. exact n_2(k), k = 1..12 --------------------------------------
    print("\n[1] Exact n_2(k): max n such that [0,n] is in A+A, |A|=k, 0 in A")
    n2 = {}
    for k in range(1, 13):
        n, wit = max_range_h2(k)
        check(len(wit) == k and wit[0] == 0, "witness shape k=" + str(k))
        check(mask_range(hfold(wit, 2)) == n, "witness range k=" + str(k))
        # independent replay of the witness by plain set arithmetic
        sums = set(a + b for a in wit for b in wit)
        top = 0
        while top + 1 in sums:
            top += 1
        check(0 in sums and top == n, "set-arithmetic replay k=" + str(k))
        n2[k] = n
        print("  k=%2d  n=%2d  A=%s" % (k, n, list(wit)))
    check([n2[k] for k in range(2, 13)] == KNOWN_STAMP_N2, "match to recalled stamp table")
    print("  matches the recalled postage-stamp table 2,4,8,12,16,20,26,32,40,46,54 (s=k-1)")

    # ---- 2. convention equivalence: stamps vs 0 in A ---------------------
    print("\n[2] Conventions")
    for mbits in range(1 << 10):
        stamps = [i + 1 for i in range(10) if (mbits >> i) & 1]
        with_zero = [0] + stamps
        two_stamps = set([0]) | set(stamps) | set(a + b for a in stamps for b in stamps)
        two_fold = set(a + b for a in with_zero for b in with_zero)
        check(two_stamps == two_fold, "stamp vs 0-in-A mismatch " + str(stamps))
    print("  all 1024 stamp sets T in [1,10]: (<=2 stamps) == (T+{0})+(T+{0}); |A| = |T|+1")
    # the ratios depend on the shift but not asymptotically
    k = 12
    print("  k=12 (|A|, includes 0): n=%d  n/k^2=%s  (n+1)/k^2=%s  n/s^2=%s (s=11 stamps)"
          % (n2[k], dec(Fraction(n2[k], k * k), 6), dec(Fraction(n2[k] + 1, k * k), 6),
             dec(Fraction(n2[k], (k - 1) ** 2), 6)))
    # Stohr (via van Doorn-Monticone-Nathanson 2610.19470, External): n_h for |A|=3
    for h in range(2, 11):
        n, _ = max_range_generic(h, 3)
        check(n == (h * h + 6 * h + 1) // 4, "Stohr formula h=" + str(h))
    print("  |A|=3 (k=2 stamps): n_h = floor((h^2+6h+1)/4) for h=2..10 reproduced exactly")
    for h, kmax in ((3, 7), (4, 6)):
        row = [max_range_generic(h, kk)[0] for kk in range(1, kmax + 1)]
        print("  n_%d(k), k=1..%d (|A|=k incl. 0): %s" % (h, kmax, row))
        for kk in range(1, kmax + 1):
            check(row[kk - 1] + 1 <= comb(kk + h - 1, h), "pigeonhole h=" + str(h))

    # ---- 3. finite inequality n+1 < c(k^2+4k) and its sharpness ----------
    print("\n[3] Finite inequality  n+1 < c(k^2+4k),  k=|A| including 0")
    for name, c in (("50/111", C_LEAN), ("12500/28621", C_NOTE), ("1000/2297", C_PAPER)):
        for k in range(1, 13):
            check(n2[k] + 1 < c * (k * k + 4 * k), name + " fails k=" + str(k))
        # stamp convention s = k-1: n+1 < c((s+1)^2+4(s+1)) = c(s^2+6s+5)
        for k in range(2, 13):
            s = k - 1
            check(n2[k] + 1 < c * (s * s + 6 * s + 5), name + " stamp form k=" + str(k))
        # trivial pigeonhole N <= k(k+1)/2 already implies the inequality for small k
        kmax = 0
        k = 1
        while k * (k + 1) // 2 < c * (k * k + 4 * k):
            kmax = k
            k += 1
        for k in range(1, kmax + 1):
            check(Fraction(k * (k + 1), 2) < c * (k * k + 4 * k), "pigeonhole " + name)
        check(Fraction((kmax + 1) * (kmax + 2), 2) >= c * ((kmax + 1) ** 2 + 4 * (kmax + 1)),
              "pigeonhole threshold " + name)
        # minimal linear coefficient b with n+1 < c(k^2 + b k) on exact data k<=12
        bmin_k = [quot(n2[k] + 1, c) - k * k for k in range(1, 13)]
        top = max(range(12), key=lambda i: quot(bmin_k[i], i + 1))
        need = quot(bmin_k[top], top + 1)
        check(need < 4, "data need b<4")
        print("  c=%-12s %s  trivial pigeonhole proves it for k<=%d;"
              " exact data k<=12 need only b>=%s (at k=%d), proof uses b=4"
              % (name, dec(c, 8), kmax, dec(need, 4), top + 1))
        # the pure-quadratic form n+1 < c k^2 is false at small k (so a linear term is needed)
        bad = [k for k in range(1, 13) if not (n2[k] + 1 < c * k * k)]
        check(len(bad) > 0, "naive form unexpectedly true")
        print("      naive n+1 < c k^2 fails at k in %s" % bad)
    # reciprocal (minimum-cardinality) form: k_2(n) = min{k : n_2(k) >= n}
    for c in (C_LEAN, C_NOTE, C_PAPER):
        for n in range(0, n2[12] + 1):
            kk = min(k for k in range(1, 13) if n2[k] >= n)
            check(n + 1 < c * (kk * kk + 4 * kk), "min-cardinality form")
            check((kk + 2) ** 2 > 4 + quot(n + 1, c), "inverted form (k+2)^2 > 4+(n+1)/c")
    print("  minimum-cardinality inversion (k+2)^2 > 4+(n+1)/c verified for all n<=54, all three c")
    naive = [k for k in range(2, 13) if not (k * k > 2 * Fraction(2297, 2000) * n2[k])]
    print("  naive liminf-form k^2 > 2*B2*n (B2=2297/2000) fails at k in %s: asymptotic statement only" % naive)

    # ---- 4. small-N tail used in the W1-Q2 finite proof -------------------
    print("\n[4] Small-N cases of the finite proof (N=n+1<=6)")
    for c in (C_LEAN, C_NOTE):
        check(1 < c * 5, "k'=1")
        check(3 < c * 12, "k'=2, N<=3")
        check(all(6 < c * (kk * kk + 4 * kk) for kk in range(3, 200)), "k'>=3 N<=6")
        check(21 * c > 6, "21c>6")
    check(12 * B_NOTE < 21, "12B < 21 (W1-Q2)")
    print("  k'=1 (N<=1), k'=2 (N<=3), k'>=3 (k'^2+4k'>=21, N<=6): all below c(k^2+4k) for c=50/111, 12500/28621")

    # ---- 5. structural checks of the diagonal / collision transfer -------
    print("\n[5] Columns: r_j >= h! unless a repeated-entry tuple reaches j; exceptional columns <= C(h,2)|A'|^(h-1)")
    total = 0
    for h, m in ((2, 11), (3, 9), (4, 7)):
        sets = 0
        for mbits in range(1 << m):
            elems = [0] + [i + 1 for i in range(m) if (mbits >> i) & 1]
            n = mask_range(hfold(elems, h))
            if n < 0:
                continue
            width = n + 1
            ap = [a for a in elems if a <= n]
            rcount = [0] * width
            coll = set()
            for tup in itertools.product(ap, repeat=h):
                sm = sum(tup)
                if sm < width:
                    rcount[sm] += 1
                    if len(set(tup)) < h:
                        coll.add(sm)
            for j in range(width):
                check(rcount[j] >= 1, "uncovered column")
                check(rcount[j] >= factorial(h) or j in coll, "column neither h! nor collision")
            check(len(coll) <= comb(h, 2) * len(ap) ** (h - 1), "collision count")
            if h == 2:
                diag = set(2 * a for a in ap if 2 * a < width)
                check(len(diag) <= len(ap), "diagonal columns <= k'")
                for j in range(width):
                    check(rcount[j] + (1 if j in diag else 0) >= 2, "r_j + 1_diag >= 2")
            sets += 1
        total += sets
        print("  h=%d: all %d subsets of [0,%d] containing 0 pass" % (h, sets, m))
    check(total > 0, "no sets")

    # ---- 6. constants and the priority comparison ------------------------
    print("\n[6] Exact constants (limsup n_h(k)/k^h <= 1/(h! B_h); Yu: (1-eps_h)/h!)")
    check(quot(Fraction(1, 2), B_LEAN) == C_LEAN, "50/111 = 1/(2*111/100)")
    check(quot(Fraction(1, 2), B_NOTE) == C_NOTE, "12500/28621 = 1/(2B)")
    check(quot(Fraction(1, 2), B_BY_H[2]) == C_PAPER, "1000/2297 = 1/(2B)")
    check(quot(Fraction(1, 6), B_BY_H[3]) == Fraction(25, 171), "25/171")
    check(quot(Fraction(1, 24), B_BY_H[4]) == Fraction(25, 687), "25/687")
    check(quot(Fraction(1, 120), B_BY_H[5]) == Fraction(25, 3363), "25/3363")
    check(B_BY_H[2] > B_NOTE > B_LEAN > B2_CANDIDATE_P, "ordering of beta_2 lower bounds")
    for name, c in (("Lean 50/111", C_LEAN), ("note 12500/28621", C_NOTE), ("paper 1000/2297", C_PAPER)):
        print("  %-18s = %s   (Yu 0.4585: %s)" % (name, dec(c, 10), "stronger" if c < YU_2 else "weaker"))
        check(c < YU_2, name + " must beat Yu")
    check(C_LEAN < YU_2 and Fraction(4585, 10000) > Fraction(50, 111), "Lean coefficient lemma")
    # a beta_2 bound beats Yu iff beta_2 > 1/(2*0.4585)
    need2 = quot(Fraction(1, 2), YU_2)
    print("  beta_2 must exceed 1/(2*0.4585) = %s to beat Yu" % dec(need2, 8))
    check(B2_CANDIDATE_P < need2, "Candidate P beta_2>10899/10000 should NOT beat Yu")
    check(B_LEAN > need2 and B_NOTE > need2 and B_BY_H[2] > need2, "newer beta_2 beat Yu")
    print("  Candidate P v1 (beta_2 > 10899/10000 -> %s) does NOT beat Yu; 111/100 -> %s, 28621/25000 -> %s, 2297/2000 -> %s do"
          % (dec(quot(Fraction(1, 2), B2_CANDIDATE_P), 8), dec(C_LEAN, 8), dec(C_NOTE, 8), dec(C_PAPER, 8)))
    print("  cardinality form: liminf k^2/n >= 2*beta_2:  Yu %s   Lean %s   note %s   paper %s"
          % (dec(quot(1, YU_2), 4), dec(quot(1, C_LEAN), 4), dec(quot(1, C_NOTE), 4), dec(quot(1, C_PAPER), 4)))
    print("  restricted comparator (KKR 2018 sec 6.1 attribution, External): limsup <= 0.41983 -> reciprocal %s;"
          " unrestricted 0.45851 -> %s" % (dec(quot(1, YU_RESTRICTED), 4), dec(quot(1, KKR_UNRESTRICTED), 4)))
    check(YU_RESTRICTED < C_PAPER, "restricted constant is below ours (not comparable families)")
    print("  => on RESTRICTED bases 0.41983 < %s: our unrestricted theorem does not improve it" % dec(C_PAPER, 5))
    print("\n[7] Yu 2015 (eps_h from Faust-Tait v1 Thm 1.2, External) vs Phase 52 for h=2..10")
    print("  h  B_h          ours 1/(h! B_h)   Yu (1-eps)/h!   ratio ours/Yu   needed B_h to beat Yu")
    for h in range(2, 11):
        bh = B_BY_H[h]
        eps = EPS_FT[h]
        ours = quot(Fraction(1, factorial(h)), bh)
        yu = (1 - eps) * Fraction(1, factorial(h))
        need = quot(1, 1 - eps)
        check(bh > need, "beats Yu at h=" + str(h))
        check(ours < yu, "range form h=" + str(h))
        check(factorial(h) * bh > factorial(h) * need, "cardinality form h=" + str(h))
        print("  %-2d %-12s %-17s %-15s %-14s %s"
              % (h, str(bh), dec(ours * factorial(h), 8) + "/h!", dec(yu * factorial(h), 8) + "/h!",
                 dec(quot(ours, yu), 6), dec(need, 6)))
    # eps_h <= 0.0830 for all h (even: equal; odd: increases to 0.0830): uniform comparison
    check(Fraction(1000, 1121) < 1 - fr("0.0830"), "uniform h>=5 comparison, 1000/1121 < 0.917")
    print("  uniform: for every h>=5, 1/B_h = 1000/1121 = %s < 1-0.0830 = 0.9170 <= 1-eps_h"
          % dec(Fraction(1000, 1121), 6))
    print("\nALL CHECKS PASSED")


main()
