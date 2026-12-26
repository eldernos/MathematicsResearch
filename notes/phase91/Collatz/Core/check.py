"""Phase 91 · Package B1 · Exact integer and Fraction verification suite for
Collatz affine cut mechanics, conditional-bit edge controls, prime & continuing
reciprocal transfers, C2 / role-swapped C2 interfaces, and observed-window tests.

Design constraints:
- Pure Python 3 standard library; public repository paths only.
- Zero floating-point arithmetic, zero assert statements (safe under -O).
- Native LF output (`sys.stdout.buffer.write`), byte-identical stdout under
  `python3 -I -B check.py` and `python3 -I -B -O check.py`.
- All 6 deliberate negative controls plus 110^infty, even-slope distinctions,
  the 9-bit C2 non-invertibility collision, role-swapped C2 oracle checks, and
  exhaustive brute-force vs observed-window predicate checks.
"""

from __future__ import annotations

import ast
import os
import sys
from fractions import Fraction
from typing import Dict, List, Sequence, Tuple

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import c2_oracle  # noqa: E402
import c2_reference  # noqa: E402


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"CHECK FAILED: {msg}")


def shortcut_T(y: int) -> int:
    if (y & 1) == 0:
        return y >> 1
    return (3 * y + 1) >> 1


def low_bits(x: int, n: int) -> List[int]:
    return [(x >> i) & 1 for i in range(n)]


def hi_bits(x: int, n: int) -> List[int]:
    return [(x >> (n - 1 - i)) & 1 for i in range(n)]


def bits_to_low_int(bits: Sequence[int]) -> int:
    val = 0
    for i, b in enumerate(bits):
        if b:
            val += 1 << i
    return val


def parity_direct(c: int, m: int, bits: Sequence[int]) -> List[int]:
    y = c + m * bits_to_low_int(bits)
    out: List[int] = []
    for _ in range(len(bits)):
        out.append(y & 1)
        y = shortcut_T(y)
    return out


def inverse_prefix(c: int, m: int, e_bits: Sequence[int]) -> List[int]:
    """Recover B^n from E^n via exact cut recurrence (requires m odd)."""
    require((m & 1) == 1, "inverse_prefix requires odd slope m")
    cur_c, cur_m = c, m
    b_out: List[int] = []
    for e in e_bits:
        b_bit = (e ^ (cur_c & 1)) & 1
        b_out.append(b_bit)
        e_check, cur_c, cur_m = c2_reference.exact_step(cur_c, cur_m, b_bit)
        require(e_check == e, "inverse_prefix parity mismatch")
    return b_out


def word_freq_exact(seq: Sequence[int], w: Tuple[int, ...]) -> Fraction:
    ell = len(w)
    n = len(seq)
    require(n >= ell >= 1, "word_freq_exact requires n >= ell >= 1")
    n_win = n - ell + 1
    hits = sum(1 for i in range(n_win) if tuple(seq[i : i + ell]) == w)
    return Fraction(hits, n_win)


def joint_freq_exact(
    row1: Sequence[int], row2: Sequence[int], u: Tuple[int, ...], v: Tuple[int, ...]
) -> Fraction:
    n = len(row1)
    require(len(row2) == n, "row lengths must match")
    width = max(len(u), len(v))
    require(n >= width >= 1, "joint_freq_exact requires n >= max(|u|,|v|) >= 1")
    n_win = n - width + 1
    hits = sum(
        1
        for i in range(n_win)
        if tuple(row1[i : i + len(u)]) == u and tuple(row2[i : i + len(v)]) == v
    )
    return Fraction(hits, n_win)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def block_val_b2(p: int) -> Tuple[int, int]:
    k = p.bit_length()
    val = ((1 << (2 * k - 1)) // p) % (1 << k)
    return k, val


def check_0_ast_hygiene() -> str:
    """Verify zero assert statements and zero float literals/calls in check.py,
    c2_reference.py, and c2_oracle.py."""
    paths = [
        os.path.join(SCRIPT_DIR, "check.py"),
        os.path.join(SCRIPT_DIR, "c2_reference.py"),
        os.path.join(SCRIPT_DIR, "c2_oracle.py"),
    ]
    for path in paths:
        with open(path, "r", encoding="utf-8") as fh:
            src = fh.read()
        tree = ast.parse(src, filename=os.path.basename(path))
        for node in ast.walk(tree):
            require(
                not isinstance(node, ast.Assert),
                f"ast.Assert found in {os.path.basename(path)}",
            )
            if isinstance(node, ast.Constant) and isinstance(node.value, float):
                raise RuntimeError(f"float constant found in {os.path.basename(path)}")
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                require(
                    node.func.id != "float",
                    f"float() call found in {os.path.basename(path)}",
                )
    return f"CHECK 0 (AST hygiene): PASS (files={len(paths)}, asserts=0, floats=0)"


def check_1_cut_bijection_and_edges() -> str:
    """Check cut recurrence, precision loss, prefix bijection, edge cases (n=1,
    all-zero, all-one, 110^infty, negative offsets, asymmetric words, n<=10 & n=12)."""
    b13 = low_bits(13, 4)
    e13 = parity_direct(0, 1, b13)
    require(b13 == [1, 0, 1, 1], "x=13 low bits")
    require(e13 == [1, 0, 0, 1], "x=13 parities")
    c2, m2, p2 = c2_reference.advance_exact_state(0, 1, b13[:2])
    require((c2, m2, p2) == (1, 3, [1, 0]), "x=13 state after 2 letters")
    require(c2 + m2 * 3 == 10 and shortcut_T(shortcut_T(13)) == 10, "x=13 lifting")

    b11 = low_bits(11, 5)
    e11 = parity_direct(0, 1, b11)
    require(b11 == [1, 1, 0, 1, 0] and e11 == [1, 1, 0, 1, 0], "x=11 asymmetric")
    require(e11 != list(reversed(e11)), "x=11 must be non-palindromic")

    b5 = low_bits(5, 3)
    e5 = parity_direct(0, 1, b5)
    require(
        hi_bits(5, 3) == [1, 0, 1]
        and e5 == [1, 0, 0]
        and list(reversed(e5)) == [0, 0, 1],
        "p=5 example",
    )

    b6 = low_bits(6, 5)
    e_neg = parity_direct(-7, 5, b6)
    require(
        e_neg == [1, 1, 1, 0, 0] and e_neg != list(reversed(e_neg)),
        "(-7,5) x=6 asymmetric",
    )
    cn, mn, pn = c2_reference.advance_exact_state(-7, 5, b6[:2])
    require((cn, mn, pn) == (8, 45, [1, 1]) and cn + mn * 1 == 53, "(-7,5) cut lifting")

    # Auxiliary input B = 110^infty (y_0 = 3 at (0, 1)): E = 11000(10)^infty
    b_110 = [1, 1] + [0] * 48
    e_110 = parity_direct(0, 1, b_110)
    require(
        e_110 == [1, 1, 0, 0, 0] + [1, 0] * 22 + [1],
        "110^infty must give E = 11000(10)^infty",
    )
    for n_cut in range(2, 51):
        require(
            word_freq_exact(e_110[:n_cut], (1, 1)) == Fraction(1, n_cut - 1),
            "110^infty has f_N(E; 11) == 1/(N-1) > 0 for every N >= 2",
        )
    require(
        word_freq_exact(e_110[5:], (1, 1)) == Fraction(0),
        "110^infty tail (10)^infty has zero 11 windows",
    )

    for (c0, m0) in [(0, 1), (-1, 1), (-7, -3), (5, 7)]:
        seen_1 = set()
        for x in (0, 1):
            bits = [x]
            ed = parity_direct(c0, m0, bits)
            _c1, _m1, er = c2_reference.advance_exact_state(c0, m0, bits)
            require(ed == er, "n=1 direct vs recurrence")
            require(inverse_prefix(c0, m0, ed) == bits, "n=1 inverse")
            seen_1.add(tuple(ed))
        require(len(seen_1) == 2, "n=1 bijection")
    require(parity_direct(0, 1, [0] * 12) == [0] * 12, "all-zero row")
    e_ones = parity_direct(0, 1, [1] * 8)
    require(inverse_prefix(0, 1, e_ones) == [1] * 8, "all-one row inverse")

    pairs_n10 = [(0, 1), (-7, 5), (19, -3), (-101, 11)]
    for (c0, m0) in pairs_n10:
        n = 10
        seen = set()
        for x in range(1 << n):
            ab = low_bits(x, n)
            ed = parity_direct(c0, m0, ab)
            _cf, _mf, er = c2_reference.advance_exact_state(c0, m0, ab)
            require(ed == er, f"n=10 direct vs recurrence at {(c0, m0, x)}")
            e_mod = c2_reference.parity_block_mod(
                c0 & ((1 << n) - 1), m0 & ((1 << n) - 1), x, n
            )
            require(low_bits(e_mod, n) == ed, f"n=10 mod-2^n mismatch at {(c0, m0, x)}")
            d_mod = c2_reference.digit_block_mod(
                c0 & ((1 << n) - 1), m0 & ((1 << n) - 1), e_mod, n
            )
            require(d_mod == x, f"n=10 digit_block_mod inverse at {(c0, m0, x)}")
            require(inverse_prefix(c0, m0, ed) == ab, f"n=10 inverse at {(c0, m0, x)}")
            c4, m4, _ = c2_reference.advance_exact_state(c0, m0, ab[:4])
            x4 = x & 15
            for z in (-3, 7):
                y_full = c0 + m0 * (x4 + (z << 4))
                for _ in range(4):
                    y_full = shortcut_T(y_full)
                require(y_full == c4 + m4 * z, f"lifting failed at {(c0, m0, x, z)}")
            seen.add(tuple(ed))
        require(len(seen) == (1 << n), f"n=10 bijection failed for {(c0, m0)}")

    for (c0, m0) in [(0, 1), (-13, 5)]:
        n = 12
        seen = set()
        for x in range(1 << n):
            ab = low_bits(x, n)
            cf, mf, er = c2_reference.advance_exact_state(c0, m0, ab)
            e_mod = c2_reference.parity_block_mod(
                c0 & ((1 << n) - 1), m0 & ((1 << n) - 1), x, n
            )
            require(low_bits(e_mod, n) == er, "n=12 mod-2^n mismatch")
            require(inverse_prefix(c0, m0, er) == ab, "n=12 inverse mismatch")
            if (c0, m0) == (0, 1):
                j_cnt = sum(er)
                require(mf == (3 ** j_cnt), "M_s == 3^{J_s}")
                require(0 <= cf < 2 * mf, "0 <= C_s < 2 * 3^{J_s}")
            seen.add(tuple(er))
        require(len(seen) == (1 << n), f"n=12 bijection failed for {(c0, m0)}")

    ab_test = low_bits(0b110101100110, 12)
    eb_test = parity_direct(0, 1, ab_test)
    for u in [(0,), (1,), (1, 0)]:
        for v in [(0, 1, 1), (1, 0, 0), (0, 0)]:
            lhs = joint_freq_exact(ab_test, eb_test, u, v)
            width = max(len(u), len(v))
            rhs = Fraction(0)
            for ext_u in range(1 << (width - len(u))):
                u_ext = u + tuple((ext_u >> i) & 1 for i in range(width - len(u)))
                for ext_v in range(1 << (width - len(v))):
                    v_ext = v + tuple((ext_v >> i) & 1 for i in range(width - len(v)))
                    rhs += joint_freq_exact(ab_test, eb_test, u_ext, v_ext)
            require(lhs == rhs, f"unequal length refinement failed for {(u, v)}")
    require(
        not c2_reference.passes_complete_block_tests(0b101, 0b100, 3, 4),
        "ell > block length rejected",
    )

    return (
        "CHECK 1 (Cut recurrence, bijection, 110^infty, edges, n=10x4 & n=12x2): PASS "
        "(12288 words exhaustive, exact 0<=C_s<2*3^J_s & 110^infty verified)"
    )


def check_2_primes_and_reciprocals() -> str:
    """Verify reset reversed primes, GF-590 reciprocal blocks, reversal equivariance,
    block-crossing decomposition, and reset vs continuing separation."""
    primes = [p for p in range(2, 100) if is_prime(p)]
    expected_b1 = {
        2: ("10", "01", "10"),
        3: ("11", "11", "11"),
        5: ("101", "100", "001"),
        7: ("111", "111", "111"),
        11: ("1011", "1101", "1011"),
        13: ("1101", "1001", "1001"),
        17: ("10001", "10100", "00101"),
    }
    expected_b2 = {
        2: (0, "00", "00", "00"),
        3: (2, "10", "01", "10"),
        5: (6, "110", "011", "110"),
        7: (4, "100", "001", "100"),
        11: (11, "1011", "1101", "1011"),
        13: (9, "1001", "1011", "1101"),
        17: (30, "11110", "01111", "11110"),
    }
    for p, (hi_s, e_low_s, e_rev_s) in expected_b1.items():
        k = p.bit_length()
        hb = hi_bits(p, k)
        el = parity_direct(0, 1, low_bits(p, k))
        er = list(reversed(el))
        require("".join(map(str, hb)) == hi_s, f"B1 hi({p})")
        require("".join(map(str, el)) == e_low_s, f"B1 e_low({p})")
        require("".join(map(str, er)) == e_rev_s, f"B1 e_rev({p})")

    for p, (ap_exp, hi_s, e_low_s, e_rev_s) in expected_b2.items():
        k, ap = block_val_b2(p)
        require(ap == ap_exp, f"B2 a_{p}")
        hb = hi_bits(ap, k)
        el = parity_direct(0, 1, low_bits(ap, k))
        er = list(reversed(el))
        require("".join(map(str, hb)) == hi_s, f"B2 hi(a_{p})")
        require("".join(map(str, el)) == e_low_s, f"B2 e_low(a_{p})")
        require("".join(map(str, er)) == e_rev_s, f"B2 e_rev(a_{p})")

    by_class: Dict[int, List[int]] = {}
    for p in range(2, 512):
        if is_prime(p):
            k, ap = block_val_b2(p)
            by_class.setdefault(k, []).append(ap)
    for k, vals in by_class.items():
        require(len(vals) == len(set(vals)), f"B2 prime injectivity failed at k={k}")
    require(
        block_val_b2(13) == (4, 9) and block_val_b2(14) == (4, 9),
        "k=4 integer mult 2 witness",
    )

    for p in primes:
        k = p.bit_length()
        if k < 3:
            continue
        al = low_bits(p, k)
        el = parity_direct(0, 1, al)
        ah = list(reversed(al))
        eh = list(reversed(el))
        for w1 in [(0, 0), (0, 1), (1, 0), (1, 1)]:
            for w2 in [(0, 0), (0, 1), (1, 0), (1, 1)]:
                f_hi = joint_freq_exact(ah, eh, w1, w2)
                f_lo = joint_freq_exact(
                    al, el, tuple(reversed(w1)), tuple(reversed(w2))
                )
                require(f_hi == f_lo, f"reversal equivariance failed at p={p}")

    # Compare reset vs continuing parities on the first 12 primes (49 bits)
    # under BOTH bit orientations (native low-first vs printed high-first):
    lo_stream: List[int] = []
    v_reset_lo: List[int] = []
    u_stream: List[int] = []
    v_reset: List[int] = []
    block_lens: List[int] = []
    s_prev = 0
    concat_int_lo = 0
    concat_int_hi = 0
    for p in primes[:12]:
        k = p.bit_length()
        lb = low_bits(p, k)
        hb = hi_bits(p, k)
        el = parity_direct(0, 1, lb)
        lo_stream.extend(lb)
        v_reset_lo.extend(el)
        u_stream.extend(hb)
        v_reset.extend(reversed(el))
        block_lens.append(k)
        concat_int_lo += p << s_prev
        concat_int_hi += bits_to_low_int(hb) << s_prev
        s_prev += k

    require(
        bits_to_low_int(lo_stream) == concat_int_lo,
        "low-first prime concatenation must use shifts S_{m-1}",
    )
    require(
        bits_to_low_int(u_stream) == concat_int_hi,
        "printed prime concatenation reverses each padded integer before shifting by S_{m-1}",
    )
    c_lo2, m_lo2, _ = c2_reference.advance_exact_state(0, 1, low_bits(2, 2))
    c_hi2, m_hi2, _ = c2_reference.advance_exact_state(0, 1, hi_bits(2, 2))
    require((c_lo2, m_lo2) == (2, 3), "low-first 01 carry after p=2 must be (2, 3)")
    require((c_hi2, m_hi2) == (1, 3), "printed 10 carry after p=2 must be (1, 3)")

    e_cont_lo = parity_direct(0, 1, lo_stream)
    diffs_lo = [i for i in range(len(lo_stream)) if v_reset_lo[i] != e_cont_lo[i]]
    require(
        len(diffs_lo) == 21 and diffs_lo[0] == 6,
        "low-first continuing vs chronological reset: first diff at index 6, 21/49 diffs",
    )

    e_cont = parity_direct(0, 1, u_stream)
    diffs = [i for i in range(len(u_stream)) if v_reset[i] != e_cont[i]]
    require(
        len(diffs) == 25 and diffs[0] == 2,
        "printed continuing vs reversed reset: first diff at index 2, 25/49 diffs",
    )
    first_diff = diffs[0]

    ell = 3
    w1, w2 = (1, 0, 1), (0, 0, 1)
    cum = [0]
    for kl in block_lens:
        cum.append(cum[-1] + kl)
    for n_cut in range(ell, len(u_stream) + 1):
        j_idx = 1
        while cum[j_idx] < n_cut:
            j_idx += 1
        tot_hits = int(
            joint_freq_exact(u_stream[:n_cut], v_reset[:n_cut], w1, w2)
            * (n_cut - ell + 1)
        )
        internal = 0
        for b_i in range(j_idx - 1):
            a_blk = u_stream[cum[b_i] : cum[b_i + 1]]
            v_blk = v_reset[cum[b_i] : cum[b_i + 1]]
            if len(a_blk) >= ell:
                internal += int(
                    joint_freq_exact(a_blk, v_blk, w1, w2) * (len(a_blk) - ell + 1)
                )
        gap = tot_hits - internal
        require(
            0 <= gap <= (j_idx - 1) * (ell - 1) + (n_cut - cum[j_idx - 1]),
            "block crossing bound",
        )

    return (
        f"CHECK 2 (Reset primes, GF-590 reciprocals, reversal, reset vs continuing): PASS "
        f"(primes<512 injective, low-first diff@{diffs_lo[0]} {len(diffs_lo)}/{len(lo_stream)}, "
        f"printed diff@{first_diff} {len(diffs)}/{len(u_stream)})"
    )


def check_3_c2_interface_collision_and_oracle() -> str:
    """Cross-verify C2 reference implementation against brute-force oracle,
    verify observed-window vs brute-force equivalence exhaustively, reproduce
    the 9-bit non-invertibility collision, and test role-swapped parity C2."""
    # 3a. Exhaustive observed-window vs brute-force predicate equivalence
    eq_checks = 0
    for w_int in range(16):
        w_b = low_bits(w_int, 4)
        for e_int in range(16):
            e_b = low_bits(e_int, 4)
            for j in (1, 2, 3, 4, 5):
                obs = c2_reference.passes_complete_block_tests(w_int, e_int, 4, j)
                bf = c2_oracle.brute_force_passes_tests(w_b, e_b, j)
                require(obs == bf, f"M=4 predicate mismatch at {(w_int, e_int, j)}")
                eq_checks += 1
    for (c_mod, m_mod) in [(0, 1), (7, 5), (13, 27), (31, 19)]:
        for w_int in range(32):
            e_int = c2_reference.parity_block_mod(c_mod, m_mod, w_int, 5)
            w_b = low_bits(w_int, 5)
            e_b = low_bits(e_int, 5)
            for j in (2, 3, 4, 5):
                obs = c2_reference.passes_complete_block_tests(w_int, e_int, 5, j)
                bf = c2_oracle.brute_force_passes_tests(w_b, e_b, j)
                require(obs == bf, f"M=5 predicate mismatch at {(c_mod, m_mod, w_int, j)}")
                eq_checks += 1

    # 3b. Exact C2 schedule on all-zero A (N=42)
    a_zero = [0] * 42
    ref_z = c2_reference.run_c2_stream(
        a_zero, prefix_p=0, init_states=((0, 1),), target_n=42
    )
    orc_z = c2_oracle.run_c2_oracle(
        a_zero, prefix_p=0, init_states=((0, 1),), target_n=42
    )
    require(ref_z["b_bits"] == orc_z["b_bits"], "C2 all-zero B mismatch ref vs oracle")
    require(
        ref_z["e_streams"] == orc_z["e_streams"],
        "C2 all-zero E mismatch ref vs oracle",
    )
    ref_levels = [b["chosen_j"] for b in ref_z["blocks"]]
    require(ref_levels == orc_z["chosen_levels"], "C2 all-zero levels mismatch")

    # 3c. Decisive 9-bit non-invertibility collision in default single-state C2 (P=0)
    col_0_9 = [0, 0, 0, 0, 0, 0, 0, 0, 0]
    col_1_9 = [0, 0, 0, 0, 0, 0, 0, 0, 1]
    r0_9 = c2_reference.run_c2_stream(col_0_9, prefix_p=0, init_states=((0, 1),), target_n=9)
    r1_9 = c2_reference.run_c2_stream(col_1_9, prefix_p=0, init_states=((0, 1),), target_n=9)
    target_9 = [0, 0, 0, 0, 0, 0, 0, 0, 1]
    require(
        r0_9["b_bits"] == target_9 and r1_9["b_bits"] == target_9,
        "9-bit collision B must equal 000000001 for both inputs",
    )
    require(
        r0_9["e_streams"][0] == target_9 and r1_9["e_streams"][0] == target_9,
        "9-bit collision E must equal 000000001 for both inputs",
    )
    require(
        r0_9["final_states"] == [(2, 3)] and r1_9["final_states"] == [(2, 3)],
        "9-bit collision next state must equal (2, 3)",
    )
    suffix = [1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1]
    r0_ext = c2_reference.run_c2_stream(col_0_9 + suffix, prefix_p=0, init_states=((0, 1),))
    r1_ext = c2_reference.run_c2_stream(col_1_9 + suffix, prefix_p=0, init_states=((0, 1),))
    require(
        r0_ext["b_bits"] == r1_ext["b_bits"]
        and r0_ext["e_streams"] == r1_ext["e_streams"],
        "9-bit collision must persist identically across common suffixes",
    )
    require(
        inverse_prefix(0, 1, r0_ext["e_streams"][0]) == r0_ext["b_bits"],
        "affine prefix bijection B <-> E still holds on collided output",
    )

    # 3d. Prefix preservation P=5 & finite strict-edit toy run [6, 6]
    a_asym = [
        1, 0, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0,
        0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 1, 1, 0, 1,
    ]
    ref_p = c2_reference.run_c2_stream(
        a_asym, prefix_p=5, init_states=((-7, 5),), target_n=28
    )
    orc_p = c2_oracle.run_c2_oracle(
        a_asym, prefix_p=5, init_states=((-7, 5),), target_n=28
    )
    require(ref_p["b_bits"][:5] == a_asym[:5], "C2 failed to preserve prefix P=5")
    require(ref_p["b_bits"] == orc_p["b_bits"], "C2 prefix-P B mismatch")
    require(ref_p["e_streams"] == orc_p["e_streams"], "C2 prefix-P E mismatch")

    toy_a = [0] * 12
    toy_ref = c2_reference.run_c2_stream(
        toy_a,
        prefix_p=0,
        init_states=((0, 1),),
        target_n=12,
        fixed_block_schedule=[6, 6],
    )
    toy_orc = c2_oracle.run_c2_oracle(
        toy_a,
        prefix_p=0,
        init_states=((0, 1),),
        target_n=12,
        fixed_block_schedule=[6, 6],
    )
    require(toy_ref["b_bits"] == toy_orc["b_bits"], "Toy strict-edit B mismatch")
    require(toy_ref["e_streams"] == toy_orc["e_streams"], "Toy strict-edit E mismatch")
    toy_edits = sum(b["edits"] for b in toy_ref["blocks"])
    toy_levels = [b["chosen_j"] for b in toy_ref["blocks"]]
    require(
        toy_edits > 0 and all(j >= 2 for j in toy_levels),
        "Toy run must exhibit strict edit with j>=2",
    )

    # 3e. Role-swapped (parity-prescribed) C2 reference vs oracle
    rev_ref = c2_reference.run_c2_reverse_stream(
        [0] * 12,
        prefix_p=0,
        init_state=(0, 1),
        target_n=12,
        fixed_block_schedule=[6, 6],
    )
    rev_orc = c2_oracle.run_c2_reverse_oracle(
        [0] * 12,
        prefix_p=0,
        init_state=(0, 1),
        target_n=12,
        fixed_block_schedule=[6, 6],
    )
    require(rev_ref["e_bits"] == rev_orc["e_bits"], "Reverse C2 E mismatch")
    require(rev_ref["b_bits"] == rev_orc["b_bits"], "Reverse C2 B mismatch")
    require(
        parity_direct(0, 1, rev_ref["b_bits"]) == rev_ref["e_bits"],
        "Reverse C2 output must satisfy continuing parity relation",
    )
    rev_p_ref = c2_reference.run_c2_reverse_stream(
        [1, 0] * 10, prefix_p=4, init_state=(-7, 5), target_n=18
    )
    rev_p_orc = c2_oracle.run_c2_reverse_oracle(
        [1, 0] * 10, prefix_p=4, init_state=(-7, 5), target_n=18
    )
    require(
        rev_p_ref["e_bits"] == rev_p_orc["e_bits"]
        and rev_p_ref["b_bits"] == rev_p_orc["b_bits"]
        and rev_p_ref["e_bits"][:4] == [1, 0, 1, 0],
        "Reverse C2 with protected prefix P=4 mismatch",
    )

    # 3f. Multi-affine C2.5 adversarial pairs & small Cert(4, 2)
    adv_pairs = [(0, 1), (0, 1), (-1, -1), (4, 1)]
    ref_m = c2_reference.run_c2_stream(
        a_asym[:20],
        prefix_p=2,
        init_states=adv_pairs,
        target_n=18,
        fixed_block_schedule=[4, 5, 5],
    )
    orc_m = c2_oracle.run_c2_oracle(
        a_asym[:20],
        prefix_p=2,
        init_states=adv_pairs,
        target_n=18,
        fixed_block_schedule=[4, 5, 5],
    )
    require(ref_m["b_bits"] == orc_m["b_bits"], "Multi-affine B mismatch")
    require(ref_m["e_streams"] == orc_m["e_streams"], "Multi-affine E mismatch")
    e0, e1, e2, e3 = ref_m["e_streams"]
    require(e0 == e1, "Duplicate pairs (0,1),(0,1) must give identical partners")
    require(e2[0] == (1 - e0[0]), "Opposite pair (-1,-1) must flip E_0")
    require(e3[:2] == e0[:2], "Shifted pair (4,1) must match E_{0:2}")

    ok_4, _info_4 = c2_reference.check_universal_tile_cert(4, 2, require_m_ge_j2=True)
    require(ok_4 is True, "Cert(4, 2) must be True (L*(2) = 4)")

    return (
        f"CHECK 3 (C2 ref vs oracle, {eq_checks} predicate checks, 9-bit collision, reverse C2, Cert(4,2)): PASS "
        f"(collision state=(2,3), toy[6,6] levels={toy_levels} edits={toy_edits}, Cert(4,2)={ok_4})"
    )


def check_4_continuing_covering_mixture_and_gf622() -> str:
    """Verify continuing reciprocal base-b to binary covering (<= 2 cells),
    non-ergodic mixture vs mean entropy separation, and bounded-free-digit
    (GF-622 pattern) pool capacity cap using exact integer/Fraction arithmetic."""
    covered_checks = 0
    for b in (2, 3, 6, 10):
        for n in range(1, 41):
            two_n = 1 << n
            m = 0
            while b ** (m + 1) <= two_n:
                m += 1
            require(b ** m <= two_n < b ** (m + 1), "exact m = floor(n log_b 2)")
            bm = b ** m
            for r in (0, 1, two_n // 3, two_n // 2, two_n - 1):
                c_lo = (r * bm) // two_n
                c_hi = ((r + 1) * bm - 1) // two_n
                require(
                    c_hi - c_lo + 1 <= 2,
                    f"covering exceeded 2 cells at b={b}, n={n}, r={r}",
                )
                covered_checks += 1

    theta = Fraction(1, 3)
    comp_h0, comp_h1 = Fraction(0), Fraction(2)
    int_pos_part = theta * max(comp_h0 - 1, Fraction(0)) + (1 - theta) * max(
        comp_h1 - 1, Fraction(0)
    )
    mean_h = theta * comp_h0 + (1 - theta) * comp_h1
    naive_wrong_bound = Fraction(2) - theta
    require(int_pos_part == 1 - theta, "componentwise integral equals 1-theta")
    require(mean_h == 2 * (1 - theta), "mean entropy equals 2(1-theta) bits")
    require(mean_h < naive_wrong_bound, "mixture refutes naive 2-theta bit bound")

    # Bounded-free-digit pool capacity check (GF-622 pattern: b=10 with r_free=2 at k=4,
    # and b=10 with r_free=6 algebraically 10^(k - (k - 6)) = 10^6):
    b_dec, k_dec, r_free = 10, 4, 2
    s_fixed = k_dec - r_free
    pool_width = b_dec ** (k_dec - s_fixed)
    require(pool_width == 100, "exact pool width 10^r_free")
    pools_dec: Dict[int, int] = {}
    for p in range(b_dec ** (k_dec - 1), b_dec ** k_dec):
        if is_prime(p):
            u_idx = p // pool_width
            pools_dec[u_idx] = pools_dec.get(u_idx, 0) + 1
    max_pool_primes = max(pools_dec.values())
    require(
        max_pool_primes <= pool_width,
        "every fixed-(k-r_free)-prefix pool is capped by b^r_free",
    )

    return (
        f"CHECK 4 (Radix covering, mixture entropy separation, bounded-free-digit pool cap): PASS "
        f"(covering checks={covered_checks}, max cells<=2, mixture mean={mean_h}<{naive_wrong_bound}, "
        f"max_dec_pool={max_pool_primes}<={pool_width})"
    )


def check_5_deliberate_bad_controls() -> str:
    """Six deliberate negative controls (including m=2 vs m=0 vs m=2^n even-slope
    distinction) that MUST trigger their expected failure."""
    # Bad control 1: Even slopes m=2 (breaks bijection, shifts parities) vs m=0 and m=2^n (collapse to 0^n)
    outputs_m2 = {tuple(parity_direct(0, 2, low_bits(x, 4))) for x in range(16)}
    outputs_m0 = {tuple(parity_direct(0, 0, low_bits(x, 4))) for x in range(16)}
    outputs_m16 = {tuple(parity_direct(0, 16, low_bits(x, 4))) for x in range(16)}
    require(
        len(outputs_m2) == 8 and len(outputs_m2) < 16,
        "Bad control 1a: m=2 must break bijection",
    )
    for x in range(16):
        require(
            parity_direct(0, 2, low_bits(x, 4)) == [0] + parity_direct(0, 1, low_bits(x, 3)),
            "Bad control 1b: m=2 at c=0 prepends 0 and shifts parities",
        )
    require(
        outputs_m0 == {(0, 0, 0, 0)} and outputs_m16 == {(0, 0, 0, 0)},
        "Bad control 1c: m=0 and m=2^n force all-zero parities identically",
    )

    # Bad control 2: Omitting reversal breaks joint frequency equivariance on asymmetric p=17
    al17 = low_bits(17, 5)
    el17 = parity_direct(0, 1, al17)
    ah17 = list(reversed(al17))
    mismatch_found = False
    for w1 in [(0, 0), (0, 1), (1, 0), (1, 1)]:
        for w2 in [(0, 0), (0, 1), (1, 0), (1, 1)]:
            f_bad = joint_freq_exact(ah17, el17, w1, w2)
            f_true = joint_freq_exact(
                al17, el17, tuple(reversed(w1)), tuple(reversed(w2))
            )
            if f_bad != f_true:
                mismatch_found = True
                break
    require(
        mismatch_found,
        "Bad control 2: unreversed parity word must fail equivariance on p=17",
    )

    # Bad control 3: Adversarial post-selected offset c = -m X_n forces all-zero parities
    for p in (2, 3, 5, 7, 11, 13, 17):
        k = p.bit_length()
        c_adv = -3 * p
        require(
            parity_direct(c_adv, 3, low_bits(p, k)) == [0] * k,
            "Bad control 3: post-selected offset",
        )

    # Bad control 4: Truncated modular state carried across blocks gives wrong parities
    blk1 = [1, 1, 0, 1]
    blk2 = [1, 0, 1, 1]
    true_e = parity_direct(0, 1, blk1 + blk2)
    cur_c, cur_m = 0, 1
    for i, b_bit in enumerate(blk1):
        mask = (1 << (4 - i)) - 1
        val = (cur_c + cur_m * b_bit) & mask
        if val & 1:
            cur_c = ((3 * val + 1) >> 1) & (mask >> 1)
            cur_m = (3 * cur_m) & (mask >> 1)
        else:
            cur_c = (val >> 1) & (mask >> 1)
            cur_m = cur_m & (mask >> 1)
    wrong_e2 = parity_direct(cur_c, cur_m, blk2)
    require(
        wrong_e2 != true_e[4:],
        "Bad control 4: truncated state across block must fail",
    )

    # Bad control 5: Fixed integer padded with zeros enters cycle 1 -> 2 -> 1 (f(11) -> 0)
    e_13_long = parity_direct(0, 1, low_bits(13, 4) + [0] * 40)
    require(
        e_13_long[7:] == [1, 0] * 18 + [1],
        "Bad control 5: x=13 padded enters (10)^inf at step 7",
    )
    require(
        word_freq_exact(e_13_long[7:], (1, 1)) == Fraction(0),
        "Bad control 5: f(11)=0 in tail",
    )

    # Bad control 6: GF-631 single-center flip collapses distinguishing difference to 0
    bg = [1, 0, 1, 1] * 4
    w_s = list(bg[:8])
    w_sk = list(bg[4:12])
    w_s[4] ^= 1
    val_s = sum(Fraction(b, 1 << (i + 1)) for i, b in enumerate(w_s))
    val_sk = sum(Fraction(b, 1 << (i + 1)) for i, b in enumerate(w_sk))
    require(
        abs(val_s - val_sk) == Fraction(1, 1 << 5),
        "GF-631 intact center diff == 2^-5",
    )
    w_s_edited = list(w_s)
    w_s_edited[4] ^= 1
    val_s_ed = sum(Fraction(b, 1 << (i + 1)) for i, b in enumerate(w_s_edited))
    require(
        abs(val_s_ed - val_sk) == Fraction(0),
        "Bad control 6: 1 edit collapses GF-631 diff to 0",
    )

    return "CHECK 5 (6 deliberate bad controls incl. m=2/0/2^n): PASS (all 6 adversarial failures confirmed)"


def emit_lf(lines: Sequence[str]) -> None:
    payload = ("\n".join(lines) + "\n").encode("utf-8")
    sys.stdout.buffer.write(payload)
    sys.stdout.buffer.flush()


def main() -> None:
    results = [
        check_0_ast_hygiene(),
        check_1_cut_bijection_and_edges(),
        check_2_primes_and_reciprocals(),
        check_3_c2_interface_collision_and_oracle(),
        check_4_continuing_covering_mixture_and_gf622(),
        check_5_deliberate_bad_controls(),
        "ALL CHECKS PASSED",
    ]
    emit_lf(results)


if __name__ == "__main__":
    main()
