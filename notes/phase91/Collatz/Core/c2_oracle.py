"""Independent brute-force oracle for the Phase 91 Collatz C2 editor and
role-swapped (parity-prescribed) editor interface.

Zero shared helper code with c2_reference.py:
- Computes shortcut Collatz parities directly from T^i(c + m * sum 2^h B_h)
  using unbounded integer arithmetic (never modular truncation).
- Recovers digit prefixes from parity prefixes by direct full-prefix simulation.
- Tests ALL 2^ell marginal words and ALL 4^ell joint word pairs explicitly
  using exact fractions.Fraction arithmetic (zero floats, zero asserts).
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, List, Sequence, Tuple


def shortcut_T(y: int) -> int:
    if (y & 1) == 0:
        return y >> 1
    return (3 * y + 1) >> 1


def full_parities_direct(c: int, m: int, bits: Sequence[int]) -> List[int]:
    """Direct evaluation of E_i = T^i(c + m * X_n) mod 2 from scratch."""
    x_val = 0
    for i, b in enumerate(bits):
        if b:
            x_val += 1 << i
    y = c + m * x_val
    out: List[int] = []
    for _ in range(len(bits)):
        out.append(y & 1)
        y = shortcut_T(y)
    return out


def full_digits_from_parities_direct(c: int, m: int, e_bits: Sequence[int]) -> List[int]:
    """Direct full-prefix recovery of B^n from E^n without carry state caching:
    at each position i, finds the unique bit b_i in {0, 1} whose i-th direct
    parity T^i(c + m * X_{i+1}) mod 2 equals e_bits[i]."""
    if (m & 1) != 1:
        raise ValueError("full_digits_from_parities_direct requires odd slope m")
    b_bits: List[int] = []
    for i, target_e in enumerate(e_bits):
        matched: List[int] = []
        for cand_b in (0, 1):
            trial = b_bits + [cand_b]
            par = full_parities_direct(c, m, trial)
            if par[i] == target_e:
                matched.append(cand_b)
        if len(matched) != 1:
            raise RuntimeError("bijection violated in full_digits_from_parities_direct")
        b_bits.append(matched[0])
    return b_bits


def brute_force_passes_tests(
    r_bits: Sequence[int], w_bits: Sequence[int], j: int
) -> bool:
    """Exhaustively enumerate ALL 2^ell words v in partner w_bits and ALL 4^ell
    pairs (u, v) in (r_bits, w_bits) for 1 <= ell <= j with tolerance 1/j."""
    m_len = len(r_bits)
    if j < 2 or j > m_len:
        return False
    tol = Fraction(1, j)
    for ell in range(1, j + 1):
        n_win = m_len - ell + 1
        target = Fraction(1, 1 << ell)
        for v_code in range(1 << ell):
            v_tup = tuple((v_code >> k) & 1 for k in range(ell))
            cnt_v = 0
            for i in range(n_win):
                if tuple(w_bits[i : i + ell]) == v_tup:
                    cnt_v += 1
            if abs(Fraction(cnt_v, n_win) - target) > tol:
                return False
        for u_code in range(1 << ell):
            u_tup = tuple((u_code >> k) & 1 for k in range(ell))
            cnt_u = 0
            for i in range(n_win):
                if tuple(r_bits[i : i + ell]) == u_tup:
                    cnt_u += 1
            f_u = Fraction(cnt_u, n_win)
            for v_code in range(1 << ell):
                v_tup = tuple((v_code >> k) & 1 for k in range(ell))
                cnt_uv = 0
                for i in range(n_win):
                    if (
                        tuple(r_bits[i : i + ell]) == u_tup
                        and tuple(w_bits[i : i + ell]) == v_tup
                    ):
                        cnt_uv += 1
                if abs(Fraction(cnt_uv, n_win) - target * f_u) > tol:
                    return False
    return True


def run_c2_oracle(
    a_stream: Sequence[int],
    prefix_p: int = 0,
    init_states: Sequence[Tuple[int, int]] = ((0, 1),),
    target_n: int | None = None,
    fixed_block_schedule: Sequence[int] | None = None,
) -> Dict[str, object]:
    """Independent brute-force C2 oracle computing continuing parities from the
    entire accumulated prefix B_{0:s+M} directly via T^i(c_0 + m_0 X_{s+M})."""
    n_avail = len(a_stream)
    if target_n is None:
        target_n = n_avail

    b_out: List[int] = list(a_stream[:prefix_p])
    s = prefix_p
    block_idx = 0
    chosen_levels: List[int] = []

    while s < target_n:
        if fixed_block_schedule is not None:
            if block_idx >= len(fixed_block_schedule):
                break
            m_len = fixed_block_schedule[block_idx]
        else:
            m_len = max(1, (s + 2).bit_length() - 1)
        if s + m_len > n_avail:
            break

        a_blk = list(a_stream[s : s + m_len])
        best_j = 0
        best_w = list(a_blk)

        if m_len >= 2:
            found = False
            for j in range(m_len, 1, -1):
                max_edits = m_len // j
                active_count = min(j, len(init_states))
                for lex_idx in range(1 << m_len):
                    w_bits = [(lex_idx >> (m_len - 1 - k)) & 1 for k in range(m_len)]
                    edits = sum(1 for x, y in zip(a_blk, w_bits) if x != y)
                    if edits > max_edits:
                        continue
                    candidate_full = b_out + w_bits
                    ok = True
                    for q in range(active_count):
                        c0, m0 = init_states[q]
                        full_e = full_parities_direct(c0, m0, candidate_full)
                        block_e = full_e[s : s + m_len]
                        if not brute_force_passes_tests(w_bits, block_e, j):
                            ok = False
                            break
                    if ok:
                        best_j = j
                        best_w = w_bits
                        found = True
                        break
                if found:
                    break

        b_out.extend(best_w)
        chosen_levels.append(best_j)
        s += m_len
        block_idx += 1

    e_streams = [full_parities_direct(c0, m0, b_out) for (c0, m0) in init_states]
    return {
        "b_bits": b_out,
        "e_streams": e_streams,
        "chosen_levels": chosen_levels,
    }


def run_c2_reverse_oracle(
    e0_stream: Sequence[int],
    prefix_p: int = 0,
    init_state: Tuple[int, int] = (0, 1),
    target_n: int | None = None,
    fixed_block_schedule: Sequence[int] | None = None,
) -> Dict[str, object]:
    """Independent brute-force oracle for role-swapped (parity-prescribed) C2."""
    n_avail = len(e0_stream)
    if target_n is None:
        target_n = n_avail

    c0, m0 = init_state
    e_out: List[int] = list(e0_stream[:prefix_p])
    s = prefix_p
    block_idx = 0
    chosen_levels: List[int] = []

    while s < target_n:
        if fixed_block_schedule is not None:
            if block_idx >= len(fixed_block_schedule):
                break
            m_len = fixed_block_schedule[block_idx]
        else:
            m_len = max(1, (s + 2).bit_length() - 1)
        if s + m_len > n_avail:
            break

        e0_blk = list(e0_stream[s : s + m_len])
        best_j = 0
        best_e = list(e0_blk)

        if m_len >= 2:
            found = False
            for j in range(m_len, 1, -1):
                max_edits = m_len // j
                for lex_idx in range(1 << m_len):
                    cand_e = [(lex_idx >> (m_len - 1 - k)) & 1 for k in range(m_len)]
                    edits = sum(1 for x, y in zip(e0_blk, cand_e) if x != y)
                    if edits > max_edits:
                        continue
                    full_e = e_out + cand_e
                    full_b = full_digits_from_parities_direct(c0, m0, full_e)
                    block_b = full_b[s : s + m_len]
                    if brute_force_passes_tests(cand_e, block_b, j):
                        best_j = j
                        best_e = cand_e
                        found = True
                        break
                if found:
                    break

        e_out.extend(best_e)
        chosen_levels.append(best_j)
        s += m_len
        block_idx += 1

    b_out = full_digits_from_parities_direct(c0, m0, e_out)
    return {
        "e_bits": e_out,
        "b_bits": b_out,
        "chosen_levels": chosen_levels,
    }
