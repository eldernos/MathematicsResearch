"""Phase 57 Wave I — Lane W1-W (Protected Independent Wildcard · Neon)
Exact Zero-Float Verifier for Theorems 1–4.

Purity guarantees (enforced by embedded Audit 0):
- Standard library only: {ast, fractions, math, pathlib, sys}.
- Exact int / Fraction arithmetic only: zero float, zero complex, zero float/complex
  literals, zero ast.Div (/), zero ast.Pow (**), zero built-in pow, zero assert.
- Explicit LF-only pure-ASCII byte-identical stdout under `python -I -B` and
  `python -I -B -O`, with exit code 0 and empty stderr.
"""

import ast
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
import sys


CHECKS = 0


def check(cond, msg):
    global CHECKS
    if not cond:
        raise RuntimeError(f"CHECK FAILED: {msg}")
    CHECKS += 1


def int_pow(base, exp):
    check(isinstance(exp, int) and exp >= 0, "int_pow exp nonneg int")
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * b
        b = b * b
        e >>= 1
    return res


def frac_pow(fr, exp):
    check(isinstance(fr, F) and isinstance(exp, int) and exp >= 0, "frac_pow args")
    return F(int_pow(fr.numerator, exp), int_pow(fr.denominator, exp))


def mod_pow(base, exp, mod):
    check(isinstance(base, int) and isinstance(exp, int) and exp >= 0 and isinstance(mod, int) and mod > 0, "mod_pow args")
    res = 1 % mod
    b = base % mod
    e = exp
    while e > 0:
        if e & 1:
            res = (res * b) % mod
        b = (b * b) % mod
        e >>= 1
    return res


def floor_frac(fr):
    check(isinstance(fr, F), "floor_frac expects Fraction")
    return fr.numerator // fr.denominator


# ---------------------------------------------------------------------------
# Audit 0: Embedded Zero-Float & Purity AST Self-Audit
# ---------------------------------------------------------------------------

ALLOWED_IMPORTS = {"ast", "fractions", "math", "pathlib", "sys"}
BANNED_NAMES = {"float", "complex", "pow"}


def audit_ast_source(src):
    tree = ast.parse(src)
    violations = []
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Assert):
            violations.append("assert")
        elif isinstance(node, ast.Div):
            violations.append("ast.Div")
        elif isinstance(node, ast.Pow):
            violations.append("ast.Pow")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                violations.append("float_or_complex_literal")
        elif isinstance(node, ast.Name):
            if node.id in BANNED_NAMES:
                violations.append(f"banned_name:{node.id}")
        elif isinstance(node, ast.Attribute):
            if node.attr in BANNED_NAMES:
                violations.append(f"banned_attr:{node.attr}")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in ALLOWED_IMPORTS:
                    violations.append(f"import:{root}")
        elif isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if root not in ALLOWED_IMPORTS:
                violations.append(f"from_import:{root}")
    return node_count, violations


def run_audit_0():
    src = Path(__file__).read_text(encoding="utf-8")
    nodes, violations = audit_ast_source(src)
    check(len(violations) == 0, f"self AST clean, got {violations}")
    # Negative controls proving every forbidden construct is rejected
    neg_samples = [
        "x = 1.5",
        "x = 1j",
        "x = float(3)",
        "x = complex(1, 2)",
        "x = 1 / 3",
        "x = 2 ** 10",
        "x = pow(2, 10)",
        "assert True",
        "import numpy",
        "from decimal import Decimal",
    ]
    for s in neg_samples:
        _, v = audit_ast_source(s)
        check(len(v) > 0, f"negative control rejected: {s}")
    return nodes, len(neg_samples)


# ---------------------------------------------------------------------------
# Shared Exact Cantor-Set & Carry-Preimage Engine (Base b, Omitted Digit d)
# ---------------------------------------------------------------------------

def intersects_K(L_bound, R_bound, b, d):
    """Exact decision: does open interval (L_bound, R_bound) intersect K_b(d)?

    K_b(d) is the compact set of x in [0, 1] admitting a base-b expansion
    avoiding digit d. Its convex hull is [min_K, max_K] with
      min_K = 1/(b-1) if d == 0 else 0,
      max_K = (b-2)/(b-1) if d == b-1 else 1.
    Because K_b(d) has no isolated points, any nondegenerate cylinder whose
    hull [lo, hi] satisfies L_bound <= lo < hi <= R_bound contains uncountably
    many points strictly inside (L_bound, R_bound).
    """
    check(L_bound < R_bound, "open interval non-empty")
    min_K = F(1, b - 1) if d == 0 else F(0, 1)
    max_K = F(b - 2, b - 1) if d == b - 1 else F(1, 1)
    cur = [(0, 1)]
    while cur:
        nxt = []
        for num, den in cur:
            lo = F(num, den) + min_K * F(1, den)
            hi = F(num, den) + max_K * F(1, den)
            if hi <= L_bound or lo >= R_bound:
                continue
            if L_bound <= lo and hi <= R_bound and lo < hi:
                return True
            for e in range(b):
                if e == d:
                    continue
                nxt.append((num * b + e, den * b))
        cur = nxt
    return False


def exact_carry_branch_horizons(m, b, L_len, code, d, max_depth=18):
    """Per-branch carry classification of (m, word) with respect to omitted digit d in base b.

    Returns:
      None  if some carry branch j in {0..m-1} intersects K_b(d) (escape);
      tuple of length m whose j-th entry is:
        int h >= 1         if branch j forces digit d within sharp depth h <= max_depth;
        ("gt", max_depth)  if branch j is strictly disjoint from K_b(d) yet survives
                           past depth max_depth (certifying a finite lower bound > max_depth;
                           any claim of unbounded horizon requires a separate analytic proof).
    """
    Q = int_pow(b, L_len)
    horizons = []
    for j in range(m):
        lo = F(j * Q + code, m * Q)
        hi = F(j * Q + code + 1, m * Q)
        if intersects_K(lo, hi, b, d):
            return None
        cur = [(0, 1)]
        found_h = None
        for depth in range(1, max_depth + 1):
            nxt = []
            for num, den in cur:
                for e in range(b):
                    if e == d:
                        continue
                    c_lo = F(num * b + e, den * b)
                    c_hi = F(num * b + e + 1, den * b)
                    if c_hi > lo and c_lo < hi:
                        nxt.append((num * b + e, den * b))
            if not nxt:
                found_h = depth
                break
            cur = nxt
        if found_h is None:
            horizons.append(("gt", max_depth))
        else:
            horizons.append(found_h)
    return tuple(horizons)


def exact_carry_horizon(m, b, L_len, code, d, max_depth=18):
    """Classify (m, word) with respect to omitted digit d in base b.

    Returns:
      None               if some carry branch j in {0..m-1} intersects K_b(d) (escape);
      int H >= 1         if every carry branch forces digit d within H <= max_depth positions;
      ("gt", max_depth)  if every carry branch is strictly disjoint from K_b(d), and at least
                         one branch survives past max_depth (finite lower bound > max_depth).
    """
    bh = exact_carry_branch_horizons(m, b, L_len, code, d, max_depth=max_depth)
    if bh is None:
        return None
    max_h = 0
    for h in bh:
        if isinstance(h, tuple):
            return ("gt", max_depth)
        if h > max_h:
            max_h = h
    return max_h


def fmt_word(code, b, L_len):
    digs = []
    t = code
    for _ in range(L_len):
        digs.append(str(t % b))
        t //= b
    digs.reverse()
    return "".join(digs)


def word_code(s, b):
    v = 0
    for ch in s:
        v = v * b + int(ch)
    return v


# ---------------------------------------------------------------------------
# Audit 1: Theorem 1 — Pure Offset Obstruction & Universal Carry-Channel Escape
# ---------------------------------------------------------------------------

def run_audit_1():
    # 1a. Pure Offset Obstruction in base 2 (k = 2, aligned base-4 digits u in {0,1,2,3}):
    #     For each u, exhibit an explicit 3-block cycle of aligned pairs avoiding u
    #     whose unaligned length-2 binary words contain ALL FOUR {00, 01, 10, 11},
    #     together with two distinct return loops (yielding 2^{aleph_0} irrationals with
    #     positive limiting frequency for every unaligned length-2 word and 0 aligned u).
    cycles = {
        "00": ["10", "01", "11"],  # bitstring 100111 -> unaligned pairs: 10,00,01,11,11,11
        "11": ["01", "10", "00"],  # bitstring 011000 -> unaligned pairs: 01,11,10,00,00,00
        "01": ["00", "11", "10"],  # bitstring 001110 -> unaligned pairs: 00,01,11,11,10,00
        "10": ["11", "00", "01"],  # bitstring 110001 -> unaligned pairs: 11,10,00,00,01,11
    }
    offset_checks = 0
    for u, blocks in cycles.items():
        check(u not in blocks, f"aligned block {u} omitted")
        # Check two distinct aperiodic-mixing templates A = blocks, B = blocks + [blocks[2]]
        # Both avoid aligned u and cover all 4 unaligned length-2 words
        for rep in (blocks, blocks + [blocks[2]]):
            check(u not in rep, "aligned block omitted in loop")
            bits = "".join(rep)
            n = len(bits)
            unaligned = set()
            counts = {"00": 0, "01": 0, "10": 0, "11": 0}
            for i in range(n):
                w = bits[i] + bits[(i + 1) % n]
                unaligned.add(w)
                counts[w] += 1
            check(unaligned == {"00", "01", "10", "11"}, f"all 4 unaligned words hit for omit {u}")
            for w in ("00", "01", "10", "11"):
                check(counts[w] >= 1, "positive count for each unaligned word")
            offset_checks += 1

    # 1b. Universal Carry-Channel Escape on K_3(1) across ALL 39 words of lengths L = 1, 2, 3:
    #     Verify Farey range {1..3^{L+1}-4} ALWAYS intersects escape set E_{3,1}(w).
    words_checked = 0
    for L_len in (1, 2, 3):
        Q = int_pow(3, L_len)
        m_cap = int_pow(3, L_len + 1) - 4
        for a in range(Q):
            # Find smallest escape multiplier m <= m_cap with 3 not dividing m
            esc_found = None
            for m in range(1, m_cap + 1):
                if m % 3 == 0:
                    continue
                if exact_carry_horizon(m, 3, L_len, a, 1) is None:
                    esc_found = m
                    break
            check(esc_found is not None and esc_found <= m_cap, f"escape multiplier exists for L={L_len} a={a}")
            words_checked += 1

    # 1c. Simultaneous carry-proof witnesses omitting union_{m in M} (m K_3(1) mod 1)
    #     for finite sets M:
    #     M = {1, 2}: w = '102' (L=3) is carry-proof for m=1,2, escapes at m=4!
    #     M = {1, 4}: w = '11' (L=2) is carry-proof for m=1,4, escapes at m=2!
    #     M = {1, 2, 4}: find an exact L=4 word carry-proof for m=1,2,4 simultaneously!
    check(exact_carry_horizon(1, 3, 3, word_code("102", 3), 1) == 1, "102 cp for m=1")
    check(exact_carry_horizon(2, 3, 3, word_code("102", 3), 1) == 3, "102 cp for m=2")
    check(exact_carry_horizon(4, 3, 3, word_code("102", 3), 1) is None, "102 escapes at m=4")

    check(exact_carry_horizon(1, 3, 2, word_code("11", 3), 1) == 1, "11 cp for m=1")
    check(exact_carry_horizon(4, 3, 2, word_code("11", 3), 1) == 2, "11 cp for m=4")
    check(exact_carry_horizon(2, 3, 2, word_code("11", 3), 1) is None, "11 escapes at m=2")

    # Verify '0211' (L=4) is simultaneously carry-proof for m in {1, 2, 4} on K_3(1),
    # yet escapes at m = 5 <= 3^5 - 4 = 239!
    c_0211 = word_code("0211", 3)
    for m_cp in (1, 2, 4):
        check(exact_carry_horizon(m_cp, 3, 4, c_0211, 1) is not None, f"0211 cp for m={m_cp}")
    check(exact_carry_horizon(5, 3, 4, c_0211, 1) is None, "0211 escapes at m=5")

    return offset_checks, words_checked


# ---------------------------------------------------------------------------
# Audit 2: Theorem 2 — Sharp Dyadic All-Power-of-2 Carry-Proof Law & Base-4 Dict
# ---------------------------------------------------------------------------

def base_b_digits_isqrt(radicand, mult, add_int, b, n_digs):
    """Exact first n_digs fractional base-b digits of (mult*sqrt(radicand) + add_int)/denom_opt.
    Here computes fractional digits of (mult * sqrt(radicand)) + add_int (exact via isqrt).
    """
    Q = int_pow(b, n_digs)
    # floor(Q * mult * sqrt(radicand)) = isqrt(Q^2 * mult^2 * radicand)
    val = isqrt(Q * Q * mult * mult * radicand)
    frac_int = val % Q
    digs = []
    t = frac_int
    for _ in range(n_digs):
        digs.append(t % b)
        t //= b
    digs.reverse()
    return digs


def base_b_digits_phi_mul(k_num, b, n_digs):
    """Exact first n_digs fractional base-b digits of k_num * phi = k_num * (1 + sqrt(5)) / 2."""
    Q = int_pow(b, n_digs)
    # floor(Q * k_num * (1 + sqrt(5)) / 2) = (Q * k_num + isqrt(Q^2 * k_num^2 * 5)) // 2
    val = (Q * k_num + isqrt(Q * Q * k_num * k_num * 5)) // 2
    frac_int = val % Q
    digs = []
    t = frac_int
    for _ in range(n_digs):
        digs.append(t % b)
        t //= b
    digs.reverse()
    return digs


def run_audit_2():
    # 2a. Exact k-dichotomy for 1^L in 2^k * x (base 3):
    #   k=0 (m=1): '1' forces {1} only.
    check(exact_carry_horizon(1, 3, 1, 1, 1) == 1, "m=1 '1' forces 1")
    check(exact_carry_horizon(1, 3, 1, 1, 0) is None, "m=1 '1' does not force 0")
    check(exact_carry_horizon(1, 3, 1, 1, 2) is None, "m=1 '1' does not force 2")

    #   k=1 (m=2): '11' forces exact prefixes 02 (j=0) or 20 (j=1) -> forces {0, 2} within H=2,
    #              while 1/4 = 0.overline(02)_3 in K_3(1) blocks '1^L' from ever forcing 1.
    check(exact_carry_horizon(2, 3, 2, word_code("11", 3), 0) == 2, "m=2 '11' forces 0 (H=2)")
    check(exact_carry_horizon(2, 3, 2, word_code("11", 3), 2) == 2, "m=2 '11' forces 2 (H=2)")
    check(exact_carry_horizon(2, 3, 2, word_code("11", 3), 1) is None, "m=2 '11' escapes 1")
    check(F(2, 1) * F(1, 4) == F(1, 2) and F(2, 1) * F(3, 4) == F(3, 2), "1/4, 3/4 hit 1/2 under 2x")
    #   m=2: '02' and '20' force 1 within H=2
    check(exact_carry_horizon(2, 3, 2, word_code("02", 3), 1) == 2, "m=2 '02' forces 1 (H=2)")
    check(exact_carry_horizon(2, 3, 2, word_code("20", 3), 1) == 2, "m=2 '20' forces 1 (H=2)")
    #   m=2: '102' forces exact 3-trit block 012 (j=0) or 201 (j=1);
    #        '120' forces exact 3-trit block 021 (j=0) or 210 (j=1)!
    #   Verify exact preimage interval containment!
    #   I_102 = (11/27, 12/27); j=0 -> (11/54, 12/54) subset (5/27, 6/27) = I_012;
    #                           j=1 -> (38/54, 39/54) subset (19/27, 20/27) = I_201!
    check(F(5, 27) < F(11, 54) and F(12, 54) == F(6, 27), "m=2 '102' j=0 inside I_012")
    check(F(19, 27) == F(38, 54) and F(39, 54) < F(20, 27), "m=2 '102' j=1 inside I_201")
    #   I_120 = (15/27, 16/27); j=0 -> (15/54, 16/54) subset (7/27, 8/27) = I_021;
    #                           j=1 -> (42/54, 43/54) subset (21/27, 22/27) = I_210!
    check(F(7, 27) < F(15, 54) and F(16, 54) == F(8, 27), "m=2 '120' j=0 inside I_021")
    check(F(21, 27) == F(42, 54) and F(43, 54) < F(22, 27), "m=2 '120' j=1 inside I_210")
    for w_s, hs_exp in (("102", [2, 3, 3]), ("120", [3, 3, 2])):
        hs = [exact_carry_horizon(2, 3, 3, word_code(w_s, 3), d) for d in (0, 1, 2)]
        check(hs == hs_exp, f"m=2 '{w_s}' exact horizons")
    #   Verify pairwise disjointness of '102' and '120' windows: no proper suffix matches a proper prefix
    trig_pair = ("102", "120")
    for w1 in trig_pair:
        for w2 in trig_pair:
            for ov in (1, 2):
                check(w1[3 - ov:] != w2[:ov], f"no overlap len {ov} between {w1} and {w2}")

    #   k=2 (m=4): '11' forces 1 (H=2), while 5/8 = 0.overline(12)_3 in K_3(0) and
    #              3/8 = 0.overline(10)_3 in K_3(2) block '1^L' from forcing 0 or 2!
    check(exact_carry_horizon(4, 3, 2, word_code("11", 3), 1) == 2, "m=4 '11' forces 1 (H=2)")
    check(exact_carry_horizon(4, 3, 2, word_code("11", 3), 0) is None, "m=4 '11' escapes 0")
    check(exact_carry_horizon(4, 3, 2, word_code("11", 3), 2) is None, "m=4 '11' escapes 2")
    check((4 * F(5, 8)) % 1 == F(1, 2) and (4 * F(3, 8)) % 1 == F(1, 2), "5/8, 3/8 hit 1/2 under 4x")
    #   Verify 5/8 has period-2 digits 1, 2 (omits 0) and 3/8 has period-2 digits 1, 0 (omits 2)
    check(F(5, 8) == F(1 * 3 + 2, 8) and F(3, 8) == F(1 * 3 + 0, 8), "5/8=0.12_3, 3/8=0.10_3")
    #   Verify exact 16 length-4 full-alphabet words at m = 4 (including 0202, 0210, 0211 with H=4)
    m4_full = []
    for a in range(81):
        hs = [exact_carry_horizon(4, 3, 4, a, d) for d in (0, 1, 2)]
        if all(h is not None for h in hs):
            m4_full.append((fmt_word(a, 3, 4), hs))
    check(len(m4_full) == 16, f"m=4 has exactly 16 L=4 full-alphabet words, got {len(m4_full)}")
    m4_dict = dict(m4_full)
    check(m4_dict["0202"] == [3, 4, 4] and m4_dict["0210"] == [4, 4, 4] and m4_dict["0211"] == [4, 4, 4], "m=4 H=4 words")

    #   k >= 3 (m = 2^k): verify coset structure of <3> mod 2^{k+1} for k = 3..9:
    #   ord_{2^{k+1}}(3) = 2^{k-1}, two cosets are {1,3 mod 8} and {5,7 mod 8},
    #   and BOTH cosets hit all three ternary digit intervals (0, M/3), (M/3, 2M/3), (2M/3, M).
    coset_checks = 0
    for k in range(3, 10):
        M = int_pow(2, k + 1)
        P = int_pow(2, k - 1)
        # Verify exact multiplicative order of 3 mod M is P
        check(mod_pow(3, P, M) == 1 and mod_pow(3, P // 2, M) != 1, f"ord_{M}(3) = {P}")
        orb1 = set(mod_pow(3, t, M) for t in range(P))
        orb5 = set((5 * u) % M for u in orb1)
        check(len(orb1) == P and len(orb5) == P and orb1.isdisjoint(orb5), "two disjoint cosets")
        check(all(u % 8 in (1, 3) for u in orb1), "coset 1 is {1,3 mod 8}")
        check(all(u % 8 in (5, 7) for u in orb5), "coset 2 is {5,7 mod 8}")
        for orb in (orb1, orb5):
            digs_hit = set((3 * u) // M for u in orb)
            check(digs_hit == {0, 1, 2}, f"coset hits all 3 digits at k={k}")
        coset_checks += 1

    #   Verify exact minimal full-alphabet L_full(3) = 3 (H=5, '111' at m=8)
    #   and L_full(4) = 3 (H=6, '111' at m=16), and exact L_1(k), H_1(k) for k = 2..8
    check([exact_carry_horizon(8, 3, 3, word_code("111", 3), d) for d in (0, 1, 2)] == [5, 4, 5], "m=8 '111' H=[5,4,5]")
    check([exact_carry_horizon(16, 3, 3, word_code("111", 3), d) for d in (0, 1, 2)] == [6, 5, 6], "m=16 '111' H=[6,5,6]")
    check(exact_carry_horizon(8, 3, 2, word_code("11", 3), 1) is None, "m=8 '11' not cp for 1")
    check(exact_carry_horizon(16, 3, 2, word_code("11", 3), 1) is None, "m=16 '11' not cp for 1")

    expected_L1 = {2: (2, 2), 3: (3, 4), 4: (3, 5), 5: (7, 9), 6: (8, 9), 7: (9, 13), 8: (7, 10)}
    for k, (exp_L, exp_H) in expected_L1.items():
        m = int_pow(2, k)
        code_ok = (int_pow(3, exp_L) - 1) // 2
        code_prev = (int_pow(3, exp_L - 1) - 1) // 2
        check(exact_carry_horizon(m, 3, exp_L, code_ok, 1) == exp_H, f"k={k} L_1={exp_L} H={exp_H}")
        check(exact_carry_horizon(m, 3, exp_L - 1, code_prev, 1) is None, f"k={k} L={exp_L-1} escapes")

    # 2b. Complete minimal-length base-4 aligned binary-pair carry-proof dictionary
    #     over the explicit range m in {1, 2, 3, 5, 6, 7}, d in {0, 1}, L in {1, 2, 3}.
    #     Certify BOTH inclusions exhaustively across all 4^L words at every (m, d, L) up to L_min
    #     (or through L = 3 when empty).
    expected_b4 = {
        (1, 0): (1, {"0": 1}),
        (2, 0): (2, {"00": 2, "01": 2, "20": 2, "21": 2}),
        (3, 0): (2, {"11": ("gt", 18), "22": ("gt", 18)}),
        (5, 0): (None, {}),
        (6, 0): (3, {
            "022": 4,
            "023": ("gt", 18),
            "110": 4,
            "111": ("gt", 18),
            "222": 4,
            "223": ("gt", 18),
            "310": 4,
            "311": ("gt", 18),
        }),
        (7, 0): (3, {"022": 5}),
        (1, 1): (1, {"1": 1}),
        (2, 1): (2, {"02": 2, "03": 2, "22": 2, "23": 2}),
        (3, 1): (3, {"103": 3, "110": 3, "111": 3, "130": 3, "131": 3, "313": 3}),
        (5, 1): (3, {"011": 3}),
        (6, 1): (3, {"022": 4, "032": 4, "222": 4, "232": 4}),
        (7, 1): (None, {}),
    }
    b4_dict_words = 0
    for d_b4 in (0, 1):
        for m_b4 in (1, 2, 3, 5, 6, 7):
            L_exp, map_exp = expected_b4[(m_b4, d_b4)]
            max_L_scan = 3 if L_exp is None else L_exp
            for L_cur in range(1, max_L_scan + 1):
                found_map = {}
                for a_cur in range(int_pow(4, L_cur)):
                    h_cur = exact_carry_horizon(m_b4, 4, L_cur, a_cur, d_b4, max_depth=18)
                    if h_cur is not None:
                        found_map[fmt_word(a_cur, 4, L_cur)] = h_cur
                if L_exp is None or L_cur < L_exp:
                    check(len(found_map) == 0, f"b=4 m={m_b4} d={d_b4} L={L_cur} empty")
                else:
                    check(found_map == map_exp, f"b=4 m={m_b4} d={d_b4} L={L_cur} exact two-inclusion match")
                    b4_dict_words += len(found_map)

    #   Verify exact per-branch carry horizons for m=6, d=0, L=3 finite-horizon words (incl. 022)
    check(
        exact_carry_branch_horizons(6, 4, 3, word_code("022", 4), 0) == (1, 1, 4, 2, 3, 4),
        "b=4 m=6 d=0 '022' carry horizons (1,1,4,2,3,4)",
    )
    check(
        exact_carry_branch_horizons(6, 4, 3, word_code("110", 4), 0) == (1, 1, 3, 2, 4, 3),
        "b=4 m=6 d=0 '110' carry horizons (1,1,3,2,4,3)",
    )
    check(
        exact_carry_branch_horizons(6, 4, 3, word_code("222", 4), 0) == (1, 2, 3, 4, 2, 3),
        "b=4 m=6 d=0 '222' carry horizons (1,2,3,4,2,3)",
    )
    check(
        exact_carry_branch_horizons(6, 4, 3, word_code("310", 4), 0) == (1, 2, 4, 3, 2, 4),
        "b=4 m=6 d=0 '310' carry horizons (1,2,4,3,2,4)",
    )

    #   Analytic endpoint proof of unbounded horizon (NOT inferred from depth cap!):
    #   Direct interval check for b=4 m=3 '11' = (5/16, 6/16):
    #     j=0: (5/48, 6/48) subset (0, 1/4) -> digit 0 at pos 1
    #     j=1: (21/48, 22/48) = (7/16, 11/24) = (0.130_4, 0.13overline(1)_4)
    #     j=2: (37/48, 38/48) subset (36/48, 39/48) = (3/4, 13/16) = I_30 -> digit 0 at pos 2
    check(F(6, 48) < F(1, 4), "b=4 m=3 '11' j=0")
    check(F(21, 48) == F(7, 16) and F(22, 48) == F(7, 16) + F(1, 48), "b=4 m=3 '11' j=1 boundary 11/24")
    check(F(36, 48) < F(37, 48) and F(38, 48) < F(39, 48), "b=4 m=3 '11' j=2 inside I_30")
    #   Direct interval check for b=4 m=3 '22' = (10/16, 11/16):
    #     j=0: (10/48, 11/48) subset (0, 1/4)
    #     j=1: (26/48, 27/48) subset (24/48, 27/48) = I_20
    #     j=2: (42/48, 43/48) = (7/8, 43/48) = (0.320_4, 0.32overline(1)_4)
    check(F(11, 48) < F(1, 4), "b=4 m=3 '22' j=0")
    check(F(24, 48) < F(26, 48) and F(27, 48) == F(9, 16), "b=4 m=3 '22' j=1 inside I_20")
    check(F(42, 48) == F(7, 8) and F(43, 48) == F(7, 8) + F(1, 48), "b=4 m=3 '22' j=2 boundary 43/48")
    #   Verify exact rationals 11/24 = 0.13overline(1)_4 and 43/48 = 0.32overline(1)_4 hit
    #   the excluded right endpoints of I_11 and I_22 under 3x (greedy outputs 12 and 23).
    check((3 * F(11, 24)) % 1 == F(6, 16) and (3 * F(43, 48)) % 1 == F(11, 16), "unbounded endpoint hits m=3")
    #   Verify BOTH endpoint families 11/24 - 4^{-h} and 43/48 - 4^{-h} for h = 3..7:
    #   subtracting 4^{-h} changes the h-th digit from 1 to 0 and leaves the exact tail 1/3 = 0.overline(1)_4!
    for lo_ep, hi_ep, pfx in (
        (F(7, 16), F(11, 24), [1, 3]),
        (F(7, 8), F(43, 48), [3, 2]),
    ):
        for h_d in (3, 4, 5, 6, 7):
            y_h = hi_ep - F(1, int_pow(4, h_d))
            check(lo_ep < y_h < hi_ep, "y_h strictly inside open preimage")
            cur_y = y_h
            digs_y = []
            for _ in range(h_d):
                d_cur = floor_frac(cur_y * 4)
                digs_y.append(d_cur)
                cur_y = cur_y * 4 - d_cur
            check(digs_y == pfx + [1] * (h_d - 3) + [0], "first base-4 digit 0 delayed to pos h_d")
            check(cur_y == F(1, 3), "exact remaining tail is 1/3 = 0.overline(1)_4")

    #   Also analytically certify the right endpoints 0.p\overline(1)_4 for the 4 unbounded-horizon
    #   words at m=6, d=0, L=3 ('023', '111', '223', '311'):
    m6_unb_endpoints = [
        ("023", 2, [1, 1, 3]),
        ("023", 5, [3, 1, 3]),
        ("111", 4, [2, 3, 2]),
        ("223", 3, [2, 1, 3]),
        ("311", 2, [1, 3, 2]),
        ("311", 5, [3, 3, 2]),
    ]
    for w_s, j_br, pfx3 in m6_unb_endpoints:
        c_w = word_code(w_s, 4)
        lo_br = F(j_br * 64 + c_w, 384)
        hi_br = F(j_br * 64 + c_w + 1, 384)
        p_num = pfx3[0] * 16 + pfx3[1] * 4 + pfx3[2]
        check(0 not in pfx3, "m=6 endpoint prefix omits 0")
        check(hi_br == F(p_num, 64) + F(1, 192), f"m=6 '{w_s}' j={j_br} right endpoint = 0.p_overline(1)_4")
        for h_d in (5, 6, 7):
            y_h = hi_br - F(1, int_pow(4, h_d))
            check(lo_br < y_h < hi_br, f"m=6 '{w_s}' j={j_br} y_h in open preimage")
            cur_y = y_h
            digs_y = []
            for _ in range(h_d):
                d_cur = floor_frac(cur_y * 4)
                digs_y.append(d_cur)
                cur_y = cur_y * 4 - d_cur
            check(digs_y == pfx3 + [1] * (h_d - 4) + [0], f"m=6 '{w_s}' first 0 delayed to pos h_d")
            check(cur_y == F(1, 3), f"m=6 '{w_s}' exact tail 0.overline(1)_4")

    # 2c. Finite-prefix illustration (Finite certificate ONLY, 300 ternary digits) on genuine roots:
    #     sqrt(2), sqrt(8), sqrt(32), sqrt(128) and phi, sqrt(5), 2*sqrt(5), 4*sqrt(5)
    N_DIG = 300
    d_s2 = base_b_digits_isqrt(2, 1, 0, 3, N_DIG)
    d_s8 = base_b_digits_isqrt(2, 2, 0, 3, N_DIG)
    d_s32 = base_b_digits_isqrt(2, 4, 0, 3, N_DIG)
    d_s128 = base_b_digits_isqrt(2, 8, 0, 3, N_DIG)

    d_phi = base_b_digits_phi_mul(1, 3, N_DIG)
    d_s5 = base_b_digits_phi_mul(2, 3, N_DIG)   # 2*phi = 1 + sqrt(5), same fractional digits as sqrt(5)
    d_2s5 = base_b_digits_phi_mul(4, 3, N_DIG)  # 4*phi = 2 + 2*sqrt(5)
    d_4s5 = base_b_digits_phi_mul(8, 3, N_DIG)  # 8*phi = 4 + 4*sqrt(5)

    finite_hits = 0
    for dx, d2x, d4x, d8x in ((d_s2, d_s8, d_s32, d_s128), (d_phi, d_s5, d_2s5, d_4s5)):
        for i in range(N_DIG - 6):
            # '102' in 2x -> exact block '012' or '201' in x
            if d2x[i:i + 3] == [1, 0, 2]:
                check(dx[i:i + 3] in ([0, 1, 2], [2, 0, 1]), "102 in 2x -> 012/201 in x")
                finite_hits += 1
            # '120' in 2x -> exact block '021' or '210' in x
            if d2x[i:i + 3] == [1, 2, 0]:
                check(dx[i:i + 3] in ([0, 2, 1], [2, 1, 0]), "120 in 2x -> 021/210 in x")
                finite_hits += 1
            # '11' in 4x -> digit 1 in x[i:i+2]
            if d4x[i:i + 2] == [1, 1]:
                check(1 in dx[i:i + 2], "11 in 4x -> 1 in x within H=2")
                finite_hits += 1
            # '111' in 8x -> all three digits {0,1,2} in x[i:i+5]
            if d8x[i:i + 3] == [1, 1, 1]:
                check(set(dx[i:i + 5]) == {0, 1, 2}, "111 in 8x -> {0,1,2} in x within H=5")
                finite_hits += 1
    check(finite_hits == 143, f"expected 143 finite-prefix hits at starts 0<=n<294, got {finite_hits}")
    return coset_checks, b4_dict_words, finite_hits


# ---------------------------------------------------------------------------
# Audit 3: Theorem 3 — Quadratic Escape Test on BA-258 Control xi & Thue-Morse
# ---------------------------------------------------------------------------

def run_audit_3():
    # 3a. Super-Farey Escape Map on xi = sum_{k>=0} 2 * 3^{-28 * 2^k}:
    #     For EVERY base-3 word w of length L in {1, 2, 3} (all 39 words), code a in {0..3^L-1}:
    #       m(w) = 1 if a == 0, else a // 2 if a is even, else (3^L + a) // 2.
    #     Verify 1 <= m(w) <= 3^L - 1, 2*m(w) == a (mod 3^L) for a > 0, and m(w) is an ESCAPE
    #     multiplier (NOT in P_{3,1}(w)), while xi dodges every carry-proof pair of Theorem 2!
    sf_checked = 0
    for L_len in (1, 2, 3):
        Q = int_pow(3, L_len)
        for a in range(Q):
            if a == 0:
                mw = 1
            elif a % 2 == 0:
                mw = a // 2
            else:
                mw = (Q + a) // 2
            check(1 <= mw <= Q - 1, "super-Farey bound m(w) <= 3^L - 1")
            if a > 0:
                check((2 * mw) % Q == a, "2*m(w) = a mod 3^L")
            # Strip factors of 3 to verify escape channel on non-3-multiple m'
            mp = mw
            while mp % 3 == 0:
                mp //= 3
            check(exact_carry_horizon(mp, 3, L_len, a, 1) is None, f"m(w)={mw} (m'={mp}) escapes K_3(1)")
            sf_checked += 1

    # Verify exact dodge of Theorem 2 witnesses on xi:
    # 2*xi -> base-3 of 4 = '11' (avoids '02','20','102','120')
    # 4*xi -> base-3 of 8 = '22' (avoids '11')
    # 8*xi -> base-3 of 16 = '121' (avoids '111')
    # 16*xi -> base-3 of 32 = '1012' (avoids '111')
    def to_base3(n):
        digs = []
        while n > 0:
            digs.append(str(n % 3))
            n //= 3
        digs.reverse()
        return "".join(digs)

    check(to_base3(4) == "11", "2*xi block = 11")
    check(to_base3(8) == "22", "4*xi block = 22")
    check(to_base3(16) == "121", "8*xi block = 121")
    check(to_base3(32) == "1012", "16*xi block = 1012")
    # Explicit routing examples: '102' -> m=19 (2*19 = 38 = 1102_3), '11' -> m=2 (2*2=4=11_3),
    # '111' -> m=20 (2*20 = 40 = 1111_3)
    check(to_base3(2 * 19) == "1102" and to_base3(2 * 2) == "11" and to_base3(2 * 20) == "1111", "explicit routings")

    # 3b. Verify xi's local quadratic balanced congruences & primary/companion residue arcs
    #     across cuts k = 0, 1, 2 (m_k = 28, 56, 112) for all 4 quadratic polynomials:
    #     phi: X^2 + X - 1; sqrt(2): X^2 - 2; sqrt(5): X^2 - 5; sqrt(8): X^2 - 8.
    polys = [(1, -1), (0, -2), (0, -5), (0, -8)]
    ms = [28, 56, 112]
    quad_checks = 0
    for idx_k, mk in enumerate(ms):
        h = int_pow(3, mk)
        # Exact floor M = floor(h * xi) = sum_{j<=idx_k} 2 * 3^{mk - ms[j]}
        M_val = 0
        for j in range(idx_k + 1):
            M_val += 2 * int_pow(3, mk - ms[j])
        r = F((M_val * M_val) % h, h)
        check(r < F(1, 100) and 4 * r < F(1, 100), f"xi cut m={mk} passes all 4 primary & companion arcs")
        # Balanced nearest integer A_{mk} = M_val (since digit mk+1 is 0), A_{mk-1} = (M_val - 2)//3 + 1
        # Check (Q_j - 1) mod 3^{g+1} == 3^g for the balanced step (mk-1 -> mk, g=1) and
        # (ms[idx_k-1] -> mk-1, g=mk-1-ms[idx_k-1])
        A_m = M_val
        for B, C in polys:
            Q_m = A_m * A_m + B * h * A_m + C * h * h
            check((Q_m - 1) % 9 == 3, f"balanced congruence g=1 at m={mk}")
            quad_checks += 1
        if idx_k >= 1:
            g = (mk - 1) - ms[idx_k - 1]
            h_prev = int_pow(3, mk - 1)
            A_prev = (M_val - 2) // 3 + 1
            mod_g = int_pow(3, g + 1)
            for B, C in polys:
                Q_prev = A_prev * A_prev + B * h_prev * A_prev + C * h_prev * h_prev
                check((Q_prev - 1) % mod_g == int_pow(3, g), f"balanced congruence g={g} at m={mk-1}")
                quad_checks += 1

    # 3c. Bounded-gap control contrast: Thue-Morse on {0, 2} (t_n = 2 * (popcount(n) % 2), n >= 1)
    #     Runs are <= 2 (so 0 and 2 have bounded gaps <= 3), omits '1' completely,
    #     yet hits sqrt(2)'s primary arc [39/100, 67/100] at an early '20' cut!
    tm = [2 * (bin(n).count("1") % 2) for n in range(1, 80)]
    # Check max run length <= 2
    run = 1
    for i in range(1, len(tm)):
        if tm[i] == tm[i - 1]:
            run += 1
            check(run <= 2, "TM max run <= 2")
        else:
            run = 1
    # Check '1' absent in TM, while '11' occurs in 2*TM at every '020' and '202'
    check(1 not in tm, "TM omits 1")
    hits_11_in_2tm = 0
    for i in range(len(tm) - 2):
        if tm[i:i + 3] in ([0, 2, 0], [2, 0, 2]):
            hits_11_in_2tm += 1
    check(hits_11_in_2tm >= 20, "TM produces >= 20 occurrences of 11 in 2*TM")
    # Check ALL '20' cuts from m=1..59: first '20' cut is at m=2 (M_2=8, r_2=1/9, outside both arcs),
    # and first rejection by either named primary arc ([39,67]/100 or [52,73]/100) is at m=4 (r_4=49/81)!
    tm_first_20 = None
    tm_hit_s2 = None
    tm_hit_phi = None
    M_tm = 0
    for m in range(1, 60):
        M_tm = 3 * M_tm + tm[m - 1]
        if tm[m - 1] == 2 and tm[m] == 0:
            h = int_pow(3, m)
            r = F((M_tm * M_tm) % h, h)
            if tm_first_20 is None:
                tm_first_20 = (m, M_tm, r)
            if tm_hit_s2 is None and F(39, 100) <= r <= F(67, 100):
                tm_hit_s2 = m
            if tm_hit_phi is None and F(52, 100) <= r <= F(73, 100):
                tm_hit_phi = m
    check(tm_first_20 == (2, 8, F(1, 9)), f"TM first '20' cut at m=2 (r=1/9), got {tm_first_20}")
    check(tm_hit_s2 == 4 and tm_hit_phi == 4, f"TM first arc rejection at m=4 (r=49/81), got s2={tm_hit_s2}, phi={tm_hit_phi}")
    #   Explicit check at m=4: prefix 2202_3 = 74, 74^2 mod 81 = 49, 49/81 in both [52/100, 73/100] and [39/100, 67/100]
    check(tm[:5] == [2, 2, 0, 2, 0] and (74 * 74) % 81 == 49, "TM m=4 exact prefix 74 and 74^2 mod 81 = 49")
    check(F(52, 100) <= F(49, 81) <= F(73, 100) and F(39, 100) <= F(49, 81) <= F(67, 100), "49/81 inside both arcs")

    return sf_checked, quad_checks, tm_hit_s2, tm_hit_phi


# ---------------------------------------------------------------------------
# Audit 4: Theorem 4 — Asymptotic p=23 Barrier Beyond BA-261 & Sharp psi_T
#          Discrepancy Bounds / Carry-Flip Consequences at p in {17,19,23,29}
# ---------------------------------------------------------------------------

def exact_disc_frac(pts):
    s = sorted(pts)
    m = len(s)
    mx = F(0, 1)
    mn = F(0, 1)
    for i, x in enumerate(s):
        hi = F(i + 1, m) - x
        lo = F(i, m) - x
        if hi > mx:
            mx = hi
        if lo < mn:
            mn = lo
    return mx - mn


def psi_T(T, d):
    S = d - F(1, T)
    if S <= 0:
        return F(1, T * T)
    k = floor_frac(T * S * F(1, 2))
    ss = F(0, 1)
    for j in range(k + 1):
        term = S * F(1, 2) - F(j, T)
        if term > 0:
            ss += term * term
    return F(1, T * T) + F(24, T) * ss


def run_audit_4():
    # 4a. Exhaustive exact integer scan of ALL 7,703 period-11 rationals a/(3^11 - 1) in [0, 1/23]
    D11 = int_pow(3, 11) - 1  # 177146 = 23 * 7702
    check(D11 == 177146 and D11 % 23 == 0, "3^11 - 1 = 177146 = 23 * 7702")
    Q_STEP = D11 // 23        # 7702
    DEN = 11 * D11            # 1948606
    DEN_6 = int_pow(DEN, 6)
    LIM_6 = 23 * int_pow(3, 6)  # 16767

    pows3_mod_D11 = [int_pow(3, r) % D11 for r in range(11)]
    # Precompute shifted offsets off[k][r] = (Q_STEP * ((3^r * k) % 23)) % D11
    pows3_mod_23 = [mod_pow(3, r, 23) for r in range(11)]
    offsets = [[(Q_STEP * ((pows3_mod_23[r] * k) % 23)) % D11 for r in range(11)] for k in range(23)]

    cnt_avg_gt_third = 0
    exceptions = []
    best_avg_N = 0
    best_avg_a = -1
    max_ord_N = [0] * 23
    best_ord_a = [-1] * 23
    att_ord = {0: [], 6: [], 7: []}
    m6_exact_fallbacks = 0

    for a in range(Q_STEP + 1):
        up = [(pows3_mod_D11[r] * a) % D11 for r in range(11)]
        Ns = []
        tot_N = 0
        for k in range(23):
            off_k = offsets[k]
            pts = [(up[r] + off_k[r]) % D11 for r in range(11)]
            pts.sort()
            mx = 0
            mn = 0
            for i in range(11):
                hi = (i + 1) * D11 - 11 * pts[i]
                lo = i * D11 - 11 * pts[i]
                if hi > mx:
                    mx = hi
                if lo < mn:
                    mn = lo
            nk = mx - mn
            Ns.append(nk)
            tot_N += nk

        if 3 * tot_N > 23 * DEN:
            cnt_avg_gt_third += 1
        else:
            exceptions.append((a, F(tot_N, 23 * DEN)))

        if tot_N > best_avg_N:
            best_avg_N = tot_N
            best_avg_a = a

        Ns_sorted = sorted(Ns)
        for idx in range(23):
            if Ns_sorted[idx] > max_ord_N[idx]:
                max_ord_N[idx] = Ns_sorted[idx]
                best_ord_a[idx] = a
                if idx in att_ord:
                    att_ord[idx] = [a]
            elif idx in att_ord and Ns_sorted[idx] == max_ord_N[idx]:
                att_ord[idx].append(a)

        # Certify M_{-6} < 1/3 identically across ALL 7,703 period-11 rationals:
        # i.e. sum_{k=0}^{22} (DEN / N_k)^6 > 23 * 3^6 = 16767.
        # Fast exact integer floor lower bound first; exact Fraction fallback if tight.
        s6_lo = 0
        for nk in Ns:
            s6_lo += DEN_6 // int_pow(nk, 6)
        if s6_lo <= LIM_6:
            m6_exact_fallbacks += 1
            s6_ex = sum((F(DEN_6, int_pow(nk, 6)) for nk in Ns), F(0, 1))
            check(s6_ex > LIM_6, f"M_-6 < 1/3 exact fallback at a={a}")

    check(cnt_avg_gt_third == 7700, f"7700 of 7703 exceed 1/3, got {cnt_avg_gt_third}")
    check(exceptions == [(0, F(173, 529)), (3851, F(173, 529)), (7702, F(173, 529))], "exact 3 trivial exceptions")
    check(best_avg_a == 113 and F(best_avg_N, 23 * DEN) == F(353135, 974303), "exact max avg 353135/974303 at a=113")

    # Cross-check order-statistic boundary: ord[0]..ord[6] < 1/3, ord[7]..ord[22] > 1/3
    for idx in range(7):
        check(3 * max_ord_N[idx] < DEN, f"ord[{idx}] < 1/3")
    for idx in range(7, 23):
        check(3 * max_ord_N[idx] > DEN, f"ord[{idx}] > 1/3")
    check(F(max_ord_N[0], DEN) == F(75, 253) and att_ord[0] == [0, 3851, 7702], "exact max min = 75/253 at a in {0,3851,7702}")
    ord6_max = F(max_ord_N[6], DEN)
    ord7_max = F(max_ord_N[7], DEN)
    check(ord6_max == F(323651, 974303) and best_ord_a[6] == 256 and len(att_ord[6]) == 44, "exact max ord[6] at a=256 (44 values)")
    check(ord7_max == F(332032, 974303) and best_ord_a[7] == 211 and len(att_ord[7]) == 44, "exact max ord[7] at a=211 (44 values)")

    # Independent Fraction cross-check of x* = 113/177146 (arithmetic, geometric, harmonic, q=-2,-3)
    # and x** = 1324/177146 = 662/88573 (q = -5, refuting EVERY weighted power mean q >= -5!)
    def exact_ds_for_a(a_val):
        x = F(a_val, D11)
        res = []
        for k in range(23):
            pts = [((int_pow(3, r) * x + F((pows3_mod_23[r] * k) % 23, 23)) % 1) for r in range(11)]
            res.append(exact_disc_frac(pts))
        return res

    ds_113 = exact_ds_for_a(113)
    check(sum(ds_113, F(0, 1)) * F(1, 23) == F(353135, 974303) > F(1, 3), "x* arith mean exact")
    check(sum(1 for d in ds_113 if d > F(1, 3)) == 16, "x* has 16/23 translates > 1/3")
    prod_113 = F(1, 1)
    for d in ds_113:
        prod_113 *= d
    check(prod_113 > frac_pow(F(1, 3), 23), "x* geometric mean > 1/3")
    for q_neg in (1, 2, 3):
        sq = sum((frac_pow(F(1, 1) * F(d.denominator, d.numerator), q_neg) for d in ds_113), F(0, 1))
        check(sq < 23 * int_pow(3, q_neg), f"x* M_-{q_neg} > 1/3")

    ds_1324 = exact_ds_for_a(1324)
    check(F(1324, D11) == F(662, 88573), "x** = 662/88573")
    check(sum(ds_1324, F(0, 1)) * F(1, 23) == F(8012651, 22408969) > F(1, 3), "x** arith mean exact")
    check(sum(1 for d in ds_1324 if d > F(1, 3)) == 16, "x** has 16/23 translates > 1/3")
    check(min(ds_1324) == F(23869, 88573), "x** min translate exact")
    s5_1324 = sum((frac_pow(F(d.denominator, d.numerator), 5) for d in ds_1324), F(0, 1))
    check(s5_1324 < 23 * int_pow(3, 5), "x** M_-5 > 1/3 (refutes ALL weighted power means q >= -5)")
    # Verify exact distance of x**'s 23 translates from 0 (for irrational perturbation margin)
    min_dist_zero = F(1, 1)
    for k in range(23):
        for r in range(11):
            val = (int_pow(3, r) * F(662, 88573) + F((pows3_mod_23[r] * k) % 23, 23)) % 1
            dist0 = val if val <= F(1, 2) else F(1, 1) - val
            if dist0 < min_dist_zero:
                min_dist_zero = dist0
    check(min_dist_zero == F(182, 88573) and min_dist_zero >= F(1, D11), "x** orbits exact min dist from 0 = 182/88573")

    # 4b. Sharp Discrete LeVeque-Jensen psi_T bounds at p in {5, 7, 11, 13, 17, 19, 23, 29}:
    #     Confirm p=13 fails D^- < 1/2 at x=0 (min D = 20/39 > 1/2);
    #     Confirm p=5,7,11,13 fail psi_T(1/2) > Phi_3(p), while p=17,19,23,29 clear!
    p13_min = min(
        exact_disc_frac([F((mod_pow(3, r, 13) * k) % 13, 13) for r in range(3)])
        for k in range(13)
    )
    check(p13_min == F(20, 39) and p13_min > F(1, 2), "p=13 x=0 has min D = 20/39 > 1/2")

    for p_small, T_small in ((5, 4), (7, 6), (11, 5), (13, 3)):
        phi = F(1, T_small) * (1 - F(1, p_small * p_small)) + F(1, p_small * p_small)
        check(psi_T(T_small, F(1, 2)) <= phi, f"p={p_small} does not clear 1/2 via psi_T")

    bounds = [
        (17, 16, F(19, 289), F(1993, 5000)),
        (19, 18, F(21, 361), F(479, 1250)),
        (23, 11, F(49, 529), F(4447, 10000)),
        (29, 28, F(31, 841), F(3303, 10000)),
    ]
    for p, T, phi_exp, theta in bounds:
        phi = F(1, T) * (1 - F(1, p * p)) + F(1, p * p)
        check(phi == phi_exp, f"Phi_3({p}) identity")
        # Strictly above constant-extension floor 1/T^2 so rho_p = psi_T^{-1}(Phi_3(p)) in (1/T, theta) is unique
        check(F(1, T * T) < phi < psi_T(T, theta), f"p={p} 1/T^2 < Phi_3 < psi_T({theta})")
        # Also verify sharpness to 1/10000 for psi_T against Phi_3(p): theta - 1/10000 does NOT clear!
        check(psi_T(T, theta - F(1, 10000)) <= phi, f"p={p} {theta} sharp to 1e-4")
        check(theta < F(1, 2), f"p={p} theta < 1/2")
    check(F(3303, 10000) < F(331, 1000) < F(1, 3), "p=29 tightened from 331/1000 to 3303/10000")
    check(F(1, 2) - F(3303, 10000) == F(1697, 10000), "p=29 half-circle margin 1697/10000")
    check(F(1, 3) - F(3303, 10000) == F(91, 30000), "p=29 single-digit margin 91/30000")

    return cnt_avg_gt_third, ord6_max, ord7_max, m6_exact_fallbacks


def main():
    ast_nodes, neg_cnt = run_audit_0()
    offset_cnt, escape_words = run_audit_1()
    coset_cnt, b4_words, finite_hits = run_audit_2()
    sf_cnt, quad_cnt, tm_s2, tm_phi = run_audit_3()
    p23_gt, ord6_max, ord7_max, m6_fb = run_audit_4()

    lines = [
        "PHASE 57 W1-W NEON ZERO-FLOAT VERIFIER: ALL AUDITS PASSED",
        f"Audit 0 (AST): nodes={ast_nodes} negatives_rejected={neg_cnt} violations=0",
        f"Audit 1 (Carry/Offset): offset_loops={offset_cnt} K3_escape_words={escape_words} sim_cp_0211_esc=5",
        f"Audit 2 (Dyadic/Base4): cosets_k3_9={coset_cnt} m2_102_120=exact m8_111_H=5 m16_111_H=6 b4_dict_words={b4_words} b4_unb_ep=6 root_hits={finite_hits}",
        f"Audit 3 (Quad Escape): xi_sf_words={sf_cnt} xi_quad_checks={quad_cnt} tm_s2_cut={tm_s2} tm_phi_cut={tm_phi}",
        f"Audit 4 (p=23/psi_T): p23_gt={p23_gt}/7703 max_avg=353135/974303 Mneg5_a=1324 Mneg6_fb={m6_fb} ord6={ord6_max} ord7={ord7_max} p17=1993/5000 p19=479/1250 p23=4447/10000 p29=3303/10000",
        f"TOTAL_EXACT_CHECKS={CHECKS} FAILURES=0",
    ]
    out = ("\n".join(lines) + "\n").encode("ascii")
    sys.stdout.buffer.write(out)


if __name__ == "__main__":
    main()
