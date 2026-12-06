#!/usr/bin/env python3
"""Phase 51 Wave I — Lane W1-F Exact Verifier (S0.3, F1, F2, F3).

Strict zero-float, zero-assert exact arithmetic verifier (int / Fraction only).
Produces deterministic, byte-identical output under `python -B` and `python -B -O`.
"""

import ast
from fractions import Fraction
import hashlib
import math
from pathlib import Path
import sys
import tomllib


def check(cond, msg):
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILURE: {msg}")


# ---------------------------------------------------------------------------
# 0. Exact integer-enclosure digit extractors for classical constants
#    (Returns exact fractional base-b digits d_1..d_N certified via strict
#     interval enclosures [lo, hi] where floor(b^N * lo) == floor(b^N * hi).)
# ---------------------------------------------------------------------------

def exact_isqrt_enclosure(n, scale):
    """Return (lo_int, hi_int) such that lo_int / scale < sqrt(n) < hi_int / scale."""
    target = n * scale * scale
    r = math.isqrt(target)
    check(r * r < target < (r + 1) * (r + 1), f"sqrt({n}) must be irrational")
    return r, r + 1


def digits_from_enclosure(lo_num, hi_num, den, b, n_digits):
    """Extract canonical base-b fractional digits d_1..d_{n_digits} from a strict open
    enclosure (lo_num/den, hi_num/den), certifying zero boundary ambiguity."""
    check(lo_num < hi_num and den > 0, "invalid enclosure")
    # Subtract integer part
    q_lo = lo_num // den
    q_hi = hi_num // den
    check(q_lo == q_hi, "enclosure straddles an integer")
    rem_lo = lo_num - q_lo * den
    rem_hi = hi_num - q_hi * den
    # Scale by b^n_digits
    p = b ** n_digits
    f_lo = (rem_lo * p) // den
    f_hi = (rem_hi * p) // den
    check(f_lo == f_hi, f"enclosure not tight enough for {n_digits} base-{b} digits")
    val = f_lo
    digs = [0] * n_digits
    for i in range(n_digits - 1, -1, -1):
        val, r = divmod(val, b)
        digs[i] = r
    check(val == 0, "digit extraction overflow")
    return digs


def enclose_ln_ratio(p_num, p_den, guard_bits):
    """Exact enclosure for ln(p_num / p_den) using atanh series:
       ln(u) = 2 * sum_{k>=0} z^{2k+1} / (2k+1),  z = (u - 1) / (u + 1).
       Requires 0 < z < 1 (i.e. p_num > p_den > 0).
    """
    check(p_num > p_den > 0, "require p_num > p_den > 0")
    z_num = p_num - p_den
    z_den = p_num + p_den
    # Choose K so that tail 2 * z^{2K+1} / ((2K+1)*(1 - z^2)) < 2^{-guard_bits}
    # Use exact integer arithmetic with denominator 2^{guard_bits + 40}
    extra = guard_bits + 64
    scale = 1 << extra
    z2_num = z_num * z_num
    z2_den = z_den * z_den
    # Accumulate floor and ceil of each term * scale
    lo_sum = 0
    hi_sum = 0
    # term_k = 2 * z_num^{2k+1} / ((2k+1) * z_den^{2k+1})
    p_z_num = z_num
    p_z_den = z_den
    k = 0
    while True:
        denom = (2 * k + 1) * p_z_den
        num_scaled = 2 * p_z_num * scale
        q, r = divmod(num_scaled, denom)
        lo_sum += q
        hi_sum += q + (1 if r else 0)
        # Check tail bound: 2 * (z^{2k+3}) / ((2k+3) * (1 - z^2))
        # = 2 * p_z_num * z2_num / ((2k+3) * p_z_den * (z2_den - z2_num))
        tail_num = 2 * p_z_num * z2_num * scale
        tail_den = (2 * k + 3) * p_z_den * (z2_den - z2_num)
        if tail_num < tail_den:
            hi_sum += 1
            break
        p_z_num *= z2_num
        p_z_den *= z2_den
        k += 1
    check(hi_sum - lo_sum < (1 << 50), "ln enclosure precision loss")
    return lo_sum, hi_sum, scale


def enclose_atan_inv(m, scale):
    """Exact enclosure for arctan(1/m) * scale (integer m >= 2) via alternating series."""
    lo_sum = 0
    hi_sum = 0
    m2 = m * m
    p_m = m
    k = 0
    while True:
        denom = (2 * k + 1) * p_m
        q, r = divmod(scale, denom)
        if k % 2 == 0:
            # + term
            lo_sum += q
            hi_sum += q + (1 if r else 0)
        else:
            # - term
            lo_sum -= q + (1 if r else 0)
            hi_sum -= q
        if scale < denom:
            # Alternating series remainder has sign of next term and abs < this term (<= 1/scale)
            if k % 2 == 0:
                lo_sum -= 1
            else:
                hi_sum += 1
            break
        p_m *= m2
        k += 1
    return lo_sum, hi_sum


def enclose_pi(guard_bits):
    """Exact Machin enclosure: pi = 16*atan(1/5) - 4*atan(1/239)."""
    scale = 1 << (guard_bits + 64)
    a_lo, a_hi = enclose_atan_inv(5, scale)
    b_lo, b_hi = enclose_atan_inv(239, scale)
    lo = 16 * a_lo - 4 * b_hi
    hi = 16 * a_hi - 4 * b_lo
    return lo, hi, scale


def enclose_e(guard_bits):
    """Exact factorial enclosure for e = sum_{k>=0} 1/k!."""
    scale = 1 << (guard_bits + 64)
    lo_sum = 0
    hi_sum = 0
    fact = 1
    k = 0
    while True:
        q, r = divmod(scale, fact)
        lo_sum += q
        hi_sum += q + (1 if r else 0)
        # Tail sum_{j>k} 1/j! < 1/(k! * k) for k >= 1
        if k >= 2 and scale < fact * k:
            hi_sum += 1
            break
        k += 1
        fact *= k
    return lo_sum, hi_sum, scale


def scale_enclosure_affine(lo, hi, den, m, r_num, r_den):
    """Exact enclosure for m * x + r_num / r_den from (lo/den, hi/den)."""
    if m >= 0:
        n_lo = m * lo * r_den + r_num * den
        n_hi = m * hi * r_den + r_num * den
    else:
        n_lo = m * hi * r_den + r_num * den
        n_hi = m * lo * r_den + r_num * den
    return n_lo, n_hi, den * r_den


# ---------------------------------------------------------------------------
# 1. S0.3 Registry, Barrier, and Benchmark Audit
# ---------------------------------------------------------------------------

def audit_s03_registry():
    root = Path(__file__).resolve().parent.parent
    gf_data = tomllib.loads(root.joinpath("docs", "registry", "GF.toml").read_text(encoding="utf-8"))
    gf_map = {r["id"]: r for r in gf_data["result"]}

    requested_gf = (
        [197, 245, 258, 275]
        + list(range(283, 287))
        + list(range(300, 318))
        + [322]
        + list(range(347, 360))
        + [364, 365]
        + list(range(404, 422))
        + [447]
        + list(range(454, 457))
        + list(range(461, 466))
    )
    status_counts = {}
    lean_decl_total = 0
    for idx in requested_gf:
        gid = f"GF-{idx}"
        check(gid in gf_map, f"Missing requested registry entry {gid}")
        rec = gf_map[gid]
        st = rec["status"]
        status_counts[st] = status_counts.get(st, 0) + 1
        lean_decl_total += len(rec.get("lean", []))

    barriers_data = tomllib.loads(root.joinpath("docs", "atlas", "barriers.toml").read_text(encoding="utf-8"))
    ba_map = {r["id"]: r for r in barriers_data["barrier"]}
    req_ba = ["BA-219", "BA-221", "BA-226", "BA-227", "BA-228", "BA-229", "BA-230"]
    for bid in req_ba:
        check(bid in ba_map, f"Missing barrier {bid}")

    cc_data = tomllib.loads(root.joinpath("docs", "benchmarks", "classical-constants.toml").read_text(encoding="utf-8"))
    cc_map = {c["id"]: c for c in cc_data["constant"]}
    check(len(cc_map) == 50, "Expected 50 permanent classical benchmarks")
    for cid in ["BC-01", "BC-03", "BC-04", "BC-08", "BC-09", "BC-10", "BC-16"]:
        check(cid in cc_map, f"Missing benchmark {cid}")
        check(cc_map[cid]["full_normality"] == "open", f"{cid} expected open")

    return {
        "gf_total_in_repo": len(gf_map),
        "gf_audited": len(requested_gf),
        "gf_status_counts": dict(sorted(status_counts.items())),
        "gf_audited_lean_decls": lean_decl_total,
        "barriers_total": len(ba_map),
        "barriers_audited": len(req_ba),
    }


# ---------------------------------------------------------------------------
# 2. Theorem F2.1: Universal Exact Additive-Multiplicative Digit-Partition Law
# ---------------------------------------------------------------------------

def verify_f21_partition_law(enclosures):
    """Verify:
       (A) Exact algebraic bijection on rational non-grid sample points across bases 2..7, 10.
       (B) Exact prefix identity on all 5 principal constants (sqrt2, phi, ln2, pi, e)
           in bases 3 (N=160), 4 (N=140), and 10 (N=70), plus named algebraic/log identities.
    """
    # (A) Exact rational grid test: pick u = a / p with prime p > b*(b-1) so no boundary hits
    grid_checks = 0
    for b in (2, 3, 4, 5, 6, 7, 10):
        p = 1009  # prime coprime to b and b-1
        for a in range(1, 200):
            u = Fraction(a, p)
            e = int((b * ((b - 1) * u % 1)).__floor__())
            digs = [int((b * ((u + Fraction(k, b - 1)) % 1)).__floor__()) for k in range(b - 1)]
            check(len(set(digs)) == b - 1, f"F2.1 digits not distinct for b={b}, u={u}")
            missing = set(range(b)) - set(digs)
            check(missing == {b - 1 - e}, f"F2.1 missing digit mismatch for b={b}, u={u}")
            grid_checks += 1

    # (B) Exact classical-constant prefix verification
    classical_checks = 0
    identity_checks = 0
    for name in ("sqrt2", "phi", "ln2", "pi", "e"):
        lo, hi, den = enclosures[name]
        for b, n_dig in ((3, 160), (4, 140), (10, 70)):
            trans_digs = []
            for k in range(b - 1):
                t_lo, t_hi, t_den = scale_enclosure_affine(lo, hi, den, 1, k, b - 1)
                trans_digs.append(digits_from_enclosure(t_lo, t_hi, t_den, b, n_dig))
            m_lo, m_hi, m_den = scale_enclosure_affine(lo, hi, den, b - 1, 0, 1)
            mult_digs = digits_from_enclosure(m_lo, m_hi, m_den, b, n_dig)
            neg_lo, neg_hi, neg_den = scale_enclosure_affine(lo, hi, den, -(b - 1), 0, 1)
            neg_digs = digits_from_enclosure(neg_lo, neg_hi, neg_den, b, n_dig)

            for pos in range(n_dig):
                row = [trans_digs[k][pos] for k in range(b - 1)]
                check(len(set(row)) == b - 1, f"F2.1 classical distinctness failed {name} b={b} pos={pos}")
                miss = (set(range(b)) - set(row)).pop()
                check(miss == b - 1 - mult_digs[pos], f"F2.1 classical missing mismatch {name}")
                check(neg_digs[pos] == b - 1 - mult_digs[pos], f"F2.1 reflection mismatch {name}")
                classical_checks += 1

            for d in range(b):
                lhs1 = sum(td.count(d) for td in trans_digs) + mult_digs.count(b - 1 - d)
                lhs2 = sum(td.count(d) for td in trans_digs) + neg_digs.count(d)
                check(lhs1 == n_dig and lhs2 == n_dig, f"F2.1 count sum failed {name} b={b} d={d}")
                identity_checks += 1

    # Named algebraic / logarithmic fractional-part equalities checked directly by enclosures
    # ({phi^-2} = {2 - phi} = {-phi} and {phi^-4} = {5 - 3*phi} = {-3*phi} are exact algebraic identities):
    # {sqrt(5)} == {2*phi}, {ln 4} == {2*ln 2}, {ln 8} == {3*ln 2}
    s5_lo, s5_hi, s5_den = enclosures["sqrt5"]
    ph_lo, ph_hi, ph_den = enclosures["phi"]
    p2_lo, p2_hi, p2_den = scale_enclosure_affine(ph_lo, ph_hi, ph_den, 2, 0, 1)
    for b, n_dig in ((3, 160), (4, 140), (10, 70)):
        check(
            digits_from_enclosure(s5_lo, s5_hi, s5_den, b, n_dig)
            == digits_from_enclosure(p2_lo, p2_hi, p2_den, b, n_dig),
            f"{{sqrt(5)}} != {{2*phi}} in base {b}",
        )
    ln2_lo, ln2_hi, ln2_den = enclosures["ln2"]
    ln4_lo, ln4_hi, ln4_den = enclosures["ln4"]
    ln8_lo, ln8_hi, ln8_den = enclosures["ln8"]
    t2_lo, t2_hi, t2_den = scale_enclosure_affine(ln2_lo, ln2_hi, ln2_den, 2, 0, 1)
    t3_lo, t3_hi, t3_den = scale_enclosure_affine(ln2_lo, ln2_hi, ln2_den, 3, 0, 1)
    for b, n_dig in ((3, 140), (4, 120), (10, 60)):
        check(
            digits_from_enclosure(ln4_lo, ln4_hi, ln4_den, b, n_dig)
            == digits_from_enclosure(t2_lo, t2_hi, t2_den, b, n_dig),
            f"ln 4 != 2 ln 2 in base {b}",
        )
        check(
            digits_from_enclosure(ln8_lo, ln8_hi, ln8_den, b, n_dig)
            == digits_from_enclosure(t3_lo, t3_hi, t3_den, b, n_dig),
            f"ln 8 != 3 ln 2 in base {b}",
        )

    return {
        "grid_checks": grid_checks,
        "classical_position_checks": classical_checks,
        "classical_count_identities": identity_checks,
    }


# ---------------------------------------------------------------------------
# 3. Theorem F2.2: Exact Interval-Refinement Multi-Multiplier Carry Automaton
# ---------------------------------------------------------------------------

def tarjan_sccs(n, adj):
    """Iterative Tarjan SCC decomposition (returns components in reverse topological order)."""
    index = [-1] * n
    lowlink = [0] * n
    on_stack = [False] * n
    stack = []
    sccs = []
    idx = 0
    for start in range(n):
        if index[start] != -1:
            continue
        call = [(start, 0)]
        index[start] = lowlink[start] = idx
        idx += 1
        stack.append(start)
        on_stack[start] = True
        while call:
            v, ei = call[-1]
            if ei < len(adj[v]):
                call[-1] = (v, ei + 1)
                w = adj[v][ei][0]
                if index[w] == -1:
                    index[w] = lowlink[w] = idx
                    idx += 1
                    stack.append(w)
                    on_stack[w] = True
                    call.append((w, 0))
                elif on_stack[w]:
                    if index[w] < lowlink[v]:
                        lowlink[v] = index[w]
            else:
                call.pop()
                if call:
                    pv = call[-1][0]
                    if lowlink[v] < lowlink[pv]:
                        lowlink[pv] = lowlink[v]
                if lowlink[v] == index[v]:
                    comp = []
                    while True:
                        w = stack.pop()
                        on_stack[w] = False
                        comp.append(w)
                        if w == v:
                            break
                    sccs.append(comp)
    return sccs


def certify_interval_automaton(b, maps, forbidden_list):
    """Exact geometric interval-refinement carry automaton for simultaneous eventual avoidance.
    maps = list of (m_i, r_i) with m_i nonzero int and r_i Fraction in [0, 1).
    Always assumes x's own digits are constrained by any (1, 0) / (-1, 0) entries.
    Returns exact certification dict including branching flag, cyclic SCCs, max_cycle,
    and (when max_cycle <= 1 and not branching) exact T_max (max digit transitions on any path).
    """
    norm_maps = []
    for (m, r), forb in zip(maps, forbidden_list):
        r = Fraction(r) % 1
        if m > 0:
            norm_maps.append((m, r, set(range(b)) - set(forb)))
        else:
            norm_maps.append((-m, (-r) % 1, set(range(b)) - {b - 1 - f for f in forb}))

    # Forward orbit of phase vector rho
    init_rho = tuple(r for (_, r, _) in norm_maps)
    phases = []
    phase_idx = {}
    cur = init_rho
    while cur not in phase_idx:
        phase_idx[cur] = len(phases)
        phases.append(cur)
        cur = tuple((b * x) % 1 for x in cur)
    phase_next = [phase_idx[tuple((b * x) % 1 for x in p)] for p in phases]

    # Build elementary interval states per phase
    states = []
    phase_states = []
    for p_i, rho in enumerate(phases):
        cuts = {Fraction(0), Fraction(1)}
        for (m, _, _), rh in zip(norm_maps, rho):
            for a in range(0, m + 2):
                u = (Fraction(a) - rh) * Fraction(1, m)
                if 0 < u < 1:
                    cuts.add(u)
        cuts = sorted(cuts)
        p_st = []
        for lo, hi in zip(cuts[:-1], cuts[1:]):
            mid = (lo + hi) * Fraction(1, 2)
            car = tuple(int((m * mid + rh).__floor__()) for (m, _, _), rh in zip(norm_maps, rho))
            sid = len(states)
            states.append((p_i, lo, hi, car))
            p_st.append(sid)
        phase_states.append(p_st)

    n = len(states)
    adj = [[] for _ in range(n)]
    for sid, (p_i, lo, hi, car) in enumerate(states):
        p_j = phase_next[p_i]
        rho = phases[p_i]
        g_vec = [int((b * rh).__floor__()) for rh in rho]
        for dig in range(b):
            u_lo = b * lo - dig
            u_hi = b * hi - dig
            if u_hi <= 0 or u_lo >= 1:
                continue
            for tid in phase_states[p_j]:
                _, lo2, hi2, car2 = states[tid]
                if hi2 <= u_lo or lo2 >= u_hi:
                    continue
                ok = True
                for (m, _, al), c_cur, c_nxt, g_i in zip(norm_maps, car, car2, g_vec):
                    e = m * dig + g_i + c_nxt - b * c_cur
                    if e not in al:
                        ok = False
                        break
                if ok:
                    adj[sid].append((tid, dig))

    sccs = tarjan_sccs(n, adj)
    branching = False
    max_cyc = 0
    cyclic_info = []
    for comp in sccs:
        cset = set(comp)
        in_edges = [(u, w, dig) for u in comp for (w, dig) in adj[u] if w in cset]
        if in_edges:
            if len(in_edges) > len(comp):
                branching = True
            else:
                max_cyc = max(max_cyc, len(comp))
                nxt_map = {u: (w, dig) for u, w, dig in in_edges}
                cur_v = comp[0]
                digs = []
                for _ in range(len(comp)):
                    cur_v, dg = nxt_map[cur_v]
                    digs.append(dg)
                cyclic_info.append((len(comp), tuple(digs)))

    t_max = None
    if not branching and max_cyc <= 1:
        dp = {}
        for comp in sccs:
            check(len(comp) == 1, "expected singleton SCCs when max_cyc <= 1")
            v = comp[0]
            loop_digs = [dig for (w, dig) in adj[v] if w == v]
            check(len(loop_digs) <= 1, "self-loop multiplicity > 1")
            out_edges = [(w, dig) for (w, dig) in adj[v] if w != v]
            for last_d in [None] + list(range(b)):
                best = 0
                for w, dig in out_edges:
                    tr = (1 if (last_d is not None and dig != last_d) else 0) + dp[(w, dig)]
                    if tr > best:
                        best = tr
                if loop_digs:
                    ld = loop_digs[0]
                    tr0 = 1 if (last_d is not None and ld != last_d) else 0
                    if tr0 > best:
                        best = tr0
                    for w, dig in out_edges:
                        tr1 = tr0 + (1 if dig != ld else 0) + dp[(w, dig)]
                        if tr1 > best:
                            best = tr1
                dp[(v, last_d)] = best
        t_max = max((dp[(v, None)] for v in range(n)), default=0)

    return {
        "states": n,
        "phases": len(phases),
        "branching": branching,
        "max_cycle": max_cyc,
        "t_max": t_max,
        "cycles": sorted(cyclic_info),
    }


def verify_f22_multi_multiplier(enclosures):
    """Certify all headline F2.2 systems and stress-test pointwise transition inequalities."""
    specs = [
        # (tag, b, maps, d, expected_branching, expected_max_cyc, expected_t_max)
        ("b3_d1_1_2", 3, [(1, 0), (2, 0)], 1, False, 1, 0),
        ("b3_d0_1_2", 3, [(1, 0), (2, 0)], 0, False, 1, 1),
        ("b3_d2_1_2", 3, [(1, 0), (2, 0)], 2, False, 1, 1),
        ("b3_d1_1_5", 3, [(1, 0), (5, 0)], 1, False, 2, None),
        ("b3_d0_1_5", 3, [(1, 0), (5, 0)], 0, False, 1, 2),
        ("b4_d1_1_2", 4, [(1, 0), (2, 0)], 1, False, 1, 2),
        ("b4_d2_1_2", 4, [(1, 0), (2, 0)], 2, False, 1, 2),
        ("b4_d0_1_2_branch_control", 4, [(1, 0), (2, 0)], 0, True, 0, None),
        ("b4_d0_1_m1_2", 4, [(1, 0), (-1, 0), (2, 0)], 0, False, 1, 1),
        ("b4_d3_1_m1_2", 4, [(1, 0), (-1, 0), (2, 0)], 3, False, 1, 1),
        ("b4_d0_1_2_m2", 4, [(1, 0), (2, 0), (-2, 0)], 0, False, 1, 2),
        ("b4_d0_1_m1_3", 4, [(1, 0), (-1, 0), (3, 0)], 0, False, 1, 1),
        ("b4_d0_pos_1_5_7", 4, [(1, 0), (5, 0), (7, 0)], 0, False, 1, 3),
        ("b4_d0_pos_1_2_3_6", 4, [(1, 0), (2, 0), (3, 0), (6, 0)], 0, False, 1, 2),
        ("b4_d0_aff_1_2_third", 4, [(1, 0), (2, 0), (1, Fraction(1, 3))], 0, False, 1, 1),
        ("b4_d0_trans_thirds", 4, [(1, 0), (1, Fraction(1, 3)), (1, Fraction(2, 3))], 0, False, 1, 0),
        ("b5_d0_1_2_3_4", 5, [(1, 0), (2, 0), (3, 0), (4, 0)], 0, False, 2, None),
        ("b5_d1_1_2_4_8", 5, [(1, 0), (2, 0), (4, 0), (8, 0)], 1, False, 1, 2),
        ("b5_d2_1_2_3_4", 5, [(1, 0), (2, 0), (3, 0), (4, 0)], 2, False, 2, None),
        ("b10_d7_signed9", 10, [(m, 0) for m in (1, -1, 2, -2, 3, 4, -4, 5, -5)], 7, False, 1, 4),
        ("b10_d2_signed9", 10, [(m, 0) for m in (1, -1, 2, -2, 3, 4, -4, 5, -5)], 2, False, 1, 4),
        ("b10_d4_signed9", 10, [(m, 0) for m in (1, -1, 2, -2, 3, 4, -4, 5, -5)], 4, False, 1, 4),
        ("b10_d5_signed9", 10, [(m, 0) for m in (1, -1, 2, -2, 3, 4, -4, 5, -5)], 5, False, 1, 4),
        ("b10_d1_signed9", 10, [(m, 0) for m in (1, -1, 2, -2, 3, 4, -4, 5, -5)], 1, False, 4, None),
        ("b10_d0_signed9", 10, [(m, 0) for m in (1, -2, 3, -3, 4, 5, -5, 7, -7)], 0, False, 2, None),
        ("b10_d3_signed15", 10, [(m, 0) for m in (1, -1, 2, -2, 3, -3, 4, 5, -5, 8, -8, 11, -11, -12, 13)], 3, False, 6, None),
        ("b10_d7_pos14", 10, [(m, 0) for m in (1, 2, 3, 4, 5, 6, 7, 9, 11, 12, 18, 24, 33, 35)], 7, False, 1, 4),
        ("b10_d3_pos12", 10, [(m, 0) for m in (1, 2, 3, 4, 5, 6, 8, 11, 12, 15, 16, 24)], 3, False, 6, None),
    ]
    certified = {}
    for tag, b, maps, d, exp_br, exp_mc, exp_tm in specs:
        res = certify_interval_automaton(b, maps, [{d}] * len(maps))
        check(res["branching"] == exp_br, f"{tag}: branching={res['branching']} != {exp_br}")
        if not exp_br:
            check(res["max_cycle"] == exp_mc, f"{tag}: max_cycle={res['max_cycle']} != {exp_mc}")
            if exp_tm is not None:
                check(res["t_max"] == exp_tm, f"{tag}: t_max={res['t_max']} != {exp_tm}")
        certified[tag] = {
            "states": res["states"],
            "branching": res["branching"],
            "max_cycle": res["max_cycle"],
            "t_max": res["t_max"],
        }

    # Stress-test pointwise transition inequalities on classical constants + adversarial Cantor truncations
    ineq_checks = 0

    def count_transitions(digs):
        return sum(1 for a, c in zip(digs, digs[1:]) if a != c)

    # 1) Exhaustive test of T_3(N; x) <= 2*C_1(N; x) + C_1(N; 2x) on all 3^7 seven-digit prefixes
    #    approximated by rational (val + 1/5) / 3^7 (irrational-like interior points)
    for val in range(3 ** 7):
        x = Fraction(val, 3 ** 7) + Fraction(1, 5 * (3 ** 7))
        d_x = []
        d_2x = []
        ux = x
        u2x = (2 * x) % 1
        for _ in range(7):
            ux *= 3
            dg = int(ux.__floor__())
            ux -= dg
            d_x.append(dg)
            u2x *= 3
            eg = int(u2x.__floor__())
            u2x -= eg
            d_2x.append(eg)
        tx = count_transitions(d_x)
        c1x = d_x.count(1)
        c12x = d_2x.count(1)
        check(tx <= 2 * c1x + c12x, f"b3 d1 sharp transition bound failed at val={val}")
        ineq_checks += 1

    # 2) Exhaustive test of b=4 d=0 signed triple: T_4(N; x) <= 3*(C_0(x) + C_0(-x) + C_0(2x)) + 1
    #    (from T_max = 1 in F2.2(2)) across all 4^6 interior points (val + 1/7)/4^6 and all prefixes N=2..6,
    #    plus explicit verification of the R1-F-Sol prefix counterexample to 2*K+1 at N=5:
    #    x = (1755 + sqrt(2)/16)/4096 has prefix 12312 (T_4=4, K_0=1 => 4 > 2*1+1, 4 <= 3*1+1).
    for val in range(4 ** 6):
        x = Fraction(val, 4 ** 6) + Fraction(1, 7 * (4 ** 6))
        d_x, d_mx, d_2x = [], [], []
        ux, umx, u2x = x, (1 - x) % 1, (2 * x) % 1
        for _ in range(6):
            ux *= 4
            dg = int(ux.__floor__())
            ux -= dg
            d_x.append(dg)
            umx *= 4
            mg = int(umx.__floor__())
            umx -= mg
            d_mx.append(mg)
            u2x *= 4
            eg = int(u2x.__floor__())
            u2x -= eg
            d_2x.append(eg)
        for plen in range(2, 7):
            tx = count_transitions(d_x[:plen])
            k0 = d_x[:plen].count(0) + d_mx[:plen].count(0) + d_2x[:plen].count(0)
            check(tx <= 3 * k0 + 1, f"b4 d0 signed-triple 3K+1 bound failed at val={val} N={plen}")
        ineq_checks += 1

    # Verify the R1-F-Sol counterexample x = (1755 + sqrt(2)/16)/4096 at N=5 explicitly:
    s2_lo, s2_hi, s2_den = enclosures["sqrt2"]
    cx_lo = 1755 * 16 * s2_den + s2_lo
    cx_hi = 1755 * 16 * s2_den + s2_hi
    cx_den = 4096 * 16 * s2_den
    c_dx = digits_from_enclosure(cx_lo, cx_hi, cx_den, 4, 5)
    c_mx_lo, c_mx_hi, c_mx_den = scale_enclosure_affine(cx_lo, cx_hi, cx_den, -1, 0, 1)
    c_2x_lo, c_2x_hi, c_2x_den = scale_enclosure_affine(cx_lo, cx_hi, cx_den, 2, 0, 1)
    c_dmx = digits_from_enclosure(c_mx_lo, c_mx_hi, c_mx_den, 4, 5)
    c_d2x = digits_from_enclosure(c_2x_lo, c_2x_hi, c_2x_den, 4, 5)
    check(c_dx == [1, 2, 3, 1, 2], f"unexpected counterexample digits {c_dx}")
    check(count_transitions(c_dx) == 4, "expected T_4=4 on counterexample")
    c_k0 = c_dx.count(0) + c_dmx.count(0) + c_d2x.count(0)
    check(c_k0 == 1 and 4 > 2 * c_k0 + 1 and 4 <= 3 * c_k0 + 1, "counterexample bound mismatch")
    ineq_checks += 1

    # 3) Classical constant replay of transition bounds (b=3 d=1, b=4 d=0 pos triple/quad & signed triple, b=10 d=7 signed9)
    for name in ("sqrt2", "phi", "ln2", "pi", "e"):
        lo, hi, den = enclosures[name]
        # b=3 d=1 (1, 2)
        dx3 = digits_from_enclosure(lo, hi, den, 3, 160)
        lo2, hi2, den2 = scale_enclosure_affine(lo, hi, den, 2, 0, 1)
        d2x3 = digits_from_enclosure(lo2, hi2, den2, 3, 160)
        check(count_transitions(dx3) <= 2 * dx3.count(1) + d2x3.count(1), f"classical b3 failed {name}")
        ineq_checks += 1

        # b=4 d=0 (1, 5, 7) with T_max=3 => (3+2)*K + 3 = 5*K + 3
        dx4 = digits_from_enclosure(lo, hi, den, 4, 140)
        k_4_157 = dx4.count(0)
        for m in (5, 7):
            mlo, mhi, mden = scale_enclosure_affine(lo, hi, den, m, 0, 1)
            k_4_157 += digits_from_enclosure(mlo, mhi, mden, 4, 140).count(0)
        check(count_transitions(dx4) <= 5 * k_4_157 + 3, f"classical b4 (1,5,7) failed {name}")
        ineq_checks += 1

        # b=10 d=7 signed9 with T_max=4 => (4+2)*K + 4 = 6*K + 4
        dx10 = digits_from_enclosure(lo, hi, den, 10, 70)
        k_10 = 0
        for m in (1, -1, 2, -2, 3, 4, -4, 5, -5):
            mlo, mhi, mden = scale_enclosure_affine(lo, hi, den, m, 0, 1)
            k_10 += digits_from_enclosure(mlo, mhi, mden, 10, 70).count(7)
        check(count_transitions(dx10) <= 6 * k_10 + 4, f"classical b10 signed9 failed {name}")
        ineq_checks += 1

    return certified, ineq_checks


# ---------------------------------------------------------------------------
# 4. Theorem F2.3: Exact Two-Variable Additive-Subtractive Ternary Automata
# ---------------------------------------------------------------------------

def certify_2var_b3(linear_forms, d_forb):
    """Exact 2D line-arrangement geometric carry automaton in base 3 avoiding d_forb."""
    D = [dig for dig in range(3) if dig != d_forb]
    lines = [(1, 0, 0), (1, 0, 1), (0, 1, 0), (0, 1, 1)]
    for a, c in linear_forms:
        lo = min(0, a) + min(0, c)
        hi = max(0, a) + max(0, c)
        for m in range(lo, hi + 1):
            lines.append((a, c, m))
    pts = set()
    for i in range(len(lines)):
        a1, c1, m1 = lines[i]
        for j in range(i + 1, len(lines)):
            a2, c2, m2 = lines[j]
            det = a1 * c2 - a2 * c1
            if det == 0:
                continue
            u = Fraction(m1 * c2 - m2 * c1, det)
            v = Fraction(a1 * m2 - a2 * m1, det)
            if 0 <= u <= 1 and 0 <= v <= 1:
                pts.add((u, v))
    us = sorted({p[0] for p in pts})
    valid_states = set()
    for u1, u2 in zip(us[:-1], us[1:]):
        um = (u1 + u2) * Fraction(1, 2)
        vs = {Fraction(0), Fraction(1)}
        for a, c in linear_forms:
            if c != 0:
                lo = min(0, a) + min(0, c)
                hi = max(0, a) + max(0, c)
                for m in range(lo, hi + 1):
                    v = (Fraction(m) - a * um) * Fraction(1, c)
                    if 0 < v < 1:
                        vs.add(v)
        vs = sorted(vs)
        for v1, v2 in zip(vs[:-1], vs[1:]):
            vm = (v1 + v2) * Fraction(1, 2)
            st = tuple(int((a * um + c * vm).__floor__()) for (a, c) in linear_forms)
            valid_states.add(st)

    states = sorted(valid_states)
    adj = [[] for _ in states]
    for i, s in enumerate(states):
        for d in D:
            for e in D:
                for j, s2 in enumerate(states):
                    ok = True
                    for (a, c), k1, k2 in zip(linear_forms, s, s2):
                        dig = a * d + c * e + k2 - 3 * k1
                        if dig not in D:
                            ok = False
                            break
                    if ok:
                        adj[i].append((j, (d, e)))

    sccs = tarjan_sccs(len(states), adj)
    cyclic = []
    all_lock_x_or_y = True
    all_lock_x = True
    all_lock_both = True
    for comp in sccs:
        cset = set(comp)
        in_edges = [(u, w, lbl) for u in comp for (w, lbl) in adj[u] if w in cset]
        if not in_edges:
            continue
        d_vals = sorted({lbl[0] for (_, _, lbl) in in_edges})
        e_vals = sorted({lbl[1] for (_, _, lbl) in in_edges})
        x_const = len(d_vals) == 1
        y_const = len(e_vals) == 1
        both_const = len(comp) == 1 and len(in_edges) == 1
        if not (x_const or y_const):
            all_lock_x_or_y = False
        if not x_const:
            all_lock_x = False
        if not both_const:
            all_lock_both = False
        cyclic.append((len(comp), len(in_edges), tuple(d_vals), tuple(e_vals)))

    return {
        "states": len(states),
        "cyclic_count": len(cyclic),
        "lock_x_or_y": all_lock_x_or_y,
        "lock_x_only": all_lock_x,
        "lock_both_const": all_lock_both,
        "cyclic": sorted(cyclic),
    }


def verify_f23_two_variable(enclosures):
    """Certify 2-variable additive-subtractive ternary exclusions and replay on classical pairs."""
    results = {}
    for d in (0, 1, 2):
        r4 = certify_2var_b3([(1, 1), (-1, 1)], d)
        check(r4["states"] == 4, f"2var 4-tuple d={d} expected 4 states")
        check(r4["lock_x_or_y"], f"2var 4-tuple d={d} must lock x or y")
        if d in (0, 2):
            check(r4["lock_x_only"], f"2var 4-tuple d={d} must lock x unconditionally")
        results[f"4tuple_d{d}"] = r4

        r6a = certify_2var_b3([(1, 1), (-1, 1), (2, 1), (1, 2)], d)
        check(r6a["states"] == 12 and r6a["lock_both_const"], f"2var 6-tuple A d={d} must dual-lock")
        results[f"6tupleA_d{d}"] = {
            "states": r6a["states"],
            "cyclic_count": r6a["cyclic_count"],
            "lock_both_const": r6a["lock_both_const"],
        }

        r6b = certify_2var_b3([(1, 1), (-1, 1), (2, -1), (-1, 2)], d)
        check(r6b["states"] == 12 and r6b["lock_both_const"], f"2var 6-tuple B d={d} must dual-lock")
        results[f"6tupleB_d{d}"] = {
            "states": r6b["states"],
            "cyclic_count": r6b["cyclic_count"],
            "lock_both_const": r6b["lock_both_const"],
        }

    # Stress-test the exact block-locking property for d=1 on 64x64 Cantor-pair truncations
    cantor_vals = []
    for mask in range(64):
        num = 0
        for bit in range(6):
            num = 3 * num + (2 if ((mask >> (5 - bit)) & 1) else 0)
        cantor_vals.append(Fraction(num, 3 ** 6) + Fraction(1, 7 * (3 ** 6)))

    block_checks = 0
    for i in range(0, 64, 2):
        x = cantor_vals[i]
        for j in range(1, 64, 2):
            y = cantor_vals[j]
            # Extract 6 ternary digits of x, y, x+y, y-x
            ux, uy, up, um = x, y, (x + y) % 1, (y - x) % 1
            dx, dy, dp, dm = [], [], [], []
            for _ in range(6):
                ux *= 3
                a = int(ux.__floor__())
                ux -= a
                dx.append(a)
                uy *= 3
                c = int(uy.__floor__())
                uy -= c
                dy.append(c)
                up *= 3
                f = int(up.__floor__())
                up -= f
                dp.append(f)
                um *= 3
                g = int(um.__floor__())
                um -= g
                dm.append(g)
            # Check every maximal contiguous avoiding block (where none of dx, dy, dp, dm equals 1)
            start = 0
            while start < 6:
                if 1 in (dx[start], dy[start], dp[start], dm[start]):
                    start += 1
                    continue
                end = start
                while end < 6 and 1 not in (dx[end], dy[end], dp[end], dm[end]):
                    end += 1
                sub_x = dx[start:end]
                sub_y = dy[start:end]
                check(
                    len(set(sub_x)) <= 1 or len(set(sub_y)) <= 1,
                    f"F2.3 d=1 block lock violated: sub_x={sub_x}, sub_y={sub_y}",
                )
                block_checks += 1
                start = end

    # Exact classical pair verification: (ln2, ln3, ln6, ln(3/2)), (sqrt2, sqrt3, ...), (e, pi, pi+e, pi-e)
    classical_pair_checks = 0
    for name_x, name_y in (("ln2", "ln3"), ("sqrt2", "sqrt3"), ("e", "pi")):
        lx, hx, dx_den = enclosures[name_x]
        ly, hy, dy_den = enclosures[name_y]
        # Sum x + y and diff y - x over common denominator
        cd = math.lcm(dx_den, dy_den)
        mx, my = cd // dx_den, cd // dy_den
        sum_lo, sum_hi = lx * mx + ly * my, hx * mx + hy * my
        dif_lo, dif_hi = ly * my - hx * mx, hy * my - lx * mx
        dig_x = digits_from_enclosure(lx, hx, dx_den, 3, 140)
        dig_y = digits_from_enclosure(ly, hy, dy_den, 3, 140)
        dig_p = digits_from_enclosure(sum_lo, sum_hi, cd, 3, 140)
        dig_m = digits_from_enclosure(dif_lo, dif_hi, cd, 3, 140)

        # Verify exact ln6 = ln2 + ln3 and ln(3/2) = ln3 - ln2 match direct atanh enclosures
        if (name_x, name_y) == ("ln2", "ln3"):
            l6, h6, d6 = enclosures["ln6"]
            l32, h32, d32 = enclosures["ln3_2"]
            check(dig_p == digits_from_enclosure(l6, h6, d6, 3, 140), "ln6 != ln2+ln3")
            check(dig_m == digits_from_enclosure(l32, h32, d32, 3, 140), "ln(3/2) != ln3-ln2")

        # Check block lock for d=1 and T_3(x) <= 3*K + 1 for d=0, 2
        start = 0
        while start < 140:
            if 1 in (dig_x[start], dig_y[start], dig_p[start], dig_m[start]):
                start += 1
                continue
            end = start
            while end < 140 and 1 not in (dig_x[end], dig_y[end], dig_p[end], dig_m[end]):
                end += 1
            check(len(set(dig_x[start:end])) <= 1 or len(set(dig_y[start:end])) <= 1, "classical F2.3 lock fail")
            classical_pair_checks += 1
            start = end

        tx = sum(1 for a, c in zip(dig_x, dig_x[1:]) if a != c)
        for d in (0, 2):
            k_sum = dig_x.count(d) + dig_y.count(d) + dig_p.count(d) + dig_m.count(d)
            check(tx <= 3 * k_sum + 1, f"classical F2.3 d={d} bound fail for {name_x},{name_y}")
            classical_pair_checks += 1

    return results, block_checks, classical_pair_checks


# ---------------------------------------------------------------------------
# 5. F3 Countermodel Elimination Checks (BA-219, BA-221, BA-229, BA-230)
# ---------------------------------------------------------------------------

def verify_f3_countermodels(enclosures):
    # (1) BA-219 witness in {1,2}_4^8: verify 2*y hits base-4 digit 0 at every `21` transition!
    ba219_hits_verified = 0
    for mask in range(1, 255):  # exclude constant all-1 and all-2
        num = 0
        digs = []
        for bit in range(8):
            dg = 1 + ((mask >> (7 - bit)) & 1)
            digs.append(dg)
            num = 4 * num + dg
        y = Fraction(num, 4 ** 8) + Fraction(1, 3 * (4 ** 8))  # tail 111... in {1,2}
        u2 = (2 * y) % 1
        d2 = []
        for _ in range(8):
            u2 *= 4
            eg = int(u2.__floor__())
            u2 -= eg
            d2.append(eg)
        down_trans = sum(1 for a, c in zip(digs, digs[1:]) if a == 2 and c == 1)
        check(d2.count(0) >= down_trans, f"BA-219 2y forced zero failed at mask={mask}")
        ba219_hits_verified += 1

    # (2) BA-221 Taylor-Legendre cross-defect check:
    #     Exact Legendre integral I_m = int_0^1 (x(1-x))^m / (1+x)^{m+1} dx = U_m * ln 2 - V_m > 0,
    #     where U_m = P_m(3) and V_m satisfy the exact recurrence:
    #     m * U_m = (6m - 3) * U_{m-1} - (m - 1) * U_{m-2}  (U_0 = 1, U_1 = 3),
    #     m * V_m = (6m - 3) * V_{m-1} - (m - 1) * V_{m-2}  (V_0 = 0, V_1 = 2).
    #     Then z_m = V_m / U_m obeys 0 < ln 2 - z_m < 1 / U_m^2, while a nonzero rational shift q
    #     creates the exact anchored defect U_m * ((ln 2 + q) - z_m) = q * U_m + o(1).
    U = [Fraction(1), Fraction(3)]
    V = [Fraction(0), Fraction(2)]
    for m in range(2, 16):
        U.append(((6 * m - 3) * U[-1] - (m - 1) * U[-2]) * Fraction(1, m))
        V.append(((6 * m - 3) * V[-1] - (m - 1) * V[-2]) * Fraction(1, m))
    ln2_lo, ln2_hi, ln2_den = enclosures["ln2"]
    ln2_f_lo = Fraction(ln2_lo, ln2_den)
    ln2_f_hi = Fraction(ln2_hi, ln2_den)
    ba221_checks = 0
    for m in range(1, 16):
        z_m = V[m] * Fraction(1, U[m])
        # Actual ln 2 obeys 0 < ln 2 - z_m < 1 / (U_m)^2
        check(z_m < ln2_f_lo and ln2_f_hi - z_m < Fraction(1, U[m] * U[m]), f"Legendre bound fail m={m}")
        # Gauge-shifted ln 2 + 1/3 violates U_m*(y - z_m) -> 0 by exact defect U_m/3 >= 1!
        shift_err = (ln2_f_lo + Fraction(1, 3)) - z_m
        check(shift_err * U[m] > Fraction(U[m], 3), f"BA-221 shift defect fail m={m}")
        ba221_checks += 1

    # (3) BA-229 folding constant R = 2 * sum_{j>=0} (-1)^{j+1} 2^{-2^j} vs actual e:
    #     Compute exact binary transitions T_R(N) = floor(log2 N) for N=1..128,
    #     and verify 2R avoids base-4 digits {1, 2} while actual e hits all 4 base-4 digits!
    #     Note R = -2*(1/2 - 1/4 + 1/16 - 1/256 + ...) = -1 + 1/2 - 1/8 + 1/128 - ...
    #     So {R} = 1/2 - 1/8 + 1/128 - 1/32768 + ... (fractional part in (0, 1))
    prec_bits = 256
    r_frac = Fraction(0)
    for j in range(1, 9):  # 2^8 = 256
        sign = 1 if (j % 2 == 1) else -1
        r_frac += Fraction(sign, 1 << ((1 << j) - 1))
    # Tail error < 2^{-(2^9 - 1)} = 2^{-511}, strictly positive (next term j=9 is +)
    r_scale = 1 << 300
    r_lo = int((r_frac * r_scale).__floor__())
    r_hi = r_lo + 2
    r_bits = digits_from_enclosure(r_lo, r_hi, r_scale, 2, 128)
    ba229_checks = 0
    for N in range(1, 129):
        t_n = sum(1 for a, c in zip(r_bits[:N], r_bits[1:N]) if a != c)
        expected_t = N.bit_length() - 1  # floor(log2 N)
        check(t_n == expected_t, f"BA-229 T_R({N}) = {t_n} != {expected_t}")
        ba229_checks += 1
    # Check 2*R base-4 digits avoid {1, 2}
    r2_lo, r2_hi, r2_scale = scale_enclosure_affine(r_lo, r_hi, r_scale, 2, 0, 1)
    r2_b4 = digits_from_enclosure(r2_lo, r2_hi, r2_scale, 4, 64)
    check(set(r2_b4).issubset({0, 3}), f"BA-229 2R must avoid {{1,2}} in base 4, got {set(r2_b4)}")
    e_lo, e_hi, e_den = enclosures["e"]
    e_b4 = digits_from_enclosure(e_lo, e_hi, e_den, 4, 64)
    check(set(e_b4) == {0, 1, 2, 3}, "actual e must hit all base-4 digits")
    ba229_checks += 2

    # (4) BA-230 sqrt(2) archimedean defect K', U' > 0 vs formal 02-cycle failure:
    #     For x = sqrt(2) - 1 (x^2 + 2x - 1 = 0, c = 2):
    #     Q = 3^n, H = floor(Q*x), K = Q^2 - H^2 - 2*Q*H > 0, U = (H+1)^2 + 2*Q*(H+1) - Q^2 > 0.
    s2_lo, s2_hi, s2_den = enclosures["sqrt2"]
    s2_t = digits_from_enclosure(s2_lo, s2_hi, s2_den, 3, 64)
    Q, H = 1, 0
    ba230_checks = 0
    first_actual_one = None
    for step, dig in enumerate(s2_t, 1):
        Q_n = 3 * Q
        H_n = 3 * H + dig
        K_n = Q_n * Q_n - H_n * H_n - 2 * Q_n * H_n
        U_n = (H_n + 1) * (H_n + 1) + 2 * Q_n * (H_n + 1) - Q_n * Q_n
        check(K_n > 0 and U_n > 0, f"actual sqrt(2) archimedean positivity failed at step {step}")
        if dig == 1 and first_actual_one is None:
            first_actual_one = step
            # Check that forcing a formal 0 or 2 digit at this step violates archimedean positivity!
            for fake_d in (0, 2):
                Hf = 3 * H + fake_d
                Kf = Q_n * Q_n - Hf * Hf - 2 * Q_n * Hf
                Uf = (Hf + 1) * (Hf + 1) + 2 * Q_n * (Hf + 1) - Q_n * Q_n
                check(not (Kf > 0 and Uf > 0), f"fake digit {fake_d} unexpectedly archimedean-valid")
        Q, H = Q_n, H_n
        ba230_checks += 1
    check(first_actual_one is not None, "sqrt(2) must hit ternary 1")

    return {
        "ba219_cantor_2y_checks": ba219_hits_verified,
        "ba221_legendre_defect_checks": ba221_checks,
        "ba229_folding_vs_e_checks": ba229_checks,
        "ba230_archimedean_checks": ba230_checks,
        "ba230_first_ternary_1_pos": first_actual_one,
    }


# ---------------------------------------------------------------------------
# 6. AST Self-Audit (zero float/complex literals, zero true division, zero assert)
# ---------------------------------------------------------------------------

def self_audit_ast():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    forbidden_names = {"float", "complex", "round", "eval", "exec"}
    for node in ast.walk(tree):
        ln = node.lineno if hasattr(node, "lineno") else "?"
        check(not isinstance(node, ast.Assert), f"AST audit: assert statement at line {ln}")
        if isinstance(node, ast.Constant):
            check(
                type(node.value).__name__ not in {"float", "complex"},
                f"AST audit: inexact literal at line {ln}",
            )
        check(not isinstance(node, ast.Div), f"AST audit: true division `/` at line {ln}")
        if isinstance(node, ast.Name):
            check(
                node.id not in forbidden_names,
                f"AST audit: forbidden name {node.id} at line {ln}",
            )
    return hashlib.sha256(src.encode("utf-8")).hexdigest()


def main():
    guard_bits = 420
    scale_sq = 1 << (guard_bits + 64)
    s2_lo, s2_hi = exact_isqrt_enclosure(2, scale_sq)
    s3_lo, s3_hi = exact_isqrt_enclosure(3, scale_sq)
    s5_lo, s5_hi = exact_isqrt_enclosure(5, scale_sq)
    # phi = (1 + sqrt(5)) / 2
    phi_lo, phi_hi, phi_den = scale_sq + s5_lo, scale_sq + s5_hi, 2 * scale_sq

    enclosures = {
        "sqrt2": (s2_lo, s2_hi, scale_sq),
        "sqrt3": (s3_lo, s3_hi, scale_sq),
        "sqrt5": (s5_lo, s5_hi, scale_sq),
        "phi": (phi_lo, phi_hi, phi_den),
        "ln2": enclose_ln_ratio(2, 1, guard_bits),
        "ln3": enclose_ln_ratio(3, 1, guard_bits),
        "ln4": enclose_ln_ratio(4, 1, guard_bits),
        "ln6": enclose_ln_ratio(6, 1, guard_bits),
        "ln8": enclose_ln_ratio(8, 1, guard_bits),
        "ln3_2": enclose_ln_ratio(3, 2, guard_bits),
        "pi": enclose_pi(guard_bits),
        "e": enclose_e(guard_bits),
    }

    s03 = audit_s03_registry()
    f21 = verify_f21_partition_law(enclosures)
    f22_cert, f22_ineq = verify_f22_multi_multiplier(enclosures)
    f23_cert, f23_blocks, f23_classical = verify_f23_two_variable(enclosures)
    f3 = verify_f3_countermodels(enclosures)
    script_sha = self_audit_ast()

    print("PHASE 51 W1-F EXACT VERIFIER: ALL CHECKS PASSED")
    print(f"AST_AUDIT: zero_float=True zero_div=True zero_assert=True script_sha256={script_sha}")
    print(f"S0.3_REGISTRY: gf_total={s03['gf_total_in_repo']} gf_audited={s03['gf_audited']} "
          f"statuses={s03['gf_status_counts']} lean_decls={s03['gf_audited_lean_decls']} "
          f"barriers_total={s03['barriers_total']} barriers_audited={s03['barriers_audited']}")
    print(f"F2.1_PARTITION: grid_checks={f21['grid_checks']} "
          f"classical_pos_checks={f21['classical_position_checks']} "
          f"count_identities={f21['classical_count_identities']}")
    print(f"F2.2_AUTOMATA: certified_systems={len(f22_cert)} transition_ineq_checks={f22_ineq}")
    for tag, info in f22_cert.items():
        print(f"  {tag}: states={info['states']} branching={info['branching']} "
              f"max_cycle={info['max_cycle']} t_max={info['t_max']}")
    print(f"F2.3_TWOVAR: certified_systems={len(f23_cert)} cantor_block_checks={f23_blocks} "
          f"classical_pair_checks={f23_classical}")
    for tag, info in f23_cert.items():
        if "lock_x_or_y" in info:
            print(f"  {tag}: states={info['states']} cyclic={info['cyclic_count']} "
                  f"lock_x_or_y={info['lock_x_or_y']} lock_x_only={info['lock_x_only']}")
        else:
            print(f"  {tag}: states={info['states']} cyclic={info['cyclic_count']} "
                  f"lock_both_const={info['lock_both_const']}")
    print(f"F3_COUNTERMODELS: ba219={f3['ba219_cantor_2y_checks']} "
          f"ba221={f3['ba221_legendre_defect_checks']} "
          f"ba229={f3['ba229_folding_vs_e_checks']} "
          f"ba230={f3['ba230_archimedean_checks']} "
          f"sqrt2_first_ternary_1={f3['ba230_first_ternary_1_pos']}")


if __name__ == "__main__":
    main()
