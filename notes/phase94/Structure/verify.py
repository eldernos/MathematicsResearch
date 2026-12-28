#!/usr/bin/env python3
"""Exact rational verifier for Phase 94 · Package C (Structure & Interpolation).

Zero floats, zero complex numbers, zero external dependencies, zero assert-based
checks (all checks stay active under both `python -I -B` and `python -I -B -O`),
native LF line endings.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import math
import sys


def _configure_lf() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconf = getattr(stream, "reconfigure", None)
        if reconf is not None:
            reconf(newline="\n")


def _fail(code: str, detail: str) -> None:
    sys.stderr.write(f"REJECT {code}: {detail}\n")
    sys.exit(1)


def _require(cond: bool, code: str, detail: str) -> None:
    if not cond:
        _fail(code, detail)


# ---------------------------------------------------------------------------
# Basic exact orbit / word / pair-divergence / discrepancy utilities
# ---------------------------------------------------------------------------

def word_counts(bits: list[int], T: int, d: int) -> dict[tuple[int, ...], int]:
    """Count overlapping length-d words at starts 0 <= n < T (requires len(bits) >= T + d - 1)."""
    _require(len(bits) >= T + d - 1, "word-len", f"need {T + d - 1} bits, have {len(bits)}")
    counts: dict[tuple[int, ...], int] = {}
    if d == 0:
        counts[()] = T
        return counts
    for n in range(T):
        w = tuple(bits[n : n + d])
        counts[w] = counts.get(w, 0) + 1
    return counts


def collision_energy(counts: dict[tuple[int, ...], int]) -> int:
    return sum(c * c for c in counts.values())


def pair_divergence_direct(bits: list[int], T: int, d1: int, d2: int, H: int) -> tuple[int, int, int, int]:
    """Return (N_T, N_short, N_long, E_d1_minus_E_d2) via direct pair scan."""
    _require(0 <= d1 < d2, "depth-order", f"d1={d1}, d2={d2}")
    _require(len(bits) >= T + d2 - 1, "pair-len", "insufficient lookahead")
    w1 = [tuple(bits[n : n + d1]) for n in range(T)]
    w2 = [tuple(bits[n : n + d2]) for n in range(T)]
    n_short = 0
    n_long = 0
    for m in range(T):
        w1m = w1[m]
        w2m = w2[m]
        for n in range(T):
            if m == n:
                continue
            if w1m == w1[n] and w2m != w2[n]:
                if abs(m - n) < H:
                    n_short += 1
                else:
                    n_long += 1
    n_tot = n_short + n_long
    e1 = collision_energy(word_counts(bits, T, d1))
    e2 = collision_energy(word_counts(bits, T, d2))
    return n_tot, n_short, n_long, e1 - e2


def signed_pair_correlation_direct(bits: list[int], T: int, d: int, H: int) -> tuple[int, int, int, int]:
    """Return (S_pair, diag, short, long) for sum_{W_d(m)=W_d(n)} sigma_d(m) sigma_d(n)."""
    _require(len(bits) >= T + d, "spc-len", "insufficient lookahead")
    wd = [tuple(bits[n : n + d]) for n in range(T)]
    sig = [1 - 2 * bits[n + d] for n in range(T)]
    diag = T
    s_short = 0
    s_long = 0
    for m in range(T):
        wm = wd[m]
        sm = sig[m]
        for n in range(T):
            if m == n:
                continue
            if wm == wd[n]:
                val = sm * sig[n]
                if abs(m - n) < H:
                    s_short += val
                else:
                    s_long += val
    return diag + s_short + s_long, diag, s_short, s_long


def transition_count(bits: list[int], T: int) -> int:
    """Count binary transitions b_{n+1} != b_{n+2} for 0 <= n < T (uses 1-bit lookahead)."""
    _require(len(bits) >= T + 1, "chg-len", "insufficient lookahead")
    return sum(1 for n in range(T) if bits[n] != bits[n + 1])


def verify_depth12_identity(bits: list[int], T: int, tag: str) -> tuple[int, int, int]:
    """Verify exact N_T(1,2) = V(T - V) + (c01 - c10)(c00 - c11) and |c01 - c10| <= 1."""
    wc2 = word_counts(bits, T, 2)
    c00 = wc2.get((0, 0), 0)
    c01 = wc2.get((0, 1), 0)
    c10 = wc2.get((1, 0), 0)
    c11 = wc2.get((1, 1), 0)
    V = c01 + c10
    _require(V == transition_count(bits, T), f"{tag}-v", "V != transition_count")
    _require(c00 + c01 + c10 + c11 == T, f"{tag}-sum", "word count sum != T")
    _require(abs(c01 - c10) <= 1, f"{tag}-end", f"|c01-c10|={abs(c01 - c10)} > 1")
    e1 = collision_energy(word_counts(bits, T, 1))
    e2 = collision_energy(wc2)
    n12 = e1 - e2
    rhs = V * (T - V) + (c01 - c10) * (c00 - c11)
    _require(n12 == rhs, f"{tag}-n12-id", f"N_T(1,2)={n12} != {rhs}")
    return n12, e1, V


def extreme_discrepancy_exact(points: list[Fraction]) -> Fraction:
    """Compute exact extreme discrepancy D(mu) = sup_{0<=u<=v<=1} |mu([u,v)) - (v - u)| via one-sided limits."""
    M = len(points)
    _require(M >= 1, "disc-empty", "empty point set")
    pts = sorted(points)
    _require(Fraction(0) <= pts[0] and pts[-1] < Fraction(1), "disc-range", "points outside [0, 1)")
    # g(t) = mu([0, t)) - t has left limit g(x^-) = count(< x)/M - x and right limit g(x^+) = count(<= x)/M - x
    vals: list[Fraction] = [Fraction(0)]  # g(0^-) = 0 and g(1^-) = 0
    idx = 0
    while idx < M:
        x = pts[idx]
        left_count = idx
        while idx < M and pts[idx] == x:
            idx += 1
        right_count = idx
        vals.append(Fraction(left_count, M) - x)
        vals.append(Fraction(right_count, M) - x)
    return max(vals) - min(vals)


# ---------------------------------------------------------------------------
# Generators: Binary Champernowne, De Bruijn, Fibonacci Sturmian, ln 2
# ---------------------------------------------------------------------------

def champernowne_bits(max_width: int) -> list[int]:
    bits: list[int] = []
    for a in range(1, 1 << max_width):
        s = bin(a)[2:]
        bits.extend(int(ch) for ch in s)
    # Append start of next width (1000...) as lookahead
    bits.append(1)
    bits.extend([0] * max_width)
    return bits


def champernowne_Tu(u: int) -> int:
    return (u - 1) * (1 << u) + 1


def debruijn_cycle(order: int) -> list[int]:
    """Deterministic binary de Bruijn cycle of length 2^order (Euler tour, least unused edge)."""
    if order == 1:
        return [0, 1]
    n_verts = 1 << (order - 1)
    mask = n_verts - 1
    next_edge = [0] * n_verts
    stack = [0]
    edge_stack: list[int] = []
    circuit: list[int] = []
    while stack:
        v = stack[-1]
        if next_edge[v] < 2:
            b = next_edge[v]
            next_edge[v] += 1
            stack.append(((v << 1) | b) & mask)
            edge_stack.append(b)
        else:
            stack.pop()
            if edge_stack:
                circuit.append(edge_stack.pop())
    circuit.reverse()
    _require(len(circuit) == (1 << order), "db-len", "wrong de Bruijn length")
    return circuit


def debruijn_cycle_base(base: int, order: int) -> list[int]:
    """Deterministic base-b de Bruijn cycle of length base^order (Euler tour, least unused edge)."""
    _require(base >= 2 and order >= 1, "db-base-args", f"base={base}, order={order}")
    if order == 1:
        return list(range(base))
    n_verts = base ** (order - 1)
    next_edge = [0] * n_verts
    stack = [0]
    edge_stack: list[int] = []
    circuit: list[int] = []
    while stack:
        v = stack[-1]
        if next_edge[v] < base:
            d = next_edge[v]
            next_edge[v] += 1
            stack.append((v * base + d) % n_verts)
            edge_stack.append(d)
        else:
            stack.pop()
            if edge_stack:
                circuit.append(edge_stack.pop())
    circuit.reverse()
    _require(len(circuit) == base**order, "db-base-len", "wrong base-b de Bruijn length")
    return circuit


def ba351_slow_gap_bits(length: int) -> tuple[list[int], list[int]]:
    """Exact binary bits of BA-351 x_slow (1-indexed ones at s_1=2, s_{j+1}=s_j+omega(s_j)+1)."""
    def omega(v: int) -> int:
        # floor(log2(log2(v + 4))) + 2 via exact integer bit_length
        m = v + 4
        l1 = m.bit_length() - 1
        l2 = l1.bit_length() - 1
        return l2 + 2

    bits = [0] * length
    positions: list[int] = []
    s = 2
    while s <= length:
        bits[s - 1] = 1
        positions.append(s)
        s = s + omega(s) + 1
    return bits, positions


def fibonacci_sturmian_bits(length: int) -> list[int]:
    """Fixed point of 0 -> 01, 1 -> 0 (w_1 w_2 ... = 01001010...)."""
    w = [0]
    while len(w) < length:
        nxt: list[int] = []
        for b in w:
            if b == 0:
                nxt.extend((0, 1))
            else:
                nxt.append(0)
        w = nxt
    return w[:length]


def ln2_taylor_state(n_max: int) -> tuple[list[int], list[int]]:
    """Exact initialized Taylor state (N_n, L_n) with L_n = lcm(1..n), N_n = L_n * 2^n * H_2(n)."""
    L_list = [1]
    N_list = [0]
    L = 1
    N = 0
    for n in range(1, n_max + 1):
        L_new = math.lcm(L, n)
        mult = L_new // L
        N = mult * 2 * N + (L_new // n)
        L = L_new
        L_list.append(L)
        N_list.append(N)
    return N_list, L_list


def ln2_certified_bits(num_bits: int, s_cut: int) -> tuple[list[int], Fraction, Fraction]:
    """Certify exact binary bits of ln 2 via dual Taylor enclosure H_2(s) + F_2(s) < ln 2 < H_2(s) + 2 F_2(s)."""
    H = Fraction(0)
    for k in range(1, s_cut + 1):
        H += Fraction(1, k * (1 << k))
    F = Fraction(1, (s_cut + 1) * (1 << (s_cut + 1)))
    lo = H + F
    hi = H + 2 * F
    scale = 1 << num_bits
    lo_int = (lo.numerator * scale) // lo.denominator
    hi_int = (hi.numerator * scale) // hi.denominator
    _require(lo_int == hi_int, "ln2-cert", f"cut {s_cut} insufficient for {num_bits} bits")
    bits = [(lo_int >> (num_bits - 1 - i)) & 1 for i in range(num_bits)]
    return bits, lo, hi


# ---------------------------------------------------------------------------
# Check 1: C1 Solvable Control (Champernowne) + C1.2 / C1.3 Resolution Tests
# ---------------------------------------------------------------------------

def check_c1_champernowne(corrupt: str | None) -> list[str]:
    lines: list[str] = []
    bits = champernowne_bits(9)

    # 1a. Exact transition count & signed potential Phi_Ch(S_n) = n/2 - V_chg(n)
    for u in range(1, 9):
        Tu = champernowne_Tu(u)
        v_chg = transition_count(bits, Tu)
        _require(2 * v_chg == Tu - 1, "ch-chg", f"u={u}: 2*{v_chg} != {Tu - 1}")
        phi = Fraction(Tu, 2) - Fraction(v_chg)
        if corrupt == "champernowne-potential" and u == 5:
            phi += Fraction(1, 2)
        _require(phi == Fraction(1, 2), "champernowne-potential", f"u={u}: Phi={phi} != 1/2")

    # 1b. Exact partial-width potential bound |Phi_Ch(S_N)| <= 2^{u-2} + (u+2)/2 for all 1 <= N <= T_7
    # Record max |Phi|/N on 16 <= N <= T_7 (and verify N = 1 gives 1/2 explicitly).
    max_ratio = Fraction(0)
    worst_N = 0
    ratio_N1 = Fraction(0)
    cur_chg = 0
    for N in range(1, champernowne_Tu(7) + 1):
        if bits[N - 1] != bits[N]:
            cur_chg += 1
        phi = Fraction(N, 2) - Fraction(cur_chg)
        u = 1
        while champernowne_Tu(u) < N:
            u += 1
        bound = Fraction(1 << max(0, u - 2)) + Fraction(u + 2, 2)
        if u == 1:
            bound = Fraction(1, 2)
        _require(abs(phi) <= bound, "ch-partial-phi", f"N={N}, u={u}, |phi|={abs(phi)} > {bound}")
        if N == 1:
            ratio_N1 = abs(phi) / Fraction(N)
        if N >= 16:
            r = abs(phi) / Fraction(N)
            if r > max_ratio:
                max_ratio = r
                worst_N = N
    _require(ratio_N1 == Fraction(1, 2), "ch-n1-ratio", f"N=1 ratio={ratio_N1} != 1/2")

    # 1c. Exact complete-width d-word count formula at width s >= d
    for d in (1, 2, 3):
        for s in range(d, 7):
            start = champernowne_Tu(s - 1) if s > 1 else 0
            end = champernowne_Tu(s)
            seg_counts: dict[tuple[int, ...], int] = {}
            for n in range(start, end):
                w = tuple(bits[n : n + d])
                seg_counts[w] = seg_counts.get(w, 0) + 1
            for code in range(1 << d):
                w = tuple((code >> (d - 1 - i)) & 1 for i in range(d))
                ones = sum(w)
                expected = Fraction(1 << (s - d)) * (Fraction(ones) + Fraction(s - d, 2))
                _require(
                    Fraction(seg_counts.get(w, 0)) == expected,
                    "ch-word-formula",
                    f"d={d}, s={s}, w={w}: got {seg_counts.get(w, 0)} != {expected}",
                )

    # 1d. Direct pair-divergence, signed pair-correlation, and depth-1->2 identity on T = T_5 = 129, H = 8
    T5 = champernowne_Tu(5)
    H = 8
    for d in (0, 1, 2):
        n_tot, n_short, n_long, e_diff = pair_divergence_direct(bits, T5, d, d + 1, H)
        s_pair, s_diag, s_short, s_long = signed_pair_correlation_direct(bits, T5, d, H)
        e_d = collision_energy(word_counts(bits, T5, d))
        e_d1 = collision_energy(word_counts(bits, T5, d + 1))
        if corrupt == "pair-divergence" and d == 1:
            n_tot += 2
        _require(n_tot == e_diff, "pair-divergence", f"d={d}: N_T={n_tot} != E_d - E_(d+1)={e_diff}")
        _require(n_tot == n_short + n_long, "pair-split", f"d={d}: split mismatch")
        _require(s_pair == e_d - 2 * n_tot, "spc-id", f"d={d}: S_pair={s_pair} != E_d - 2 N_T")
        _require(s_pair == 2 * e_d1 - e_d, "spc-id2", f"d={d}: S_pair != 2 E_(d+1) - E_d")
        _require(s_pair == s_diag + s_short + s_long, "spc-split", f"d={d}: spc split mismatch")
    verify_depth12_identity(bits, T5, "ch-T5")

    # 1e. Exact telescoping D_{2, T}(r)^2, eta_{T_u}(d) ~ 1/(2(u-1)^2), and halfway intermediate cut
    eta_summary: list[str] = []
    for u in (5, 6, 7, 8):
        Tu = champernowne_Tu(u)
        etas: list[Fraction] = []
        prod = Fraction(1)
        for d in range(3):
            e_d = collision_energy(word_counts(bits, Tu, d))
            e_d1 = collision_energy(word_counts(bits, Tu, d + 1))
            n_div = e_d - e_d1
            eta = Fraction(1, 2) - Fraction(n_div, e_d)
            _require(eta >= 0, "eta-nonneg", f"u={u}, d={d}: eta={eta} < 0")
            etas.append(eta)
            prod *= Fraction(1) + 2 * eta
        e3 = collision_energy(word_counts(bits, Tu, 3))
        d2_sq = Fraction(e3, Tu * Tu) - Fraction(1, 8)
        telescoping_rhs = Fraction(1, 8) * (prod - 1)
        _require(d2_sq == telescoping_rhs, "telescope-eq", f"u={u}: {d2_sq} != {telescoping_rhs}")
        if u == 8:
            scaled = [2 * (u - 1) * (u - 1) * e for e in etas]
            for idx, sc in enumerate(scaled):
                _require(Fraction(9, 10) < sc < Fraction(11, 10), "eta-asymp", f"d={idx}: scaled={sc}")
            eta_summary = [f"d={i}:{etas[i].numerator}/{etas[i].denominator}" for i in range(3)]

    # Halfway intermediate cut T_half = T_7 + 8 * 2^6 = 1281 (partial width = 512/1281 > 1/3 of T)
    T_half = champernowne_Tu(7) + 8 * (1 << 6)
    _require(3 * (T_half - champernowne_Tu(7)) > T_half, "ch-half-frac", "partial width not > T/3")
    wc1_half = word_counts(bits, T_half, 1)
    wc2_half = word_counts(bits, T_half, 2)
    max_freq_err_d2 = max(abs(Fraction(wc2_half.get(w, 0), T_half) - Fraction(1, 4)) for w in ((0, 0), (0, 1), (1, 0), (1, 1)))
    e1_half = collision_energy(wc1_half)
    e2_half = collision_energy(wc2_half)
    eta1_half = Fraction(1, 2) - Fraction(e1_half - e2_half, e1_half)
    _require(max_freq_err_d2 < Fraction(1, 12) and eta1_half < Fraction(1, 25), "ch-half-bound", f"err={max_freq_err_d2}, eta1={eta1_half}")

    # Base-3 (ternary) normalization & telescoping check for eta_T(d; b) = E_T^(b)(d+1)/E_T^(b)(d) - 1/b
    db3 = debruijn_cycle_base(3, 3)  # length 27, uniform through depth 3
    db3_ext = db3 + db3[:3]
    for d in (0, 1, 2):
        e_d3 = collision_energy(word_counts(db3_ext, 27, d))
        e_d3_nxt = collision_energy(word_counts(db3_ext, 27, d + 1))
        ratio_3 = Fraction(e_d3_nxt, e_d3)
        eta_3 = ratio_3 - Fraction(1, 3)
        _require(ratio_3 == Fraction(1, 3) and eta_3 == Fraction(0), "eta-b3-unif", f"d={d}: ratio={ratio_3}, eta3={eta_3}")
        # Retaining binary constant 1/2 gives -1/6 < 0 on uniform ternary frequencies
        _require(ratio_3 - Fraction(1, 2) == Fraction(-1, 6), "eta-b3-not-half", f"d={d}: ratio-1/2 mismatch")
    # Non-uniform ternary string telescoping identity: E_T^(3)(3)/T^2 = 3^{-3} * prod_{d=0}^2 (1 + 3*eta_T(d;3))
    tern_bias = [0, 0, 1, 2, 0, 1, 0, 0, 2, 2, 1, 0, 2, 0, 1, 1, 0, 2, 0, 0, 1, 2, 0]
    T_tb = 20
    prod_3 = Fraction(1)
    for d in (0, 1, 2):
        et_d = collision_energy(word_counts(tern_bias, T_tb, d))
        et_d1 = collision_energy(word_counts(tern_bias, T_tb, d + 1))
        eta_tb = Fraction(et_d1, et_d) - Fraction(1, 3)
        _require(eta_tb >= 0, "eta-b3-nonneg", f"d={d}: eta={eta_tb}")
        prod_3 *= Fraction(1) + 3 * eta_tb
    e3_tb = collision_energy(word_counts(tern_bias, T_tb, 3))
    _require(Fraction(e3_tb, T_tb * T_tb) == Fraction(1, 27) * prod_3, "eta-b3-telescope", "ternary telescoping failed")

    # 1f. Blocker 2, Major 1, Minor 1 & Minor 4 resolution tests:
    # (i) Square-flipped alternating word (T = 400): simply normal, V/T -> 1, rho_T(1,2) -> 0
    T_sq = 400
    sq_set = {k * k for k in range(1, 25)}
    sq_bits = [((n % 2) ^ (1 if (n + 1) in sq_set else 0)) for n in range(T_sq + 4)]
    n12_sq, e1_sq, v_sq = verify_depth12_identity(sq_bits, T_sq, "sq-alt")
    rho12_sq = Fraction(n12_sq, e1_sq)
    ones_sq = word_counts(sq_bits, T_sq, 1).get((1,), 0)
    _require(abs(Fraction(ones_sq, T_sq) - Fraction(1, 2)) <= Fraction(1, T_sq), "sq-alt-sn", f"ones={ones_sq}")
    _require(Fraction(v_sq, T_sq) > Fraction(9, 10) and rho12_sq < Fraction(1, 5), "sq-alt-sep", f"V/T={v_sq}/{T_sq}, rho12={rho12_sq}")

    # (ii) Exhaustive 3-bit check for CC-90 on 3x: alternating prefixes 010 and 101 map under 3*theta
    # to [3/4, 9/8) subset [1-1/4, 1+1/4] and [15/8, 9/4) subset [2-1/4, 2+1/4], each within 1/4 of a single integer.
    alt_centers = {0b010: 1, 0b101: 2}
    seen_alt: set[int] = set()
    for code in range(8):
        b1, b2, b3 = (code >> 2) & 1, (code >> 1) & 1, code & 1
        has_repeat = (b1 == b2) or (b2 == b3)
        if not has_repeat:
            seen_alt.add(code)
            lo3 = Fraction(3 * code, 8)
            hi3 = Fraction(3 * (code + 1), 8)
            m_int = alt_centers[code]
            _require(
                Fraction(m_int) - Fraction(1, 4) <= lo3 and hi3 <= Fraction(m_int) + Fraction(1, 4),
                "cc90-3x",
                f"code={code}: [{lo3},{hi3}] not within 1/4 of {m_int}",
            )
    _require(seen_alt == {0b010, 0b101} and Fraction(1, 4) < Fraction(1, 3), "cc90-3x-set", f"seen={seen_alt}")

    # (iii) Dyadic-block witness 1^{2^j} 0^{2^j} (j = 0..7) for (alpha, beta) = (2, 1):
    # One-sided limsup Phi/N <= 0 holds (Phi_cum <= 0), exact peak density at A_j = 3*2^j - 2 is (2*2^j - 1)/(3*2^j - 2) -> 2/3
    # (3/4 at j = 1), rising on [B_{j-1}, A_j] and falling on [A_j, B_j] for j >= 1, while no |Phi| = o(N) potential exists.
    blk_visits: list[int] = []
    block_bounds: list[tuple[int, int, int]] = []
    pos = 0
    for j in range(8):
        L_blk = 1 << j
        blk_visits.extend([1] * L_blk)
        A_j = pos + L_blk
        blk_visits.extend([0] * L_blk)
        B_j = A_j + L_blk
        _require(A_j == 3 * L_blk - 2 and B_j == 4 * L_blk - 2, "blk-ab", f"j={j}: A={A_j}, B={B_j}")
        block_bounds.append((j, A_j, B_j))
        pos = B_j
    # Realize as binary transitions by flipping bit on V = 1
    blk_bits = [0]
    for v in blk_visits:
        blk_bits.append(blk_bits[-1] ^ v)
    _require(all((1 if blk_bits[n] != blk_bits[n + 1] else 0) == blk_visits[n] for n in range(len(blk_visits))), "blk-real", "transition realization failed")
    cum_counts: list[int] = [0]
    cum_v = 0
    for N_idx, v in enumerate(blk_visits, start=1):
        cum_v += v
        cum_counts.append(cum_v)
        _require(2 * cum_v >= N_idx, "blk-dens", f"N={N_idx}: 2*{cum_v} < {N_idx}")
        phi_cum = N_idx - 2 * cum_v
        _require(phi_cum <= 0, "blk-onesided", f"N={N_idx}: phi_cum={phi_cum} > 0")
    for j, A_j, B_j in block_bounds:
        L_blk = 1 << j
        _require(cum_counts[A_j] == 2 * L_blk - 1, "blk-peak-cnt", f"j={j}: cnt={cum_counts[A_j]} != {2 * L_blk - 1}")
        peak_dens = Fraction(cum_counts[A_j], A_j)
        _require(peak_dens == Fraction(2 * L_blk - 1, 3 * L_blk - 2), "blk-peak-dens", f"j={j}: peak={peak_dens}")
        if j == 1:
            _require(peak_dens == Fraction(3, 4), "blk-j1-peak", f"j=1 peak={peak_dens} != 3/4")
        if j >= 1:
            B_prev = block_bounds[j - 1][2]
            for N_cur in range(B_prev, A_j):
                _require(Fraction(cum_counts[N_cur], N_cur) <= Fraction(cum_counts[N_cur + 1], N_cur + 1), "blk-rise", f"j={j}, N={N_cur}")
            for N_cur in range(A_j, B_j):
                _require(Fraction(cum_counts[N_cur], N_cur) >= Fraction(cum_counts[N_cur + 1], N_cur + 1), "blk-fall", f"j={j}, N={N_cur}")
        _require(sum(blk_visits[A_j:B_j]) == 0, "blk-miss", f"j={j} nonzero visit in miss block")
        # Any Phi obeying Phi(n+1)-Phi(n) >= 1 - 2V(n) satisfies Phi(B_j) - Phi(A_j) >= 2^j,
        # hence max(|Phi(A_j)|/A_j, |Phi(B_j)|/B_j) >= 2^{j-1}/B_j > 1/8.
        lb_ratio = Fraction(L_blk, 2 * B_j)
        _require(lb_ratio > Fraction(1, 8), "blk-no-abs-sublin", f"j={j}: lb={lb_ratio} <= 1/8")

    lines.append("CHECK1_C1_CHAMPERNOWNE PASS")
    lines.append(f"  complete_widths_u=1..8 Phi_Ch(T_u)=1/2 exact V_chg(T_8)={transition_count(bits, champernowne_Tu(8))}/{champernowne_Tu(8)}")
    lines.append(f"  partial_widths_16<=N<=T_7 max_|Phi|/N={max_ratio.numerator}/{max_ratio.denominator} at N={worst_N} (N=1:{ratio_N1})")
    lines.append(f"  T_5={T5} H={H} pair_divergence_and_signed_correlation_identities=EXACT")
    lines.append(f"  T_8={champernowne_Tu(8)} eta_d={' '.join(eta_summary)} ternary_unif_eta=0_telescope=EXACT")
    lines.append(f"  halfway_cut_T={T_half} max_d2_err={max_freq_err_d2} eta1={eta1_half}")
    lines.append(f"  c12_c13_tests sq_alt_T={T_sq}_V={v_sq}_rho12={rho12_sq} dyadic_blocks_j=0..7_peak_j1=3/4_lb>1/8")
    return lines


# ---------------------------------------------------------------------------
# Check 2: C1 Target ln 2 (BC-09) Initialized State & Finite Diagnostic
# ---------------------------------------------------------------------------

def check_c1_ln2() -> list[str]:
    lines: list[str] = []
    N_list, L_list = ln2_taylor_state(60)
    bits, lo, hi = ln2_certified_bits(64, 72)

    # Independent direct Taylor sum H_2(n) and direct lcm(1..n) comparison for 1 <= n <= 60
    H_dir = Fraction(0)
    for n in range(1, 61):
        H_dir += Fraction(1, n * (1 << n))
        L_dir = math.lcm(*range(1, n + 1))
        _require(L_list[n] == L_dir, "ln2-lcm-dir", f"n={n}: L mismatch")
        state_val = Fraction(N_list[n], L_list[n])
        _require(state_val == (1 << n) * H_dir, "ln2-taylor-dir", f"n={n}: N_n/L_n != 2^n H_2(n)")
        # Lag-1 Taylor difference is exactly 1/n (refuting exponential-in-lag denominator)
        lag1 = state_val - 2 * Fraction(N_list[n - 1], L_list[n - 1])
        _require(lag1 == Fraction(1, n), "ln2-lag1", f"n={n}: lag1={lag1} != 1/{n}")
        if n <= 56:
            approx_lo = state_val + Fraction(1, 2 * (n + 1))
            approx_hi = state_val + Fraction(1, n + 1)
            exact_lo = (1 << n) * lo
            exact_hi = (1 << n) * hi
            # Strict containment of certified 2^n ln 2 inside (approx_lo, approx_hi)
            _require(approx_lo < exact_lo and exact_hi < approx_hi, "ln2-state", f"n={n} containment failed")

    # Verify interval-lcm divisibility for multi-step lags (m, n)
    for m, n in ((10, 15), (20, 30), (45, 60)):
        diff_mn = Fraction(N_list[n], L_list[n]) - (1 << (n - m)) * Fraction(N_list[m], L_list[m])
        iv_lcm = math.lcm(*range(m + 1, n + 1))
        _require(iv_lcm % diff_mn.denominator == 0, "ln2-iv-lcm", f"({m},{n}): den does not divide interval lcm")

    # Barrier C1.4 Fact 1.1 tests: constant stream 0^N (independent of cut/state, non-fair) & terminal-cut fraction
    N_cut, k_blk = 16, 3
    const_stream = [0] * (N_cut + k_blk)
    complete_blocks = [tuple(const_stream[i : i + k_blk]) for i in range(N_cut - k_blk + 1)]
    _require(len(set(complete_blocks)) == 1 and complete_blocks[0] == (0, 0, 0), "c14-const", "constant stream check failed")
    term_weight = Fraction(k_blk - 1, N_cut)
    _require(term_weight == Fraction(1, 8), "c14-term", f"terminal weight={term_weight}")

    # Barrier C1.4 Major 1 retests:
    # (i) Shorter-coupling two-dyadic ensemble on ln 2 (copy N-1 bits, flip bit N, bit N+1 in {0,1}, terminate):
    #     no sample matches N bits, yet |y - ln 2| < 2^{-(N-1)} gives Weyl-sum error < 4*pi*|h|/N.
    pi_hi = Fraction(355, 113)
    for N_ens in (16, 32):
        pref_int = 0
        for b in bits[: N_ens - 1]:
            pref_int = (pref_int << 1) | b
        flipped_N = 1 - bits[N_ens - 1]
        for b_next in (0, 1):
            y_num = (((pref_int << 1) | flipped_N) << 1) | b_next
            y_val = Fraction(y_num, 1 << (N_ens + 1))
            # Verify bit N differs from ln 2 and distance < 2^{-(N-1)} over entire certified enclosure [lo, hi]
            y_bit_N = (y_num >> 1) & 1
            _require(y_bit_N != bits[N_ens - 1], "c14-short-flip", f"N={N_ens}: bit N not flipped")
            dist_ub = max(abs(y_val - lo), abs(y_val - hi))
            _require(dist_ub < Fraction(1, 1 << (N_ens - 1)), "c14-short-dist", f"N={N_ens}: dist_ub={dist_ub}")
            for h_freq in (1, 2, 3):
                chord_err_ub = Fraction(2 * h_freq * ((1 << N_ens) - 1), N_ens) * pi_hi * dist_ub
                bound_4pi = Fraction(4 * h_freq, N_ens) * pi_hi
                _require(chord_err_ub < bound_4pi, "c14-short-chord", f"N={N_ens}, h={h_freq}: {chord_err_ub} >= {bound_4pi}")

    # (ii) Shrinking-atom exceptional-set ensemble nu_N = (1/N)*delta_0 + (1 - 1/N)*delta_{1/3} (even N):
    #      atom {0} has positive weight 1/N -> 0 and carries the entire exceptional set for g_N(y) = c_N(0)/N - 1/2.
    for N_atom in (4, 16, 64):
        bits_zero = [0] * N_atom
        bits_third = [n % 2 for n in range(N_atom)]  # 1/3 = 0.010101..._2
        g_zero = Fraction(word_counts(bits_zero, N_atom, 1).get((0,), 0), N_atom) - Fraction(1, 2)
        g_third = Fraction(word_counts(bits_third, N_atom, 1).get((0,), 0), N_atom) - Fraction(1, 2)
        ens_mean = Fraction(1, N_atom) * abs(g_zero) + Fraction(N_atom - 1, N_atom) * abs(g_third)
        _require(g_zero == Fraction(1, 2) and g_third == Fraction(0), "c14-atom-vals", f"N={N_atom}")
        _require(ens_mean == Fraction(1, 2 * N_atom), "c14-atom-mean", f"N={N_atom}: mean={ens_mean}")

    # Verify exponential decay of 2^n / L_n at n = 60 (exact ratio ~ 1.19e-7 < 10^-6)
    ratio_60 = Fraction(1 << 60, L_list[60])
    _require(ratio_60 < Fraction(1, 10**6), "ln2-lcm-decay", f"2^60/L_60 = {ratio_60}")

    # Finite prefix diagnostic (explicitly NOT an asymptotic proof)
    T = 60
    e0 = T * T
    n12, e1, v_chg = verify_depth12_identity(bits, T, "ln2-T60")
    rho01 = Fraction(e0 - e1, e0)
    rho12 = Fraction(n12, e1)
    lines.append("CHECK2_C1_LN2_STATE_DIAGNOSTIC PASS")
    lines.append(f"  certified_bits_0..15={''.join(str(b) for b in bits[:16])} direct_taylor_exact_n=1..60 lag1=1/n lcm_decay_2^60/L_60<10^-6")
    lines.append(f"  finite_prefix_T={T}_ONLY V_chg={v_chg} rho01={rho01} rho12={rho12} c14_term_wt={term_weight} c14_short_and_atom=EXACT")
    return lines


# ---------------------------------------------------------------------------
# Check 3: C2 All Five Mandatory Negative & Positive Controls + Major 3 Checks
# ---------------------------------------------------------------------------

def check_c2_controls() -> list[str]:
    lines: list[str] = []

    # Control 1 (illustrative finite prefix-collapse model): 32-bit de Bruijn prefix + sparse zero tail
    db5 = debruijn_cycle(5)  # length 32, balanced through depth 5
    T_match = 32
    T_late = 512
    ctrl1_norm = (db5 * 20)[: T_late + 8]
    ctrl1_coll = db5[:] + [0] * (T_late + 8 - T_match)
    for p in (64, 128, 256, 512):
        ctrl1_coll[p - 1] = 1
    for d in (1, 2, 3):
        _require(
            word_counts(ctrl1_norm, 30, d) == word_counts(ctrl1_coll, 30, d),
            "ctrl1-prefix",
            f"prefix mismatch at d={d}",
        )
    e1_coll = collision_energy(word_counts(ctrl1_coll, T_late, 1))
    e2_coll = collision_energy(word_counts(ctrl1_coll, T_late, 2))
    rho12_coll = Fraction(e1_coll - e2_coll, e1_coll)
    v_coll = transition_count(ctrl1_coll, T_late)
    _require(rho12_coll < Fraction(1, 10) and v_coll == 24, "ctrl1-collapse", f"rho12={rho12_coll}, v={v_coll}")

    # Control 2 (illustrative finite oscillating-epoch model): balanced epoch vs zero epoch
    ctrl2 = db5[:] + [0] * (512 - 32) + (db5 * 130)
    e1_ep1 = collision_energy(word_counts(ctrl2, 32, 1))
    e2_ep1 = collision_energy(word_counts(ctrl2, 32, 2))
    rho12_ep1 = Fraction(e1_ep1 - e2_ep1, e1_ep1)
    e1_ep2 = collision_energy(word_counts(ctrl2, 512, 1))
    e2_ep2 = collision_energy(word_counts(ctrl2, 512, 2))
    rho12_ep2 = Fraction(e1_ep2 - e2_ep2, e1_ep2)
    e1_ep3 = collision_energy(word_counts(ctrl2, 4096, 1))
    e2_ep3 = collision_energy(word_counts(ctrl2, 4096, 2))
    rho12_ep3 = Fraction(e1_ep3 - e2_ep3, e1_ep3)
    _require(
        rho12_ep1 > Fraction(4, 10) and rho12_ep2 < Fraction(1, 12) and rho12_ep3 > Fraction(4, 10),
        "ctrl2-osc",
        f"ep1={rho12_ep1}, ep2={rho12_ep2}, ep3={rho12_ep3}",
    )

    # Control 3: GF-648 Fibonacci Sturmian word w_Fib
    T_fib = 377  # F_14
    fib_bits = fibonacci_sturmian_bits(T_fib + 20)
    for k in range(1, 13):
        wc = word_counts(fib_bits, T_fib, k)
        _require(len(wc) == k + 1, "ctrl3-comp", f"k={k}: p(k)={len(wc)} != {k + 1}")
    # Verify absence of '11' (fails depth-2 balance for any tolerance < 1/4)
    wc2_fib = word_counts(fib_bits, T_fib, 2)
    _require(wc2_fib.get((1, 1), 0) == 0, "ctrl3-no11", "11 appeared in Fibonacci word")
    # Bounded one-step transition potential Phi(n) in {0, 1} with (alpha, beta) = (3, 1)
    run_len = 0
    max_run = 0
    for n in range(T_fib):
        v = 1 if fib_bits[n] != fib_bits[n + 1] else 0
        nxt_run = 0 if v == 1 else run_len + 1
        _require(nxt_run <= 1, "ctrl3-run", f"run > 2 bits at n={n}")
        _require(nxt_run - run_len >= 1 - 3 * v, "ctrl3-pot", f"potential failed at n={n}")
        run_len = nxt_run
        if run_len > max_run:
            max_run = run_len
    v_fib = transition_count(fib_bits, T_fib)
    _require(Fraction(v_fib, T_fib) > Fraction(3, 4), "ctrl3-chg", f"v_fib/T={v_fib}/{T_fib}")
    fib_rhos: list[Fraction] = []
    for d in (0, 1, 2, 5, 10):
        ed = collision_energy(word_counts(fib_bits, T_fib, d))
        ed1 = collision_energy(word_counts(fib_bits, T_fib, d + 1))
        fib_rhos.append(Fraction(ed - ed1, ed))
    _require(
        fib_rhos[0] > Fraction(4, 10) and fib_rhos[1] > Fraction(3, 10) and fib_rhos[-1] < Fraction(1, 10),
        "ctrl3-rho",
        f"fib_rhos={fib_rhos}",
    )

    # Control 4: Phase 93 Slow.md base-2^r forced-prefix failure
    s_par, r_par, N_par = 3, 6, 16
    b_par = 1 << r_par
    slow_blocks = [0b101010] + [i % 8 for i in range(N_par - 1)]
    hits_in_interval = sum(1 for blk in slow_blocks if blk < (b_par >> s_par))
    star_disc_lb = Fraction(hits_in_interval, N_par) - Fraction(1, 1 << s_par)
    _require(star_disc_lb == Fraction(13, 16) and star_disc_lb > Fraction(3, 4), "ctrl4-slow", f"D*={star_disc_lb}")

    # Major 3 exact D=1 superlinear-onset boundary checks:
    # (i) At d = 2: 8*2*(log2(log2(2)) + 2) = 32, v/d = 16; (0, 2^{-48}) and (1, 1 + 2^{-48}) fail ||2^32 x|| > 2^{-16}
    #     and 3^31 > 2^48 certifies positive Cantor-branch probability >= 2^{-31} for X in (1, 1 + 2^{-48}).
    _require((1 << 32) * Fraction(1, 1 << 48) == Fraction(1, 1 << 16), "i3b-d2-v32", "d=2,v=32 arithmetic mismatch")
    _require(3**31 > (1 << 48), "i3b-cantor-prob", "3^31 <= 2^48")
    # (ii) Binary Champernowne fails D=1 superlinear onset at u = 74, d = 2^73, v = T_73 + 1 = 72*2^73 + 2:
    #      log2(d) = 73 < 2^7 => 8*d*(log2(log2(d)) + 2) < 72*d < v, while v/d < 73 and 0^{73} gives ||2^v x_Ch|| < 2^{-73}.
    d_ch = 1 << 73
    v_ch = champernowne_Tu(73) + 1
    _require(73 < (1 << 7) and 72 * d_ch < v_ch and v_ch < 73 * d_ch, "i3b-ch-fail", "x_Ch u=74 inequality failed")

    # Control 5: Scalar-vs-joint X = (1 + sqrt(1 + 4Y))/2 (f(t) = t^2 - t)
    for m in range(-6, 7):
        if m == 0:
            continue
        c_hi = 2 * m * (m - 2)
        c_lo = -m * (m - 1)
        _require((c_hi != 0) or (c_lo != 0), "ctrl5-wronsk", f"m={m} vanished")
    cantor_digits = [0, 2, 2, 0, 2, 0]
    Y_rat = sum(Fraction(cantor_digits[k], 3 ** (k + 1)) for k in range(6))
    rem = Y_rat
    seen_digits: list[int] = []
    for _ in range(6):
        rem *= 3
        dig = rem.numerator // rem.denominator
        rem -= dig
        seen_digits.append(dig)
    _require(seen_digits == cantor_digits and 1 not in seen_digits, "ctrl5-cantor", f"digits={seen_digits}")

    # Auxiliary BA-351 (x_slow) finite orbit test (T = 512): omits '11', alternating gaps, D=1 bound at d=2, v=32
    T_ba = 512
    ba_bits, ba_pos = ba351_slow_gap_bits(T_ba + 16)
    wc2_ba = word_counts(ba_bits, T_ba, 2)
    _require(wc2_ba.get((1, 1), 0) == 0, "ba351-no11", "11 appeared in BA-351 orbit")
    n12_ba, e1_ba, v_ba = verify_depth12_identity(ba_bits, T_ba, "ba351-T512")
    rho12_ba = Fraction(n12_ba, e1_ba)
    # Transition positions occur at s_j - 2 and s_j - 1 (0-indexed), so gaps alternate 1 and omega(s_j)
    trans_idx = [n for n in range(T_ba) if ba_bits[n] != ba_bits[n + 1]]
    _require(len(trans_idx) == v_ba, "ba351-v-cnt", "transition index count mismatch")
    for i in range(len(trans_idx) // 2):
        _require(trans_idx[2 * i + 1] - trans_idx[2 * i] == 1, "ba351-alt-gap1", f"i={i}")
        if 2 * i + 2 < len(trans_idx):
            s_cur = ba_pos[i]
            om_cur = ((s_cur + 4).bit_length() - 1).bit_length() - 1 + 2
            _require(trans_idx[2 * i + 2] - trans_idx[2 * i + 1] == om_cur, "ba351-alt-gap-om", f"i={i}")
    # Post-onset D=1 bound at d=2, v=32: dyadic enclosure of {2^32 * x_slow} from bits 33..64 clears Z by > 2^{-16}
    tail_32 = 0
    for b in ba_bits[32:64]:
        tail_32 = (tail_32 << 1) | b
    x32_lo = Fraction(tail_32, 1 << 32)
    x32_hi = Fraction(tail_32 + 1, 1 << 32)
    _require(Fraction(1, 1 << 16) < x32_lo and x32_hi < Fraction(1) - Fraction(1, 1 << 16), "ba351-v32", f"[{x32_lo},{x32_hi}]")

    lines.append("CHECK3_C2_FIVE_CONTROLS PASS")
    lines.append(f"  ctrl1_toy_prefix_collapse T=512 V_chg={v_coll} rho12={rho12_coll}")
    lines.append(f"  ctrl2_toy_osc_epochs rho12_ep1={rho12_ep1} rho12_ep2={rho12_ep2} rho12_ep3={rho12_ep3}")
    lines.append(f"  ctrl3_sturmian T={T_fib} p(k)=k+1(k<=12) c(11)=0 max_run_bits={max_run+1} V_chg={v_fib} rho01={fib_rhos[0]} rho12={fib_rhos[1]} rho10_11={fib_rhos[-1]}")
    lines.append(f"  ctrl4_slow_base64 N={N_par} hits={hits_in_interval}/{N_par} D*_lb={star_disc_lb} i3b_checks=EXACT")
    lines.append(f"  ctrl5_scalar_vs_joint nonzero_Wronskian_m=-6..6\\{{0}} Y_ternary_digits={''.join(str(x) for x in seen_digits)} ba351_T={T_ba}_c11=0_V={v_ba}_rho12={rho12_ba}")
    return lines


# ---------------------------------------------------------------------------
# Check 4: C3 Positive Interpolation Certificates & Obstructions
# ---------------------------------------------------------------------------

def check_c3_interpolation(corrupt: str | None) -> list[str]:
    lines: list[str] = []

    # 4a. Circle Fejer-Riesz exact primal/dual optimality + Caratheodory-Toeplitz + Fejer error correction
    q_coeffs = {0: Fraction(1, 2), 1: Fraction(1, 2), 2: Fraction(1, 2)}
    p_coeffs: dict[int, Fraction] = {}
    for a, ca in q_coeffs.items():
        for b, cb in q_coeffs.items():
            k = a - b
            p_coeffs[k] = p_coeffs.get(k, Fraction(0)) + ca * cb
    expected_p = {-2: Fraction(1, 4), -1: Fraction(1, 2), 0: Fraction(3, 4), 1: Fraction(1, 2), 2: Fraction(1, 4)}
    if corrupt == "fejer-duality":
        p_coeffs[0] -= Fraction(1, 8)
    _require(p_coeffs == expected_p, "fejer-duality", f"SOS mismatch: {p_coeffs} != {expected_p}")

    # Dual witness: doubling-invariant orbit {1/3, 2/3}
    cos1 = Fraction(-1, 2)
    cos2 = 2 * cos1 * cos1 - 1
    h_at_third = cos1 + Fraction(1, 2) * cos2
    p_at_third = p_coeffs[0] + h_at_third
    _require(h_at_third == Fraction(-3, 4) and p_at_third == Fraction(0), "fejer-dual-orb", f"h={h_at_third}, P={p_at_third}")

    # Major 4 signed-cancellation majorant witness: P_A(theta) = A*(cos(2*pi*theta) + 1/2)^2 on I = [0, 1/6) and {1/3, 2/3}
    A_cancel = Fraction(10)
    cos_at_0 = Fraction(1)
    cos_at_sixth = Fraction(1, 2)
    # On [0, 1/6], cos(2*pi*theta) decreases monotonically from 1 to 1/2, so (cos + 1/2)^2 >= 1 everywhere on I
    pA_at_sixth = A_cancel * (cos_at_sixth + Fraction(1, 2)) ** 2
    pA_at_0 = A_cancel * (cos_at_0 + Fraction(1, 2)) ** 2
    pA_zero_mode = A_cancel * p_coeffs[0]
    pA_nonzero_on_orb = A_cancel * h_at_third
    _require(
        pA_at_sixth == A_cancel and pA_at_0 > pA_at_sixth and pA_zero_mode == Fraction(15, 2)
        and pA_nonzero_on_orb == Fraction(-15, 2) and pA_zero_mode + pA_nonzero_on_orb == Fraction(0),
        "signed-cancel-maj",
        f"pA_0={pA_zero_mode}, nz={pA_nonzero_on_orb}",
    )

    # Minor 2: Exact Toeplitz determinant factorization det T_2(c, h) = (1/16)(4c - 1)(4c^2 + c - 2)
    # and strict PD at c = 3/5 > (sqrt(33)-1)/8 vs indefinite at c = 1/2
    def det_t2(c: Fraction) -> Fraction:
        return (
            c * (c * c - Fraction(1, 4))
            - Fraction(1, 2) * (Fraction(1, 2) * c - Fraction(1, 8))
            + Fraction(1, 4) * (Fraction(1, 4) - Fraction(1, 4) * c)
        )

    for c_test in (Fraction(1, 2), Fraction(3, 5), Fraction(3, 4), Fraction(1)):
        factored = Fraction(1, 16) * (4 * c_test - 1) * (4 * c_test * c_test + c_test - 2)
        _require(det_t2(c_test) == factored, "toeplitz-det", f"c={c_test}: det mismatch")
    # Leading principal minors at c = 3/5: c, c^2 - 1/4, det_t2(c) all strictly positive; at c = 1/2: det < 0
    c_pd = Fraction(3, 5)
    _require(c_pd > 0 and (c_pd * c_pd - Fraction(1, 4)) > 0 and det_t2(c_pd) > 0, "toeplitz-pd", "T_2(3/5) not PD")
    _require(det_t2(Fraction(1, 2)) < 0, "toeplitz-indef", "T_2(1/2) det not < 0")

    # Minor 2: Fejer smoothing + exact finite Fourier error polynomial + sup-norm shift at M = 10
    M_fej = 10
    q_fej = {k: v * (Fraction(1) - Fraction(abs(k), M_fej + 1)) for k, v in expected_p.items()}
    r_err = {k: expected_p[k] * Fraction(abs(k), M_fej + 1) for k in (-2, -1, 1, 2)}
    r_sup_ub = sum(abs(v) for v in r_err.values())  # 2/11 >= ||R_M||_inf
    _require(r_sup_ub == Fraction(2, 11), "fejer-err-sup", f"r_sup_ub={r_sup_ub}")
    p_exact_M = {k: q_fej[k] + r_err.get(k, Fraction(0)) + (r_sup_ub if k == 0 else Fraction(0)) for k in expected_p}
    for k in (-2, -1, 1, 2):
        _require(p_exact_M[k] == expected_p[k], "fejer-exact-mom", f"k={k}: moment mismatch")
    _require(p_exact_M[0] == expected_p[0] + r_sup_ub, "fejer-exact-mass", "zero-mode shift mismatch")

    # 4b. Exact two-measure degree-2 Fourier-matching separation (Minor 3):
    # Verify exact vanishing of sum_{r=0}^{M-1} e(k r / M) via polynomial reduction mod Phi_12(x) = x^4 - x^2 + 1
    def poly_mod_phi12(coeffs: list[Fraction]) -> list[Fraction]:
        rem = coeffs[:]
        # Divide by x^4 - x^2 + 1 (degree 4)
        while len(rem) > 4:
            lead = rem.pop()
            if lead != 0:
                deg = len(rem)  # represents lead * x^deg = lead * (x^{deg-2} - x^{deg-4})
                rem[deg - 2] += lead
                rem[deg - 4] -= lead
        while len(rem) < 4:
            rem.append(Fraction(0))
        return rem

    for M_pts in (3, 12):
        step = 12 // M_pts
        for k in (1, 2):
            poly = [Fraction(0)] * 12
            for r in range(M_pts):
                exp = (k * r * step) % 12
                poly[exp] += Fraction(1)
            _require(poly_mod_phi12(poly) == [Fraction(0)] * 4, "two-meas-vanish", f"M={M_pts}, k={k} nonzero")

    # Directly compute exact extreme discrepancies via half-open endpoint limits (no hardcoding)
    disc_A = extreme_discrepancy_exact([Fraction(j, 3) for j in range(3)])
    disc_B = extreme_discrepancy_exact([Fraction(j, 12) for j in range(12)])
    _require(disc_A == Fraction(1, 3) and disc_B == Fraction(1, 12) and disc_A == 4 * disc_B, "two-meas-disc", f"disc_A={disc_A}, disc_B={disc_B}")

    # 4c. Exact discrete positive annihilator q^(2) on {0..6} vanishing to order 2 at Gamma = {+-pi/2, pi}
    def conv(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
        out = [Fraction(0)] * (len(a) + len(b) - 1)
        for i, va in enumerate(a):
            for j, vb in enumerate(b):
                out[i + j] += va * vb
        return out

    f_half = [Fraction(1, 2), Fraction(0), Fraction(1, 2)]
    f_pi = [Fraction(1, 2), Fraction(1, 2)]
    q2 = conv(conv(f_half, f_half), conv(f_pi, f_pi))
    _require(all(v >= 0 for v in q2) and sum(q2) == Fraction(1), "q2-mass", f"q2={q2}")

    def eval_jets(vec: list[Fraction], T_shift: int) -> tuple[Fraction, Fraction, Fraction, Fraction, Fraction, Fraction]:
        """Return (P(pi), -i P'(pi), Re P(pi/2), Im P(pi/2), Re(-i P'(pi/2)), Im(-i P'(pi/2)))."""
        val_pi = Fraction(0)
        der_pi = Fraction(0)
        re_p2 = Fraction(0)
        im_p2 = Fraction(0)
        re_dp2 = Fraction(0)
        im_dp2 = Fraction(0)
        for j, v in enumerate(vec):
            n = T_shift + j
            sgn_pi = 1 if (n % 2 == 0) else -1
            val_pi += sgn_pi * v
            der_pi += n * sgn_pi * v
            r4 = n % 4
            if r4 == 0:
                re_p2 += v
                re_dp2 += n * v
            elif r4 == 1:
                im_p2 += v
                im_dp2 += n * v
            elif r4 == 2:
                re_p2 -= v
                re_dp2 -= n * v
            else:
                im_p2 -= v
                im_dp2 -= n * v
        return val_pi, der_pi, re_p2, im_p2, re_dp2, im_dp2

    _require(eval_jets(q2, 0) == (Fraction(0),) * 6, "q2-jets", f"q2 jets={eval_jets(q2, 0)}")

    # 4d. Exact discrete half-line positive Hermite interpolation on {4k, ..., 4k+7} + Major 6 rescaling & h = P_0
    cond_records: list[str] = []
    for k in (1, 2, 5, 10, 25):
        T = 4 * k
        P_opt = [
            Fraction(0),
            Fraction(2 * k + 2),
            Fraction(3 * k + 3),
            Fraction(4 * k + 4),
            Fraction(4 * k + 3),
            Fraction(2 * k + 2),
            Fraction(k + 1),
            Fraction(0),
        ]
        _require(all(v >= 0 for v in P_opt), "hermite-nonneg", f"k={k}")
        jets = eval_jets(P_opt, T)
        rhs = (Fraction(-1), Fraction(0), Fraction(-1), Fraction(0), Fraction(0), Fraction(0))
        _require(jets == rhs, "hermite-jets", f"k={k}: jets={jets} != {rhs}")
        primal_mass = sum(P_opt)
        _require(primal_mass == Fraction(4 * T + 15), "hermite-primal", f"k={k}: mass={primal_mass}")

        a0, a1 = Fraction(-7 - 2 * T), Fraction(2)
        b0, b1 = Fraction(-8 - 2 * T), Fraction(2)
        c0, c1 = Fraction(-6 - 2 * T), Fraction(2)
        dual_val = a0 * rhs[0] + a1 * rhs[1] + b0 * rhs[2] + c0 * rhs[3] + b1 * rhs[4] + c1 * rhs[5]
        if corrupt == "hermite-conditioning" and k == 10:
            dual_val -= Fraction(1)
        _require(dual_val == primal_mass, "hermite-conditioning", f"k={k}: dual={dual_val} != primal={primal_mass}")
        for j in range(8):
            n = T + j
            sgn_pi = 1 if (n % 2 == 0) else -1
            r4 = n % 4
            cos_p2 = 1 if r4 == 0 else (-1 if r4 == 2 else 0)
            sin_p2 = 1 if r4 == 1 else (-1 if r4 == 3 else 0)
            D_val = (a0 + a1 * n) * sgn_pi + (b0 + b1 * n) * cos_p2 + (c0 + c1 * n) * sin_p2
            _require(D_val <= Fraction(1), "hermite-dual-feas", f"k={k}, j={j}: D={D_val} > 1")
            if P_opt[j] > 0:
                _require(D_val == Fraction(1), "hermite-comp-slack", f"k={k}, j={j}: D={D_val} != 1")
            else:
                _require(D_val == Fraction(-15), "hermite-slack-end", f"k={k}, j={j}: D={D_val} != -15")
        if k in (1, 10, 25):
            cond_records.append(f"T={T}:mass={primal_mass}")

        # Major 6 rescaling test: P_tilde = lam * P_opt scales jets by lam and sample-error bound to |lam|*eps*(4T+15)
        eps = Fraction(1, 1000)
        for lam in (Fraction(1, 4 * T + 15), Fraction(-3, 2)):
            P_scaled = [lam * v for v in P_opt]
            _require(eval_jets(P_scaled, T) == tuple(lam * r for r in rhs), "hermite-rescale-jets", f"k={k}, lam={lam}")
            worst_err = sum(abs(v) * eps for v in P_scaled)
            _require(worst_err == abs(lam) * eps * Fraction(4 * T + 15), "hermite-rescale-err", f"k={k}, lam={lam}")

    # Major 6 & Minor 4 trivial compact nonnegative input h = P_0 on {40, ..., 47}:
    # independently computed jets for P(40)=1, P(42)=2, P(44)=1 are (4, 168, 0, 0, 0, 0).
    P_triv = [Fraction(1), Fraction(0), Fraction(2), Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0)]
    expected_triv_jets = (Fraction(4), Fraction(168), Fraction(0), Fraction(0), Fraction(0), Fraction(0))
    _require(eval_jets(P_triv, 40) == expected_triv_jets and sum(P_triv) == Fraction(4), "hermite-triv", f"got {eval_jets(P_triv, 40)}")

    # Verify adding positive annihilator q^(2) shifted to T preserves all 6 jets while increasing mass freely
    T_test = 40
    P_base = [Fraction(v) for v in (0, 22, 33, 44, 43, 22, 11, 0)]
    P_shifted = [P_base[j] + (q2[j] if j < len(q2) else Fraction(0)) for j in range(8)]
    _require(eval_jets(P_shifted, T_test) == eval_jets(P_base, T_test), "q2-invis", "q2 altered jets")
    _require(sum(P_shifted) == sum(P_base) + 1, "q2-mass-shift", "q2 mass shift mismatch")

    # 4e. Blocker 1 resolution test: 32-bit shared prefix -> identical prefix-factored observations,
    # strictly positive T = k = 1 character difference strictly inside chord bound 2*pi*2^{-32}, opposite late density
    db5 = debruijn_cycle(5)
    M_pref = 32
    h_plus = (db5 * 17)[:520]
    h_minus = db5[:] + [0] * (520 - M_pref)
    for pos in (64, 128, 256, 512):
        h_minus[pos - 1] = 1
    _require(h_plus[:M_pref] == h_minus[:M_pref], "two-hist-pref", "32-bit prefix mismatch")
    # Exact identity on prefix-factored word counts with T + d - 1 <= 32, and depth-d splits with T + d <= 32
    for d in (1, 2, 3, 4):
        T_obs = M_pref - d + 1
        _require(word_counts(h_plus, T_obs, d) == word_counts(h_minus, T_obs, d), "two-hist-match", f"d={d}")
    for d in (0, 1, 2, 3):
        T_split = M_pref - d
        e_p0 = collision_energy(word_counts(h_plus, T_split, d))
        e_p1 = collision_energy(word_counts(h_plus, T_split, d + 1))
        e_m0 = collision_energy(word_counts(h_minus, T_split, d))
        e_m1 = collision_energy(word_counts(h_minus, T_split, d + 1))
        _require(e_p0 == e_m0 and e_p1 == e_m1, "two-hist-split-match", f"d={d}, T={T_split}")
    # Minor 2 counterexample: 000 vs 001 share M=2 bits and depth-1 counts at T=2, yet differ in depth-1 split (needs T+d=3)
    s_000 = [0, 0, 0]
    s_001 = [0, 0, 1]
    _require(word_counts(s_000, 2, 1) == word_counts(s_001, 2, 1), "split-000-001-d1", "depth-1 counts differ")
    n12_000 = collision_energy(word_counts(s_000, 2, 1)) - collision_energy(word_counts(s_000, 2, 2))
    n12_001 = collision_energy(word_counts(s_001, 2, 1)) - collision_energy(word_counts(s_001, 2, 2))
    _require(n12_000 == 0 and n12_001 == 2, "split-000-001-d12", f"got {n12_000} vs {n12_001}")
    for r in (0, 1, 2):
        m_plus = sum(h_plus[n] * ((n + 1) ** r) for n in range(M_pref))
        m_minus = sum(h_minus[n] * ((n + 1) ** r) for n in range(M_pref))
        _require(m_plus == m_minus, "two-hist-mom", f"r={r}")

    # Actual T = k = 1 character check on exact dyadic rational completions x_plus, x_minus in (0, 1)
    # Evaluate 64-bit truncations of h_plus and h_minus (differing past bit 32, so 0 < delta < 2^{-32} < 1/2)
    def dyadic_val(bit_seq: list[int], n_bits: int) -> Fraction:
        num = 0
        for b in bit_seq[:n_bits]:
            num = (num << 1) | b
        return Fraction(num, 1 << n_bits)

    x_plus = dyadic_val(h_plus, 64)
    x_minus = dyadic_val(h_minus, 64)
    delta = abs(x_plus - x_minus)
    _require(Fraction(0) < delta < Fraction(1, 1 << M_pref), "two-hist-delta", f"delta={delta}")
    # Zero character k = 0 has zero phase on both distinct dyadic reals x_plus != x_minus (always agrees identically)
    _require(all(0 * (1 << n) * x_plus == Fraction(0) and 0 * (1 << n) * x_minus == Fraction(0) for n in range(5)), "two-hist-k0", "k=0 phase nonzero")
    # Jordan's inequality on (0, 1/2): 4*delta <= |e(x+) - e(x-)| = 2*sin(pi*delta) < 2*pi*delta < 2*pi*2^{-M}
    # Using exact rational bounds 314159/100000 < pi < 355/113:
    pi_lo = Fraction(314159, 100000)
    pi_hi = Fraction(355, 113)
    char_err_lb = 4 * delta
    char_err_ub = 2 * pi_hi * delta
    chord_bound_lo = 2 * pi_lo * Fraction(1, 1 << M_pref)  # strictly below 2*pi*2^{-M}
    _require(Fraction(0) < char_err_lb < char_err_ub < chord_bound_lo, "two-hist-char-T1k1", f"lb={char_err_lb}, ub={char_err_ub}")

    v_plus_512 = transition_count(h_plus, 512)
    v_minus_512 = transition_count(h_minus, 512)
    _require(v_plus_512 == 256 and v_minus_512 == 24, "two-hist-div", f"v+={v_plus_512}, v-={v_minus_512}")

    lines.append("CHECK4_C3_INTERPOLATION PASS")
    lines.append(f"  fejer_riesz_opt c0*={p_coeffs[0]} dual_orbit={{1/3,2/3}} gap=0 signed_cancel_A10_zero_mode={pA_zero_mode} toeplitz_pd_at_3/5 fejer_M10_shift={r_sup_ub}")
    lines.append(f"  two_measure_deg2_match cyclotomic_mod_Phi12=0 disc_A={disc_A} disc_B={disc_B}")
    lines.append(f"  discrete_annihilator_q2 mass={sum(q2)} jets_at_Gamma=0")
    lines.append(f"  halfline_hermite_LP_strong_duality {' '.join(cond_records)} formula=4T+15 rescale_and_h=P0_(4,168,0,0,0,0)=EXACT")
    lines.append(f"  two_history_32bit_match prefix_and_split_obs=IDENTICAL split_000_001=0_vs_2 char_T1k1_err_in_(0,2pi*2^-32) T=512_V_chg={v_plus_512}_vs_{v_minus_512}")
    return lines


def main(argv: list[str] | None = None) -> int:
    _configure_lf()
    parser = argparse.ArgumentParser(description="Verify Phase 94 Package C exact rational certificates.")
    parser.add_argument(
        "--negative",
        choices=("pair-divergence", "champernowne-potential", "fejer-duality", "hermite-conditioning"),
        default=None,
        help="Inject a deliberate corruption to test rejection.",
    )
    args = parser.parse_args(argv)

    out: list[str] = []
    out.extend(check_c1_champernowne(args.negative))
    out.extend(check_c1_ln2())
    out.extend(check_c2_controls())
    out.extend(check_c3_interpolation(args.negative))
    out.append("ALL_CHECKS_PASSED")
    sys.stdout.write("\n".join(out) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
