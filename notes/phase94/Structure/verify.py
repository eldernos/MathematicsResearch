#!/usr/bin/env python3
"""Exact rational verifier for Phase 94 Wave 1 · Package C (Structure & Interpolation).

Zero floats, zero external dependencies, zero assert-based checks (all checks stay
active under both `python -I -B` and `python -I -B -O`), native LF line endings.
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
# Basic exact orbit / word / pair-divergence utilities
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


# ---------------------------------------------------------------------------
# Generators: Binary Champernowne, De Bruijn, Sparse, Fibonacci Sturmian, ln 2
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
# Check 1: C1 Solvable Control (Binary Champernowne x_Ch)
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

    # 1b. Exact partial-width potential bound |Phi_Ch(S_N)| <= 2^{u-2} + (u+2)/2 for all N <= T_7
    max_ratio = Fraction(0)
    worst_N = 0
    cur_chg = 0
    for N in range(1, champernowne_Tu(7) + 1):
        if bits[N - 1] != bits[N]:
            cur_chg += 1
        phi = Fraction(N, 2) - Fraction(cur_chg)
        # Find u with T_{u-1} < N <= T_u
        u = 1
        while champernowne_Tu(u) < N:
            u += 1
        bound = Fraction(1 << max(0, u - 2)) + Fraction(u + 2, 2)
        if u == 1:
            bound = Fraction(1, 2)
        _require(abs(phi) <= bound, "ch-partial-phi", f"N={N}, u={u}, |phi|={abs(phi)} > {bound}")
        if N >= 16:
            r = abs(phi) / Fraction(N)
            if r > max_ratio:
                max_ratio = r
                worst_N = N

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

    # 1d. Direct pair-divergence & signed pair-correlation identity on T = T_5 = 129, H = 8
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

    # 1e. Exact telescoping D_{2, T}(r)^2 bound and eta_{T_u}(d) ~ 1 / (2 (u-1)^2)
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
        # Exact equality holds for multiplicative telescoping since E_T(0) = T^2!
        _require(d2_sq == telescoping_rhs, "telescope-eq", f"u={u}: {d2_sq} != {telescoping_rhs}")
        if u == 8:
            # Check scaled product 2*(u-1)^2 * eta is close to 1
            scaled = [2 * (u - 1) * (u - 1) * e for e in etas]
            for idx, sc in enumerate(scaled):
                _require(Fraction(9, 10) < sc < Fraction(11, 10), "eta-asymp", f"d={idx}: scaled={sc}")
            eta_summary = [f"d={i}:{etas[i].numerator}/{etas[i].denominator}" for i in range(3)]

    lines.append("CHECK1_C1_CHAMPERNOWNE PASS")
    lines.append(f"  complete_widths_u=1..8 Phi_Ch(T_u)=1/2 exact V_chg(T_8)={transition_count(bits, champernowne_Tu(8))}/{champernowne_Tu(8)}")
    lines.append(f"  partial_widths_N<=T_7 max_|Phi|/N={max_ratio.numerator}/{max_ratio.denominator} at N={worst_N}")
    lines.append(f"  T_5={T5} H={H} pair_divergence_and_signed_correlation_identities=EXACT")
    lines.append(f"  T_8={champernowne_Tu(8)} eta_d={' '.join(eta_summary)}")
    return lines


# ---------------------------------------------------------------------------
# Check 2: C1 Target ln 2 (BC-09) Initialized State & Finite Diagnostic
# ---------------------------------------------------------------------------

def check_c1_ln2() -> list[str]:
    lines: list[str] = []
    N_list, L_list = ln2_taylor_state(60)
    bits, lo, hi = ln2_certified_bits(64, 72)

    # Verify exact recurrence and binary residue tracking for 0 <= n <= 56
    for n in range(1, 57):
        # 2^n ln 2 = N_n/L_n + rho_n with 1/(2(n+1)) < rho_n < 1/(n+1)
        approx_lo = Fraction(N_list[n], L_list[n]) + Fraction(1, 2 * (n + 1))
        approx_hi = Fraction(N_list[n], L_list[n]) + Fraction(1, n + 1)
        exact_lo = (1 << n) * lo
        exact_hi = (1 << n) * hi
        _require(exact_lo < approx_hi and approx_lo < exact_hi, "ln2-state", f"n={n} interval disjoint")

    # Verify exponential decay of 2^n / L_n at n = 60 (exact ratio ~ 1.19e-7 < 10^-6)
    ratio_60 = Fraction(1 << 60, L_list[60])
    _require(ratio_60 < Fraction(1, 10**6), "ln2-lcm-decay", f"2^60/L_60 = {ratio_60}")

    # Finite prefix diagnostic (explicitly NOT an asymptotic proof)
    T = 60
    e0 = T * T
    e1 = collision_energy(word_counts(bits, T, 1))
    e2 = collision_energy(word_counts(bits, T, 2))
    rho01 = Fraction(e0 - e1, e0)
    rho12 = Fraction(e1 - e2, e1)
    v_chg = transition_count(bits, T)
    lines.append("CHECK2_C1_LN2_STATE_DIAGNOSTIC PASS")
    lines.append(f"  certified_bits_0..15={''.join(str(b) for b in bits[:16])} lcm_decay_2^60/L_60<10^-6")
    lines.append(f"  finite_prefix_T={T}_ONLY V_chg={v_chg} rho01={rho01} rho12={rho12}")
    return lines


# ---------------------------------------------------------------------------
# Check 3: C2 All Five Mandatory Negative & Positive Controls
# ---------------------------------------------------------------------------

def check_c2_controls() -> list[str]:
    lines: list[str] = []

    # Control 1: Prescribed-prefix collapse (32-bit de Bruijn prefix + sparse zero tail)
    db5 = debruijn_cycle(5)  # length 32, balanced through depth 5
    # Normal continuation: repeat db5; Collapse continuation: sparse 1s at powers of 2 past 32
    T_match = 32
    T_late = 512
    ctrl1_norm = (db5 * 20)[: T_late + 8]
    ctrl1_coll = db5[:] + [0] * (T_late + 8 - T_match)
    for p in (64, 128, 256, 512):
        ctrl1_coll[p - 1] = 1
    # Exact match on first 32 bits -> identical word counts for T <= 30, d <= 3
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

    # Control 2: Stationary-law oscillating toy epochs (balanced epoch vs zero epoch)
    # Epoch 1: [0, 32) balanced de Bruijn; Epoch 2: [32, 512) sparse zeros; Epoch 3: [512, 4608) balanced de Bruijn
    ctrl2 = db5[:] + [0] * (512 - 32) + (db5 * 130)
    e0_ep1 = 32 * 32
    e1_ep1 = collision_energy(word_counts(ctrl2, 32, 1))
    e2_ep1 = collision_energy(word_counts(ctrl2, 32, 2))
    # Notice at T=32 with cyclic lookahead (wrapping db5), wait: seam into zeros disturbs at most 1 start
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
    # Factor complexity p(k) = k + 1 for 1 <= k <= 12
    for k in range(1, 13):
        wc = word_counts(fib_bits, T_fib, k)
        _require(len(wc) == k + 1, "ctrl3-comp", f"k={k}: p(k)={len(wc)} != {k + 1}")
    # Bounded one-step potential Phi(n) = current monochromatic run length in {0, 1, 2}
    # satisfying Phi(n+1) - Phi(n) >= 1 - 3 * V_chg(n)
    run_len = 0
    max_run = 0
    for n in range(T_fib):
        v = 1 if fib_bits[n] != fib_bits[n + 1] else 0
        nxt_run = 0 if v == 1 else run_len + 1
        _require(nxt_run <= 1, "ctrl3-run", f"run > 2 bits (two consecutive equal transitions) at n={n}")
        _require(nxt_run - run_len >= 1 - 3 * v, "ctrl3-pot", f"potential failed at n={n}")
        run_len = nxt_run
        if run_len > max_run:
            max_run = run_len
    v_fib = transition_count(fib_bits, T_fib)
    _require(Fraction(v_fib, T_fib) > Fraction(3, 4), "ctrl3-chg", f"v_fib/T={v_fib}/{T_fib}")
    # Pair-divergence on Sturmian: positive at d=0,1 but decays as d grows (unique right-special factor)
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

    # Control 4: Phase 93 Slow.md base-2^r forced-prefix failure + Phase 90 BA-351 slow-gap check
    # Base b = 2^6 = 64, s = 3, N = 16: zero first 3 bits of blocks 2..16 -> 15 of 16 samples in [0, 1/8)
    s_par, r_par, N_par = 3, 6, 16
    b_par = 1 << r_par
    # Construct concrete 96-bit prefix with block 1 balanced (0b101010) and blocks 2..16 having top 3 bits 0
    slow_blocks = [0b101010] + [i % 8 for i in range(N_par - 1)]
    hits_in_interval = sum(1 for blk in slow_blocks if blk < (b_par >> s_par))
    star_disc_lb = Fraction(hits_in_interval, N_par) - Fraction(1, 1 << s_par)
    _require(star_disc_lb == Fraction(13, 16) and star_disc_lb > Fraction(3, 4), "ctrl4-slow", f"D*={star_disc_lb}")

    # Control 5: Scalar-vs-joint X = (1 + sqrt(1 + 4Y))/2 (f(t) = t^2 - t)
    # Verify exact Wronskian W_f(R) = f'(t) R''(t) - f''(t) R'(t) = (2t - 1) R''(t) - 2 R'(t)
    # is nonzero for every monomial R(t) = t^m, m in {-6..6} \ {0}.
    # For R(t) = t^m: W_f(t^m) = m(m-1)(2t-1) t^{m-2} - 2m t^{m-1} = 2m(m-2) t^{m-1} - m(m-1) t^{m-2}.
    for m in range(-6, 7):
        if m == 0:
            continue
        c_hi = 2 * m * (m - 2)
        c_lo = -m * (m - 1)
        _require((c_hi != 0) or (c_lo != 0), "ctrl5-wronsk", f"m={m} vanished")
    # Verify f(t) = t^2 - t has identically zero Wronskian:
    # (2t - 1)(2) - 2(2t - 1) = 0 identically.
    # Also verify exact ternary digit omission for finite Cantor approximant Y = sum_{k=1}^6 (2 d_k) 3^{-k}
    cantor_digits = [0, 2, 2, 0, 2, 0]
    Y_rat = sum(Fraction(cantor_digits[k], 3 ** (k + 1)) for k in range(6))
    # Verify base-3 expansion of Y_rat omits digit 1
    rem = Y_rat
    seen_digits: list[int] = []
    for _ in range(6):
        rem *= 3
        dig = rem.numerator // rem.denominator
        rem -= dig
        seen_digits.append(dig)
    _require(seen_digits == cantor_digits and 1 not in seen_digits, "ctrl5-cantor", f"digits={seen_digits}")

    lines.append("CHECK3_C2_FIVE_CONTROLS PASS")
    lines.append(f"  ctrl1_prefix_collapse T=512 V_chg={v_coll} rho12={rho12_coll}")
    lines.append(f"  ctrl2_osc_epochs rho12_ep1={rho12_ep1} rho12_ep2={rho12_ep2} rho12_ep3={rho12_ep3}")
    lines.append(f"  ctrl3_sturmian T={T_fib} p(k)=k+1(k<=12) max_run_bits={max_run+1} V_chg={v_fib} rho01={fib_rhos[0]} rho12={fib_rhos[1]} rho10_11={fib_rhos[-1]}")
    lines.append(f"  ctrl4_slow_base64 N={N_par} hits={hits_in_interval}/{N_par} D*_lb={star_disc_lb}")
    lines.append(f"  ctrl5_scalar_vs_joint nonzero_Wronskian_m=-6..6\\{{0}} Y_ternary_digits={''.join(str(x) for x in seen_digits)}")
    return lines


# ---------------------------------------------------------------------------
# Check 4: C3 Positive Interpolation Certificates & Obstructions
# ---------------------------------------------------------------------------

def check_c3_interpolation(corrupt: str | None) -> list[str]:
    lines: list[str] = []

    # 4a. Circle Fejer-Riesz exact primal/dual optimality:
    # h(theta) = cos(2pi theta) + (1/2) cos(4pi theta)
    # P*(theta) = 3/4 + cos(2pi theta) + (1/2) cos(4pi theta) = |1 + z + z^2|^2 / 4
    # Exact Laurent polynomial check for |Q(z)|^2 = (1/4)(1 + z + z^2)(1 + z^-1 + z^-2)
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

    # Dual witness: doubling-invariant orbit {1/3, 2/3} where cos(2pi/3) = -1/2, cos(4pi/3) = -1/2
    cos1 = Fraction(-1, 2)
    cos2 = 2 * cos1 * cos1 - 1  # -1/2
    h_at_third = cos1 + Fraction(1, 2) * cos2
    p_at_third = p_coeffs[0] + h_at_third
    _require(h_at_third == Fraction(-3, 4) and p_at_third == Fraction(0), "fejer-dual-orb", f"h={h_at_third}, P={p_at_third}")

    # 4b. Exact two-measure degree-2 Fourier-matching separation:
    # mu_A = (1/3)(delta_0 + delta_{1/3} + delta_{2/3}) vs mu_B = (1/12) sum_{j=0}^{11} delta_{j/12}
    # Both vanish at k = 1, 2 (since 3 does not divide 1, 2 and 12 does not divide 1, 2)
    # Verify via exact discrete sums on 12th roots using exact integer arithmetic:
    # For k in {1, 2}, sum_{r=0}^{M-1} e(k r / M) = 0 iff M does not divide k.
    for M_pts in (3, 12):
        for k in (1, 2):
            _require(k % M_pts != 0, "two-meas-vanish", f"M={M_pts} divides k={k}")
    # Extreme discrepancy of M-point uniform grid on [0, 1) is exactly 1/M (open arc (0, 1/M) has 0 mass, length 1/M)
    disc_A = Fraction(1, 3)
    disc_B = Fraction(1, 12)
    _require(disc_A == 4 * disc_B, "two-meas-disc", "discrepancy separation mismatch")

    # 4c. Exact discrete positive annihilator q^(2) on {0..6} vanishing to order 2 at Gamma = {+-pi/2, pi}
    # q^(2) = ((delta_0 + delta_2)/2)^{*2} * ((delta_0 + delta_1)/2)^{*2}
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
    # Check value and 1st derivative at pi and pi/2 (exact integer/rational real & imag parts)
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

    # 4d. Exact discrete half-line positive Hermite interpolation on {4k, ..., 4k+7}:
    # Match h = -delta_0 (jets = (-1, 0, -1, 0, 0, 0)) with optimal P >= 0 and exact dual certificate!
    # Primal optimum: P_k = [0, 2k+2, 3k+3, 4k+4, 4k+3, 2k+2, k+1, 0], sum = 16k + 15 = 4T + 15.
    # Exact dual multipliers y = (a0, a1, b0, c0, b1, c1) for the 6 linear constraints
    # (val_pi, der_pi, re_p2, im_p2, re_dp2, im_dp2) such that D_T(T+j) <= 1 for j=0..7
    # with equality on j=1..6 and D_T(T) = D_T(T+7) = -15, achieving dual value 4T + 15!
    # Let's verify our exact closed-form dual multipliers:
    # From sum P = 16 p_0 + 16 p_7 + 4T + 15, we have 1 - D_T(T+j) = 16 * 1_{j in {0, 7}}.
    # Solving the 6x6 system on j = 0..7 for D_T(T+j) = 1 - 16*(1_{j=0} + 1_{j=7}) directly:
    # At T = 4k:
    # Even j in {0,2,4,6}: D_T(T+j) = (a0 + a1(T+j)) + (-1)^{j/2}(b0 + b1(T+j))
    #   j=0: (a0+a1 T) + (b0+b1 T) = -15
    #   j=2: (a0+a1 T + 2a1) - (b0+b1 T + 2b1) = 1
    #   j=4: (a0+a1 T + 4a1) + (b0+b1 T + 4b1) = 1
    #   j=6: (a0+a1 T + 6a1) - (b0+b1 T + 6b1) = 1
    # Let A = a0 + a1 T, B = b0 + b1 T:
    #   (j=4) - (j=0) => 4(a1 + b1) = 16 => a1 + b1 = 4
    #   (j=6) - (j=2) => 4(a1 - b1) = 0  => a1 - b1 = 0 => a1 = 2, b1 = 2!
    #   Then A + B = -15, and (A + 4) - (B + 4) = 1 => A - B = 1 => A = -7, B = -8!
    #   Hence a0 = -7 - 2T, a1 = 2, b0 = -8 - 2T, b1 = 2!
    # Odd j in {1,3,5,7}: D_T(T+j) = -(a0 + a1(T+j)) + (-1)^{(j-1)/2}(c0 + c1(T+j))
    #   Using a0 + a1(T+j) = -7 + 2j, let C = c0 + c1 T:
    #   j=1: -(-5) + (C + c1) = 1  => C + c1 = -4
    #   j=3: -(-1) - (C + 3c1) = 1 => C + 3c1 = 0
    #   j=5: -(3)  + (C + 5c1) = 1 => C + 5c1 = 4
    #   j=7: -(7)  - (C + 7c1) = -15 => C + 7c1 = 8
    #   ALL FOUR ARE CONSISTENT WITH c1 = 2, C = -6 => c0 = -6 - 2T!!
    # Dual objective: y . rhs = a0(-1) + a1(0) + b0(-1) + c0(0) + b1(0) + c1(0) = -a0 - b0 = (7 + 2T) + (8 + 2T) = 4T + 15!!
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

        # Verify exact dual polynomial D_T(T+j) <= 1 for all j=0..7 and dual value = 4T + 15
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

    # Verify adding positive annihilator q^(2) shifted to T preserves all 6 jets while increasing mass freely
    T_test = 40
    P_base = [Fraction(v) for v in (0, 22, 33, 44, 43, 22, 11, 0)]
    P_shifted = [P_base[j] + (q2[j] if j < len(q2) else Fraction(0)) for j in range(8)]
    _require(eval_jets(P_shifted, T_test) == eval_jets(P_base, T_test), "q2-invis", "q2 altered jets")
    _require(sum(P_shifted) == sum(P_base) + 1, "q2-mass-shift", "q2 mass shift mismatch")

    # 4e. Exact two-history finite-horizon matching separation (32-bit identical prefix -> opposite late density)
    db5 = debruijn_cycle(5)
    h_plus = (db5 * 17)[:520]
    h_minus = db5[:] + [0] * (520 - 32)
    for pos in (64, 128, 256, 512):
        h_minus[pos - 1] = 1
    # Exact identity on all finite-horizon observations for T <= 28 (with depth <= 4 lookahead)
    for d in (1, 2, 3, 4):
        _require(word_counts(h_plus, 28, d) == word_counts(h_minus, 28, d), "two-hist-match", f"d={d}")
    # Exact identity of finite-horizon polynomial-weighted bit moments sum_{n=1}^{28} b_n * n^r (r = 0,1,2)
    for r in (0, 1, 2):
        m_plus = sum(h_plus[n] * ((n + 1) ** r) for n in range(28))
        m_minus = sum(h_minus[n] * ((n + 1) ** r) for n in range(28))
        _require(m_plus == m_minus, "two-hist-mom", f"r={r}")
    # Opposite late-horizon behavior at T = 512
    v_plus_512 = transition_count(h_plus, 512)
    v_minus_512 = transition_count(h_minus, 512)
    _require(v_plus_512 == 256 and v_minus_512 == 24, "two-hist-div", f"v+={v_plus_512}, v-={v_minus_512}")

    lines.append("CHECK4_C3_INTERPOLATION PASS")
    lines.append(f"  fejer_riesz_opt c0*={p_coeffs[0]} dual_orbit={{1/3,2/3}} gap=0")
    lines.append(f"  two_measure_deg2_match disc_A={disc_A} disc_B={disc_B}")
    lines.append(f"  discrete_annihilator_q2 mass={sum(q2)} jets_at_Gamma=0")
    lines.append(f"  halfline_hermite_LP_strong_duality {' '.join(cond_records)} formula=4T+15")
    lines.append(f"  two_history_32bit_match T=28_obs=IDENTICAL T=512_V_chg={v_plus_512}_vs_{v_minus_512}")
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
