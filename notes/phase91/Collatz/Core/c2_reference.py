"""Deterministic reference implementation of the Phase 91 Collatz C2 short-block
editor and role-swapped (parity-prescribed) editor interface.

Design guarantees:
- Exact integer arithmetic only (zero floating-point operations, zero asserts).
- Exact observed-window evaluation (kernel-verified equivalent to 4^ell brute-force
  enumeration in NormalityChecker/Phase91CollatzCut.lean).
- True exact integer state carrying (C_s, M_s) across blocks.
- Forward digit-editing mode (A -> (B, E)), role-swapped parity-editing mode
  (E0 -> (E, B)), multi-affine mode (C2.5), and universal tile certification
  Cert(M, j) (C2.4).
"""

from __future__ import annotations

from typing import Dict, List, Sequence, Tuple


def exact_step(c: int, m: int, b_bit: int) -> Tuple[int, int, int]:
    """One exact step of the cut recurrence: returns (e_bit, c_next, m_next)."""
    val = c + m * b_bit
    e_bit = val & 1
    if e_bit == 0:
        return 0, val >> 1, m
    return 1, (3 * val + 1) >> 1, 3 * m


def exact_reverse_step(c: int, m: int, e_bit: int) -> Tuple[int, int, int]:
    """One exact inverse step (requires m odd): given (c, m, e_bit), returns
    (b_bit, c_next, m_next) with (c + m * b_bit) mod 2 == e_bit."""
    if (m & 1) != 1:
        raise ValueError("exact_reverse_step requires odd slope m")
    b_bit = (e_bit ^ (c & 1)) & 1
    _e_chk, c_next, m_next = exact_step(c, m, b_bit)
    return b_bit, c_next, m_next


def advance_exact_state(c: int, m: int, bits: Sequence[int]) -> Tuple[int, int, List[int]]:
    """Advance exact integer state (c, m) across digit bits; return (c_new, m_new, parities)."""
    parities: List[int] = []
    cur_c, cur_m = c, m
    for b_bit in bits:
        e_bit, cur_c, cur_m = exact_step(cur_c, cur_m, b_bit)
        parities.append(e_bit)
    return cur_c, cur_m, parities


def advance_exact_reverse_state(
    c: int, m: int, e_bits: Sequence[int]
) -> Tuple[int, int, List[int]]:
    """Advance exact integer state (c, m) across parity bits (m odd);
    return (c_new, m_new, digit_bits)."""
    if (m & 1) != 1:
        raise ValueError("advance_exact_reverse_state requires odd slope m")
    digits: List[int] = []
    cur_c, cur_m = c, m
    for e_bit in e_bits:
        b_bit, cur_c, cur_m = exact_reverse_step(cur_c, cur_m, e_bit)
        digits.append(b_bit)
    return cur_c, cur_m, digits


def parity_block_mod(c_mod: int, m_mod: int, w_int: int, length: int) -> int:
    """Compute length-bit parity word of candidate digit word w_int (bit i = W_i)
    using only residues mod 2^length. Returns integer e_int with bit i = E'_i."""
    cur_c = c_mod
    cur_m = m_mod
    e_int = 0
    for i in range(length):
        mask = (1 << (length - i)) - 1
        b_bit = (w_int >> i) & 1
        val = (cur_c + (cur_m if b_bit else 0)) & mask
        e_bit = val & 1
        if e_bit:
            e_int |= 1 << i
            cur_c = ((3 * val + 1) >> 1) & (mask >> 1)
            cur_m = (3 * cur_m) & (mask >> 1)
        else:
            cur_c = (val >> 1) & (mask >> 1)
            cur_m = cur_m & (mask >> 1)
    return e_int


def digit_block_mod(c_mod: int, m_mod: int, e_int: int, length: int) -> int:
    """Compute length-bit digit word of candidate parity word e_int (bit i = E'_i)
    using only residues mod 2^length (requires m_mod odd when length >= 1).
    Returns integer b_int with bit i = B'_i."""
    cur_c = c_mod
    cur_m = m_mod
    b_int = 0
    for i in range(length):
        mask = (1 << (length - i)) - 1
        e_bit = (e_int >> i) & 1
        b_bit = (e_bit ^ (cur_c & 1)) & 1
        if b_bit:
            b_int |= 1 << i
        val = (cur_c + (cur_m if b_bit else 0)) & mask
        if e_bit:
            cur_c = ((3 * val + 1) >> 1) & (mask >> 1)
            cur_m = (3 * cur_m) & (mask >> 1)
        else:
            cur_c = (val >> 1) & (mask >> 1)
            cur_m = cur_m & (mask >> 1)
    return b_int


def passes_complete_block_tests(r_int: int, w_int: int, length: int, j: int) -> bool:
    """Exact observed-window test on sampled/edited row R (r_int) and partner row W (w_int):
    checks whether for every 1 <= ell <= j and all u, v in {0,1}^ell,
    |f_M(W; v) - 2^-ell| <= 1/j and |f_M(R, W; u, v) - 2^-ell f_M(R; u)| <= 1/j."""
    if j < 2 or j > length:
        return False
    for ell in range(1, j + 1):
        n_win = length - ell + 1
        two_ell = 1 << ell
        mask = two_ell - 1
        rhs = two_ell * n_win

        c_partner: Dict[int, int] = {}
        c_sampled: Dict[int, int] = {}
        c_joint: Dict[Tuple[int, int], int] = {}
        v_per_u: Dict[int, int] = {}

        for i in range(n_win):
            u = (r_int >> i) & mask
            v = (w_int >> i) & mask
            c_partner[v] = c_partner.get(v, 0) + 1
            c_sampled[u] = c_sampled.get(u, 0) + 1
            key = (u, v)
            prev = c_joint.get(key, 0)
            c_joint[key] = prev + 1
            if prev == 0:
                v_per_u[u] = v_per_u.get(u, 0) + 1

        for cnt in c_partner.values():
            diff = two_ell * j * cnt - j * n_win
            if diff < 0:
                diff = -diff
            if diff > rhs:
                return False
        if len(c_partner) < two_ell and j > two_ell:
            return False

        for (u, _v), cnt_uv in c_joint.items():
            diff = two_ell * j * cnt_uv - j * c_sampled[u]
            if diff < 0:
                diff = -diff
            if diff > rhs:
                return False
        for u, cnt_u in c_sampled.items():
            if v_per_u[u] < two_ell:
                if j * cnt_u > rhs:
                    return False
    return True


def hamming_int(a_int: int, b_int: int) -> int:
    return (a_int ^ b_int).bit_count()


def lex_to_low_int(lex_idx: int, length: int) -> int:
    """Convert tuple-lexicographic index (MSB = bit 0) to low-first integer (LSB = bit 0)."""
    out = 0
    for i in range(length):
        bit = (lex_idx >> (length - 1 - i)) & 1
        if bit:
            out |= 1 << i
    return out


def block_len_c2(s: int) -> int:
    """M = max(1, floor(log2(s + 2)))."""
    return max(1, (s + 2).bit_length() - 1)


def choose_block_c2(
    a_bits: Sequence[int],
    affine_states: Sequence[Tuple[int, int]],
    j_cap: int | None = None,
) -> Tuple[int, List[int], List[List[int]]]:
    """Choose largest feasible level j in [2, min(M, j_cap)] (simultaneously for
    the first min(j, len(affine_states)) states) and lexicographically first feasible
    word W in tuple order (W_0, ..., W_{M-1}).

    Returns (chosen_j, w_bits, parities_per_state_mod).
    If no j >= 2 is feasible, returns (0, list(a_bits), parities of a_bits).
    """
    m_len = len(a_bits)
    mask = (1 << m_len) - 1
    a_int = 0
    for i, b in enumerate(a_bits):
        if b:
            a_int |= 1 << i

    max_j = m_len if j_cap is None else min(m_len, j_cap)
    mod_states = [(c & mask, m & mask) for (c, m) in affine_states]

    if max_j >= 2:
        for j in range(max_j, 1, -1):
            max_edits = m_len // j
            active_count = min(j, len(mod_states))
            for lex_idx in range(1 << m_len):
                w_int = lex_to_low_int(lex_idx, m_len)
                if hamming_int(w_int, a_int) > max_edits:
                    continue
                ok = True
                for q in range(active_count):
                    c_mod, m_mod = mod_states[q]
                    e_int = parity_block_mod(c_mod, m_mod, w_int, m_len)
                    if not passes_complete_block_tests(w_int, e_int, m_len, j):
                        ok = False
                        break
                if ok:
                    w_bits = [(w_int >> i) & 1 for i in range(m_len)]
                    par_list = []
                    for c_mod, m_mod in mod_states:
                        e_int = parity_block_mod(c_mod, m_mod, w_int, m_len)
                        par_list.append([(e_int >> i) & 1 for i in range(m_len)])
                    return j, w_bits, par_list

    w_bits = list(a_bits)
    par_list = []
    for c_mod, m_mod in mod_states:
        e_int = parity_block_mod(c_mod, m_mod, a_int, m_len)
        par_list.append([(e_int >> i) & 1 for i in range(m_len)])
    return 0, w_bits, par_list


def run_c2_stream(
    a_stream: Sequence[int],
    prefix_p: int = 0,
    init_states: Sequence[Tuple[int, int]] = ((0, 1),),
    target_n: int | None = None,
    fixed_block_schedule: Sequence[int] | None = None,
) -> Dict[str, object]:
    """Run deterministic C2 short-block edit transformation on supplied prefix a_stream.

    Carries TRUE exact integer states (C_s, M_s) across every block for all states
    in the finite supplied list init_states (does not execute the paper's background
    pair-generation/admission schedule or online C2.4 epoch search).
    Note: A -> (B, E) is many-to-one (non-invertible), whereas B <-> E is prefix-bijective.
    """
    n_avail = len(a_stream)
    if target_n is None:
        target_n = n_avail

    b_out: List[int] = list(a_stream[:prefix_p])
    states: List[Tuple[int, int]] = list(init_states)
    e_streams: List[List[int]] = [[] for _ in states]

    for idx, (c0, m0) in enumerate(states):
        c_new, m_new, p_bits = advance_exact_state(c0, m0, b_out)
        states[idx] = (c_new, m_new)
        e_streams[idx].extend(p_bits)

    s = prefix_p
    block_records: List[Dict[str, object]] = []
    block_idx = 0

    while s < target_n:
        if fixed_block_schedule is not None:
            if block_idx >= len(fixed_block_schedule):
                break
            m_len = fixed_block_schedule[block_idx]
        else:
            m_len = block_len_c2(s)

        if s + m_len > n_avail:
            break

        a_blk = a_stream[s : s + m_len]
        chosen_j, w_bits, _par_mod = choose_block_c2(a_blk, states)
        edits = sum(1 for x, y in zip(a_blk, w_bits) if x != y)

        for idx, (cur_c, cur_m) in enumerate(states):
            c_new, m_new, p_bits = advance_exact_state(cur_c, cur_m, w_bits)
            states[idx] = (c_new, m_new)
            e_streams[idx].extend(p_bits)

        b_out.extend(w_bits)
        block_records.append(
            {
                "block_index": block_idx,
                "start": s,
                "length": m_len,
                "chosen_j": chosen_j,
                "edits": edits,
                "a_bits": "".join(str(x) for x in a_blk),
                "b_bits": "".join(str(x) for x in w_bits),
                "e0_bits": "".join(str(x) for x in e_streams[0][s : s + m_len]),
            }
        )
        s += m_len
        block_idx += 1

    return {
        "b_bits": b_out,
        "e_streams": e_streams,
        "final_states": states,
        "blocks": block_records,
    }


def run_c2_reverse_stream(
    e0_stream: Sequence[int],
    prefix_p: int = 0,
    init_state: Tuple[int, int] = (0, 1),
    target_n: int | None = None,
    fixed_block_schedule: Sequence[int] | None = None,
) -> Dict[str, object]:
    """Role-swapped (parity-prescribed) C2 editor: given prescribed parity stream e0_stream,
    edits the parity row on density zero to produce e_bits and unique continuing digit
    partner b_bits. Does NOT invert forward C2."""
    n_avail = len(e0_stream)
    if target_n is None:
        target_n = n_avail

    c0, m0 = init_state
    if (m0 & 1) != 1:
        raise ValueError("run_c2_reverse_stream requires odd slope m0")

    e_out: List[int] = list(e0_stream[:prefix_p])
    cur_c, cur_m, b_out = advance_exact_reverse_state(c0, m0, e_out)

    s = prefix_p
    block_records: List[Dict[str, object]] = []
    block_idx = 0

    while s < target_n:
        if fixed_block_schedule is not None:
            if block_idx >= len(fixed_block_schedule):
                break
            m_len = fixed_block_schedule[block_idx]
        else:
            m_len = block_len_c2(s)

        if s + m_len > n_avail:
            break

        e0_blk = e0_stream[s : s + m_len]
        e0_int = 0
        for i, bit in enumerate(e0_blk):
            if bit:
                e0_int |= 1 << i

        mask = (1 << m_len) - 1
        c_mod, m_mod = cur_c & mask, cur_m & mask

        chosen_j = 0
        chosen_e_bits = list(e0_blk)
        if m_len >= 2:
            found = False
            for j in range(m_len, 1, -1):
                max_edits = m_len // j
                for lex_idx in range(1 << m_len):
                    cand_e_int = lex_to_low_int(lex_idx, m_len)
                    if hamming_int(cand_e_int, e0_int) > max_edits:
                        continue
                    cand_b_int = digit_block_mod(c_mod, m_mod, cand_e_int, m_len)
                    if passes_complete_block_tests(cand_e_int, cand_b_int, m_len, j):
                        chosen_j = j
                        chosen_e_bits = [(cand_e_int >> i) & 1 for i in range(m_len)]
                        found = True
                        break
                if found:
                    break

        edits = sum(1 for x, y in zip(e0_blk, chosen_e_bits) if x != y)
        cur_c, cur_m, blk_b_bits = advance_exact_reverse_state(cur_c, cur_m, chosen_e_bits)
        e_out.extend(chosen_e_bits)
        b_out.extend(blk_b_bits)
        block_records.append(
            {
                "block_index": block_idx,
                "start": s,
                "length": m_len,
                "chosen_j": chosen_j,
                "edits": edits,
                "e0_bits": "".join(str(x) for x in e0_blk),
                "e_bits": "".join(str(x) for x in chosen_e_bits),
                "b_bits": "".join(str(x) for x in blk_b_bits),
            }
        )
        s += m_len
        block_idx += 1

    return {
        "e_bits": e_out,
        "b_bits": b_out,
        "final_state": (cur_c, cur_m),
        "blocks": block_records,
    }


def check_universal_tile_cert(
    m_len: int, j: int, require_m_ge_j2: bool = True
) -> Tuple[bool, Dict[str, int]]:
    """Exact finite checker for Cert(M, j) (C2.4): exhausts all odd slopes and offsets
    mod 2^M and all 2^M supplied words to check whether every (c, m, X) has a feasible
    word W with d_H(W, X) <= M // j passing all length <= j tests to tolerance 1/j."""
    if require_m_ge_j2 and m_len < j * j:
        return False, {"reason_code": 1, "m_len": m_len, "j": j}
    max_edits = m_len // j
    total_words = 1 << m_len
    checked_states = 0
    for m_mod in range(1, total_words, 2):
        for c_mod in range(total_words):
            checked_states += 1
            feasible: List[int] = []
            for w_int in range(total_words):
                e_int = parity_block_mod(c_mod, m_mod, w_int, m_len)
                if passes_complete_block_tests(w_int, e_int, m_len, j):
                    feasible.append(w_int)
            if not feasible:
                return False, {
                    "checked_states": checked_states,
                    "witness_c": c_mod,
                    "witness_m": m_mod,
                    "witness_x": 0,
                    "feasible_count": 0,
                }
            for x_int in range(total_words):
                covered = False
                for w_int in feasible:
                    if hamming_int(w_int, x_int) <= max_edits:
                        covered = True
                        break
                if not covered:
                    return False, {
                        "checked_states": checked_states,
                        "witness_c": c_mod,
                        "witness_m": m_mod,
                        "witness_x": x_int,
                        "feasible_count": len(feasible),
                    }
    return True, {"checked_states": checked_states, "m_len": m_len, "j": j}
