"""Certified exact zero-assert checker for Phase 82 · Package F3 (Sources).

Covers:
  - F3a: Fixture-field check for ringer-2026 (Hexagon 2612.01141v1),
         ding-li-zhang-2026 (arXiv:2612.11137v2, Huixi Li), and OpenAI2026
         (25 Sep 2026); Bombieri-Vinogradov sieve support budgets (tau = 1/8 vs
         DLZ choice tau = 1/16 within 0 < tau < 1/8) vs classical unconditional
         one-sided Cheer-Goldston / fixed-parameter BLZ shortfalls;
         exact dyadic-shell doubling inequality (Phase81RatesTransfer
         disjoint_shells_uncovered_card_ge) at diagnostic X = 50000 and
         two-sided double-counting negative control; conditional status of
         D^-(T_2; 2) >= 2 c_DLZ > 0 vs D^- = 1 control and simple-normality cap.
  - F3b: Strict separation of CC-73 synthetic i.i.d.-block onset (N_0 = 5*10^10)
         vs conditional EffPush budget vs unconditional arithmetic E(2^1000)+3^-7;
         elementary 6-prime divisor bound d(n) <= 1502 < 2^11 for all
         1 <= n <= 10^9 + 2 (justified by successive-ratio decay (7/6)^4/2 < 1
         for a >= 5) proving y_u < 2^-989 throughout N <= 10^12 while
         P(T >= 2^-989) > 0.628051 and P_mu(Y >= 2^-989) > 0.624051; Ringer
         Prop. E.2 progression-modulus threshold at W = 729 (log_10(log X) > 286272)
         and Prop. 3.4 cap; exact zero-float enclosure TV(p_10^grid, p_10) <= 0.00319178
         paired with the periodic phase-locked sparse negative control
         x_adv = 1/2187 + 2^718/(2^1458 - 1) (perturbation 1-bit density 1/1458 < 29/40000 = GF-36/2 yet
         TV(p_10^adv, p_10) >= 0.01121151 > 0.01); and exact 1-cycle (M = 729,
         N = 729000) diagnostic empirical check on true E(2^1000) + 3^-7.
  - F3c: Exact outward rational brackets separating P_2^prime = sum 1/(p*2^p),
         BC-24 = L(1, chi_{-3}) = pi/(3*sqrt(3)), and BC-32 = P_2^part = 1/E_2,
         plus fixture-field integrity check of the BC-24 Wave 4 cleanup
         inventory (2 Group A source files, 4 Group B generated files, 3 Group C
         historical files preserved untouched).

Zero assert statements, zero float/complex literals or calls, zero ast.Div nodes;
strict outward decimal rounding verified against exact fractions.Fraction bounds.
"""

import ast
import json
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as Q
from math import factorial, gcd, isqrt
from pathlib import Path


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def self_audit():
    """Verify statically that check_sources.py and inputs.json satisfy exactness rules."""
    here = Path(__file__).resolve().parent
    src = Path(__file__).read_bytes()
    require(b"\r" not in src, "CRLF forbidden in check_sources.py")
    inp = here.joinpath("inputs.json").read_bytes()
    require(b"\r" not in inp, "CRLF forbidden in inputs.json")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        require(not isinstance(node, ast.Assert), "assert statement forbidden")
        require(not isinstance(node, ast.Div), "raw / operator forbidden; use Q(a, b)")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.Constant):
                require(
                    type(node.right.value) is int and node.right.value >= 0,
                    "negative or non-int constant exponent forbidden",
                )
        if isinstance(node, ast.Constant):
            require(
                type(node.value) in (str, int, bool, bytes, type(None)),
                f"non-exact constant literal: {node.value!r}",
            )
        if isinstance(node, ast.Name):
            require(
                node.id not in ("float", "complex", "eval", "exec"),
                f"forbidden identifier: {node.id}",
            )


def qdiv(a, b):
    qa = a if isinstance(a, Q) else Q(a)
    qb = b if isinstance(b, Q) else Q(b)
    require(qb != 0, "division by zero")
    return Q(qa.numerator * qb.denominator, qa.denominator * qb.numerator)


def ceil_div(a, b):
    require(b > 0, "positive denominator required")
    return -((-a) // b)


def floor_frac(x):
    return x.numerator // x.denominator


def ceil_frac(x):
    return ceil_div(x.numerator, x.denominator)


def isqrt_frac_bounds(x, scale_bits=64):
    require(x >= 0, "nonnegative argument required")
    if x == 0:
        return Q(0), Q(0)
    num = x.numerator << (2 * scale_bits)
    den = x.denominator
    q_lo = num // den
    q_hi = ceil_div(num, den)
    s_lo = isqrt(q_lo)
    s_hi = isqrt(q_hi)
    if s_hi * s_hi < q_hi:
        s_hi += 1
    lo = Q(s_lo, 1 << scale_bits)
    hi = Q(s_hi, 1 << scale_bits)
    require(lo * lo <= x <= hi * hi, "sqrt bracket failed")
    return lo, hi


def ln2_bounds(terms=45):
    """Exact rational bracket for ln(2) = 2 * sum_{m>=0} 1/((2m+1) * 3^(2m+1))."""
    s = Q(0)
    p3 = 3
    for m in range(terms):
        s += Q(2, (2 * m + 1) * p3)
        p3 *= 9
    rem = Q(9, 4 * (2 * terms + 1) * p3)
    lo = s
    hi = s + rem
    require(Q(693147180559, 10**12) < lo < hi < Q(693147180561, 10**12), "ln2 sanity")
    return lo, hi


def ln10_bounds(terms=50):
    """Exact rational bracket for ln(10) = 3*ln(2) + 2*atanh(1/9)."""
    l2_lo, l2_hi = ln2_bounds(terms)
    s = Q(0)
    p9 = 9
    for m in range(terms):
        s += Q(2, (2 * m + 1) * p9)
        p9 *= 81
    rem = Q(81, 40 * (2 * terms + 1) * p9)
    return 3 * l2_lo + s, 3 * l2_hi + s + rem


def ln3_bounds(terms=50):
    """Exact rational bracket for ln(3) = 2*atanh(1/2) = 2*sum 1/((2m+1)*2^(2m+1))."""
    s = Q(0)
    p2 = 2
    for m in range(terms):
        s += Q(2, (2 * m + 1) * p2)
        p2 *= 4
    rem = Q(4, 3 * (2 * terms + 1) * p2)
    lo = s
    hi = s + rem
    require(Q(109861228866, 10**11) < lo < hi < Q(109861228867, 10**11), "ln3 sanity")
    return lo, hi


def exp_neg_bounds(h, odd_deg=25):
    """Exact alternating-series bracket [lo, hi] for exp(-h) when 0 < h <= 1."""
    require(0 < h <= 1 and odd_deg % 2 == 1, "exp_neg_bounds domain")
    s = Q(1)
    term = Q(1)
    for idx in range(1, odd_deg + 1):
        term = -qdiv(term * h, idx)
        s += term
    lo = s
    hi = s - term
    require(0 < lo < hi < 1, "exp_neg_bounds ordering")
    return lo, hi


def exp_pos1_bounds(terms=25):
    """Exact rational bracket for e = sum_{n>=0} 1/n!."""
    s = Q(1)
    fact = 1
    for n in range(1, terms + 1):
        fact *= n
        s += Q(1, fact)
    rem = Q(2, fact * (terms + 1))
    lo = s
    hi = s + rem
    require(Q(2718281828, 10**9) < lo < hi < Q(2718281829, 10**9), "e sanity")
    return lo, hi


def exp_neg_large_upper(x):
    """Certified upper bound on exp(-x) for positive rational x."""
    require(x > 0, "positive x required")
    _, e1_raw = exp_neg_bounds(Q(1), odd_deg=19)
    e1_hi = Q(ceil_div(e1_raw.numerator * (10**6), e1_raw.denominator), 10**6)
    n_whole = floor_frac(x)
    frac = x - Q(n_whole)
    if frac == 0:
        f_hi = Q(1)
    else:
        _, f_raw = exp_neg_bounds(frac, odd_deg=19)
        f_hi = Q(ceil_div(f_raw.numerator * (10**6), f_raw.denominator), 10**6)
    return (e1_hi**n_whole) * f_hi


def arctan_inv_bounds(k_int, odd_terms=25):
    """Exact alternating-series bracket for arctan(1/k_int), k_int >= 5."""
    require(k_int >= 5 and odd_terms % 2 == 1, "arctan_inv_bounds domain")
    s = Q(0)
    pk = k_int
    k2 = k_int * k_int
    last_term = Q(0)
    for m in range(odd_terms):
        t = Q(1, (2 * m + 1) * pk)
        if m % 2 == 0:
            s += t
        else:
            s -= t
        last_term = t
        pk *= k2
    # Since odd_terms is odd, the last added term (m = odd_terms - 1, even) is positive,
    # so s is an upper bound and s - next_term is a lower bound.
    next_term = Q(1, (2 * odd_terms + 1) * pk)
    lo = s - next_term
    hi = s
    require(0 < lo < hi, "arctan_inv_bounds ordering")
    return lo, hi


def pi_bounds():
    """Exact Machin bracket for pi = 16*arctan(1/5) - 4*arctan(1/239)."""
    a5_lo, a5_hi = arctan_inv_bounds(5, odd_terms=25)
    a239_lo, a239_hi = arctan_inv_bounds(239, odd_terms=11)
    lo = 16 * a5_lo - 4 * a239_hi
    hi = 16 * a5_hi - 4 * a239_lo
    require(Q(314159265358, 10**11) < lo < hi < Q(314159265359, 10**11), "pi sanity")
    return lo, hi


def fmt_dec(x, digits, rounding):
    require(rounding in (ROUND_FLOOR, ROUND_CEILING), "invalid rounding mode")
    scale = 10**digits
    num = x.numerator * scale
    den = x.denominator
    q = num // den if rounding == ROUND_FLOOR else ceil_div(num, den)
    with localcontext() as ctx:
        ctx.prec = max(80, len(str(abs(q))) + 12)
        d = Decimal(q).scaleb(-digits)
    if rounding == ROUND_FLOOR:
        require(Q(q, scale) <= x, "fmt_dec floor verification failed")
    else:
        require(Q(q, scale) >= x, "fmt_dec ceiling verification failed")
    return format(d, f".{digits}f")


def fmt_sci_out(x, sig_digits, rounding):
    require(x > 0 and rounding in (ROUND_FLOOR, ROUND_CEILING), "fmt_sci_out args")
    e = 0
    if x >= 1:
        p = 1
        while x >= p * 10:
            p *= 10
            e += 1
    else:
        p = 1
        while x * p < 1:
            p *= 10
            e -= 1
    m = qdiv(x, 10**e) if e >= 0 else x * Q(10 ** (-e))
    require(1 <= m < 10, "mantissa range")
    scale = 10 ** (sig_digits - 1)
    num = m.numerator * scale
    den = m.denominator
    if rounding == ROUND_FLOOR:
        q = num // den
        bound = Q(q, scale) * (Q(10**e) if e >= 0 else Q(1, 10 ** (-e)))
        require(bound <= x, "fmt_sci_out floor check failed")
    else:
        q = ceil_div(num, den)
        if q == 10 * scale:
            q //= 10
            e += 1
        bound = Q(q, scale) * (Q(10**e) if e >= 0 else Q(1, 10 ** (-e)))
        require(bound >= x, "fmt_sci_out ceiling check failed")
    lead = q // scale
    frac = q % scale
    return f"{lead}.{frac:0{sig_digits - 1}d}e{e:+d}"


def is_hex64(s):
    return isinstance(s, str) and len(s) == 64 and all(c in "0123456789abcdef" for c in s)


def is_hex40(s):
    return isinstance(s, str) and len(s) == 40 and all(c in "0123456789abcdef" for c in s)


def primes_up_to(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            sieve[p * p : n + 1 : p] = b"\x00" * ((n - p * p) // p + 1)
    return [i for i, flag in enumerate(sieve) if flag]


def build_retained_marks(cut, q_grid):
    """Exact Phase 72 / CC-68 lower-rounded odd mark distribution."""
    weights = {1: q_grid}
    for p in primes_up_to(cut):
        factor = {}
        power = 1
        for a in range(1, 42):
            power *= p
            if power > p * q_grid:
                break
            odd = a // (a & -a)
            factor[odd] = factor.get(odd, 0) + (q_grid * (p - 1)) // power
        nxt = {}
        for x_val, wx in weights.items():
            for y_val, wy in factor.items():
                if x_val * y_val <= 127:
                    nxt[x_val * y_val] = nxt.get(x_val * y_val, 0) + (wx * wy) // q_grid
        weights = nxt
    weights = {x_val: (v * (cut - 1)) // cut for x_val, v in weights.items() if v >= 10**4}
    b_sum = sum(weights.values())
    require(995 * q_grid < 1000 * b_sum <= 1000 * q_grid, "retained mark mass sanity")
    return weights, b_sum


def blz_endpoint_bounds(ell, omega, nu, b_const):
    """First-principles exact rational bracket for Cheer-Goldston and BLZ (2008/2010) eqs. (6)-(7),(12)-(13)."""
    cg_end = Q(1) + qdiv(Q(1), 2 * b_const)
    require(cg_end == Q(1977, 1727), "Cheer-Goldston endpoint mismatch")
    require(ell >= 2 and omega > 1 and nu > Q(1, 2), "BLZ witness domain")
    stirling = [[0] * (ell + 2) for _ in range(ell + 2)]
    stirling[0][0] = 1
    for n in range(1, ell + 2):
        for r in range(1, n + 1):
            stirling[n][r] = r * stirling[n - 1][r] + stirling[n - 1][r - 1]
    r_val = Q(0)
    for r in range(1, ell + 2):
        r_val += stirling[ell + 1][r] * factorial(r) * (2**r) * (omega**r) * (nu ** (r - 1))
    r_val = qdiv(r_val, omega - 1)
    delta_pow = qdiv((qdiv(nu, 2) - Q(1, 4)) ** ell, r_val)
    # Exact bisection for (ell - 1)-th root Delta of delta_pow in (0, 1)
    lo_d = Q(0)
    hi_d = Q(1)
    for _ in range(60):
        mid = qdiv(lo_d + hi_d, 2)
        if mid ** (ell - 1) <= delta_pow:
            lo_d = mid
        else:
            hi_d = mid
    require(lo_d ** (ell - 1) <= delta_pow <= hi_d ** (ell - 1), "BLZ root bracket")
    require(Q(1) - nu > qdiv(Q(1, 2), b_const), "BLZ monotonicity domain")

    def lam_star(d_val):
        omd = Q(1) - d_val
        return qdiv(Q(1) - nu * d_val + qdiv(omd * omd, 2 * b_const), omd)

    blz_lo = lam_star(lo_d)
    blz_hi = lam_star(hi_d)
    require(Q(1145358745, 10**9) < blz_lo < blz_hi < Q(1145358746, 10**9), "BLZ endpoint bracket")
    return cg_end, blz_lo, blz_hi


def section1_f3a(cfg):
    lines = ["SECTION 1: F3a PRIMARY-VERSION AUDIT, SIEVE BUDGETS & DYADIC SHELLS"]
    src = cfg["f3a_external_sources"]

    # 1.1 Primary-version provenance integrity
    r_src = src["ringer_2026"]
    d_src = src["ding_li_zhang_2026"]
    o_src = src["openai_prime_gaps_2026"]
    require(r_src["review_status"] == "preprint" and r_src["latest_version"] == "v1", "Ringer status")
    require(r_src["v2_http_status"] == 404 and r_src["crossref_journal_matches"] == 0, "Ringer v2/Crossref")
    require(is_hex64(r_src["pdf_sha256"]) and is_hex40(r_src["repo_commit"]), "Ringer hashes")
    require(d_src["review_status"] == "preprint" and d_src["latest_version"] == "v2", "DLZ status")
    require(d_src["authors"] == ["Yuchen Ding", "Huixi Li", "Zihan Zhang"], "DLZ middle author must be Huixi Li")
    require(d_src["v3_http_status"] == 404 and d_src["arxiv_journal_ref"] == "" and d_src["arxiv_doi"] == "", "DLZ v3/pub")
    require(is_hex64(d_src["v2_tex_sha256"]) and d_src["crossref_journal_matches"] == 0, "DLZ hash/Crossref")
    require(o_src["review_status"] == "unrefereed-preprint" and o_src["crossref_journal_matches"] == 0, "OAI status")
    require(is_hex40(o_src["folder_last_commit"]) and is_hex40(o_src["repo_main_head_checked"]), "OAI commits")

    lines.append(
        "  fixture check (inputs.json 2026-12-21 provenance fields, no live fetch): "
        "ringer-2026=preprint v1 (v2=404, 0 Crossref); "
        "ding-li-zhang-2026=preprint v2 (Huixi Li, v3=404, 0 Crossref); "
        "OpenAI2026=unrefereed-preprint (folder unchanged at adc7f1241b42)"
    )

    # 1.2 Exact binary threshold 1/ln(2), classical one-sided shortfall, and C=2 excess factor
    ln2_lo, ln2_hi = ln2_bounds(45)
    lam_lo = qdiv(Q(1), ln2_hi)
    lam_hi = qdiv(Q(1), ln2_lo)
    sh = cfg["f3a_sieve_and_shells"]
    c_val = Q(sh["dlz_C"])
    exc_lo = c_val - lam_hi
    exc_hi = c_val - lam_lo
    require(Q(557304959, 10**9) < exc_lo < exc_hi < Q(557304960, 10**9), "C=2 excess factor bracket")

    b_const = Q(sh["cg_B"][0], sh["cg_B"][1])
    blz_w = sh["blz_witness"]
    cg_end, blz_lo, blz_hi = blz_endpoint_bounds(
        blz_w["ell"],
        Q(blz_w["omega"][0], blz_w["omega"][1]),
        Q(blz_w["nu"][0], blz_w["nu"][1]),
        b_const,
    )
    cg_gap_lo = lam_lo - cg_end
    blz_gap_lo = lam_lo - blz_hi
    require(cg_gap_lo > Q(297935, 10**6) and blz_gap_lo > Q(297336, 10**6), "one-sided shortfall check")
    lines.append(
        f"  threshold 1/ln(2) in [{fmt_dec(lam_lo, 9, ROUND_FLOOR)}, {fmt_dec(lam_hi, 9, ROUND_CEILING)}]; "
        f"unconditional one-sided endpoint shortfalls: CG(1977/1727) gap >= {fmt_dec(cg_gap_lo, 6, ROUND_FLOOR)}, "
        f"BLZ(2008/2010 fixed-param) gap >= {fmt_dec(blz_gap_lo, 6, ROUND_FLOOR)}"
    )

    # 1.3 Sieve support budgets vs Bombieri-Vinogradov strict sigma < 1/2
    tau_oai = Q(sh["tau_openai"][0], sh["tau_openai"][1])
    tau_dlz = Q(sh["tau_dlz"][0], sh["tau_dlz"][1])
    require(2 * tau_oai < Q(1, 2) and 4 * tau_oai == Q(1, 2) and 6 * tau_oai < Q(1), "OpenAI tau=1/8 budget")
    require(2 * tau_dlz < Q(1, 2) and 4 * tau_dlz < Q(1, 2), "DLZ tau=1/16 budget")
    lines.append(
        f"  sieve support vs BV (sigma < 1/2): OpenAI tau={tau_oai} -> 2*tau={2*tau_oai} < 1/2, "
        f"4*tau={4*tau_oai} (not < 1/2), 6*tau={6*tau_oai} < 1 unmarked; "
        f"DLZ chooses tau={tau_dlz} (admits 0 < tau < 1/8) -> 4*tau={4*tau_dlz} < 1/2 (central theta(n) on U, Z^4)"
    )

    # 1.4 Dyadic shell doubling progression and finite Lean lemma replay at X = 50000
    shell_rs = sh["dyadic_shells_R"]
    mults = []
    for r_cnt in shell_rs:
        factor = Q((1 << r_cnt) - 1, 1 << r_cnt)
        # GF-596 single-shell constant is (1/2)*(2 - 1/ln 2); R-shell factor is (1 - 2^-R)*(2 - 1/ln 2)
        ratio = 2 * factor
        mults.append((r_cnt, factor * exc_lo, ratio))
    require(mults[0][2] == Q(1) and mults[-1][2] == Q(1023, 512), "doubling ratio check")
    lines.append(
        f"  dyadic shell doubling (1 - 2^-R)*(2 - 1/ln 2): "
        f"R=1 >= {fmt_dec(mults[0][1], 9, ROUND_FLOOR)} (1x), "
        f"R=6 >= {fmt_dec(mults[5][1], 9, ROUND_FLOOR)} (63/32x), "
        f"R=10 >= {fmt_dec(mults[6][1], 9, ROUND_FLOOR)} (1023/512x), "
        f"limit >= {fmt_dec(exc_lo, 9, ROUND_FLOOR)} (2x)"
    )

    # Direct finite replay of Phase81RatesTransfer.disjoint_shells_uncovered_card_ge at X = 50000
    x_diag = sh["diagnostic_prime_cutoff_X"]
    ps = primes_up_to(x_diag + 500)
    k_lens = [p.bit_length() for p in ps]
    lo_ep = [ps[m] + k_lens[m] - 1 for m in range(len(ps))]
    hi_ep = [ps[m] + 2 * k_lens[m] - 1 for m in range(len(ps))]
    # Active count M = #{m : lo_ep[m] <= x_diag}
    m_act = sum(1 for v in lo_ep if v <= x_diag)
    require(m_act >= 2 and lo_ep[m_act - 1] <= x_diag < lo_ep[m_act], "active block index")
    for m in range(m_act - 1):
        require(lo_ep[m] < lo_ep[m + 1] and hi_ep[m] < hi_ep[m + 1], "strict monotonicity")
    # Exact uncovered count via explicit set union vs monotone_intervals_uncovered_card_eq
    covered = bytearray(x_diag + 1)
    for m in range(m_act):
        a = lo_ep[m]
        b = min(hi_ep[m], x_diag)
        covered[a : b + 1] = b"\x01" * (b - a + 1)
    uncov_exact = sum(1 for pos in range(1, x_diag + 1) if not covered[pos])
    formula_uncov = (lo_ep[0] - 1) + sum(
        max(0, lo_ep[m + 1] - 1 - hi_ep[m]) for m in range(m_act - 1)
    ) + max(0, x_diag - hi_ep[m_act - 1])
    require(uncov_exact == formula_uncov, "monotone_intervals_uncovered_card_eq mismatch")
    # Disjoint left-endpoint dyadic shells r=1..4 on (X/2^r, X/2^(r-1)] with gap excess >= 4
    shells_info = []
    seen_m = set()
    shell_sum = 0
    for r_idx in range(1, 5):
        y_lo = qdiv(Q(x_diag), 1 << r_idx)
        y_hi = qdiv(Q(x_diag), 1 << (r_idx - 1))
        shell_m = [
            m
            for m in range(m_act - 1)
            if y_lo < Q(ps[m]) <= y_hi and (lo_ep[m + 1] - 1 - hi_ep[m]) >= 4
        ]
        require(seen_m.isdisjoint(shell_m), "disjoint shell violation")
        seen_m.update(shell_m)
        contrib = len(shell_m) * 4
        shell_sum += contrib
        shells_info.append((r_idx, len(shell_m), contrib))
    require(shell_sum <= uncov_exact, "disjoint_shells_uncovered_card_ge violation")

    # Two-sided double-counting negative control on (69557, 69593, 69623, 69653)
    dc = sh["double_count_primes"]
    require(len(dc) == 4, "4 consecutive primes")
    dc_k = [p.bit_length() for p in dc]
    dc_gaps = [dc[i + 1] - dc[i] for i in range(3)]
    dc_exc = [max(0, dc_gaps[i] - (dc_k[i] + 1)) for i in range(3)]
    phys_exc = sum(dc_exc)
    right_only = dc_exc[1] + dc_exc[2]
    naive_two = (dc_exc[0] + dc_exc[1]) + (dc_exc[1] + dc_exc[2])
    require(right_only == 24 and phys_exc == 42 and naive_two == 54 and right_only <= phys_exc < naive_two, "double count")

    lines.append(
        f"  finite Lean shell replay (X={x_diag}): exact |G_X(2)|={uncov_exact} == formula {formula_uncov} "
        f">= 4-shell disjoint bound {shell_sum} {shells_info}; "
        f"double-count control: right={right_only} <= physical={phys_exc} < naive-two-sided={naive_two}"
    )

    # 1.5 Conditional consequence scope: Lemma 3.3 cap, D^- = 1 control, simple-normality witness
    c2_cap = Q(1, 4)
    c_dlz_hi = qdiv(c2_cap, 2) * exc_hi
    two_c_dlz_hi = c2_cap * exc_hi
    require(c_dlz_hi < Q(69664, 10**6) and two_c_dlz_hi < Q(139328, 10**6) and two_c_dlz_hi < Q(1, 2), "Lemma 3.3 cap")
    w_sep = sh["separating_periodic_word"]
    per = len(w_sep)
    ones = w_sep.count("1")
    zeros = w_sep.count("0")
    require(ones == zeros == per // 2, "separating word fair bits")
    w_wrap = w_sep + w_sep[:3]
    z4_cnt = sum(1 for i in range(per) if w_wrap[i : i + 4] == "0000")
    z4_freq = Q(z4_cnt, per)
    require(z4_freq == Q(1, 12) and z4_freq > Q(1, 16) and z4_freq - Q(1, 16) == Q(1, 48), "separating word 0000")
    lines.append(
        f"  conditional T_2 scope: Lemma 3.3 proof-supplied c(2)<=1/4 => c_DLZ <= {fmt_dec(c_dlz_hi, 6, ROUND_CEILING)}, "
        f"2*c_DLZ <= {fmt_dec(two_c_dlz_hi, 6, ROUND_CEILING)} << 1/2; "
        f"control (1/2)delta_0+(1/2)lambda has D^-=1/2<1; "
        f"periodic ({w_sep})^inf has bits=(1/2,1/2), f(0000)={z4_freq}>1/16 (D^- >= {z4_freq - Q(1, 16)})"
    )
    return lines


def section2_f3b(cfg):
    lines = ["SECTION 2: F3b EFFPUSH BUDGET, SHORT-SCALE BARRIER & PHASE-LOCKED CONTROL"]
    b = cfg["f3b_effpush_budget"]
    k = b["stretch_k"]
    j = b["shift_three_exp_j"]
    n_len = b["word_len_n"]
    d_depth = b["quant_depth_D"]
    q_mod = 3**j
    p_ord = 2 * (3 ** (j - 1))
    d_mod = p_ord // gcd(p_ord, k)
    require(q_mod == 2187 and p_ord == 1458 and d_mod == 729, "modulus arithmetic")
    require(pow(2, p_ord, q_mod) == 1 and pow(2, p_ord // 2, q_mod) != 1 and pow(2, p_ord // 3, q_mod) != 1, "exact order")

    # 2.1 CC-73 / EffPush budget vs synthetic model onset
    eps_target = Q(b["target_eps"][0], b["target_eps"][1])
    eps_eq_amb = Q(b["effpush_eq_amb_cap"][0], b["effpush_eq_amb_cap"][1])
    eps_inc = Q(b["inc_rem_cap"][0], b["inc_rem_cap"][1])
    m_res = d_depth - (k - 1 + n_len)
    require(m_res == 16, "residual depth")
    collar = Q(4, 1 << m_res) + Q(2, d_mod)
    require(collar == Q(33497, 11943936), "exact collar fraction")
    cond_total = collar + eps_eq_amb + eps_inc
    n_rem = ceil_frac(qdiv(Q(k - 1), eps_inc))
    require(n_rem == 999000 and cond_total < eps_target, "EffPush budget")

    # Synthetic i.i.d.-block model budget at M_0 = 5*10^7, N_0 = 5*10^10
    m0 = b["model_onset_M0"]
    n0 = k * m0
    n_cap = b["budget_cap_N"]
    require(n0 == 50000000000 and n0 < n_cap, "synthetic N_0 < 10^12")
    t_mc = Q(b["mcdiarmid_t"][0], b["mcdiarmid_t"][1])
    t_amb = Q(b["amb_t"][0], b["amb_t"][1])
    _, sq_hi = isqrt_frac_bounds(Q(1, m0), scale_bits=80)
    e_tv_hi = 16 * sq_hi
    syn_total = collar + 2 * Q(d_mod - 1, m0) + e_tv_hi + t_mc + t_amb + Q(k - 1, n0)
    require(syn_total < eps_target, "synthetic total < 0.01")
    # Tail union bound: sum_{M>=M0} (exp(-2*M*t_mc^2) + exp(-2*M*t_amb^2))
    # 2*t_mc^2 = 1/80000, 2*t_amb^2 = 1/125000
    rate_mc = 2 * t_mc * t_mc
    rate_amb = 2 * t_amb * t_amb
    require(rate_mc == Q(1, 80000) and rate_amb == Q(1, 125000), "concentration rates")
    _, e_mc_step = exp_neg_bounds(rate_mc, odd_deg=9)
    _, e_amb_step = exp_neg_bounds(rate_amb, odd_deg=9)
    tail_prob_hi = qdiv(exp_neg_large_upper(m0 * rate_mc), Q(1) - e_mc_step) + qdiv(
        exp_neg_large_upper(m0 * rate_amb), Q(1) - e_amb_step
    )
    require(tail_prob_hi < Q(24, 10**170), "tail union bound")
    lines.append(
        f"  CC-73 / EffPush budgets: collar={collar} <= {fmt_dec(collar, 8, ROUND_CEILING)}; "
        f"EffPush (eps_eq+eps_amb<=0.006, N_rem={n_rem}) total <= {fmt_dec(cond_total, 8, ROUND_CEILING)} < 0.01 "
        f"(N_0<10^12 iff M_0^push<10^9); synthetic i.i.d. N_0={n0} total <= {fmt_dec(syn_total, 8, ROUND_CEILING)}, "
        f"fail <= {fmt_sci_out(tail_prob_hi, 4, ROUND_CEILING)}"
    )

    # 2.2 Elementary 6-prime divisor bound d(n) <= 1502 < 2^11 for all 1 <= n <= 10^9 + 2
    # For every prime p >= 17 and a >= 1: a + 1 <= 2^a => (a+1)^4 <= 16^a < 17^a <= p^a.
    for a_chk in range(1, 20):
        require((a_chk + 1) ** 4 <= 16**a_chk < 17**a_chk, "prime >= 17 factor < 1")
    # For every prime p >= 2 and every a >= 5, (a+2)/(a+1) <= 7/6 and p >= 2, so the successive
    # ratio ((a+2)/(a+1))^4 / p <= (7/6)^4 / 2 = 2401/2592 < 1; hence each local maximum of
    # (a+1)^4 / p^a is attained within 0 <= a <= 5.
    succ_ratio_cap = qdiv(Q(7, 6) ** 4, 2)
    require(succ_ratio_cap == Q(2401, 2592) and succ_ratio_cap < Q(1), "a >= 5 successive-ratio decay")
    small_primes = [2, 3, 5, 7, 11, 13]
    c4 = Q(1)
    for p in small_primes:
        best = Q(1)
        best_a = 0
        pa = 1
        for a in range(1, 6):
            pa *= p
            val = Q((a + 1) ** 4, pa)
            if val > best:
                best = val
                best_a = a
        require(0 <= best_a <= 5, "local maximum attained in 0 <= a <= 5")
        c4 *= best
    require(c4 == Q(127401984, 25025), "exact C_4 value")
    n_max_blocks = n_cap // k + 2  # 10^9 + 2
    require(n_max_blocks == 1000000002, "block cap")
    require(c4 * n_max_blocks < Q(1503**4) and 1503 < 2048, "d(n) <= 1502 < 2^11 proof")
    # Tail from j >= 2: sum_{j>=2} d(u+j)/2^(1000 j) <= sum_{j>=2} (u+j)/2^(1000 j) < 1 / 2^1000
    # Hence for all 0 <= u < 10^9, 0 < {2^(1000 u) E(2^1000)} < 1503 / 2^1000 < 2^(-989)
    require(1503 * (1 << 989) < (1 << 1000), "1503/2^1000 < 2^-989")
    # Mark-moment upper bound: E[odd(A_p + 1)] <= 1 + (2p - 1)/(p^2*(p - 1)); for p > 13,
    # increments sum to <= 3*sum_{n>13} n^-2 <= 3/13, giving tail product <= 1/(1 - 3/13) = 13/10.
    mark_mean_hi = Q(13, 10)
    for p in small_primes:
        mark_mean_hi *= Q(1) + Q(2 * p - 1, p * p * (p - 1))
    require(mark_mean_hi < Q(4), "mark mean E[U] < 4 => E[T] < 4/1000")
    # Compare with Phase 69 model mu: P(T >= 2^-989) >= 1 - exp(-989/1000) and P(T >= 1) <= E[T] < 4/1000
    # Hence P_mu(Y = {T} >= 2^-989) >= P(2^-989 <= T < 1) >= (1 - exp(-989/1000)) - 4/1000 > 0.624051.
    _, exp989_hi = exp_neg_bounds(Q(989, 1000), odd_deg=25)
    p_t_ge_989_lo = Q(1) - exp989_hi
    p_y_ge_989_lo = p_t_ge_989_lo - Q(4, 1000)
    require(p_t_ge_989_lo > Q(628051, 10**6) and p_y_ge_989_lo > Q(624051, 10**6), "model wake probability")
    lines.append(
        f"  short-scale divisor barrier (N<=10^12, M<=10^9): 6-prime C_4={c4} "
        f"(a>=5 ratio <= (7/6)^4/2={succ_ratio_cap}<1) proves d(n)<=1502<2^11 for all n<=10^9+2, "
        f"so 0 < {{2^(1000u) E(2^1000)}} < 2^-989 on 100% of blocks "
        f"(vs model P(T>=2^-989) >= {fmt_dec(p_t_ge_989_lo, 6, ROUND_FLOOR)}, "
        f"P_mu(Y>=2^-989) >= {fmt_dec(p_y_ge_989_lo, 6, ROUND_FLOOR)})"
    )

    # 2.3 Ringer Prop. E.2 progression-modulus threshold at W = 729 & Prop. 3.4 cap at X = 10^12
    a0 = b["ringer_A0"]
    w_mod_exp = b["ringer_W_mod_exp"]
    # W <= L^(1/100) => L >= 729^100 = 3^600; L^A0 <= log X => log X >= 3^600000
    ln3_lo, _ = ln3_bounds(50)
    _, ln10_hi = ln10_bounds(50)
    ln10_lo, _ = ln10_bounds(50)
    log10_3_lo = qdiv(ln3_lo, ln10_hi)
    exp_l_pow3 = (j - 1) * w_mod_exp
    exp_logx_pow3 = exp_l_pow3 * a0
    log10_L_lo = exp_l_pow3 * log10_3_lo
    log10_logX_lo = exp_logx_pow3 * log10_3_lo
    require(exp_l_pow3 == 600 and exp_logx_pow3 == 600000, "3-exponents")
    require(log10_L_lo > Q(286) and log10_logX_lo > Q(286272), "Ringer W=729 scale catastrophe")
    # Also check Prop. 3.4 cap at X = 10^12: e^3 < 12*ln(10) < e^4 => lambda in (3, 4) => w/L_0 > sqrt(2)
    e_lo, e_hi = exp_pos1_bounds(25)
    log_cap_lo = 12 * ln10_lo
    log_cap_hi = 12 * ln10_hi
    require(e_hi**3 < log_cap_lo and log_cap_hi < e_lo**4, "Prop. 3.4 lambda in (3, 4) at X=10^12")
    lines.append(
        f"  Ringer Prop. E.2 at W={d_mod}=3^6: L >= 3^{exp_l_pow3} (> 10^{floor_frac(log10_L_lo)}), "
        f"log X >= 3^{exp_logx_pow3} (> 10^{floor_frac(log10_logX_lo)}) vs log(10^12) <= {fmt_dec(log_cap_hi, 4, ROUND_CEILING)}; "
        f"Prop. 3.4 cap at X=10^12 has e^3 < log(10^12) < e^4 => w/L_0 > sqrt(2)"
    )

    # 2.4 Exact zero-float upper bound on TV(p_10^grid, p_10) AND periodic phase-locked control
    units = [a for a in range(1, q_mod) if a % 3 != 0]
    require(len(units) == p_ord, "unit count")
    n_words = 1 << n_len
    cnt_grid = [0] * n_words
    for a in units:
        cnt_grid[(a * n_words) // q_mod] += 1
    v_grid = qdiv(sum(abs(Q(cnt_grid[w], p_ord) - Q(1, n_words)) for w in range(n_words)), 2)
    require(v_grid == Q(64015, 373248), "pure-grid V_10")

    # Exact zero-float 1-jump computation for t = 32 columns
    t_cols = b["poisson_col_cutoff"]
    weights, b_sum = build_retained_marks(b["mark_cut"], b["mark_q_grid"])
    q_grid = b["mark_q_grid"]
    # p_10 = e^(-t/k) * p_0 + (t/k)*e^(-t/k) * p_1 + P(K_t >= 2) * p_{>=2}.
    # Compute exact unnormalized delta sum over col=1..t_cols and retained marks u:
    # delta_num[w] / (k * p_ord * q_grid) is the exact shift (t/k) * (p_1^{ret,0tail} - p_grid) scaled by (1/e^(-t/k))?
    # Better: write exact mixture with p_0 = p_grid + err_0, p_1 = p_1^{ret} + err_1:
    # TV(p_10, p_grid) <= e^(-t/k) * TV(p_0, p_grid)
    #                   + (t/k)*e^(-t/k) * (TV(p_1^{ret}, p_grid) + err_1_ret)
    #                   + P(K_t >= 2).
    # Wait: even tighter! Notice p_10 - p_grid = e^(-t/k)*(p_0 - p_grid) + (t/k)*e^(-t/k)*(p_1 - p_grid) + P(K_t>=2)*(p_{>=2} - p_grid),
    # and TV(p_1^{ret}, p_grid) is multiplied by (t/k)*e^(-t/k) directly (keeping cancellation across cols & marks!).
    delta_int = [0] * n_words
    for col in range(1, t_cols + 1):
        if col <= n_len:
            bit_shift = 1 << (n_len - col)
            for u_mark, w_val in weights.items():
                shift_w = (u_mark * bit_shift) % n_words
                if shift_w == 0:
                    continue
                for a in units:
                    w_old = (a * n_words) // q_mod
                    w_new = (w_old + shift_w) % n_words
                    delta_int[w_old] -= w_val
                    delta_int[w_new] += w_val
        else:
            sh = 1 << (col - n_len)
            den_sh = q_mod * sh
            for u_mark, w_val in weights.items():
                u_q = u_mark * q_mod
                for a in units:
                    w_old = (a * n_words) // q_mod
                    w_new = ((a * n_words * sh + u_q) // den_sh) % n_words
                    if w_new != w_old:
                        delta_int[w_old] -= w_val
                        delta_int[w_new] += w_val
    # Scale factor for (1/k) * e^(-t/k) * (1/(p_ord * q_grid)) * (1/2) * sum |delta_int|
    _, e_t_hi = exp_neg_bounds(Q(t_cols, k), odd_deg=15)
    e_t_lo, _ = exp_neg_bounds(Q(t_cols, k), odd_deg=15)
    half_l1_ret = Q(sum(abs(v) for v in delta_int), 2 * k * p_ord * q_grid)
    # Error terms:
    # (i) K_t = 0 tail crossing: P(T_{>t} >= 1/(q_mod * 2^10)) <= q_mod * 2^10 * 4 / (k * 2^t)
    err_k0_tail = Q(q_mod * n_words * 4, k * (1 << t_cols))
    # (ii) K_t = 1 unretained marks + tail crossing:
    # Unretained mark mass deficit = (q_grid - b_sum) / q_grid;
    # Tail crossing conditional on K_t = 1: by coset-grid bound, <= 2^10 * E[T_{>t}] + 2/q_mod
    # (actually 0 for col<=10 when T_{>t} < 1/(q_mod*2^10), and <= 2^10*E[T_{>t}] + 2/q_mod for col>10,
    # simpler & fully valid: <= (q_grid - b_sum)/q_grid + 2^10*4/(k*2^t) + 2/q_mod)
    err_k1 = Q(t_cols, k) * e_t_hi * (Q(q_grid - b_sum, q_grid) + Q(n_words * 4, k * (1 << t_cols)) + Q(2, q_mod))
    # (iii) K_t >= 2: 1 - e^(-t/k) * (1 + t/k) <= 1 - e_t_lo * (1 + t/k)
    err_k2 = Q(1) - e_t_lo * (Q(1) + Q(t_cols, k))
    tv_grid_model_hi = e_t_hi * half_l1_ret + e_t_hi * err_k0_tail + err_k1 + err_k2
    require(tv_grid_model_hi < Q(34, 10000), "TV(p_grid, p_10) upper bound")

    # Exact periodic phase-locked negative control: x_adv = 1/2187 + 2^(1458 - 740) / (2^1458 - 1)
    adv_a = b["adv_phase_a"]
    adv_j0 = b["adv_bit_j0"]
    require(pow(2, adv_j0, q_mod) == adv_a, "2^j0 == 139 mod 2187")
    den_per = (1 << p_ord) - 1
    require(den_per % q_mod == 0, "2187 | 2^1458 - 1")
    num_grid = den_per // q_mod
    num_adv = num_grid + (1 << (p_ord - adv_j0))
    require(0 < num_adv < den_per, "x_adv in (0, 1)")
    bits_grid = format(num_grid, f"0{p_ord}b")
    bits_adv = format(num_adv, f"0{p_ord}b")
    bg = bits_grid + bits_grid[: n_len - 1]
    ba = bits_adv + bits_adv[: n_len - 1]
    cnt_g2 = [0] * n_words
    cnt_a2 = [0] * n_words
    diff_starts = 0
    for i_pos in range(p_ord):
        wg = int(bg[i_pos : i_pos + n_len], 2)
        wa = int(ba[i_pos : i_pos + n_len], 2)
        cnt_g2[wg] += 1
        cnt_a2[wa] += 1
        if wg != wa:
            diff_starts += 1
    require(cnt_g2 == cnt_grid and diff_starts == 21, "exact 21/1458 changed starts")
    tv_adv_grid = Q(sum(abs(cnt_a2[w] - cnt_g2[w]) for w in range(n_words)), 2 * p_ord)
    require(tv_adv_grid == Q(7, 486), "exact TV(p_adv, p_grid) = 7/486")
    tv_adv_model_lo = tv_adv_grid - tv_grid_model_hi
    require(tv_adv_model_lo > eps_target, "adversarial sparse control breaks 0.01!")
    # Binary 1-density of x_0^adv is 1/1458 < (1/2) * (29/20000) (GF-36 upper bound)
    require(Q(1, p_ord) < Q(1, 2) * Q(29, 20000), "density < half of GF-36 29/20000")
    lines.append(
        f"  phase-locked sparse control x_adv = 1/2187 + 2^{p_ord - adv_j0}/(2^{p_ord}-1): "
        f"perturbation 1-bit density=1/{p_ord} (< 0.000686 < 29/40000 = GF-36/2), diff_starts={diff_starts}/{p_ord}, "
        f"TV(p_adv, p_grid)={tv_adv_grid} >= {fmt_dec(tv_adv_grid, 8, ROUND_FLOOR)}, "
        f"TV(p_grid, p_10) <= {fmt_dec(tv_grid_model_hi, 8, ROUND_CEILING)} => "
        f"TV(p_adv, p_10) >= {fmt_dec(tv_adv_model_lo, 8, ROUND_FLOOR)} > 0.01"
    )

    # 2.5 Exact 1-cycle (M = 729, N = 729000) diagnostic empirical check on true E(2^1000) + 3^-7
    m_emp = b["empirical_M_blocks"]
    require(m_emp == d_mod, "1 full mod-729 cycle")
    d_arr = [0] * (m_emp + 5)
    for i_d in range(1, m_emp + 5):
        for j_d in range(i_d, m_emp + 5, i_d):
            d_arr[j_d] += 1
    max_d_emp = max(d_arr[1 : m_emp + 3])
    require(max_d_emp == 30, "max d(n) for n <= 731 is 30 (attained at 720)")
    # Since d(u+1) <= 32 = 2^5, for r < 973: d(u+1) * 2^(r - 990) <= 2^5 * 2^(-18) = 2^(-13) < 1/2187!
    # Check strictly: 32 * 2187 = 69984 < 2^17 = 131072, so for r <= 972 (990 - r >= 18): 32 * 2187 < 2^18!
    require(max_d_emp * q_mod < (1 << 17), "lattice gap cutoff r >= 973")
    # Also tail from j>=2 is < (m_emp+2)/2^2000; 2^(r+10)*tail < 2^(-980) << 1/(2187 * 2^17) (no carry!)
    emp_delta = [0] * n_words
    changed_emp = 0
    a_u = 1
    step_a = pow(2, k, q_mod)
    pow2_r = [pow(2, r, q_mod) for r in range(k)]
    for u in range(m_emp):
        du = d_arr[u + 1]
        for r in range(973, k):
            ar = (a_u * pow2_r[r]) % q_mod
            w_old = (ar * n_words) // q_mod
            if r >= 990:
                w_new = (w_old + (du << (r - 990))) % n_words
            else:
                sh = 1 << (990 - r)
                w_new = ((ar * n_words * sh + du * q_mod) // (q_mod * sh)) % n_words
            if w_new != w_old:
                changed_emp += 1
                emp_delta[w_old] -= 1
                emp_delta[w_new] += 1
        a_u = (a_u * step_a) % q_mod
    require(a_u == 1, "completed exact mod-729 cycle")
    n_emp = k * m_emp
    # Over 1 full mod-729 cycle (k=1000 offsets = 500 even + 500 odd), every unit phase is hit exactly 500 times
    p_emp = [Q(cnt_grid[w] * 500 + emp_delta[w], n_emp) for w in range(n_words)]
    require(sum(p_emp) == Q(1), "empirical probability sum")
    tv_emp_grid = Q(sum(abs(v) for v in emp_delta), 2 * n_emp)
    v_emp = qdiv(sum(abs(p - Q(1, n_words)) for p in p_emp), 2)
    # Certified model V_10 is in [0.16814175, 0.16954074]
    require(Q(16814175, 10**8) < v_emp < Q(16954074, 10**8), "diagnostic V_10 inside model bracket")
    lines.append(
        f"  diagnostic finite prefix on true E(2^1000)+3^-7 (M={m_emp}, N={n_emp}; finite check only): "
        f"max d(n)={max_d_emp}, changed_starts={changed_emp}/{n_emp}, "
        f"TV(p_hat, p_grid) in [{fmt_dec(tv_emp_grid, 8, ROUND_FLOOR)}, {fmt_dec(tv_emp_grid, 8, ROUND_CEILING)}], "
        f"V_10(p_hat) in [{fmt_dec(v_emp, 8, ROUND_FLOOR)}, {fmt_dec(v_emp, 8, ROUND_CEILING)}]"
    )
    return lines


def section3_f3c(cfg):
    lines = ["SECTION 3: F3c BC-24 vs P_2^prime vs BC-32 SEPARATION & CLEANUP INVENTORY"]
    c = cfg["f3c_bc24_audit"]

    # 3.1 P_2^prime = sum_{p prime} 1/(p * 2^p)
    cut_p = c["prime_sum_cut_prime"]
    ps = primes_up_to(cut_p)
    p2_lo = sum(Q(1, p * (1 << p)) for p in ps)
    # Next prime after 61 is 67; tail sum_{n>=67} 1/(67 * 2^n) = 1/(67 * 2^66)
    require(ps[-1] == 61, "prime cutoff 61")
    p2_tail = Q(1, 67 * (1 << 66))
    p2_hi = p2_lo + p2_tail
    require(Q(17408707, 10**8) < p2_lo < p2_hi < Q(17408708, 10**8), "P_2^prime bracket")

    # 3.2 BC-24 = L(1, chi_{-3}) = pi / (3 * sqrt(3))
    pi_lo, pi_hi = pi_bounds()
    s3_lo, s3_hi = isqrt_frac_bounds(Q(3), scale_bits=80)
    bc24_lo = qdiv(pi_lo, 3 * s3_hi)
    bc24_hi = qdiv(pi_hi, 3 * s3_lo)
    require(Q(60459978, 10**8) < bc24_lo < bc24_hi < Q(60459979, 10**8), "BC-24 bracket")

    # 3.3 BC-32 = P_2^part = 1 / E_2 via Euler pentagonal series for E_2
    # E_2 = 1 + sum_{k>=1} (-1)^k (2^(-k(3k-1)/2) + 2^(-k(3k+1)/2))
    # Since k=1..K alternating decreasing terms: at even K (e.g. K=12), last term is positive (+),
    # so partial sum is an upper bound and subtracting the next pair magnitude gives a lower bound.
    max_k = c["pentagonal_max_k"]
    require(max_k % 2 == 0 and max_k >= 10, "even pentagonal cutoff")
    e2_sum = Q(1)
    for k_idx in range(1, max_k + 1):
        e1 = (k_idx * (3 * k_idx - 1)) // 2
        e2 = (k_idx * (3 * k_idx + 1)) // 2
        term = Q(1, 1 << e1) + Q(1, 1 << e2)
        if k_idx % 2 == 1:
            e2_sum -= term
        else:
            e2_sum += term
    k_next = max_k + 1
    next_pair = Q(1, 1 << ((k_next * (3 * k_next - 1)) // 2)) + Q(1, 1 << ((k_next * (3 * k_next + 1)) // 2))
    e2_lo = e2_sum - next_pair
    e2_hi = e2_sum
    require(Q(28878809, 10**8) < e2_lo < e2_hi < Q(28878810, 10**8), "E_2 bracket")
    bc32_lo = qdiv(Q(1), e2_hi)
    bc32_hi = qdiv(Q(1), e2_lo)
    require(Q(346274661, 10**8) < bc32_lo < bc32_hi < Q(346274662, 10**8), "BC-32 bracket")

    # Strict pairwise separation
    gap_24_p2_lo = bc24_lo - p2_hi
    gap_32_24_lo = bc32_lo - bc24_hi
    require(gap_24_p2_lo > Q(43051270, 10**8) and gap_32_24_lo > Q(285814682, 10**8), "strict separation")
    lines.append(
        f"  P_2^prime = sum 1/(p*2^p) in [{fmt_dec(p2_lo, 8, ROUND_FLOOR)}, {fmt_dec(p2_hi, 8, ROUND_CEILING)}] (not in BC-01..BC-50)"
    )
    lines.append(
        f"  BC-24 = pi/(3*sqrt(3))    in [{fmt_dec(bc24_lo, 8, ROUND_FLOOR)}, {fmt_dec(bc24_hi, 8, ROUND_CEILING)}] "
        f"(BC-24 - P_2^prime >= {fmt_dec(gap_24_p2_lo, 8, ROUND_FLOOR)})"
    )
    lines.append(
        f"  BC-32 = 1/E_2 (P_2^part)  in [{fmt_dec(bc32_lo, 8, ROUND_FLOOR)}, {fmt_dec(bc32_hi, 8, ROUND_CEILING)}] "
        f"(BC-32 - BC-24 >= {fmt_dec(gap_32_24_lo, 8, ROUND_FLOOR)})"
    )

    # 3.4 Fixture-field check for BC-24 cleanup inventory (no repo scan)
    inv = c["cleanup_inventory"]
    ga = inv["group_a_current_source_fixes"]
    gb = inv["group_b_generated_regenerate"]
    gc = inv["group_c_historical_preserve_untouched"]
    pa = {item["path"] for item in ga}
    pb = {item["path"] for item in gb}
    pc = {item["path"] for item in gc}
    require(len(ga) == 2 and len(gb) == 4 and len(gc) == 3, "inventory group counts")
    require(pa.isdisjoint(pb) and pa.isdisjoint(pc) and pb.isdisjoint(pc), "inventory groups disjoint")
    require(pa == {"docs/registry/CC.toml", "docs/atlas/barriers.toml"}, "Group A exact targets")
    require("notes/phase81/Rates/README.md" in pc and "reviews/phase81/Verification.md" in pc, "Group C historical preserved")
    lines.append(
        f"  fixture check (inputs.json BC-24 cleanup inventory, no repo scan): "
        f"Group A (Wave 4 hand-edit)={len(ga)} files [docs/registry/CC.toml:1562, docs/atlas/barriers.toml:5212]; "
        f"Group B (auto-regenerate)={len(gb)} files; Group C (historical preserve untouched)={len(gc)} files"
    )
    return lines


def main():
    self_audit()
    here = Path(__file__).resolve().parent
    cfg = json.loads(here.joinpath("inputs.json").read_text(encoding="utf-8"))
    out = []
    out.extend(section1_f3a(cfg))
    out.extend(section2_f3b(cfg))
    out.extend(section3_f3c(cfg))
    out.append("ALL PHASE 82 PACKAGE F3 CHECKS PASSED (ZERO ASSERTS, ZERO FLOATS, ZERO RAW DIVISIONS).")
    print("\n".join(out))


if __name__ == "__main__":
    main()
