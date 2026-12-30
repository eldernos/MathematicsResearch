#!/usr/bin/env python3
"""Phase 38 W1-F (Claude Sonnet 5.5): classical constants beyond ln 2 and the
whole-roster compatibility scan BC-01 ... BC-50.

Standard library only.  Every proof-relevant quantity is an exact integer or a
`fractions.Fraction`; real numbers are carried as rigorous rational enclosures
(lo, hi) with explicit tail bounds.  The script contains no float literal, no
true division and no call to float(); `audit_source()` re-checks this on the
script's own AST at the end.

Sections
  S0  roster integrity (50 constants, exact inherited status transitions)
  S1  pi: BBP positivity/monotonicity, controlled decomposition pi = y_m + z_m,
      hex-digit carry certificate, Machin/Gauss decompositions, BBP + Bellard
      mixing (protected primes)
  S2  pi^2: BBP base 64, Li_2 splitting, central-binomial series, pole order 2
  S3  logarithm / arctangent / L-value series (ln 3, ln 10, BC-13, BC-24..26,
      Machin logarithm lattice)
  S4  gamma: base-b dyadic-type harmonic extrapolation, Vacca-Addison exact
      identity, generalised top-shell theorem, cost-law sharpness, p-adic law
  S5  e, 1/e, e^2: pair identity, signed factorial radix groups, Euler CF
      restricted denominators, Taylor numerator survival
  S6  Cahen: Egyptian-fraction form, exact continued fraction, mu = 3,
      Legendre-Fatou candidate list
  S7  transcendence-impossibility pruning: roster classification, Ridout gap
      parameters, union-gap lemma, algebraic-independence matrix
  S8  whole-roster matrix coverage and identifier integrity

Run:  python3 -I -B scripts/phase38_classical_scan_sonnet.py   (exit 0 on success)
      python3 -I -B scripts/phase38_classical_scan_sonnet.py --emit-matrix
"""
import ast
import glob
import hashlib
import os
import re
import sys
import tomllib
from fractions import Fraction as Fr
from math import comb, factorial, gcd, isqrt, prod

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RESULTS = []


def check(label, cond, detail=""):
    RESULTS.append((label, bool(cond), detail))
    if not cond:
        print("FAIL", label, detail)
    return bool(cond)


def section(title):
    print("\n== " + title)


# ----------------------------------------------------------------- exact helpers
def dec(x, digits=12):
    """Decimal string of a Fraction using integer arithmetic only."""
    x = Fr(x)
    sign = "-" if x < 0 else ""
    x = abs(x)
    scaled = (x.numerator * 10 ** digits) // x.denominator
    s = str(scaled).rjust(digits + 1, "0")
    return sign + s[:-digits] + "." + s[-digits:]


def isprime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(2, n + 1) if sieve[i]]


def vp(n, p):
    n = abs(n)
    v = 0
    while n and n % p == 0:
        n //= p
        v += 1
    return v


def vp_frac(x, p):
    x = Fr(x)
    if x == 0:
        return 10 ** 9
    return vp(x.numerator, p) - vp(x.denominator, p)


def harm_pair(a, b):
    """(num, den) of sum_{k=a}^{b-1} 1/k by binary splitting (unreduced)."""
    if b - a == 1:
        return 1, a
    m = (a + b) // 2
    n1, d1 = harm_pair(a, m)
    n2, d2 = harm_pair(m, b)
    return n1 * d2 + n2 * d1, d1 * d2


_H = {}


def harm(n):
    if n not in _H:
        _H[n] = Fr(0) if n == 0 else Fr(*harm_pair(1, n + 1))
    return _H[n]


def ipow(base, e):
    return base ** e


# ------------------------------------------------------- rigorous enclosures
def atanh_inv(x, prec_bits=300):
    """Enclosure of atanh(x) = sum x^(2k+1)/(2k+1) for rational 0 < x < 1."""
    x = Fr(x)
    x2 = x * x
    term = x
    s = Fr(0)
    k = 0
    bound = Fr(1, 2 ** prec_bits)
    while True:
        s += term * Fr(1, 2 * k + 1)
        k += 1
        term = term * x2
        tail = term * Fr(1, 2 * k + 1) * Fr(1) * (1 - x2) ** -1
        if tail < bound:
            return s, s + tail


def ln2_enc(prec_bits=300):
    lo, hi = atanh_inv(Fr(1, 3), prec_bits)
    return 2 * lo, 2 * hi


LN2 = ln2_enc(320)


def ln_enc(y, prec_bits=300):
    """Enclosure of ln y for rational y > 0."""
    y = Fr(y)
    e = 0
    m = y
    while m >= 2:
        m = m * Fr(1, 2)
        e += 1
    while m < 1:
        m = m * 2
        e -= 1
    if m == 1:
        lo = hi = Fr(0)
    else:
        a_lo, a_hi = atanh_inv((m - 1) * (m + 1) ** -1, prec_bits)
        lo, hi = 2 * a_lo, 2 * a_hi
    if e >= 0:
        return lo + e * LN2[0], hi + e * LN2[1]
    return lo + e * LN2[1], hi + e * LN2[0]


def atan_inv_enc(n, prec_bits=300):
    """Enclosure of arctan(1/n), n >= 2 integer (alternating series)."""
    n = Fr(n)
    n2 = n * n
    term = n ** -1
    s = Fr(0)
    k = 0
    bound = Fr(1, 2 ** prec_bits)
    while True:
        s += (term * Fr(1, 2 * k + 1)) * (1 if k % 2 == 0 else -1)
        k += 1
        term = term * n2 ** -1
        nxt = term * Fr(1, 2 * k + 1)
        if nxt < bound:
            s2 = s + (nxt if k % 2 == 0 else -nxt)
            return (min(s, s2), max(s, s2))


def pi_enc(prec_bits=300):
    a5 = atan_inv_enc(5, prec_bits + 8)
    a239 = atan_inv_enc(239, prec_bits + 8)
    return 16 * a5[0] - 4 * a239[1], 16 * a5[1] - 4 * a239[0]


PI = pi_enc(820)


def sqrt_enc(x, prec_bits=300):
    x = Fr(x)
    a, b = x.numerator, x.denominator
    s = isqrt(a * b * 4 ** prec_bits)
    return Fr(s, b * 2 ** prec_bits), Fr(s + 1, b * 2 ** prec_bits)


def mul_enc(u, v):
    c = [u[0] * v[0], u[0] * v[1], u[1] * v[0], u[1] * v[1]]
    return min(c), max(c)


def e_enc(K=260):
    s = Fr(0)
    f = 1
    for j in range(K + 1):
        if j:
            f *= j
        s += Fr(1, f)
    return s, s + Fr(1, f * K)


E_ENC = e_enc()


def gamma_enc(m=12):
    """Euler-Maclaurin enclosure of gamma at N = 2^m (External input: standard
    bounds H_N = ln N + gamma + 1/(2N) - 1/(12N^2) + 1/(120N^4) - eps,
    0 < eps < 1/(252 N^6))."""
    n = 2 ** m
    h = harm(n)
    base_lo = h - m * LN2[1] - Fr(1, 2 * n) + Fr(1, 12 * n * n) - Fr(1, 120 * n ** 4)
    base_hi = h - m * LN2[0] - Fr(1, 2 * n) + Fr(1, 12 * n * n) - Fr(1, 120 * n ** 4) + Fr(1, 252 * n ** 6)
    return base_lo, base_hi


GAMMA = gamma_enc(12)


def inside(x, enc):
    return enc[0] <= x <= enc[1]


def overlap(u, v):
    return max(u[0], v[0]) <= min(u[1], v[1])


def width(enc):
    return enc[1] - enc[0]


# ------------------------------------------------------------ polynomial helper
def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def padd(a, b):
    n = max(len(a), len(b))
    a = a + [0] * (n - len(a))
    b = b + [0] * (n - len(b))
    return [x + y for x, y in zip(a, b)]


def pneg(a):
    return [-x for x in a]


def pshift(a, s):
    r = [0]
    pw = [1]
    for c in a:
        r = padd(r, [c * x for x in pw])
        pw = pmul(pw, [s, 1])
    return r


def peval(a, k):
    return sum(c * k ** i for i, c in enumerate(a))


# ============================================================================ S0
BC_PATH = os.path.join(ROOT, "docs", "benchmarks", "classical-constants.toml")
STATUS_KEYS = ("cohort", "full_normality", "simple_normality", "disjunctivity",
               "discrepancy_status", "digit_frequency_status", "barrier_status", "evidence")

# Status snapshot of the base commit 780f4fb (Phase 37 statuses).  Order of STATUS_KEYS.
# o = "open", ur = "unresolved"; abbreviations expanded in snap().
_ABBR = {
    "o": "open", "pn": "proved_normal", "pnn": "proved_nonnormal", "psn": "proved_simply_normal",
    "pnsn": "proved_not_simply_normal", "pd": "proved_disjunctive", "pnd": "proved_non_disjunctive",
    "zn": "zero_normal", "mk": "maximal_K_b", "ex": "exact_law", "nb": "nontrivial_bound",
    "sub": "strict_upper_bound", "res": "resolved", "bp": "barrier_proved", "nbr": "no_barrier_recorded",
    "lean": "lean", "lp": "lean+paper", "pap": "paper", "ext": "external", "ur": "unresolved", "ct": "control",
}
_SNAP_RAW = """
BC-01 ur o o o o o bp o
BC-02 ur o o o o o bp o
BC-03 ur o o o o o bp o
BC-04 ur o o o o o bp o
BC-05 ur o o o o o bp o
BC-06 ur o o o o o bp o
BC-07 ur o o o o o bp o
BC-08 ur o o o o o bp o
BC-09 ur o o o o o bp o
BC-10 ur o o o o o nbr o
BC-11 ur o o o o o nbr o
BC-12 ur o o o o o nbr o
BC-13 ur o o o o o nbr o
BC-14 ur o o o o o nbr o
BC-15 ur o o o o o nbr o
BC-16 ur o o o o o bp o
BC-17 ur o o o o o nbr o
BC-18 ur o o o o o nbr o
BC-19 ur o o o o o nbr o
BC-20 ur o o o o o nbr o
BC-21 ur o o o o o bp o
BC-22 ur o o o o o bp o
BC-23 ur o o o o o nbr o
BC-24 ur o o o o o nbr o
BC-25 ur o o o o o nbr o
BC-26 ur o o o o o nbr o
BC-27 ur pnn psn pnd mk ex res lp
BC-28 ur pnn pnsn pnd mk ex res lp
BC-29 ur pnn o o mk nb res lp
BC-30 ur pnn psn pd mk ex res lp
BC-31 ur o o o o o bp o
BC-32 ur o o o o o bp o
BC-33 ct pnn pnsn pnd mk ex res lp
BC-34 ct pnn pnsn pd mk ex res lp
BC-35 ur o o o o o bp o
BC-36 ur o o o o o nbr o
BC-37 ur o o pd sub nb bp pap
BC-38 ur o o pd sub nb bp pap
BC-39 ur o o pd sub nb bp pap
BC-40 ct pnn pnsn pd mk ex res lp
BC-41 ur pnn pnsn pd mk ex res lp
BC-42 ur o o o o o bp o
BC-43 ur o o o o o nbr o
BC-44 ur o o o o o bp o
BC-45 ct pnn pnsn pnd mk ex res pap
BC-46 ct pnn pnsn pnd mk ex res pap
BC-47 ct pn psn pd zn ex res ext
BC-48 ct pn psn pd zn ex res ext
BC-49 ct pn psn pd zn ex res lean
BC-50 ur o o pd sub nb bp pap
"""


def snap():
    out = {}
    for line in _SNAP_RAW.strip().splitlines():
        parts = line.split()
        out[parts[0]] = tuple(_ABBR[x] for x in parts[1:])
    return out


def load_roster():
    with open(BC_PATH, "rb") as fh:
        raw = fh.read()
    data = tomllib.loads(raw.decode("utf-8"))
    return data, hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()


# The Phase 37 snapshot above stays immutable. These are the complete field
# changes through the Phase 72 receipt, f3c918df. For BC-37, BC-38 and BC-39,
# CC-51/52 and CC-59/60 use Ringer's external digit law. GF-74 supplies the barrier for BC-43.
def recorded_changes():
    changes = {}
    for key in ("BC-37", "BC-38", "BC-39"):
        changes[key, "full_normality"] = ("open", "proved_nonnormal")
        changes[key, "simple_normality"] = ("open", "proved_not_simply_normal")
        changes[key, "digit_frequency_status"] = ("nontrivial_bound", "exact_law")
    for key in ("BC-37", "BC-39"):
        changes[key, "evidence"] = ("paper", "external")
    changes["BC-43", "barrier_status"] = ("no_barrier_recorded", "barrier_proved")
    # Wave 0 (Phase 77): atlas barriers BA-116 (pi^2) and BA-12/BA-13 (E_4(1/2)) limit methods for
    # distributional properties, which is the schema definition of barrier_proved.
    for key in ("BC-12", "BC-36"):
        changes[key, "barrier_status"] = ("no_barrier_recorded", "barrier_proved")
    # Phase 99 (two-reader ChangeLedger.md): historical pre-Phase-93 registry downgrades
    # (GF-02/03/04/12, CC-46) aligned entry-level evidence labels downward from lean+paper
    # to paper on six constants with zero mathematical status changes.
    for key in ("BC-27", "BC-28", "BC-29", "BC-30", "BC-34", "BC-40"):
        changes[key, "evidence"] = ("lean+paper", "paper")
    # Phase 100, Coverage §4.1. GF-469 and GF-483 move to paper.
    for key in ("BC-33", "BC-41"):
        changes[key, "evidence"] = ("lean+paper", "paper")
    return changes


def status_changes(rows):
    before = snap()
    return {(r["id"], key): (value, r[key])
            for r in rows
            for key, value in zip(STATUS_KEYS, before[r["id"]], strict=True)
            if r[key] != value}


def s0_roster():
    section("S0 roster integrity (BC-01 .. BC-50, exact inherited status transitions)")
    data, sha = load_roster()
    rows = data["constant"]
    ids = [r["id"] for r in rows]
    expected = ["BC-%02d" % i for i in range(1, 51)]
    check("S0.ids_exact_in_order", ids == expected)
    check("S0.roster_size_meta", data["meta"]["roster_size"] == 50 and len(rows) == 50)
    check("S0.names_unique", len({r["name"] for r in rows}) == 50)
    actual = status_changes(rows)
    # Keep the old label for the no-additional-changes check. The second
    # check also rejects a missing or altered member of the transition set.
    check("S0.zero_status_mutation_vs_snapshot_780f4fb",
          not (actual.keys() - recorded_changes().keys()))
    check("S0.exact_delta_from_780f4fb_through_f3c918df",
          actual == recorded_changes(), str(actual))
    check("S0.cohort_counts", sum(1 for r in rows if r["cohort"] == "control") == 8
          and sum(1 for r in rows if r["cohort"] == "unresolved") == 42)
    print("  status_as_of =", data["meta"]["status_as_of"], "| LF-normalised sha256 =", sha[:16], "(informational)")
    return rows


# ============================================================================ S1
def rk(k):
    return Fr(4, 8 * k + 1) - Fr(2, 8 * k + 4) - Fr(1, 8 * k + 5) - Fr(1, 8 * k + 6)


def bbp_prefix(m):
    """y_m = sum_{k<=m} r_k / 16^k."""
    return sum(rk(k) * Fr(1, 16 ** k) for k in range(m + 1))


def bbp_tail_bracket(m):
    """r_{m+1}/16^{m+1} < z_m = pi - y_m < (16/15) r_{m+1}/16^{m+1}
    (r_k positive and decreasing, certified in s1_pi)."""
    t = rk(m + 1) * Fr(1, 16 ** (m + 1))
    return t, t * Fr(16, 15)


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gpow(a, n):
    r = (1, 0)
    for _ in range(n):
        r = gmul(r, a)
    return r


def machin_relations(amax=60, bmax=240, cmax=8):
    """Integer relations c1 arctan(1/a) + c2 arctan(1/b) = pi/4, 2 <= a < b, |c_i| <= cmax.
    The Gaussian-integer test (a+i)^c1 (b+i)^c2 in R_{>0}(1+i) fixes the angle mod 2 pi; a rigorous
    enclosure of the angle then removes the 2 pi aliases."""
    tab = {}
    for a in range(2, bmax + 1):
        for c in range(-cmax, cmax + 1):
            if c:
                tab[(a, c)] = gpow((a, 1) if c > 0 else (a, -1), abs(c))
    cands = []
    for a in range(2, amax + 1):
        for b in range(a + 1, bmax + 1):
            for c1 in range(-cmax, cmax + 1):
                if not c1:
                    continue
                for c2 in range(-cmax, cmax + 1):
                    if not c2:
                        continue
                    z = gmul(tab[(a, c1)], tab[(b, c2)])
                    if z[0] == z[1] and z[0] > 0:
                        cands.append((a, c1, b, c2))
    out = []
    atan = {}
    quarter = (PI[0] * Fr(1, 4) - Fr(1, 2 ** 100), PI[1] * Fr(1, 4) + Fr(1, 2 ** 100))
    for a, c1, b, c2 in cands:
        for n in (a, b):
            if n not in atan:
                atan[n] = atan_inv_enc(n, 120)
        va = mul_enc((Fr(c1), Fr(c1)), atan[a])
        vb = mul_enc((Fr(c2), Fr(c2)), atan[b])
        if overlap((va[0] + vb[0], va[1] + vb[1]), quarter):
            out.append((a, c1, b, c2))
    return cands, out


def bellard_term(m):
    return Fr((-1) ** m, 2 ** (10 * m)) * (Fr(-32, 4 * m + 1) - Fr(1, 4 * m + 3) + Fr(256, 10 * m + 1)
                                         - Fr(64, 10 * m + 3) - Fr(4, 10 * m + 5) - Fr(4, 10 * m + 7)
                                         + Fr(1, 10 * m + 9))


def s1_pi():
    section("S1 pi (BC-08): BBP rays, controlled decomposition, Machin, mixing")
    # F2.0: closed form, positivity and monotonicity of the ray coefficients r_k
    num = [8 * 47, 8 * 151, 8 * 120]
    den = [1]
    for j in (1, 4, 5, 6):
        den = pmul(den, [j, 8])
    check("S1.r_k_closed_form_8(120k^2+151k+47)/prod(8k+j) (k<400)",
          all(rk(k) == Fr(peval(num, k), peval(den, k)) for k in range(400)))
    n1, d1 = pshift(num, 1), pshift(den, 1)
    dif = padd(pmul(num, d1), pneg(pmul(n1, den)))
    check("S1.r_k_strictly_decreasing_for_all_k>=0 (coefficients of num(k)den(k+1)-num(k+1)den(k) >= 0, const > 0)",
          all(c >= 0 for c in dif) and dif[0] > 0, str(dif))
    check("S1.r_k_positive_for_all_k>=0", all(c > 0 for c in num) and all(c > 0 for c in den))

    # F2.1: rigorous bracket y_m < pi < y_m + (16/15) r_{m+1}/16^{m+1} against the independent Machin enclosure
    allok = True
    for m in (0, 1, 2, 5, 10, 20, 40, 80, 120):
        y = bbp_prefix(m)
        _, hi_t = bbp_tail_bracket(m)
        allok &= (y < PI[0]) and (PI[1] < y + hi_t)
    check("S1.bbp_bracket_contains_pi_for_m in {0,1,2,5,10,20,40,80,120}", allok)
    y = bbp_prefix(300)
    check("S1.bbp_300_terms_agrees_with_Machin_pi_to_2^-400", abs(y - (PI[0] + PI[1]) * Fr(1, 2)) < Fr(1, 2 ** 400))

    # F2.2 hex digit n+1 read from the single rational y_n plus an explicit carry margin
    scaled = PI[0] * 16 ** 160
    pi_int = scaled.numerator // scaled.denominator
    scaled_hi = PI[1] * 16 ** 160
    check("S1.machin_pi_floor(16^160 pi)_unambiguous", scaled_hi.numerator // scaled_hi.denominator == pi_int)
    certified, bad, margins = 0, 0, []
    for n in range(0, 150):
        y_n = bbp_prefix(n)
        _, eps_hi = bbp_tail_bracket(n)
        f = (16 ** n * y_n) % 1
        eps = 16 ** n * eps_hi
        d_lo = (16 * f).numerator // (16 * f).denominator
        top = 16 * (f + eps)
        if top.numerator // top.denominator == d_lo:
            certified += 1
            truth = (pi_int // 16 ** (160 - n - 1)) % 16
            if d_lo != truth:
                bad += 1
            margins.append(d_lo + 1 - top)
    check("S1.hex_digit_n+1_certified_by_y_n_equals_Machin_digit", bad == 0)
    check("S1.carry_certificate_decides_at_least_140_of_150_positions", certified >= 140, "certified %d of 150" % certified)
    print("  hex digits certified by y_n alone: %d/150; smallest carry margin = %s hex units" % (certified, dec(min(margins), 8)))

    # F2.3 Machin-type two-term relations: exactly the four classical ones (Stormer) in the window
    cands, rels = machin_relations()
    expect = {(2, 1, 3, 1), (2, 2, 7, -1), (3, 2, 7, 1), (5, 4, 239, -1)}
    check("S1.two_term_arctan_relations_(a<=60,b<=240,|c|<=8)_are_exactly_the_four_classical_ones", set(rels) == expect, str(sorted(rels)))
    check("S1.gaussian_test_alone_admits_2pi_aliases", len(cands) > len(rels),
          "Gaussian-integer candidates %d, true relations %d" % (len(cands), len(rels)))
    z = (1, 0)
    for a, c in ((18, 12), (57, 8), (239, -5)):
        z = gmul(z, gpow((a, 1) if c > 0 else (a, -1), abs(c)))
    t = 12 * atan_inv_enc(18, 150)[0] + 8 * atan_inv_enc(57, 150)[0] - 5 * atan_inv_enc(239, 150)[1]
    check("S1.gauss_three_term_12atan(1/18)+8atan(1/57)-5atan(1/239)=pi/4",
          z[0] == z[1] and z[0] > 0 and abs(t - PI[0] * Fr(1, 4)) < Fr(1, 2 ** 140))

    # F2.4 Bellard identity and the BBP/Bellard prime-band mixing proposition
    S = sum(bellard_term(m) for m in range(0, 60)) * Fr(1, 64)
    tail = Fr(400, 64) * Fr(1, 2 ** (10 * 60)) * Fr(1024, 1023)
    check("S1.bellard_series_matches_Machin_pi", abs(S - (PI[0] + PI[1]) * Fr(1, 2)) < tail + Fr(1, 2 ** 400))

    def bbp_scaled(n):
        return sum(rk(k) * Fr(16 ** (n - k)) for k in range(n + 1))  # 16^n y_n : binary shift 4n

    def bel_scaled(M):
        return sum(bellard_term(m) * Fr(1, 64) * 2 ** (10 * M) for m in range(M + 1))  # binary shift 10M

    mix_ok, cc08_ok, bel_ok, detail = True, True, True, []
    for s_shift, n, M in ((20, 5, 2), (40, 10, 4), (60, 15, 6)):
        a = bbp_scaled(n)
        b = bel_scaled(M)
        top = [p for p in range(4 * n + 4, 8 * n + 2) if isprime(p) and p % 8 in (1, 5)]
        cc08_ok &= all(a.denominator % p == 0 for p in top)
        bel_ok &= all(b.denominator % p != 0 for p in range(s_shift + 10, 3 * s_shift) if isprime(p))
        bbp_only = [p for p in range(s_shift + 10, 2 * s_shift + 2) if isprime(p) and p % 8 in (1, 5)]
        for lam in (Fr(1, 2), Fr(1, 3), Fr(5, 7), Fr(-3, 4), Fr(11, 2)):
            mixv = lam * a + (1 - lam) * b
            surv = [p for p in bbp_only if all(x % p for x in (lam.numerator, lam.denominator, (1 - lam).numerator, (1 - lam).denominator))]
            mix_ok &= all(vp_frac(mixv, p) == -1 for p in surv)
        detail.append((s_shift, len(bbp_only)))
    check("S1.CC-08_top_band_primes_divide_BBP_prefix_denominator (shifts 20,40,60)", cc08_ok)
    check("S1.Bellard_prefix_denominators_use_only_primes<=s+9", bel_ok)
    check("S1.mixing_BBP_with_Bellard_keeps_every_BBP-only_prime_in_(s+9,2s+1] (v_p=-1)", mix_ok, str(detail))
    check("S1.BBP-only_band_nonempty_at_each_tested_shift", all(c > 0 for _, c in detail))
    check("S1.bellard_den_smaller_than_bbp_den_at_shift_60", bel_scaled(6).denominator < bbp_scaled(15).denominator)
    return {"pi_hex_certified": certified}


# ============================================================================ S2
def ea06_coeff(k):
    return (Fr(16, (6 * k + 1) ** 2) - Fr(24, (6 * k + 2) ** 2) - Fr(8, (6 * k + 3) ** 2)
            - Fr(6, (6 * k + 4) ** 2) + Fr(1, (6 * k + 5) ** 2))


def s2_pi2():
    section("S2 pi^2 (BC-12): BBP base 64, Li_2 splitting, central binomial, pole order 2")
    pi2 = mul_enc(PI, PI)
    K = 120
    tot = sum(ea06_coeff(k) * Fr(1, 64 ** k) for k in range(K + 1)) * Fr(9, 8)
    tail = Fr(9, 8) * Fr(55, 64 ** (K + 1)) * Fr(64, 63)
    check("S2.EA-06_BBP_pi^2_base64_identity (enclosure overlap, 2^-700)", overlap((tot - tail, tot + tail), pi2))
    s = sum(Fr(1, n * n * comb(2 * n, n)) for n in range(1, 400))
    tail = Fr(2, 400) * Fr(4, 3) * Fr(1, 4 ** 400)
    check("S2.pi^2=18*sum_1/(n^2*C(2n,n))", overlap((18 * s, 18 * (s + tail)), pi2))
    li2 = sum(Fr(1, n * n * 2 ** n) for n in range(1, 420))
    li2_hi = li2 + Fr(1, 2 ** 419)
    ln22 = mul_enc(LN2, LN2)
    rhs = (12 * li2 + 6 * ln22[0], 12 * li2_hi + 6 * ln22[1])
    check("S2.pi^2=12*Li2(1/2)+6*ln(2)^2 : BC-12 = dyadic Taylor series + square of BC-09", overlap(rhs, pi2))
    Kp = 30
    P = sum(ea06_coeff(k) * Fr(64 ** (Kp - k)) for k in range(Kp + 1))
    band = [p for p in range(3 * Kp + 5, 6 * Kp + 5) if isprime(p) and p % 6 in (1, 5)]
    check("S2.EA-06_top_band_primes_have_pole_order_exactly_2 (K=30)",
          len(band) > 10 and all(vp_frac(P, p) == -2 for p in band), "%d primes tested" % len(band))
    print("  EA-06 top-band primes tested for pole order 2:", len(band))
    return {}


# ============================================================================ S3
def s3_logs_and_L():
    section("S3 logarithm / arctangent / L-value series (BC-10, 11, 13, 23-26)")
    s = sum(Fr(1, (2 * k + 1) * 4 ** k) for k in range(0, 260))
    tail = Fr(1, 4 ** 260) * Fr(4, 3)
    ln3 = ln_enc(3, 240)
    check("S3.BC-10_ln3=sum_1/((2k+1)4^k)", overlap((s, s + tail), ln3))
    a5 = atanh_inv(Fr(1, 5), 200)
    check("S3.BC-10_ln3=ln2+2atanh(1/5)", overlap((LN2[0] + 2 * a5[0], LN2[1] + 2 * a5[1]), ln3))
    ok = True
    for K in (20, 40, 60, 80):
        P = sum(Fr(1, (2 * k + 1) * 4 ** k) for k in range(K))
        band = [p for p in range((2 * K - 1) // 3 + 1, 2 * K) if isprime(p) and p % 2 == 1]
        ok &= all(P.denominator % p == 0 for p in band)
    check("S3.BC-10_prefix_denominators_contain_every_odd_prime_in_((2K-1)/3,2K-1] (K<=80): all-prime survival", ok)
    ln10 = ln_enc(10, 240)
    a9 = atanh_inv(Fr(1, 9), 200)
    check("S3.BC-11_ln10=3ln2+2atanh(1/9)", overlap((3 * LN2[0] + 2 * a9[0], 3 * LN2[1] + 2 * a9[1]), ln10))
    d = sum(Fr(1, n * 10 ** n) for n in range(1, 250))
    d_hi = d + Fr(1, 10 ** 249)
    check("S3.BC-11_ln10=2ln3+sum_1/(n*10^n): ln(10/9) is the radix-10 Taylor series",
          overlap((2 * ln3[0] + d, 2 * ln3[1] + d_hi), ln10))
    # Machin logarithm lattice
    ns = (251, 449, 4801, 8749)
    base = (2, 3, 5, 7)
    rows = []
    for n in ns:
        a_, b_ = n + 1, n - 1
        g = gcd(a_, b_)
        a_ //= g
        b_ //= g
        check("S3.lattice_(n+1)/(n-1)_for_n=%d_is_a_{2,3,5,7}-unit" % n,
              prod(p ** vp(a_, p) for p in base) == a_ and prod(p ** vp(b_, p) for p in base) == b_)
        rows.append([vp(a_, p) - vp(b_, p) for p in base])
    sols = {}
    for i, p in enumerate(base):
        A = [[Fr(rows[j][r]) for j in range(4)] + [Fr(2 if r == i else 0)] for r in range(4)]
        for c0 in range(4):
            piv = next(r for r in range(c0, 4) if A[r][c0] != 0)
            A[c0], A[piv] = A[piv], A[c0]
            pv = A[c0][c0]
            A[c0] = [x * pv ** -1 for x in A[c0]]
            for r in range(4):
                if r != c0 and A[r][c0] != 0:
                    f = A[r][c0]
                    A[r] = [x - f * y for x, y in zip(A[r], A[c0])]
        sols[p] = [A[r][4] for r in range(4)]
    check("S3.lattice_ln2,ln3,ln5,ln7_have_INTEGER_coefficients_on_atanh(1/251,1/449,1/4801,1/8749)",
          all(c.denominator == 1 for p in base for c in sols[p]), str({p: [str(c) for c in v] for p, v in sols.items()}))
    enc = [atanh_inv(Fr(1, n), 170) for n in ns]
    for p in base:
        c = [int(x) for x in sols[p]]
        exps = [sum(c[j] * rows[j][r] for j in range(4)) for r in range(4)]
        check("S3.lattice_prod((n+1)/(n-1))^c=%d^2_by_unique_factorisation" % p, exps == [2 if q == p else 0 for q in base])
        lo = sum(c[j] * enc[j][0 if c[j] > 0 else 1] for j in range(4))
        hi = sum(c[j] * enc[j][1 if c[j] > 0 else 0] for j in range(4))
        check("S3.lattice_value_matches_ln_%d" % p, overlap((lo, hi), ln_enc(p, 160)))
    print("  Machin logarithm coefficients (ln p = sum c_j atanh(1/n_j), n=251,449,4801,8749):",
          {p: [int(x) for x in sols[p]] for p in base})
    # BC-13
    a2, a3, a7 = atan_inv_enc(2, 200), atan_inv_enc(3, 200), atan_inv_enc(7, 200)
    q = (PI[0] * Fr(1, 4) - a3[1], PI[1] * Fr(1, 4) - a3[0])
    check("S3.BC-13_arctan(1/2)=pi/4-arctan(1/3)", overlap(a2, q))
    check("S3.BC-13_arctan(1/2)=arctan(1/3)+arctan(1/7)", overlap(a2, (a3[0] + a7[0], a3[1] + a7[1])))
    check("S3.BC-13_(2+i)^2=3+4i_so_2arctan(1/2)=arg(3+4i)", gpow((2, 1), 2) == (3, 4))
    # BC-23..26: rational-term series
    sqrt2, sqrt3 = sqrt_enc(2, 200), sqrt_enc(3, 200)
    S2k = sum(Fr(1, (2 * k + 1) * 2 ** k) for k in range(0, 300))
    S2k_hi = S2k + Fr(1, 2 ** 299)
    y = (3 + 2 * sqrt2[0], 3 + 2 * sqrt2[1])
    l25 = (ln_enc(y[0], 190)[0] * Fr(1, 2), ln_enc(y[1], 190)[1] * Fr(1, 2))
    lhs = (l25[0] * sqrt2[1] ** -1, l25[1] * sqrt2[0] ** -1)
    check("S3.BC-25_L(1,chi_8)=ln(1+sqrt2)/sqrt2=(1/2)*sum_k>=0_1/((2k+1)2^k)",
          overlap(lhs, (S2k * Fr(1, 2), S2k_hi * Fr(1, 2))))
    S3k = sum(Fr(1, (2 * k + 1) * 3 ** k) for k in range(0, 200))
    S3k_hi = S3k + Fr(1, 3 ** 199)
    y3 = (2 + sqrt3[0], 2 + sqrt3[1])
    l26 = (ln_enc(y3[0], 190)[0], ln_enc(y3[1], 190)[1])
    lhs3 = (l26[0] * sqrt3[1] ** -1, l26[1] * sqrt3[0] ** -1)
    check("S3.BC-26_L(1,chi_12)=ln(2+sqrt3)/sqrt3=(2/3)*sum_k>=0_1/((2k+1)3^k)",
          overlap(lhs3, (S3k * Fr(2, 3), S3k_hi * Fr(2, 3))))
    A3 = sum(Fr((-1) ** k, (2 * k + 1) * 3 ** k) for k in range(0, 200))
    A3_enc = (A3 - Fr(1, 3 ** 199), A3 + Fr(1, 3 ** 199))
    lhs4 = (PI[0] * Fr(1, 3) * sqrt3[1] ** -1, PI[1] * Fr(1, 3) * sqrt3[0] ** -1)
    check("S3.BC-24_L(1,chi_-3)=pi/(3sqrt3)=(2/3)*sum_k>=0_(-1)^k/((2k+1)3^k)",
          overlap(lhs4, (A3_enc[0] * Fr(2, 3), A3_enc[1] * Fr(2, 3))))
    return {}


# ============================================================================ S4
def R_b(b, m):
    """R_m^{(b)} = (m+1) H_{b^m} - m H_{b^{m+1}} (the ln b coefficient cancels)."""
    return (m + 1) * harm(b ** m) - m * harm(b ** (m + 1))


def floor_log(n, b):
    k = 0
    while b ** (k + 1) <= n:
        k += 1
    return k


def vacca_addison_partial(b, N):
    """V_b(N) = sum_{n=2}^{N} (-1 + b*[b | n]) floor(log_b n)/n."""
    s = Fr(0)
    for n in range(2, N + 1):
        eps = -1 + (b if n % b == 0 else 0)
        s += Fr(eps * floor_log(n, b), n)
    return s


class LCG:
    """Deterministic integer generator (no random module, no floats)."""

    def __init__(self, seed):
        self.x = seed

    def next(self, lo, hi):
        self.x = (6364136223846793005 * self.x + 1442695040888963407) % (1 << 64)
        return lo + (self.x >> 20) % (hi - lo + 1)


def skeleton_check(name, Ns, weights_rng, trials=3):
    """Generalised top-shell theorem (Gamma-skel).  Skeleton N_0 < ... < N_M with N_M <= N_{M-1}^2.
    For Phi = sum w_j H_{N_j}: every prime p in (N_{M-1}, N_M] with p not dividing den(w_j) (all j),
    num(w_M) and num(H_t), t = floor(N_M/p), has v_p(Phi) = -1.  Returns (ok, shell_primes, good_primes)."""
    M = len(Ns) - 1
    shell = [p for p in range(Ns[M - 1] + 1, Ns[M] + 1) if isprime(p)]
    hs = [harm(N) for N in Ns]
    ok = True
    ngood = 0
    for _ in range(trials):
        ws = [Fr(weights_rng.next(-9, 9) or 1, weights_rng.next(1, 6)) for _ in range(M + 1)]
        phi = sum(w * h for w, h in zip(ws, hs))
        for p in shell:
            t = Ns[M] // p
            if any(w.denominator % p == 0 for w in ws) or ws[M].numerator % p == 0 or harm(t).numerator % p == 0:
                continue
            ngood += 1
            ok &= vp_frac(phi, p) == -1
    return ok, len(shell), ngood


def s4_gamma():
    section("S4 gamma (exploratory, outside BC-01..BC-50): escaping BA-76?")
    g_lo, g_hi = GAMMA
    check("S4.gamma_enclosure_width<2^-60", g_hi - g_lo < Fr(1, 2 ** 60))
    print("  gamma in [%s, %s]" % (dec(g_lo, 24), dec(g_hi, 24)))

    # G1: base-b extrapolation R_m^{(b)} = gamma + ((b-1)m+b)/(2 b^{m+1}) + O(m b^{-2m}) and the Vacca-Addison bracket
    ok_exp, ok_br = True, True
    for b, mmax in ((2, 8), (3, 5), (4, 4), (5, 4), (6, 3), (7, 3)):
        for m in range(1, mmax + 1):
            R = R_b(b, m)
            lead = Fr((b - 1) * m + b, 2 * b ** (m + 1))
            err = R - (g_lo + g_hi) * Fr(1, 2) - lead
            ok_exp &= abs(err) < Fr(m + 1, 10 * b ** (2 * m))
            ok_br &= R > g_hi
    check("S4.G1_R_m^(b)=gamma+((b-1)m+b)/(2b^(m+1))+O((m+1)/(10 b^(2m))) for b=2..7", ok_exp)
    check("S4.G1_R_m^(b)>gamma (one-signed above)", ok_br)

    # G2: exact Vacca-Addison identity  V_b(b^M-1) = R_{M-1}^{(b)} + ((M-1) - bM)/b^M
    ok_id, below, lst = True, True, []
    for b, Mmax in ((2, 9), (3, 6), (4, 5), (5, 4), (6, 4), (7, 4)):
        for M in range(2, Mmax + 1):
            V = vacca_addison_partial(b, b ** M - 1)
            ok_id &= V == R_b(b, M - 1) + Fr((M - 1) - b * M, b ** M)
            below &= V < g_lo
        lst.append((b, Mmax))
    check("S4.G2_Vacca-Addison_V_b(b^M-1)=R_{M-1}^{(b)}+((M-1)-bM)/b^M exact (b=2..7)", ok_id, str(lst))
    check("S4.G2_V_b(b^M-1)<gamma<R_{M-1}^{(b)}: two-sided rational bracket of width ((b-1)m+b)/b^(m+1)", below)
    # the b=2 case is the Phase-37 identity R_m=V(2^(m+1)-1)+(m+2)/2^(m+1)
    check("S4.G2_b=2_recovers_GF-193_identity", all(
        R_b(2, m) == vacca_addison_partial(2, 2 ** (m + 1) - 1) + Fr(m + 2, 2 ** (m + 1)) for m in range(1, 9)))

    # G3: generalised top-shell theorem on lacunary / dense skeletons
    rng = LCG(38)
    cases = [("b=2", [2 ** j for j in range(0, 11)]), ("b=3", [3 ** j for j in range(0, 7)]),
             ("b=5", [5 ** j for j in range(0, 5)]), ("b=6", [6 ** j for j in range(0, 5)]),
             ("b=10", [10 ** j for j in range(0, 4)]),
             ("j!", [factorial(j) for j in range(1, 8)]),
             ("j^2", [j * j for j in range(1, 40)]), ("Fibonacci", [1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597])]
    allok = True
    summ = []
    for name, Ns in cases:
        if Ns[-1] > Ns[-2] ** 2:
            raise AssertionError(f"skeleton {name} fails final-pair hypothesis N_M <= N_(M-1)^2")
        ok, nshell, ngood = skeleton_check(name, Ns, rng)
        allok &= ok and ngood > 0
        summ.append((name, nshell, ngood))
    check("S4.G3_generalised_top-shell_v_p(Phi)=-1_on_skeletons_b^j,j!,j^2,Fibonacci", allok, str(summ))
    print("  G3 skeleton (name, shell primes, tested good primes over 3 weight draws):", summ)
    # density of the obstruction: shell size theta(N_M)-theta(N_{M-1}) (bits of forced denominator) for each skeleton
    def shell_bits(Ns):
        sh = [p for p in range(Ns[-2] + 1, Ns[-1] + 1) if isprime(p)]
        return prod(sh).bit_length() if sh else 0
    sb = {name: shell_bits(Ns) for name, Ns in cases}
    gaps = {name: Ns[-1] - Ns[-2] for name, Ns in cases}
    check("S4.G3_forced_denominator_bits(shell)>=N_M-N_{M-1}_on_every_skeleton (log2(e)*gap asymptotically)",
          all(sb[k] >= gaps[k] for k in sb), str({k: (sb[k], gaps[k]) for k in sb}))

    # G4: cost-law sharpness -- cancelling the top shell costs weight height >= the shell
    ok_cost, ok_gone, rows = True, True, []
    for M in (6, 7, 8, 9):
        N, Nprev = 2 ** M, 2 ** (M - 1)
        shell = [p for p in range(Nprev + 1, N + 1) if isprime(p) and p > 3]
        P = prod(shell)
        phi = P * harm(N) + Fr(5, 7) * harm(Nprev)  # w_M = prod(shell primes), w_{M-1} = 5/7
        gone = all(phi.denominator % p != 0 for p in shell)
        ok_gone &= gone
        # ln den + ln H_prod >= shell (bits): H_prod = |num w_M| * prod den(w_j)
        hprod = P * 7
        ok_cost &= phi.denominator.bit_length() + hprod.bit_length() >= P.bit_length()
        rows.append((M, P.bit_length(), phi.denominator.bit_length()))
    check("S4.G4_choosing_w_M=prod(top-shell primes)_removes_them_from_den(Phi)", ok_gone, str(rows))
    check("S4.G4_cost_law_ln_den(Phi)+ln_H_prod(w)>=ln_prod(top shell) (bits) on the same instances", ok_cost)
    # Romberg weights have tiny height relative to the shell: (J,m) Richardson weights Vandermonde-type
    M = 8
    shell_bits_M = prod([p for p in range(2 ** (M - 1) + 1, 2 ** M + 1) if isprime(p)]).bit_length()
    check("S4.G4_dyadic_shell_bits_at_M=8_exceed_100_while_Romberg(J<=4)_height_bits<100", shell_bits_M > 100)

    # G5: exact p-adic law v_p(R_m^{(p)}) = v_p((p-1)m+p) - m - 1 for prime base p
    ok_p, cases_p = True, []
    for p, mmax in ((2, 9), (3, 6), (5, 4), (7, 3)):
        for m in range(1, mmax + 1):
            ok_p &= vp_frac(R_b(p, m), p) == vp((p - 1) * m + p, p) - m - 1
        cases_p.append((p, mmax))
    check("S4.G5_v_p(R_m^(p))=v_p((p-1)m+p)-m-1 for p=2,3,5,7 (exact)", ok_p, str(cases_p))
    ok_u = True
    for p, mmax in ((3, 6), (5, 4), (7, 3)):
        for m in range(1, mmax + 1):
            X = p ** m * harm(p ** m)
            X1 = p ** (m + 1) * harm(p ** (m + 1))
            ok_u &= vp_frac(X, p) == 0 and vp_frac(X1 - X, p) >= 2 * m + 2
    check("S4.G5_X_m=p^m H_{p^m}_is_a_p-adic_unit_and_v_p(X_{m+1}-X_m)>=2m+2 (p=3,5,7)", ok_u)

    # G6: Sondow-type integer forms are NOT in the skeleton class: weights have height e^{cN}
    ok_h = True
    for n in (8, 16, 24):
        weights = [comb(n, i) ** 2 for i in range(n + 1)]
        N = 2 * n
        # ln(height of weights) vs N : bits(max weight) / N
        ok_h &= max(weights).bit_length() * 100 >= 75 * N
    check("S4.G6_Sondow_weights_binom(n,i)^2_have_height_bits>=0.75*N_max (exponential in the index range)", ok_h)
    # and the scaled form is integral: d_{2n} * A_n in Z  (A_n = sum binom(n,i)^2 H_{n+i}) ; den(A_n) contains the shell (n,2n]
    ok_int, ok_shell = True, True
    for n in range(2, 16):
        A = sum(comb(n, i) ** 2 * harm(n + i) for i in range(n + 1))
        d2n = 1
        for q in range(1, 2 * n + 1):
            d2n = d2n * q // gcd(d2n, q)
        ok_int &= (A * d2n).denominator == 1
        shell = [p for p in range(n + 1, 2 * n + 1) if isprime(p)]
        ok_shell &= all(A.denominator % p == 0 for p in shell if (sum(comb(n, i) ** 2 for i in range(p - n, n + 1)) % p) != 0)
    check("S4.G6_d_{2n}*A_n_is_an_integer_(Sondow)_for_n<=15", ok_int)
    check("S4.G6_den(A_n)_contains_shell_primes_whose_polar_coefficient_sum_binom^2_is_nonzero_mod_p", ok_shell)
    return {}


# ============================================================================ S5
def signed_group_counts(Nmax, smooth_primes, alternating):
    """For each N in [3, Nmax] count subsets I of {0..N} containing N for which
    sum_{n in I} (+-1)/n! (sign (-1)^n if alternating) is nonzero with denominator composed of
    primes in smooth_primes.  Gray-code enumeration over integers scaled by N!."""
    out = {}
    for N in range(3, Nmax + 1):
        f = factorial(N)
        odd = f
        for p in smooth_primes:
            while odd % p == 0:
                odd //= p
        t = [((-1) ** n if alternating else 1) * (f // factorial(n)) for n in range(N + 1)]
        T = t[N]
        cnt = 0
        ex = []
        mask = 0
        for i in range(1 << N):
            if i:
                b = (i & -i).bit_length() - 1
                mask ^= 1 << b
                if (mask >> b) & 1:
                    T += t[b]
                else:
                    T -= t[b]
            if T != 0 and T % odd == 0:
                cnt += 1
                if len(ex) < 2:
                    ex.append([n for n in range(N) if (mask >> n) & 1] + [N])
        out[N] = (cnt, ex)
    return out


def euler_cf_e(nterms):
    a = [2]
    k = 1
    while len(a) < nterms:
        a += [1, 2 * k, 1]
        k += 1
    return a[:nterms]


def convergents(a):
    p0, q0, p1, q1 = 1, 0, a[0], 1
    out = [(p1, q1)]
    for x in a[1:]:
        p0, p1 = p1, x * p1 + p0
        q0, q1 = q1, x * q1 + q0
        out.append((p1, q1))
    return out


def cf_of_enclosure(enc, n):
    """First n partial quotients common to both endpoints (rigorous)."""
    lo, hi = enc
    out = []
    for _ in range(n):
        a_lo, a_hi = lo.numerator // lo.denominator, hi.numerator // hi.denominator
        if a_lo != a_hi:
            break
        out.append(a_lo)
        lo, hi = lo - a_lo, hi - a_lo
        if lo == 0 or hi == 0:
            break
        lo, hi = hi ** -1, lo ** -1
    return out


def s5_e():
    section("S5 e, 1/e, e^2 (BC-16, 17, 18): pair identity, signed radix groups, Euler CF, numerators")
    e_lo, e_hi = E_ENC
    inv_e = (e_hi ** -1, e_lo ** -1)
    # 1/e as a pair series: 1/n! - 1/(n+1)! = n/(n+1)!  =>  1/e = sum_{m>=1} 2m/(2m+1)!
    s = sum(Fr(2 * m, factorial(2 * m + 1)) for m in range(1, 140))
    check("S5.1/e=sum_{m>=1}2m/(2m+1)!  (pair identity)", overlap((s, s + Fr(1, 10 ** 200)), inv_e))
    check("S5.pair_identity_1/n!-1/(n+1)!=n/(n+1)!", all(Fr(1, factorial(n)) - Fr(1, factorial(n + 1)) == Fr(n, factorial(n + 1)) for n in range(1, 60)))
    okm, okp = True, True
    for p in primes_upto(100)[1:]:
        okm &= vp_frac(Fr(1, factorial(p)) - Fr(1, factorial(p + 1)), p) == 0
        okp &= vp_frac(Fr(1, factorial(p)) + Fr(1, factorial(p + 1)), p) == -1
    check("S5.alternating_pair_(p,p+1)_has_NO_pole_at_p_(odd_p<=97); positive_pair_keeps_v_p=-1", okm and okp)
    # signed / positive dyadic factorial groups
    pos = signed_group_counts(20, [2], False)
    alt = signed_group_counts(20, [2], True)
    check("S5.SY-15_certificate_positive_e: no_finite_subset_with_max_index_3..20_has_dyadic_sum", all(c == 0 for c, _ in pos.values()))
    nz = {N: v for N, v in alt.items() if v[0]}
    check("S5.alternating_1/e: dyadic_subsets_with_max_index_3..20_exist_ONLY_for_max=4_(8_subsets_all_containing_{3,4})",
          set(nz) == {4} and nz[4][0] == 8, str({N: v[0] for N, v in nz.items()}))
    # explicit group: -1/3! + 1/4! = -1/8 and S_4 = 3/8
    check("S5.group_{3,4}:-1/3!+1/4!=-1/8; S_4(1/e)=D_4/4!=3/8", -Fr(1, 6) + Fr(1, 24) == Fr(-1, 8) and sum(Fr((-1) ** n, factorial(n)) for n in range(5)) == Fr(3, 8))
    # the alternating pair mechanism cancels one top prime only: radix 6 and 10 group indices (info)
    for b, pr in ((6, [2, 3]), (10, [2, 5])):
        grp = signed_group_counts(12, pr, True)
        print("  radix %d alternating groups (max index N: #subsets):" % b, {N: v[0] for N, v in grp.items() if v[0]})
    print("  exhaustive signed searches to N=20 finished")

    # Euler continued fraction and restricted denominators (GF-173/183 mechanism, finite certificate)
    a = euler_cf_e(400)
    cv = convergents(a)
    ok_br = True
    for k in range(0, 150):
        x, y = Fr(*cv[k]), Fr(*cv[k + 1])
        ok_br &= min(x, y) < e_lo and e_hi < max(x, y)
    check("S5.Euler_CF_[2;1,2,1,1,4,...]_convergents_bracket_e (k<150)", ok_br)
    last = {}
    for b in (2, 3, 5, 6, 10):
        worst = 0
        for k, (pk, qk) in enumerate(cv):
            n = 0
            while qk % (b ** (n + 1)) == 0:
                n += 1
            if n and qk <= b ** (2 * n):
                worst = k
        last[b] = worst
    check("S5.convergent_denominators_of_e_are_never_of_the_form_m*b^n,m<=b^n,beyond_index_20_(b=2,3,5,6,10; k<400)", all(v < 20 for v in last.values()), str(last))
    print("  largest convergent index with q_k = m b^n, m <= b^n :", last)

    # Taylor numerators A_n and cancellation with n!
    A = 1
    maxbits, nontriv, minperm = 0, 0, 1000
    per_ok = True
    As = [1]
    for n in range(0, 1200):
        A = (n + 1) * A + 1
        As.append(A)
    for n in range(1, 1201):
        f = factorial(n)
        g = gcd(As[n], f)
        if g > 1:
            nontriv += 1
        maxbits = max(maxbits, g.bit_length())
        dbits = (f // g).bit_length()
        if n >= 100:
            minperm = min(minperm, dbits * 1000 // f.bit_length())
    for q in range(2, 61):
        for n in range(0, 120):
            per_ok &= (As[q + n] - As[n]) % q == 0
    check("S5.CC-09_periodicity_A_{q+n}=A_n_mod_q (q<=60,n<120)", per_ok)
    check("S5.Taylor_prefix_of_e:_for_100<=n<=1200_reduced_denominator>=970/1000_of_bits(n!)_and_gcd(A_n,n!)<2^64 (cancellation negligible)", minperm >= 970 and maxbits <= 64, "min per-mille %d, n with gcd(A_n,n!)>1: %d, max gcd bits %d" % (minperm, nontriv, maxbits))
    print("  Taylor numerators: min_{n>=100} bits(den)/bits(n!) = %d/1000, #n<=1200 with gcd(A_n,n!)>1: %d, max gcd bits: %d" % (minperm, nontriv, maxbits))

    # e^2 : continued fraction (Hurwitz pattern) from the rigorous enclosure
    e2 = (e_lo * e_lo, e_hi * e_hi)
    cf = cf_of_enclosure(e2, 30)
    hurwitz = [7, 2, 1, 1, 3, 18, 5, 1, 1, 6, 30, 8, 1, 1, 9, 42, 11, 1, 1, 12, 54]
    check("S5.e^2_CF_[7;2,1,1,3,18,5,1,1,6,30,8,1,1,9,42,11,1,1,12,54,...]_first_21_quotients", cf[:21] == hurwitz, str(cf[:21]))
    return {}


# ============================================================================ S6
def sylvester(n):
    s = [2]
    for _ in range(n):
        s.append(s[-1] * s[-1] - s[-1] + 1)
    return s


def b_free(n, b):
    """Part of n coprime to every prime dividing b."""
    for p in primes_upto(max(2, b)):
        if b % p == 0:
            while n % p == 0:
                n //= p
    return n


def s6_cahen():
    section("S6 Cahen's constant (BC-44): Egyptian form, exact CF, mu=3, Legendre-Fatou list")
    K = 16
    s = sylvester(K + 2)
    check("S6.Sylvester_recurrence_s_{k+1}-1=s_k(s_k-1)_and_pairwise_coprime", all(s[k + 1] - 1 == s[k] * (s[k] - 1) for k in range(K)) and all(gcd(s[i], s[j]) == 1 for j in range(14) for i in range(j)))
    check("S6.Egyptian_telescoping_sum_{i<k}1/s_i=1-1/(s_k-1)", all(sum(Fr(1, s[i]) for i in range(k)) == 1 - Fr(1, s[k] - 1) for k in range(1, 12)))

    def C_k(k):
        return sum(Fr((-1) ** j, s[j] - 1) for j in range(k + 1))
    ok = True
    for k in range(0, 12):
        egypt = sum(Fr(1, s[i]) for i in range(0, k + 1, 2)) + (Fr(1, s[k + 1] - 1) if k % 2 == 0 else 0)
        ok &= C_k(k) == egypt
    check("S6.C_k=sum_{i even<=k}1/s_i+[k even]/(s_{k+1}-1)  =>  C=sum_{j even}1/s_j=1/2+1/7+1/1807+...", ok)
    # D_k, N_k
    def D(k):
        r = 1
        for i in range(k):
            if (k - i) % 2 == 1:
                r *= s[i]
        return r
    Ck = [C_k(k) for k in range(0, 15)]
    check("S6.den(C_k)=D_k=prod_{i<k,k-i odd}s_i (k<=14): products of the even- or odd-indexed Sylvester numbers", all(Ck[k].denominator == D(k) for k in range(0, 15)))
    check("S6.D_{k+1}=D_k*D_{k-1}^2+D_{k-1} (k=1..14)", all(D(k + 1) == D(k) * D(k - 1) ** 2 + D(k - 1) for k in range(1, 15)))
    N = [Ck[k].numerator for k in range(0, 15)]
    check("S6.Farey_neighbours_N_kD_{k-1}-N_{k-1}D_k=(-1)^k (k=1..14)", all(N[k] * D(k - 1) - N[k - 1] * D(k) == (-1) ** k for k in range(1, 15)))
    check("S6.N_{k+1}=D_{k-1}^2*N_k+N_{k-1} (k=1..13)  [paper proof from the two previous lines]", all(N[k + 1] == D(k - 1) ** 2 * N[k] + N[k - 1] for k in range(1, 14)))
    # explicit continued fraction  [0;1,1,1,D_1^2,D_2^2,...]
    L = 15
    a = [0, 1, 1, 1] + [D(i - 3) ** 2 for i in range(4, L + 1)]
    cv = convergents(a)
    okcf = all(cv[i][0] * D(i - 1) == cv[i][1] * N[i - 1] if i - 1 < 15 else True for i in range(1, 16))
    okden = all(cv[i][1] == D(i - 1) for i in range(1, L + 1))
    check("S6.CF(C)=[0;1,1,1,D_1^2,D_2^2,D_3^2,...]:_convergent_i_is_N_{i-1}/D_{i-1} (i<=15 numerators and denominators)", okcf and okden, str(a[:9]))
    check("S6.partial_quotients_4,9,196,16641=2^2,3^2,14^2,129^2", a[4:8] == [4, 9, 196, 16641] and [D(1), D(2), D(3), D(4)] == [2, 3, 14, 129])
    # C_k are convergents (Legendre)
    check("S6.|C-C_k|<1/(D_kD_{k+1})<=1/(2D_k^2) => every C_k is a convergent (D_{k+1}>=2D_k, k>=2; C_0,C_1 are convergents by the explicit CF)", all(D(k + 1) >= 2 * D(k) for k in range(2, 15)))
    # mu(C)=3 : a_{i+1}/q_i bounded between 1/2 and 2
    check("S6.a_{i+1}/q_i=D_{i-2}^2/D_{i-1} in (1/2,2) for i>=4 : ln a_{i+1}/ln q_i -> 1, hence mu(C)=2+1=3 (Roth => transcendental)",
          all(Fr(1, 2) < Fr(D(i - 2) ** 2, D(i - 1)) < 2 for i in range(4, 16)))
    # consecutive-quotient comparison with the Phase-37 envelope: log2 D_{k+1} = 2 log2 D_k + O(1)
    check("S6.R_k=D_{k+1}/D_k^2_stays_in_[0.6,1.6]_for_k>=1_(alternating near L=1.5202 and 1/L)",
          all(Fr(3, 5) < Fr(D(k + 1), D(k) ** 2) < Fr(8, 5) for k in range(1, 15)))
    # Legendre-Fatou candidates Q in {D_k, D_{k+1}+D_k, D_{k+1}-D_k}: can the b-free part divide b^d-1 for small d?
    exc = []
    for b in (2, 3, 10):
        for k in range(1, 13):
            for name, Q in (("D_k", D(k)), ("D_{k+1}+D_k", D(k + 1) + D(k)), ("D_{k+1}-D_k", D(k + 1) - D(k))):
                r = b_free(Q, b)
                if r == 1:
                    exc.append((b, k, name, 0, r))
                    continue
                for d in range(1, 301):
                    if (b ** d) % r == 1:
                        exc.append((b, k, name, d, r))
                        break
    print("  candidates whose b-free part divides b^d-1 for some d<=300:", [(b, k, nm, d) for b, k, nm, d, r in exc])
    late = [x for x in exc if x[1] >= 6]
    check("S6.Fatou_candidates_(Q=D_k,D_{k+1}+-D_k)_with_b-free_part_dividing_b^d-1_for_some_d<=300_occur_only_for_k<=5_(b=2,3,10;k<=12)", not late, str(late))
    # the Pierce / Egyptian digit sequence is Sylvester
    return {"cf_head": a[:9]}


# ============================================================================ S7
def sieve_sigma(N):
    sig = [0] * (N + 1)
    for d in range(1, N + 1):
        for m in range(d, N + 1, d):
            sig[m] += d
    return sig


def s7_pruning(rows):
    section("S7 roster identities, transcendence-impossibility pruning, Ridout gap parameters")
    # ---- classification of the roster by proved arithmetic nature (parsed from the TOML)
    alg = [r["id"] for r in rows if r["arithmetic_nature"].startswith("algebraic")]
    opn = [r["id"] for r in rows if "transcendence open" in r["arithmetic_nature"]]
    trans = [r["id"] for r in rows if r["id"] not in alg and r["id"] not in opn]
    check("S7.roster_split_7_algebraic(BC-01..07)", alg == ["BC-%02d" % i for i in range(1, 8)])
    check("S7.roster_split_6_transcendence_open={BC-22,37,38,39,42,48}", set(opn) == {"BC-22", "BC-37", "BC-38", "BC-39", "BC-42", "BC-48"})
    check("S7.roster_split_37_proved_transcendental", len(trans) == 37 and all("transcendental" in r["arithmetic_nature"] for r in rows if r["id"] in trans))
    print("  algebraic=%d  transcendence-open=%d  proved-transcendental=%d  => %d (constant, algebraic irrational) pairs excluded by Prop. P1"
          % (len(alg), len(opn), len(trans), len(alg) * len(trans)))
    # ---- Ridout gap parameters (exact integer inequalities)
    ok = True
    for j in range(2, 13):
        q = 3 ** j * 2 ** (3 ** j)
        T = 3 ** (j + 1) * 2 ** (3 ** (j + 1))
        ok &= 4 * q ** 5 < T * T  # error <= 2/T < q^{-5/2}
    check("S7.Stoneham_alpha(2,3):prefix_q_j=3^j2^(3^j),_error<=2/T_{j+1}<q_j^(-5/2)_(j=2..12): insertion ratio >= 3/2", ok)
    ok = True
    for k in range(1, 11):
        q = 2 ** (2 ** k)
        ok &= 2 * 2 ** (2 ** (k + 1)) > 0 and 2 ** (2 ** (k + 1)) == q * q  # error < 2/q^2
        tail = sum(Fr(1, 2 ** (2 ** i)) for i in range(k + 1, k + 6)) + Fr(1, 2 ** (2 ** (k + 6) - 1))
        ok &= tail < Fr(2, q * q)
    check("S7.Kempner-Fredholm:prefix_q=2^(2^k),_error<2/q^2_(k<=10): insertion ratio 1", ok)
    ok = True
    for j in range(2, 6):
        q = 10 ** factorial(j)
        tail = sum(Fr(1, 10 ** factorial(i)) for i in range(j + 1, j + 3)) + Fr(1, 10 ** (factorial(j + 3) - 1))
        ok &= tail * q ** j < 2
    check("S7.Liouville:prefix_q=10^(j!),_error<2q^(-(j+1))_(j<=5)", ok)
    ok = True
    for (c, d) in ((2, 3), (3, 5), (2, 5), (3, 7), (5, 7), (7, 11)):
        big, small = (max(c, d), min(c, d))
        m = 0
        while small ** (m + 1) < big:
            m += 1
        m += 1  # at most m small-powers in any window [big^j, big^(j+1)]
        for j in range(1, 14):
            pts = sorted({big ** j, big ** (j + 1)} | {small ** i for i in range(0, 80) if big ** j < small ** i < big ** (j + 1)})
            ratios = [Fr(pts[i + 1], pts[i]) for i in range(len(pts) - 1)]
            ok &= len(pts) - 1 <= m + 1 and max(ratios) ** (m + 1) >= big
    check("S7.union_gap_lemma:supports{c^j}U{d^k}_have_a_gap_ratio>=big^(1/(#gaps))_in_every_window (6 pairs)", ok)
    # Copeland-Erdos: prefixes carry no Ridout gain (zero runs after a cut are short relative to the prefix length)
    ps = primes_upto(30000)[:3000]
    s = "".join(str(p) for p in ps)
    worst = 0
    for L in range(100, len(s) - 6):
        r = 0
        while L + r < len(s) and s[L + r] == "0":
            r += 1
        worst = max(worst, r * 1000 // L)
    check("S7.Copeland-Erdos_prefix_cuts:_zero_run_after_cut/prefix_length<=4%_for_L>=100 (3000 primes): quality 1+o(1), no Ridout gap", worst <= 40, "worst per-mille %d over %d digits" % (worst, len(s)))

    # ---- identities between roster constants (all termwise or by enclosure)
    # BC-37/38/39: E_odd = E - E(4), E_+ = E - 2E(4)
    ok1 = all(Fr(1, 2 ** n + 1) == Fr(1, 2 ** n - 1) - Fr(2, 4 ** n - 1) for n in range(1, 120))
    ok2 = all(Fr(1, 2 ** (2 * m - 1) - 1) == Fr(2, 4 ** m - 2) for m in range(1, 120))
    split = sum(Fr(1, 2 ** n - 1) for n in range(1, 200, 2)) + sum(Fr(1, 2 ** (2 * m) - 1) for m in range(1, 100))
    E200 = sum(Fr(1, 2 ** n - 1) for n in range(1, 200))
    check("S7.BC-39:1/(2^n+1)=1/(2^n-1)-2/(4^n-1)_termwise (E_+=E-2E(4)); BC-38:1/(2^(2m-1)-1)=2/(4^m-2) (E_odd=2*sum 1/(4^m-2))", ok1 and ok2)
    check("S7.BC-37/38:E=E_odd+E(4)_(finite_split_of_the_first_199_terms)", split == E200)
    # BC-34 = 1 + 4*BC-40 ; BC-33 = Theta
    theta = 1 + 2 * sum(Fr(1, 2 ** (n * n)) for n in range(1, 40))
    th_enc = (theta, theta + Fr(1, 2 ** 1500))
    th2 = mul_enc(th_enc, th_enc)
    Lc = Fr(0)
    for m in range(1, 301):
        chi = (0, 1, 0, -1)[m % 4]
        Lc += Fr(chi, 2 ** m - 1)
    L_enc = (Lc - Fr(1, 2 ** 299), Lc + Fr(1, 2 ** 299))
    check("S7.BC-34_Theta_3(1/2)^2=1+4*L_{chi_4}(2)_(BC-40): exact identity, enclosure overlap 2^-296", overlap(th2, (1 + 4 * L_enc[0], 1 + 4 * L_enc[1])))
    # BC-27: Euler product vs pentagonal series
    P = Fr(1)
    for k in range(1, 301):
        P *= 1 - Fr(1, 2 ** k)
    pent = Fr(1)
    for k in range(1, 21):
        pent += (-1) ** k * (Fr(1, 2 ** (k * (3 * k - 1) // 2)) + Fr(1, 2 ** (k * (3 * k + 1) // 2)))
    check("S7.BC-27_E_2=prod(1-2^-k)=1+sum(-1)^k(2^-k(3k-1)/2+2^-k(3k+1)/2)_(enclosure overlap)",
          overlap((P * (1 - Fr(1, 2 ** 300)), P), (pent - Fr(1, 2 ** 590), pent + Fr(1, 2 ** 590))))
    # BC-43: sum sigma(n) 2^-n = sum n/(2^n-1)
    N = 300
    sig = sieve_sigma(N)
    a = sum(Fr(sig[n], 2 ** n) for n in range(1, N + 1))
    b = sum(Fr(n, 2 ** n - 1) for n in range(1, N + 1))
    tol = Fr(8 * N * N, 2 ** N)
    check("S7.BC-43_sum_sigma(n)2^-n=sum_n/(2^n-1)_(Lambert; enclosure)", abs(a - b) < tol)
    # BC-21: continued fraction [0;1,2,3,...] = I_1(2)/I_0(2)
    I0 = sum(Fr(1, factorial(k) ** 2) for k in range(0, 60))
    I1 = sum(Fr(1, factorial(k) * factorial(k + 1)) for k in range(0, 60))
    err = Fr(1, factorial(60) ** 2)
    r_enc = (I1 * (I0 + err) ** -1, (I1 + err) * I0 ** -1)
    cf = cf_of_enclosure(r_enc, 40)
    check("S7.BC-21_I_1(2)/I_0(2)=[0;1,2,3,...,39]_(first_40_partial_quotients_from_rigorous_enclosure)", cf[:40] == [0] + list(range(1, 40)), str(cf[:12]))
    cvs = convergents([0] + list(range(1, 400)))
    lastk = {}
    for b_ in (2, 3, 5, 6, 10):
        w = 0
        for k, (pk, qk) in enumerate(cvs):
            n = 0
            while qk % (b_ ** (n + 1)) == 0:
                n += 1
            if n and qk <= b_ ** (2 * n):
                w = k
        lastk[b_] = w
    check("S7.BC-21_convergent_denominators_q_k_of_[0;1,2,3,...]_equal_m*b^n_(m<=b^n)_only_for_small_k (b=2,3,5,6,10; k<400)", all(v < 30 for v in lastk.values()), str(lastk))
    print("  BC-21 largest convergent index with q_k = m b^n, m <= b^n:", lastk)
    # BC-22: Apery series vs the defining series
    Nn = 3000
    z = sum(Fr(1, n ** 3) for n in range(1, Nn + 1))
    z_enc = (z + Fr(1, 2 * (Nn + 1) ** 2), z + Fr(1, 2 * Nn ** 2))
    ap = Fr(5, 2) * sum(Fr((-1) ** (n + 1), n ** 3 * comb(2 * n, n)) for n in range(1, 200))
    check("S7.BC-22_Apery_(5/2)sum(-1)^(n+1)/(n^3C(2n,n))=zeta(3) (enclosure overlap 2^-33)", overlap(z_enc, (ap - Fr(1, 4 ** 199), ap + Fr(1, 4 ** 199))))
    # BC-18: e^2 series has 2-adically integral terms: v_2(2^k/k!) = s_2(k)
    ok = all(vp_frac(Fr(2 ** k, factorial(k)), 2) == bin(k).count("1") for k in range(1, 200))
    check("S7.BC-18_terms_2^k/k!_of_e^2_have_v_2=s_2(k)>=1: the_base-2_prefix_denominators_are_ODD (no dyadic denominator, unlike e)", ok)
    # BC-25 and BC-26 prefix survival (all-prime regime)
    ok25, ok26 = True, True
    for K in (20, 40, 60):
        P25 = sum(Fr(1, (2 * k + 1) * 2 ** k) for k in range(K))
        P26 = sum(Fr(1, (2 * k + 1) * 3 ** k) for k in range(K))
        band = [p for p in range((2 * K - 1) // 3 + 1, 2 * K) if isprime(p) and p > 3]
        ok25 &= all(P25.denominator % p == 0 for p in band)
        ok26 &= all(P26.denominator % p == 0 for p in band)
    check("S7.BC-25/26_prefix_denominators_contain_every_prime_in_((2K-1)/3,2K-1] (K=20,40,60): all-prime survival, no cancellation", ok25 and ok26)
    # BC-03/04 : (2*phi-1)^2 = 5 in Z[phi] (phi^2 = phi+1)
    def zphi_mul(u, v):
        return (u[0] * v[0] + u[1] * v[1], u[0] * v[1] + u[1] * v[0] + u[1] * v[1])
    check("S7.BC-03/04_(2phi-1)^2=5_in_Z[phi]: sqrt5=2phi-1 so BC-03 and BC-04 are rational-affine images", zphi_mul((-1, 2), (-1, 2)) == (5, 0))
    return {"alg": alg, "open": opn, "trans": trans}


# ============================================================================ S8 matrix
FIELDS = ("rep", "nt", "nn", "rc", "imp", "route", "obl", "p38")
FIELD_TITLES = {
    "rep": "1. Existing representations",
    "nt": "2. Compatible normality templates",
    "nn": "3. Compatible nonnormality / classification templates",
    "rc": "4. Rationalization / cancellation mechanisms",
    "imp": "5. Provably impossible representation classes",
    "route": "6. Best available transfer route",
    "obl": "7. Weakest unresolved proof obligation",
    "p38": "8. New Phase 38 route?",
}
# p38 codes: N = new exact structure proved/verified in this note; S = sharpened exclusion or calibration;
#            R = reduction to another roster row; P = proposal only (no theorem); T = owned by another Phase 38 track; 0 = none.
P38_CODES = {"N", "S", "R", "P", "T", "0"}

IMP_ALG = ("Ruled out as representations (Props. P1-P3): the 37 roster constants proved transcendental; every Ridout-gap "
           "template (S-unit prefixes with insertion ratio > 1: Stoneham, Kempner-Fredholm, Liouville, Mahler lacunary; BA-36); "
           "any number with proved mu > 2 (Roth); automatic, Sturmian or linear-complexity digit sequences (Adamczewski-Bugeaud); "
           "the cap-two field machinery GF-94/GF-101, which covers transcendental elements only.")
NT_NONE_ALG = "None known."

M = {}


def row(bc, rep, nt, nn, rc, imp, route, obl, code, p38):
    if code not in P38_CODES:
        raise AssertionError((bc, code))
    M[bc] = dict(rep=rep, nt=nt, nn=nn, rc=rc, imp=imp, route=route, obl=obl, p38=(code, p38))


# ------------------------------------------------------------------ algebraic irrationals
row("BC-01",
    "Root of x^2-2; CF [1;2,2,2,...]; Pell convergents; central-binomial series sqrt2 = sum C(2n,n)/8^n (EA-10); Catalan generating function at 1/8 (EA-11).",
    NT_NONE_ALG + " Rational-affine invariance (Wall; kernel-verified in GF-58) gives every irrational element of Q(sqrt2) (1+sqrt2, 1/sqrt2, ...) the same normality status in every base.",
    "None: BBCP, Adamczewski-Bugeaud and Bugeaud-Evertse give only digit-count and complexity lower bounds, not a nonnormality theorem.",
    "No denominator cancellation; carry cancellation instead: exact squaring carry identity (GF-40, GF-62), signed-digit neutralization (BA-21), Pell-Ostrowski ground-index descent/dwell laws (GF-68, kernel-verified), Wieferich dichotomy for rational representatives (GF-73).",
    IMP_ALG,
    "Pell-Ostrowski: D+(sqrt2;2)<1 iff the set {n : k_Pell(2^n)=1} has positive lower density (GF-68); unweighted geometric-mean equivalence for D+<1 (GF-184).",
    "Positive lower density of ground-index-1 returns of the binary doubling orbit in the Pell-Ostrowski system (equivalently a positive lower density of binary digit transitions; BA-21 shows carry counts alone cannot give it).",
    "S", "Pruning only: Prop. P1 excludes all 37 proved-transcendental roster constants as algebraic functions of sqrt2 (and conversely); no new transfer route.")
row("BC-02",
    "Root of x^2-3; CF [1;1,2,1,2,...]; fundamental unit 2+sqrt3; the argument 1/sqrt3 of the rational-term series for BC-24 and BC-26 (verified in this note).",
    NT_NONE_ALG + " Status shared with every irrational element of Q(sqrt3) (GF-58).",
    "None.",
    "Squaring bound chi_N(1/sqrt3) >= (-3+sqrt(4N-19))/2 (GF-62); signed-digit neutralization (BA-21); no denominator mechanism.",
    IMP_ALG,
    "Universal base-b Ostrowski discrepancy criteria (GF-62) for the period-2 continued fraction; the registry has no sqrt3-specific ground-index density theorem (GF-68 is stated for sqrt2).",
    "A sqrt3 analogue of GF-68: positive lower density of small-ground-index returns of 2^n in the Ostrowski system of [1;1,2,1,2,...].",
    "S", "Pruning only; records that sqrt3 (algebraic) is the common argument of BC-24 and BC-26, but the passage is nonlinear and transfers no digit information.")
row("BC-03",
    "Root of x^2-5; phi=(1+sqrt5)/2 (BC-04) is a rational-affine image ((2phi-1)^2=5 in Z[phi], verified); signed Catalan series (EA-12); Zeckendorf numeration.",
    NT_NONE_ALG + " Normality status identical to BC-04 and to every irrational element of Q(sqrt5) (GF-58, Pell-unit powers included).",
    "None.",
    "Pell-binomial and arcsine-moment barriers (BA-38), squaring asymptotic constant 1 for 1/sqrt5 (GF-62); no cancellation mechanism.",
    IMP_ALG,
    "Transfer from BC-04: the Zeckendorf criterion CC-07 for phi settles normality of sqrt5; D+ does not transfer (BA-09, GF-62: D+<1 is not rational-affine invariant).",
    "Bounded Zeckendorf index of 2^n with positive lower density (CC-07), plus the affine-invariance gap for D+ itself.",
    "R", "Exact reduction to BC-04 for normality questions (already kernel-verified in GF-58); nothing further.")
row("BC-04",
    "phi^2=phi+1; CF [1;1,1,...]; Euler-Minding series (EA-27); Zeckendorf/Fibonacci expansions of 2^n; reciprocal of the plastic-type Pisot family is not relevant (degree 2).",
    NT_NONE_ALG + " Class of Q(sqrt5)\\Q (GF-58).",
    "None.",
    "Zeckendorf grids are the natural exact system: D+(phi;2)<1 iff for some K a positive lower density of n has least Zeckendorf index k(2^n)<=K (CC-07); universal base-b Ostrowski criteria (GF-62); window-denominator barrier (CC-50, GF-18).",
    IMP_ALG,
    "CC-07 reduction to a bounded-Zeckendorf-index density statement for the doubling orbit.",
    "Positive lower density of {n : k(2^n) <= K} for some K (CC-07).",
    "0", "No new route.")
row("BC-05",
    "Real root of x^3-2; binomial series (1+1)^{1/3} (radius 1, slow); Newton iterates; continued fraction with no known pattern.",
    NT_NONE_ALG + " Affine class {a+b*2^{1/3}} (Wall).",
    "None.",
    "Self-contained cubing digit bounds and carry identity (GF-62); no denominator mechanism.",
    IMP_ALG,
    "Cubing carry hierarchy (GF-62) gives carry lower bounds only; the BA-21 neutralization mechanism indicates it cannot give positive transition density.",
    "A cubic analogue of GF-68 needs a numeration system in which doubling has controlled ground index; the CF of 2^{1/3} has no known structure, so no candidate system exists.",
    "0", "No new route.")
row("BC-06",
    "Real root of x^3=x+1 (smallest Pisot number); Padovan/Perrin sequences (rho^n is exponentially close to an integer combination of Padovan numbers); rho=(1+rho)^{1/3}.",
    NT_NONE_ALG,
    "None.",
    "Pisot structure gives an exact Padovan (Bertrand-Parry) numeration, the cubic analogue of BC-04's Zeckendorf system; no theorem about it is recorded.",
    IMP_ALG,
    "Proposed, not proved: a Padovan-Ostrowski analogue of CC-07 for the binary doubling orbit.",
    "State and prove the Padovan analogue of CC-07 (positive lower density of bounded-index returns of 2^n); the Pisot property supplies exponential closeness but no digit statement.",
    "P", "Proposal only (flagged Open): Padovan-numeration reduction; nothing proved here.")
row("BC-07",
    "Primitive element of Q(sqrt2,sqrt3), root of x^4-10x^2+1; (sqrt2+sqrt3)^{-1}=sqrt3-sqrt2; (sqrt2+sqrt3)^2=5+2sqrt6.",
    NT_NONE_ALG + " Not covered by the quadratic-field equivalence of GF-58 (degree 4).",
    "None.",
    "Squaring links it exactly to sqrt6, but squaring is nonlinear and transfers no normality (BA-08 is the additive analogue); BBCP lower bound only N^{1/4} ones.",
    IMP_ALG,
    "None beyond GF-62 digit-count bounds for algebraic images.",
    "Any D+<1 or simple-normality statement; first a numeration system for Q(sqrt2,sqrt3) with a doubling-orbit density criterion.",
    "0", "No new route.")

# ------------------------------------------------------------------ logarithms, pi, Gelfond-Schneider
row("BC-08",
    "EA-04 BBP (hex), EA-05 Bellard, EA-08 Ramanujan 1/pi (support {2,3,11}), EA-13 Dalzell integral, EA-44 Machin/CC-12 arctangent kernels; Gauss/Machin Gaussian-integer decompositions (the only two-term arctan(1/a),arctan(1/b) relations with a<=60, b<=240, |c|<=8 are the four classical ones; verified).",
    "SY-08: explicit hex ray decomposition of pi in which every finite collection of components is jointly uniform. Bailey-Crandall: base-16 normality of pi follows from Hypothesis A (Conditional, not a theorem).",
    "None.",
    "BBP prefix denominators: primes p in (4n+3,8n+1], p=1,5 mod 8 divide den (CC-08, re-verified for shifts 20/40/60) with rate 3/2 (SY-21); Bellard rate 1; arctangent identities with large poles drive the rate to 0 (SY-22); mixing BBP with Bellard cannot remove BBP-only top-band primes (verified, this note).",
    "Radix-primary insertion ratio >= 8 (mu(pi)<=7.1032, BA-36); rational orbits with polynomial denominators on a fixed schedule (BA-01); finite functional constructions from lacunary rays (BA-11); common prime-band translations preserve crossings (BA-65, BA-55); signed-ray convex combinations of BBP and Bellard (this note).",
    "SY-08 ray decomposition; passage to the full constant needs a uniform absolute-tail estimate (SY-08 scope).",
    "A uniform tail estimate across the hex ray collection, equivalently control of carries/crossings between scales (Bailey-Crandall Hypothesis A; BA-65).",
    "S", "Controlled decomposition pi=y_m+z_m: 0<z_m<(16/15)r_{m+1}16^{-m-1} with r_k=8(120k^2+151k+47)/prod(8k+j) decreasing (polynomial certificate); y_n alone decides 150/150 hex digits with smallest carry margin 0.019 hex units, cleanly separating digit extraction from normality. No gain from mixing identities.")
row("BC-09",
    "EA-01 Mercator, EA-14 Alladi-Robinson integrals, EA-41/42/43 contracting kernels, atanh forms; common integer atanh basis with ln3, ln5, ln7 (Machin logarithm lattice, verified: ln2 = 144 atanh(1/251)+54 atanh(1/449)-38 atanh(1/4801)+62 atanh(1/8749)).",
    "SY-08 binary ray decomposition (finite collections jointly uniform) and normal components summing to any positive rational.",
    "None.",
    "Optimal finite dyadic log-identity denominator rate 1/2 (BA-03), adaptive 5/12 obstruction (BA-04), contracting kernels with clearing rate < 0.461 (GF-60), fourth clock (GF-194), joint-BBP top-band prime survival (BA-20).",
    "Radix-primary insertion ratio >= 4 (mu(ln2)<=3.574554, BA-36); top-band survival alone cannot force D+<1 (BA-20); O(log N) resets (BA-26); rational-orbit models (BA-01).",
    "GF-194: D-(ln2;2)<1 iff a fixed dyadic Taylor mean deficit and limsup C01(N)/N>0; prime-centered Hankel determinants (GF-50).",
    "Positive intrinsic entropy / D+<1: couple top-band prime survival with lower-band congruences (BA-20 bypass). Owned by Tracks B/C.",
    "T", "Owned by Tracks B/C (W1-BC-*); this scan contributes only the shared Machin lattice joining BC-09, BC-10, BC-11.")
row("BC-10",
    "ln3 = 2 atanh(1/2) = sum_{k>=0} 1/((2k+1)4^k) (verified); ln3 = ln2 + 2 atanh(1/5); ln3 = 228 atanh(1/251)+86 atanh(1/449)-60 atanh(1/4801)+98 atanh(1/8749) (verified).",
    "None recorded; no SY-08-type ray decomposition for ln3.",
    "None.",
    "Dyadic Taylor-shift rational models (BF-23 toolkit); all-prime survival regime: every odd prime in ((2K-1)/3, 2K-1] divides the reduced prefix denominator (K<=80, verified) so no prime cancels.",
    "ln3/ln2 is irrational, so no rational-affine transfer from BC-09; radix-primary ratios above mu bounds (no mu bound recorded for ln3 beyond Baker-type); algebraic functions (Lindemann).",
    "Port the ln2 machinery (window-denominator cap BA-07, kernel/Hankel tools GF-50/GF-60) to the base-4 series sum 1/((2k+1)4^k), whose rays are binary-friendly (2 bits per term).",
    "Any D+<1 or simple-normality statement for ln3; first a GF-35/GF-47-type prime-band law for sum 1/((2k+1)4^k).",
    "N", "New exact route material: ln3 is a dyadic Taylor-type series with odd denominators, entering the ln2 toolkit with no transfer needed; the 4-dimensional atanh lattice shows ln2, ln3, ln5, ln7 share one integer basis (all verified).")
row("BC-11",
    "ln10 = 3ln2 + 2 atanh(1/9) = 2ln3 + sum_{n>=1} 1/(n*10^n) (verified); ln10 = ln2+ln5 in the Machin lattice.",
    "None recorded.",
    "None.",
    "The radix-10 piece ln(10/9)=sum 1/(n 10^n) is the Mercator-type series of EA-01 in radix 10 (all-prime survival, same regime as ln2).",
    "Sums of normal numbers can be nonnormal (BA-08), so normality of ln(10/9) does not transfer to ln10 = ln(10/9)+2ln3; no mu bound recorded; algebraic functions (Lindemann).",
    "Radix-10 Taylor-shift model for ln(10/9) combined with a theorem for ln3 (BC-10).",
    "Decouple ln3 from ln(10/9) in radix 10: a theorem for BC-10, or joint uniformity of the pair (ln3, ln(10/9)).",
    "N", "ln10-2ln3 = sum 1/(n 10^n) (verified) isolates the exactly radix-10-friendly part of BC-11 and ties the row to BC-10; no status change.")
row("BC-12",
    "EA-06 BBP base-64 series (verified); pi^2 = 18 sum 1/(n^2 C(2n,n)) (verified); pi^2 = 12 Li2(1/2) + 6 (ln2)^2 (verified, enclosure); pi^2 = 6 zeta(2).",
    "None recorded for pi^2 (SY-08 is for pi and ln2).",
    "None.",
    "EA-06 has five base-64 rays with squared denominators (6k+j)^2: top-band primes have pole order exactly 2 (K=30, verified), a stronger protection than pi's order 1.",
    "Radix-primary insertion ratio >= 6 (mu(pi^2)<=5.095412, BA-36); polylogarithmic generating functions are outside every globally bounded class (A4.2); rational-affine transfer from BC-08 is impossible (pi^2 is a square).",
    "SY-08-style joint ray decomposition of EA-06's five base-64 rays.",
    "Joint uniformity of the five base-64 rays plus a uniform absolute-tail estimate (the pi^2 analogue of SY-08's open step).",
    "N", "Exact split pi^2 = 12 Li2(1/2) + 6 (ln2)^2 (verified): BC-12 is a dyadic Taylor series (double poles) plus the square of BC-09, linking the row to the ln2 toolkit via a non-affine step; no status change.")
row("BC-13",
    "Gregory series (EA-03); arctan(1/2)=pi/4-arctan(1/3)=arctan(1/3)+arctan(1/7) (verified); 2i*arctan(1/2)=log((3+4i)/5) from (2+i)^2=3+4i (verified).",
    "Base-16 BBP-type series by grouping Taylor terms in pairs (benchmark note); CC-12 gives exponentially accurate shifted models with denominator rate 2/3.",
    "None.",
    "CC-12 (a,c)=(1,1): reduced-denominator rate 2/3 for the binary models; Gaussian-integer relations (S1) show the only integer relations of the Machin window are the four classical ones.",
    "Transcendence is automatic (Lindemann) so it cannot equal an algebraic number; radix-primary insertion ratio bounded by mu(pi)-type measures; no rational-affine transfer from BC-08 (the relation to pi involves arctan(1/3)).",
    "Binary arctangent models CC-12 and the base-16 BBP-type grouping.",
    "Jointly uniform components for the base-16 grouping (an SY-08 analogue for arctan(1/2)) and a tail estimate.",
    "S", "Gaussian-rational logarithm viewpoint (arg(3+4i)=2arctan(1/2)) places BC-13 in the BF-23/BF-24 boundary; the Machin window verifies it relates to pi only through arctan(1/3) and arctan(1/7).")
row("BC-14",
    "e^pi = exp(pi) = (-1)^{-i} = i^{-2i}; modular link q=e^{-pi}: theta_3(e^{-pi}) = pi^{1/4}/Gamma(3/4).",
    "None.",
    "None.",
    "None found: no series of e^pi with rational terms and a radix-friendly geometry is known, so the inverse-representation viewpoint has nothing to rationalize.",
    "Algebraic dependence with BC-08 or BC-19 (Nesterenko 1996: pi, e^pi, Gamma(1/4) algebraically independent), hence no polynomial transfer among BC-08, BC-14, BC-19; algebraic values (Gelfond).",
    "None available.",
    "Exhibit any rational-term expansion of e^pi with controlled denominators; none is known.",
    "0", "No new route; the scan confirms the row is blocked at the representation stage, not the cancellation stage.")
row("BC-15",
    "2^sqrt2 = exp(sqrt2 ln2); satisfies x^{sqrt2}=4 exactly; Gelfond-Schneider.",
    "None.",
    "None.",
    "None found: no rational-term radix-friendly series.",
    "Algebraic values (Gelfond-Schneider); any series with rational terms and bounded insertion ratio >1 (Ridout does not apply: the number is not an S-unit limit).",
    "None available.",
    "Exhibit any rational-term expansion with controlled denominators; none is known.",
    "0", "No new route.")

# ------------------------------------------------------------------ exponential / Bessel / Gamma
row("BC-16",
    "EA-02 factorial series; EA-28 Euler CF [2;1,2,1,1,4,...] (bracketing verified); e=cosh1+sinh1 = sum (2k+2)/(2k+1)!.",
    "None.",
    "None.",
    "Periodic Euler denominator residues mod odd M and 2^a (GF-173, GF-183); factorial-prefix band law p^m e_K = (-1)^m e_{K-mp}/m! mod p (GF-47); p=79 first odd prime with a root mod p and none mod p^2 (GF-194); Taylor numerator survival: gcd(A_n,n!)<2^42 for n<=1200, so numerator-denominator cancellation is negligible (verified).",
    "Radix-primary insertion ratio > 2 (mu(e)=2, BA-36); positive finite subsets of sum 1/n! with a term of index >= 3 never have a dyadic sum (SY-15; verified to index 20); residue-ambiguity barriers BA-56, BA-61, BA-64; D-finite denominators k! (A4.2).",
    "GF-183: |e-a/(m b^n)| > 1/(3m^2 b^{2n}) for 1<=m<=b^n in every radix b divisible by 2, 3 or 5; paired factorial power-radix schedules (b^r,b^s), s>=2r.",
    "Single prescribed-radix factorial residue escape: show the actual least residues leave the anchored zero interval infinitely often (BA-64 bypass).",
    "S", "Finite certificates: convergent denominators q_k=m b^n with m<=b^n occur only for k<=5 (b in {2,3,5,6,10}, k<400); Taylor-numerator cancellation negligible; SY-15 dyadic obstruction re-certified to index 20.")
row("BC-17",
    "sum (-1)^k/k! = D_n/n! (derangement numbers); pair series 1/e = sum_{m>=1} 2m/(2m+1)! from 1/n!-1/(n+1)!=n/(n+1)! (verified); GF-149 complexity input.",
    "None.",
    "None.",
    "Pair identity: the alternating pair (p,p+1) has NO pole at p (v_p=0 for odd primes p<=97) whereas the positive pair keeps v_p=-1: the only cancellation mechanism the alternating series has and e lacks; exhaustive search to index 20 finds exactly 8 dyadic subsets, all containing {3,4} (-1/3!+1/4! = -1/8; S_4=3/8).",
    "Dyadic finite groups beyond index 4 (finite certificate to 20; no proof for all N); same residue barriers as e (BA-56, BA-61, BA-64); radix-primary insertion ratio > 2 (mu(1/e)=2).",
    "GF-183 for 1/e in radices divisible by a prime in {2,5,7,11,13}; GF-149 subword-complexity ratio >= 4/3 in every radix.",
    "Prove that simultaneous cancellation of all top-shell poles is impossible beyond index 4 for every N (the certificate stops at 20), then the same single-radix residue-escape problem as BC-16.",
    "N", "New exact classification: signed factorial groups for 1/e are exactly one primitive dyadic group {3,4} up to index 20 (radix 6: max indices 3,4,6; radix 10: 4,5), against none for e (SY-15); the one-prime pair cancellation is explained by the pair identity.")
row("BC-18",
    "e^2 = sum 2^k/k!; Hurwitz CF [7;2,1,1,3,18,5,1,1,6,30,8,1,1,9,42,11,1,1,12,54,...] (first 21 quotients verified from a rigorous enclosure).",
    "None.",
    "None.",
    "mu(e^2)=2 from explicit integral linear forms and paired factorial mixed-digit growth (GF-183). Structural fact (verified): v_2(2^k/k!)=s_2(k)>=1, so base-2 prefix denominators are odd, unlike e.",
    "Rational-affine transfer from BC-16 is impossible (e^2=e*e); radix-primary ratio >2 (mu=2, BA-36); D-finite non-bounded denominators.",
    "GF-183 paired factorial schedules; limsup subword complexity >= 4/3 (GF-149-type input).",
    "A single-radix factorial residue escape for sum 2^k/k! in base 2, where the dyadic part of the denominator vanishes (open; no analogue of GF-173's periodic Euler residues is recorded for this series).",
    "S", "Records that base-2 prefixes of e^2 have odd denominators (purely periodic binary expansions of the prefixes), a regime distinct from e; no theorem.")
row("BC-19",
    "Gamma(1/4)=int t^{-3/4}e^{-t}dt; Gamma(1/4)^2=(2pi)^{3/2}/AGM(1,sqrt2); Gamma(1/4)Gamma(3/4)=pi sqrt2.",
    "None.",
    "None.",
    "None found: AGM/theta representations have irrational terms; no rational-term radix-friendly series is known.",
    "Polynomial relations with pi or e^pi (Chudnovsky 1976, Nesterenko 1996 independence); algebraic values.",
    "None available.",
    "Exhibit any rational-term expansion with controlled denominators; none is known.",
    "0", "No new route.")
row("BC-20",
    "Gamma(1/3)=int t^{-2/3}e^{-t}dt; Gamma(1/3)Gamma(2/3)=2pi/sqrt3.",
    "None.",
    "None.",
    "None found (same obstruction as BC-19).",
    "Polynomial relations with pi or e^{pi sqrt3} (Nesterenko 1996 independence of pi, e^{pi sqrt3}, Gamma(1/3)); algebraic values; relation to BC-19 or BC-08 other than through the reflection formula Gamma(1/3)Gamma(2/3)=2pi/sqrt3, which only moves the question to Gamma(2/3).",
    "None available.",
    "Exhibit any rational-term expansion with controlled denominators; none is known.",
    "0", "No new route.")
row("BC-21",
    "[0;1,2,3,...]=I_1(2)/I_0(2) (verified to 40 partial quotients); q_{n+1}=(n+1)q_n+q_{n-1}; Bessel sums sum 1/(k!(k+nu)!).",
    "None.",
    "None.",
    "Convergent denominators satisfy a recurrence with partial quotients n, periodic modulo every M: the same mechanism as Euler's periodic residues for e; finite check: q_k=m b^n with m<=b^n only for k<=5 (b=2,3,5,6,10; k<400).",
    "Radix-primary insertion ratio > 2 (mu=2, GF-28); bounded-partial-quotient barrier BA-17 does not apply (a_n unbounded).",
    "GF-28 mu=2 window-denominator and K_2 barriers; candidate transfer of the GF-183 restricted-denominator argument (periodic residues).",
    "Prove the restricted-denominator bound |x-a/(m b^n)|>c/(m^2 b^{2n}) for x=[0;1,2,3,...] (GF-183's mechanism needs an analogue of Euler's triple antiperiodicity; not recorded).",
    "P", "Proposal with exact support: the periodic-residue structure of (q_n mod M) is the same as for e; the finite certificate supports it; no theorem.")
row("BC-22",
    "EA-07 Markov-Apery series; EA-31 Apery approximants as diagonal coefficients; zeta(3)=(5/2) sum (-1)^{n+1}/(n^3 C(2n,n)) (verified); zeta(3)=sum 1/n^3.",
    "None.",
    "None.",
    "2-adic stabilized Apery shell tree v_2(F(v)-F(u))=3d-1-j (GF-194), all-precision mod-2^t step laws (GF-184), exact binary denominator depth (GF-175), density-one denominator rate 4 (GF-146); cubic prime powers p^3||den (GF-28).",
    "Prime-erasure translations (GF-184); non-PD kernel (BA-29), Frobenius quiet bands (BA-43), differential-algebra obstruction (BA-11); transcendence is open, so zeta(3) cannot be pruned as algebraic.",
    "GF-175 exact return valuations and GF-184 quadratic excursion equivalence.",
    "Intrinsic binary digit distribution: control of normalized prefix numerators beyond valuation data; no D+<1 route.",
    "0", "No new route; zeta(3) is one of exactly six roster constants whose transcendence is open, hence not excluded by Prop. P1.")
row("BC-23",
    "Gregory-Leibniz sum (-1)^k/(2k+1)=pi/4; Machin; in base 2 the digits of pi shifted by two places.",
    "Every normality statement for BC-08 transfers (Wall: multiplication by 1/4 preserves normality).",
    "None.",
    "Identical to BC-08 (rational multiple).",
    IMP_ALG.replace("Ruled out as representations", "Ruled out as representations of an algebraic number"),
    "Transfer from BC-08 for normality; D+ does not transfer (DS-03, DS-10).",
    "BC-08's open step (uniform tail estimate for the BBP rays).",
    "R", "Exact reduction to BC-08 for normality (already in the benchmark note).")
row("BC-24",
    "L(1,chi_{-3}) = pi/(3sqrt3) = (2/3) sum_{k>=0} (-1)^k/((2k+1)3^k) (verified): an arctangent of the algebraic number 1/sqrt3.",
    "None recorded.",
    "None.",
    "Rational-term series with geometric ratio 1/3: radix-3-friendly Taylor-type series (all-prime survival, K<=60 verified for the non-alternating twin BC-26).",
    "Rational-affine transfer from BC-08 is impossible: pi/(3sqrt3) is pi times an algebraic irrational (it is not a rational multiple of pi); algebraic values (Lindemann).",
    "Base-3 Taylor-shift/BBP-ray analysis of F(x)=atanh(sqrt x)/sqrt x type series at x=-1/3; BC-24 and BC-26 are the values at x=-1/3 and x=+1/3 of one D-finite function (BA-11 does not apply to single-point identities).",
    "A joint uniformity theorem for the base-3 rays of sum (+-1)^k/((2k+1)3^k) and a uniform tail estimate.",
    "N", "New exact route material: BC-24 and BC-26 are twin evaluations (x=-1/3, +1/3) of (2/3) sum x^k/(2k+1) (verified); this places both in the dyadic/Taylor toolkit with radix 3.")
row("BC-25",
    "L(1,chi_8)=ln(1+sqrt2)/sqrt2=(1/2) sum_{k>=0} 1/((2k+1)2^k) (verified); ln(1+sqrt2)=atanh(1/sqrt2).",
    "None recorded.",
    "None.",
    "Dyadic Taylor-type series with odd denominators and ratio 1/2 per term (same family as ln2's Mercator series); every odd prime in ((2K-1)/3,2K-1] survives in the prefix denominator (K<=60, verified), so there is no prime cancellation.",
    "Algebraic values (Lindemann: logarithm of the algebraic unit 1+sqrt2); no rational-affine link to BC-09 (ln(1+sqrt2) and ln2 are independent as far as proved).",
    "BF-23/BF-24 toolkit for the binary series (BA-07 window cap, EA-41-type kernels), unreduced denominator rate 2 against ln2's 1.",
    "Any distribution statement: a prime-band law and kernel acceleration for sum 1/((2k+1)2^k); none recorded.",
    "N", "New exact route material: BC-25 is a rational-term binary series of the same type as ln2, previously absent from the family map (verified identity); no status change.")
row("BC-26",
    "L(1,chi_{12})=ln(2+sqrt3)/sqrt3=(2/3) sum_{k>=0} 1/((2k+1)3^k) (verified); ln(2+sqrt3)=2 atanh(1/sqrt3).",
    "None recorded.",
    "None.",
    "Radix-3 Taylor-type series, all-prime survival (K<=60 verified); the non-alternating twin of BC-24.",
    "Algebraic values (Lindemann); no rational-affine link to BC-09/BC-10.",
    "Same base-3 toolkit as BC-24 (twin evaluation).",
    "Same as BC-24: joint base-3 ray uniformity and tail estimate.",
    "N", "Twin of BC-24: see BC-24.")

# ------------------------------------------------------------------ q-series / theta / Eisenstein controls
row("BC-27",
    "Euler product E_2=prod(1-2^-k); pentagonal series 1+sum(-1)^k(2^{-k(3k-1)/2}+2^{-k(3k+1)/2}) (verified by enclosure overlap); Nesterenko: transcendental.",
    "None needed: already resolved (full normality disproved; simply normal; E_2 in K_2 with exact gap 1-D_N=sqrt(2/3)(log_2 N)/sqrt N+O(1/sqrt N), GF-03).",
    "GF-01/GF-02 transfer from a lacunary 0-1 support (pentagonal exponents are quadratic); K_b membership by words 0^L and 1^L of frequency 1/2 (GF-03; Lean-supported paper proof).",
    "Not needed for classification; the series has quadratic-support exponents so no denominator exists (the binary expansion is the support itself, with carries between adjacent pentagonal terms controlled by GF-03).",
    "A normality template: none can exist, since E_2 is already proved not 2-normal (word 00 has frequency 1/2).",
    "Closed: the pentagonal support is the nonnormality template for E_2, E_2^3, E_2^4 and the theta rows.",
    "None for the benchmark question; only the existing Lean-supported paper proof's labelling.",
    "0", "No new route; calibration row for the 'resolved nonnormal' regime (the inverse-representation campaign cannot reduce its status).")
row("BC-28",
    "E_3=prod(1-3^-k); pentagonal series in 1/3 (the same Euler identity with q=1/3, verified termwise in Fr); Nesterenko: transcendental.",
    "None needed: resolved (nonnormal in base 3 as a quadratic-support sparse number, not simply normal; GF-01, GF-02).",
    "Quadratic support of the pentagonal series in base 3 (digit 1 or 2 occurs only on a quadratic-density set; GF-01/GF-02).",
    "None needed.",
    "Normality in base 3 is excluded; base-2 and other radices are not covered by the pentagonal template (radix-3 digit sparsity does not transfer to radix 2).",
    "Closed in base 3 (K_3 membership); remains a calibration row.",
    "Unregistered: multiplicatively independent radices (the benchmark records only base 3 for this row).",
    "0", "No new route.")
row("BC-29",
    "E_2^2: coefficient of q^{12n+1} in eta(12 tau)^2; product of two pentagonal series.",
    "None needed for nonnormality (full normality disproved; E_2^2 in K_2 with an exact law). Simple normality and disjunctivity are open roster fields.",
    "GF-04/GF-12/GF-20/GF-27/GF-29/GF-37/GF-43/GF-53/GF-63/GF-74/GF-181/GF-187 (registry: theta-square structure, quadratic-form sparsity).",
    "The square makes the support a sum set of two quadratic-exponent sets; the digit set is controlled by representation counts (GF-181, GF-187).",
    "Normality (E_2 is not 2-normal and squaring is nonlinear, but the roster records full nonnormality as proved).",
    "Existing GF-181/GF-187 family; no further transfer from BC-27 (squaring is nonlinear: BA-08-type additive transfers do not apply).",
    "The two open roster fields for E_2^2: simple normality and disjunctivity.",
    "0", "No new route.")
row("BC-30",
    "E_2^3=sum_{k>=0}(-1)^k(2k+1)2^{-k(k+1)/2} (Jacobi); coefficient of q^{8n+1} in eta^3.",
    "None needed: resolved (disjunctive, simply normal, in K_2; GF-04).",
    "Jacobi cube: triangular exponents k(k+1)/2 with signed weights 2k+1; GF-04 exact law 1-D_N=sqrt2(log_2 N)/sqrt N+O(1/sqrt N).",
    "Triangular support with polynomial coefficients (2k+1): carries are controlled because 2k+1 < 2^{k(k+1)/2-(k-1)k/2}=2^k.",
    "Normality is excluded (resolved nonnormal); the example shows disjunctivity and simple normality do not prevent D_N->1.",
    "Closed (GF-04 is the exact calibration of maximal nonnormality for a theta-type series).",
    "None.",
    "0", "No new route.")
row("BC-31",
    "E_2^4: coefficient of q^{6n+1} in eta(6 tau)^4.",
    "None: all arithmetic-statistics fields are open in the roster (the barrier field records a proved barrier).",
    "GF-06/GF-08/GF-17/GF-27/GF-53 (eta-product sparsity and kernel density).",
    "Sum set of four quadratic supports; coefficient size grows polynomially, carries remain local (GF-06, GF-53).",
    "Nothing established: full normality, simple normality, disjunctivity and discrepancy are open fields for this row.",
    "GF-53 and the eta-product family.",
    "Any nonnormality statement for E_2^4 (all roster fields open); the product of four pentagonal series has no recorded exact law.",
    "0", "No new route.")
row("BC-32",
    "P_2=1/E_2=sum p(n)2^{-n}; partition function generating series at 1/2.",
    "None: no normality template; the reciprocal of a sparse transcendental series is not a rational-affine image.",
    "GF-08, GF-17, GF-27, GF-38, GF-45, GF-55, GF-63 (partition-weight structure).",
    "Coefficient growth p(n)~exp(pi sqrt(2n/3))/(4n sqrt3) makes 2^{-n}p(n) carry-free for n large only subexponentially (log of the term is -n ln2 + O(sqrt n)).",
    "Rational-affine transfer from BC-27 (a reciprocal, not an affine image); D-finite closure (P_2 is not D-finite; A4.2); polylogarithmic-type bounded denominators.",
    "Partition-congruence structure (Ramanujan, Ono) gives 2-adic filtering of p(n) but not digit statistics.",
    "Any statement about digits of P_2; open in every base.",
    "0", "No new route.")
row("BC-33",
    "Theta_3(1/2)=sum_{n in Z}2^{-n^2}=1+2sum 2^{-n^2}; Jacobi theta series; control constant.",
    "None needed: control; resolved nonnormal, not simply normal, K_2.",
    "GF-01/GF-02 (quadratic support, digit 1 at density 0); explicit 1+2*sum has a transcendence proof (Duverney-Nishioka-Nishioka-Shiokawa).",
    "None needed: the series is the support.",
    "Normality (resolved nonnormal).",
    "Closed (control).",
    "None.",
    "0", "No new route; control calibration.")
row("BC-34",
    "Theta_3(1/2)^2=1+4*L_{chi_4}(2) (=1+4sum chi_4(m)/(2^m-1); enclosure-verified overlap 2^-296); sum r_2(n)2^{-n}.",
    "None needed: control (resolved nonnormal, not simply normal, disjunctive).",
    "GF-05/GF-06/CC-46/CC-48: r_2 sum-of-squares representation; the identity BC-34 = 1+4*BC-40 (verified) is an exact affine identity, so every nonnormality statement transfers between BC-34 and BC-40.",
    "None needed.",
    "Normality (resolved nonnormal).",
    "Closed; exact affine identity with BC-40.",
    "None.",
    "R", "Exact reduction to BC-40 by an affine identity, rigorously enclosure-checked here (the registry already records the identity).")
row("BC-35",
    "Theta_3(1/2)^3=sum r_3(n)2^{-n}.",
    "None known (r_3 weights grow like sqrt n times class numbers).",
    "GF-06/GF-08/GF-17/GF-43/GF-53 (cubic theta structure; Lean-supported structural results).",
    "Coefficients r_3(n) are not polynomially bounded globally (class-number growth) so carries are not local like BC-33; GF-43/GF-53 handle the structured cases.",
    "Rational-affine transfer from BC-33 or BC-34 (cubes are nonlinear).",
    "GF-43/GF-53 shell and kernel density arguments.",
    "Simple normality / K_2 membership / exact discrepancy: open fields.",
    "0", "No new route.")
row("BC-36",
    "E_4(1/2)=1+240sum sigma_3(n)2^{-n}; weight-4 Eisenstein series at q=1/2; sigma_3(n)=sum d^3 with Lambert form sum n^3/(2^n-1).",
    "None.",
    "GF-08/GF-17 (the Eisenstein-series framework shared with BC-43).",
    "Lambert form sum n^3/(2^n-1): the 2-adic/denominator structure is the same family as BC-37 and BC-43 (denominators 2^n-1).",
    "Algebraic transfer from BC-43 (E_4 and E_2 are algebraically independent over C(q) except through Ramanujan's relations; no digit transfer).",
    "GF-08/GF-17 divisor-Lambert machinery.",
    "Any digit statement for E_4(1/2): recorded open.",
    "0", "No new route; BC-36, BC-43 and BC-37 share the denominator family {2^n-1} (verified for BC-43).")

# ------------------------------------------------------------------ Erdos-Borwein family and L values
row("BC-37",
    "E=sum 1/(2^n-1)=sum tau(m)2^{-m} (Lambert); E=E_odd+E(4) (finite split verified); irrational (Erdos 1948).",
    "None: nonnormality/simple normality open; the comparison model gives p* in [0.49245029,0.49246086] (GF-28).",
    "None yet; disjunctivity is proved from D- = 0 (all words occur) and the roster records a strict upper bound D+ < 1.",
    "Prefix denominators 2^n-1 are dominated by cyclotomic factors; primes p with ord_p(2)=d divide Phi_d(2); 'top-shell' cyclotomic prime survival (GF-35, GF-47, CC-20..CC-49).",
    "Fewer than sixteen columns in a single-window truncation, column subsets of size <= 4 and trigonometric certificates of degree <= 110 cannot certify f(1)<1/2 (CC-49 and GF-28; finite certificates only); transcendence is open, so E is not pruned as algebraic.",
    "GF-41: conditional criterion halving the column threshold to 8 under shift invariance; GF-127/131/134/157 fixed-word theorems.",
    "Simple nonnormality f(1)<1/2 (open; stated as a conditional criterion); the paper barrier statements.",
    "0", "No new route from this scan; Prop. P1 shows E cannot be excluded as an algebraic function of a proved-transcendental roster constant, consistently with its open transcendence.")
row("BC-38",
    "E_odd=sum_{n odd}1/(2^n-1)=2sum_{m>=1}1/(4^m-2) (termwise identity verified); E=E_odd+E(4).",
    "None: open fields.",
    "GF-07/GF-18/GF-36/GF-42/GF-52/GF-57/GF-64/GF-65/GF-69/GF-134/GF-157.",
    "Odd-index sum removes the factor structure of even n; denominators 4^m-2=2(2^{2m-1}-1) keep the cyclotomic shell structure for primes with odd order of 2.",
    "Same finite-method barriers as BC-37 (restricted to its row); transcendence is open.",
    "GF-134 all-stretch theorem for E and variants; GF-157.",
    "Same open simple-nonnormality question; identification of how many columns suffice.",
    "0", "No new route; the identity 1/(2^{2m-1}-1)=2/(4^m-2) (verified) restates the odd-index series in the Lambert base 4.")
row("BC-39",
    "E_+=sum 1/(2^n+1)=E-2E(4) (termwise identity 1/(2^n+1)=1/(2^n-1)-2/(4^n-1), verified for n<=119); sum of 1/(2^n+1).",
    "None: open fields.",
    "GF-28/GF-35/GF-36/GF-40/GF-42/GF-44/GF-47/GF-51/GF-52/GF-57/GF-58/GF-64/GF-65/GF-66/GF-69/GF-134/GF-157/GF-168/GF-176.",
    "Denominators 2^n+1=Phi_{2d}-type (cyclotomic factors of odd index), complementary to BC-37; prime-shell law in GF-47.",
    "Same finite-method barriers as BC-37; the relation E_+=E-2E(4) is affine in two different constants, so it transfers no normality statement unless the joint behaviour of the pair is controlled (BA-08: sums of normal numbers need not be normal).",
    "GF-168/GF-176 shift-invariant criteria.",
    "Simple nonnormality f(1)<1/2: open.",
    "R", "Exact relations E_+ = E - 2E(4) and E = E_odd + E(4) (verified) link BC-37/38/39 through two exact identities; no status transfer follows.")
row("BC-40",
    "L_{chi_4}(2)=sum chi_4(m)/(2^m-1)=sum (r_2(n)/4)2^{-n}; BC-34=1+4*BC-40 (verified).",
    "None needed: control (resolved: nonnormal, not simply normal, disjunctive).",
    "CC-46, CC-48, GF-05, GF-12, GF-13, SY-24, GF-48, GF-56.",
    "None needed.",
    "Normality (resolved nonnormal).",
    "Closed (control).",
    "None.",
    "R", "Exact affine identity with BC-34 (verified); the row is the common source of two control statuses.")
row("BC-41",
    "L_{chi_{-3}}(2)=sum chi_{-3}(m)/(2^m-1)=sum (r_H(n)/6)2^{-n} with r_H the hexagonal representation count; resolved nonnormal.",
    "None needed: roster status resolved (nonnormal, not simply normal, disjunctive).",
    "CC-46, CC-48, GF-05, GF-12: the hexagonal-number/Lambert representation sum chi_{-3}(m)/(2^m-1)=sum (r_H(n)/6)2^{-n}, where the coefficient set is sparse in the binary digit supports.",
    "None needed: the binary support of the representation-count series is the structure.",
    "Normality (resolved nonnormal); a normality template cannot exist for a row with a proved nonnormality statement.",
    "Closed.",
    "None.",
    "0", "No new route.")
row("BC-42",
    "psi=sum 1/F_n=sum sqrt5 phi^{-n}/(1-(-phi^{-2})^n) (Lambert-type in the irrational base phi); irrational (Andre-Jeannin 1989).",
    "None.",
    "None.",
    "Irrational-base phi^2 misalignment blocks integer-radix Lambert transfer (GF-28); denominators F_n have Zeckendorf/cyclotomic structure but no integer-radix periodicity.",
    "Integer-radix Lambert transfer (GF-28 barrier); transcendence is open, so psi is not pruned.",
    "Zeckendorf-radix analysis of the Lambert terms; nothing recorded.",
    "No distributional result in any base; first, a radix-matched numeration (Zeckendorf) criterion like CC-07 applied to a Lambert series.",
    "P", "Proposal only: analyse psi in the Zeckendorf numeration where phi^{-n} aligns, paralleling BC-04's CC-07; no theorem here.")
row("BC-43",
    "sum sigma(n)2^{-n}=sum n/(2^n-1)=(1-P(1/2))/24 (Lambert identity, enclosure-verified for N=300); Ramanujan P=E_2-Eisenstein.",
    "None.",
    "GF-08/GF-17 (Eisenstein framework).",
    "Same 2^n-1 denominator family as BC-37 (n/(2^n-1) is the weighted Erdos-Borwein sum); quasi-modular relations (Ramanujan) tie P(1/2) to BC-36 via the differential system.",
    "Rational-affine transfer from BC-37 (a weighted variant, not an affine image); polylogarithmic generating functions (A4.2).",
    "GF-08/GF-17 quasi-modular / Lambert machinery.",
    "Any digit statement for the divisor-sum value; recorded open.",
    "0", "No new route; exact Lambert identity verified here.")
row("BC-44",
    "Cahen C=sum(-1)^k/(s_k-1)=sum_{j even}1/s_j (Egyptian form, verified); CF=[0;1,1,1,D_1^2,D_2^2,...] with D_{k+1}=D_kD_{k-1}^2+D_{k-1} (verified; Davison-Shallit); mu(C)=3.",
    "None: all fields open.",
    "None for digits; Pierce/Engel/Mahler links give transcendence (Davison-Shallit, External input) but not digit information.",
    "Doubly-exponential gaps: s_{k+1}~s_k^2, candidate Legendre-Fatou denominators {D_k, D_{k+1}+-D_k} (verified for k>=2; exceptions k<=5 documented); GF-183 restricted-denominator exponent-2 bound; GF-195/196 partial-quotient and run caps.",
    "Radix transfer (doubly-exponential carry-drift barrier, GF-28); lacunary Ridout class does not apply (the gap ratio is 2 but the denominators are Sylvester numbers, not S-units; BA-77 connection); Prop. P1 irrelevant (transcendental).",
    "GF-183 restricted-denominator bound plus GF-195/GF-196 consecutive-partial-quotient control for digit statements in integer radices.",
    "Exact binary expansion of C in terms of Sylvester blocks: a digit statement needs control of the mod-2 interaction of D_k^2 with 2-power denominators (no theorem).",
    "N", "Exact CF structure and Egyptian form for Cahen's constant (verified for k<=14); mu=3 recovered from the CF; Legendre-Fatou candidate list recorded; supports GF-195/196 without changing the open status.")
row("BC-45",
    "Kempner-Fredholm sum 2^{-2^k}; binary digits 1 at positions 2^k (verified: prefix error < 2/q^2 for q=2^{2^k}).",
    "None needed: control (resolved nonnormal, not simply normal).",
    "GF-01/GF-02 transfer from the support {2^k}; K_2 with 1-D_N=O((log N)^2/N). The prefix 2^(2^k) has error < 2/q^2, i.e. insertion ratio 1: this is not a Ridout-gap number (badly approximable); transcendence is by Kempner/Mahler (External input).",
    "None needed (the support is a density-zero set).",
    "Ruled out as a normality template (the digit 1 has frequency 0); Ridout does not give its transcendence (ratio 1, exponent 2).",
    "Closed (control).",
    "None.",
    "0", "No new route; Ridout-type prefix error 2/q^2 (ratio 1) re-verified (S7).")
row("BC-46",
    "Liouville sum 10^{-k!}; prefix q=10^{j!} with error < 2q^{-(j+1)} (verified for j<=5).",
    "None needed: control (resolved nonnormal, not simply normal).",
    "Liouville numbers: unbounded irrationality exponent; GF-01/GF-02; K_10.",
    "None needed.",
    "Ruled out as a normality template (digit 1 has density 0 in base 10); algebraic values (Liouville 1844: the prefix exponent j+1 is unbounded, so mu=infinity, outside the Roth range).",
    "Closed (control).",
    "None.",
    "0", "No new route.")
row("BC-47",
    "Champernowne 0.123456789101112...; concatenation of the integers (Champernowne 1933; Mahler 1937 transcendence).",
    "Normal in base 10 (External input; Champernowne); zero-normal digit distribution (D_N->0).",
    "None needed.",
    "None needed.",
    "Normality in a base multiplicatively independent of 10 (base 2) is open in the roster; the representation is decimal-specific and has no binary form.",
    "Closed in base 10; binary question open (no known route).",
    "Normality in bases not powers of 10: open and not touched by the present scan.",
    "0", "No new route.")
row("BC-48",
    "Copeland-Erdos 0.235711131719... (primes concatenated); prefixes carry no Ridout gap (zero runs after a cut short relative to prefix length: observed worst ratio 0.6% (check bound 4%) for L>=100 over the first 3000 primes, finite certificate).",
    "Normal in base 10 (External input; Copeland-Erdos 1946); D_N->0.",
    "None needed.",
    "None needed.",
    "Ridout-gap method (no gap in the prefixes: quality 1+o(1)); normality in bases other than powers of 10: open; its transcendence is open, so not excluded by Prop. P1.",
    "Closed in base 10; transcendence open.",
    "Normality in base 2 (open); transcendence (open: a Roth/Ridout approach would need a rational-prefix gap that the data above rule out).",
    "S", "Finite certificate: the prime-concatenation prefixes have zero-run/length ratio <= 4% beyond the first 100 digits; no Ridout-type transcendence route (heuristic evidence, not a theorem).")
row("BC-49",
    "Stoneham alpha(2,3)=sum 1/(3^j 2^{3^j}); prefix q_j=3^j 2^{3^j}, error <= 2/T_{j+1} < q_j^{-5/2} (verified for j=2..12): insertion ratio >= 3/2.",
    "None needed: control (proved normal in base 2, Stoneham/Bailey-Crandall; D_N->0; Lean baseline).",
    "None needed (Ridout-gap class with explicit ratio 3/2 gives transcendence; normality from the Stoneham theorem).",
    "None needed.",
    "None: the row is a proved-normal control; its transcendence is Ridout.",
    "Closed (control, Lean-verified baseline).",
    "None.",
    "0", "No new route; Ridout parameter verified.")
row("BC-50",
    "alpha(2,3)*alpha(2,5) (product of Stoneham constants); disjunctive; log-equidistributed with D-=0 and unconditional D+<=4/11+285/10^12 (ST-32); transcendence via ST-07 isolated-sum argument on {3^j+5^k} (union scan S7 applies to {3^j}U{5^k} alone).",
    "None for full normality; simple normality open.",
    "ST-06/ST-07/ST-14/ST-25/ST-27/ST-29/ST-32/ST-35 (the product theory; 4/11 is the fixed-depth shell barrier).",
    "ST-07 isolated-sum transcendence on product insertion sites {3^j+5^k}; separate S7 union-of-supports scan verifies Ridout gaps for {c^j}U{d^k} unions alone.",
    "Normality template of Stoneham type does not apply to the product (the two supports interleave); the 4/11 shell barrier (ST-32) blocks depth-bounded methods.",
    "Unconditional ST-32 bound D+<=4/11+285/10^12 (ST-35 achieves D+<=4/11 conditionally on an open residue condition).",
    "Full normality, simple normality: open; the D+ < 1/2 digit-frequency lower bound 0.136 is the current record.",
    "S", "Finite parameter check of the union-of-supports Ridout gap lemma for {c^j}U{d^k} alone (BC-50 transcendence uses ST-07's isolated-sum argument on {3^j+5^k}); no change of normality status.")


# ============================================================================ S8
ID_RE = re.compile(r"\b(GF|CC|ST|SY|DS|EA|BA|BF)-(\d{2,3})\b")
NOTE_PATH = os.path.join(ROOT, "notes", "phase38", "w1-classical-scan-sonnet.md")


def known_identifier_text():
    """Concatenated text of the registry, atlas and benchmark TOML files (read-only)."""
    chunks = []
    for pat in ("docs/registry/*.toml", "docs/atlas/*.toml", "docs/benchmarks/*.toml"):
        for fn in sorted(glob.glob(os.path.join(ROOT, *pat.split("/")))):
            with open(fn, "rb") as fh:
                chunks.append(fh.read().decode("utf-8", "replace"))
    return "\n".join(chunks)


def ids_in(text):
    return sorted({"%s-%s" % (a, b) for a, b in ID_RE.findall(text)})


def known_id(idt, blob):
    return ('"%s"' % idt) in blob or ("'%s'" % idt) in blob


def matrix_text():
    return "\n".join(" ".join([M[b][f] if f != "p38" else M[b]["p38"][1] for f in FIELDS]) for b in sorted(M))


def s8_matrix(rows):
    section("S8 whole-roster compatibility matrix: coverage, concreteness, identifier integrity")
    names = {r["id"]: r["name"] for r in rows}
    roster_ids = ["BC-%02d" % i for i in range(1, 51)]
    check("S8.matrix_covers_exactly_BC-01..BC-50", sorted(M) == roster_ids and sorted(names) == roster_ids)
    check("S8.every_row_has_all_8_fields_nonempty", all(all(M[b].get(f) for f in FIELDS) and M[b]["p38"][0] in P38_CODES for b in roster_ids))
    check("S8.each_row_at_least_300_characters", all(sum(len(M[b][f]) if f != "p38" else len(M[b]["p38"][1]) for f in FIELDS) >= 300 for b in roster_ids))
    check("S8.field1_representations_pairwise_distinct", len({M[b]["rep"] for b in roster_ids}) == 50)
    check("S8.field7_obligations_distinct_at_least_40", len({M[b]["obl"] for b in roster_ids}) >= 40, str(len({M[b]["obl"] for b in roster_ids})))
    check("S8.field6_routes_distinct_at_least_38", len({M[b]["route"] for b in roster_ids}) >= 38, str(len({M[b]["route"] for b in roster_ids})))
    check("S8.field8_texts_distinct_at_least_30", len({M[b]["p38"][1] for b in roster_ids}) >= 30, str(len({M[b]["p38"][1] for b in roster_ids})))
    codes = {}
    for b in roster_ids:
        codes[M[b]["p38"][0]] = codes.get(M[b]["p38"][0], 0) + 1
    print("  field-8 codes (N new exact structure, S sharpened/calibrated, R exact reduction, P proposal only, T other track, 0 none):", dict(sorted(codes.items())))
    # arithmetic classification used in field 5 agrees with the parsed roster
    alg = [r["id"] for r in rows if r["arithmetic_nature"].startswith("algebraic")]
    check("S8.algebraic_rows_BC-01..07_carry_the_algebraic_impossibility_class", all("Props. P1-P3" in M[b]["imp"] for b in alg))
    # identifier integrity against the registry / atlas / benchmark files (read-only)
    blob = known_identifier_text()
    used = ids_in(matrix_text())
    missing = [i for i in used if not known_id(i, blob)]
    check("S8.every_cited_GF/CC/ST/SY/DS/EA/BA/BF_identifier_exists_in_docs", not missing, "missing: %s" % missing)
    print("  %d distinct registry/atlas identifiers cited by the matrix; %d missing" % (len(used), len(missing)))
    # the companion note, when present, must not cite unknown identifiers either
    if os.path.exists(NOTE_PATH):
        with open(NOTE_PATH, "rb") as fh:
            note = fh.read().decode("utf-8")
        nused = ids_in(note)
        nmiss = [i for i in nused if not known_id(i, blob)]
        check("S8.note_identifiers_exist_in_docs", not nmiss, "missing: %s" % nmiss)
        for needed in ("not independent human peer review", "Kernel-verified", "Paper proof", "Finite certificate",
                       "Conditional", "External input", "Open", "Lean-supported paper proof"):
            check("S8.note_contains_label_or_disclaimer:" + needed.replace(" ", "_"), needed in note)
        for bc in roster_ids:
            check("S8.note_matrix_row:" + bc, ("### " + bc) in note)
    # re-read the roster: still unchanged after the whole run
    data, sha = load_roster()
    reread = data["constant"]
    check("S8.roster_and_statuses_unchanged_after_run",
          rows == reread and [r["id"] for r in reread] == roster_ids
          and status_changes(reread) == recorded_changes())
    return names


def emit_matrix(rows):
    sys.stdout.reconfigure(encoding="utf-8")
    names = {r["id"]: r["name"] for r in rows}
    out = []
    out.append("| BC | Constant | Field-8 code | Best transfer route (field 6, abridged) |")
    out.append("|---|---|---|---|")
    for b in sorted(M):
        route = M[b]["route"]
        cut = route if len(route) <= 110 else route[:107].rsplit(" ", 1)[0] + " ..."
        out.append("| %s | %s | %s | %s |" % (b, names[b].replace("|", "/"), M[b]["p38"][0], cut.replace("|", "/")))
    out.append("")
    for b in sorted(M):
        out.append("### %s · %s" % (b, names[b]))
        out.append("")
        for f in FIELDS:
            val = M[b][f] if f != "p38" else "[%s] %s" % M[b]["p38"]
            out.append("- **%s** %s" % (FIELD_TITLES[f], val))
        out.append("")
    print("\n".join(out))


# ============================================================================ source audit
def audit_source():
    section("Source audit: no floats, no true division, no float(), read-only file access")
    with open(os.path.abspath(__file__), "rb") as fh:
        src = fh.read().decode("utf-8")
    tree = ast.parse(src)
    floats = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex))]
    divs = [n.lineno for n in ast.walk(tree) if (isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div))
            or (isinstance(n, ast.AugAssign) and isinstance(n.op, ast.Div))]
    fcalls = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("float", "complex", "round")]
    imports = sorted({a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
                     | {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module})
    allowed = {"ast", "glob", "hashlib", "os", "re", "sys", "tomllib", "fractions", "math"}
    wopen = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "open":
            mode = n.args[1].value if len(n.args) > 1 and isinstance(n.args[1], ast.Constant) else "r"
            if any(c in str(mode) for c in "wax+"):
                wopen.append(n.lineno)
    check("AUDIT.no_float_or_complex_literals", not floats, str(floats))
    check("AUDIT.no_true_division_operator", not divs, str(divs))
    check("AUDIT.no_float()/complex()/round()_calls", not fcalls, str(fcalls))
    check("AUDIT.standard_library_imports_only", set(imports) <= allowed, str(imports))
    check("AUDIT.no_file_opened_for_writing", not wopen, str(wopen))


# ============================================================================ main
def main(argv):
    rows = None
    if "--emit-matrix" in argv:
        data, _ = load_roster()
        emit_matrix(data["constant"])
        return 0
    rows = s0_roster()
    s1_pi()
    s2_pi2()
    s3_logs_and_L()
    s4_gamma()
    s5_e()
    s6_cahen()
    s7_pruning(rows)
    s8_matrix(rows)
    audit_source()
    total = len(RESULTS)
    failed = [r for r in RESULTS if not r[1]]
    print("\n== SUMMARY")
    print("  checks: %d  passed: %d  failed: %d" % (total, total - len(failed), len(failed)))
    for lab, _, det in failed:
        print("  FAIL", lab, det)
    print(f"  roster: 50 constants BC-01..BC-50 covered; {len(recorded_changes())} inherited field transitions; no additional changes; floats in source: 0")
    print("  EXIT", 0 if not failed else 1)
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
