"""Deterministic certificate checkers. No search or database dependency."""

from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache, partial
from math import gcd, isqrt, lcm, prod

import representation_synthesis as toolbox

from .log_nullspace import target_enclosure

from .discovery import (
    PHASE42_SCOPE, PHASE44_ADAPTERS, PHASE45_ADAPTERS, PHASE46_ADAPTERS, bbp_polylog, candidate,
    euler_poly_operator_classify, increment_doubling,
    legendre_window, ln2_transition_menu, ln2_twelve_node_endpoint, mixed_degree_word_law,
    phase42_result, phi_undilated_order_test, stern_clock,
)

LOG = "rational-log"
DIGITS = "quadratic-digit-law"
GAUSSIAN = "gaussian-arctangent"
QUADRATIC = "quadratic-l-value"

PHASE43_ADAPTERS = {
    "mixed-degree-word-law": (mixed_degree_word_law, "Polynomial clocks with periodic signed coefficients",
                              "Phase 43 E1.2 algebraic word laws"),
    "phi-undilated-order": (phi_undilated_order_test, "Undilated phi(-1/2)/d",
                            "Phase 43 E3 half-period peeling and binary word laws"),
    "euler-poly-operator": (euler_poly_operator_classify, "Polynomial Euler operators on E and E^3",
                             "Phase 43 E4 zero-row and odd-order obstructions"),
    "increment-doubling": (increment_doubling, "Reciprocal-minus and reciprocal Fermat series",
                           "Phase 43 increment-doubling digit-frequency series and binary complement"),
    "legendre-window": (legendre_window, "Local post-clearing windows for ln 2 and BC-24", None),
    "ln2-transition-menu": (ln2_transition_menu, "Seven ln 2 representations at common binary shifts", None),
    "ln2-twelve-node-endpoint": (ln2_twelve_node_endpoint, "The corrected 12-node ln 2 depth threshold", None),
}

CAPABILITIES = {
    LOG: {
        "targets": "Finite rational combinations of logarithms of positive rationals",
        "generation": "Bounded rational nodes, sparse supports and bounded rational coefficients",
        "transformations": "Prime-vector identities, vanishing moments and rational cutoff slopes",
        "check": "Prime valuations, exact Taylor prefixes, signed remainders and prime bands",
        "certificate": "Canonical target, scheduled nodes, exact moments and replayed bounds",
        "finite_arithmetic": True,
        "asymptotic": "Prime-number-theorem rate for good primes when terminal nonvanishing is certified",
        "unsupported": "Classical digit laws, general staggered zero bands and unresolved exceptional-prime rates",
    },
    DIGITS: {
        "targets": "Registered Euler, theta and explicit quadratic-exponent grammars",
        "generation": "Bounded scalar and ordered pair parameter grids",
        "transformations": "Dilation, Euler derivative, rational scaling and sign of q",
        "check": "Periodic residue and phase cycles with the oriented endpoint rule",
        "certificate": "Automaton input, exact site/word laws, discrepancy and scope",
        "finite_arithmetic": True,
        "asymptotic": "GF-255/GF-257 scalar and two-coordinate laws, including clock-conditioned coupling",
        "unsupported": "Three or more series, sums of input coordinates and off-template supports",
    },
    GAUSSIAN: {
        "targets": "pi, pi/4 and arctangent of a rational",
        "generation": "Bounded integer-weight combinations of rational arctangent nodes",
        "transformations": "Addition and rational scaling after clearing denominators",
        "check": "Exact Gaussian rational unit products, branch enclosures and optional rational Taylor prefixes",
        "certificate": "Target and nodes, cleared exponents, exact product, angle enclosure",
        "finite_arithmetic": True,
        "asymptotic": None,
        "unsupported": "Digit laws and denominator rates for Gaussian series",
    },
    QUADRATIC: {
        "targets": "BC-24, BC-25 and BC-26",
        "generation": "The native series and the registered GF-251 three-node transformations",
        "transformations": "Exact tangent or hyperbolic tangent addition in a quadratic field",
        "check": "Quadratic-field identity, rational tail, finite bands and GF-251 theorem applicability",
        "certificate": "Corpus identity, exact field relation, branch proof and finite prime-band replay",
        "finite_arithmetic": True,
        "asymptotic": "GF-251 for BC-24 and BC-25 with the registered exceptional prime set",
        "unsupported": "Arbitrary quadratic fields, unrestricted transformations and digit laws",
    },
    "approximation-family": {"finite_arithmetic": False, "asymptotic": None, "unsupported": "Planned adapter"},
    "bbp-polylog": {"finite_arithmetic": True, "asymptotic": None,
                    "targets": "Hexadecimal slot values and rational-argument polylogarithms"},
    "gaussian-log": {"finite_arithmetic": True, "asymptotic": None,
                     "targets": "Principal logarithms of right-half-plane Gaussian rationals"},
    "quadratic-log": {"finite_arithmetic": True, "asymptotic": None,
                      "targets": "Positive real quadratic-field logarithms"},
    "log-chamber": {"finite_arithmetic": True, "asymptotic": None,
                     "targets": "Two-group dyadic schedules and their normalized closure optima"},
    "stern-clock": {"finite_arithmetic": True, "asymptotic": "GF-277",
                     "targets": "Positive Stern series on distinct polynomial degrees"},
}


CAPABILITIES.update({action: {"finite_arithmetic": True, "check": scope,
                              "asymptotic": {"log-identity": "GF-265", "quadratic-word-law": "GF-272",
                                             "coupled-recoding": "GF-274", "stern-residues": "GF-277",
                                             "kempner-mahler": "GF-278"}.get(action)}
                     for action, scope in PHASE42_SCOPE.items()})
CAPABILITIES.update({action: {"finite_arithmetic": True, "targets": target, "asymptotic": asymptotic}
                     for action, (_, target, asymptotic) in PHASE43_ADAPTERS.items()})
CAPABILITIES.update({action: {"finite_arithmetic": True, "targets": target,
                             "asymptotic": "Paper proof instances" if action in {
                                 "arithmetic-balance-certificate", "polynomial-phase-order", "divisibility-chain-reflection",
                                 "gould-discrepancy", "kempner-multiradix-order", "theta-prime-power-core"} else None}
                     for action, (_, target) in PHASE44_ADAPTERS.items()})
CAPABILITIES.update({action: {"finite_arithmetic": True, "targets": target,
                             "asymptotic": "Paper proof instances with checked hypotheses" if action in {
                                 "phase45-polynomial-order", "phase45-lambert-chain", "phase45-stoneham",
                                 "phase45-factorial"} else None}
                     for action, (_, target) in PHASE45_ADAPTERS.items()})
CAPABILITIES.update({action: {"finite_arithmetic": True, "targets": target,
                             "asymptotic": "Paper proof or Conditional where specified"}
                     for action, (_, target) in PHASE46_ADAPTERS.items()})


class Rejected(ValueError):
    """An exact mathematical condition failed."""


class Unsupported(ValueError):
    """No implemented theorem checker covers the input."""


def target_record(value):
    return {str(p): str(a) for p, a in toolbox.exponent_vector(value).items()}


def log_parameters(spec):
    toolbox.fields(spec, "target nodes coefficients slopes moment exact_order b N shift max_cutoff window_cap zero_bands",
                   required="target nodes coefficients slopes")
    nodes = toolbox.node_vector(spec["nodes"], 64)
    coefficients = toolbox.rational_vector(spec["coefficients"])
    slopes = toolbox.rational_vector(spec["slopes"])
    if len(nodes) != len(coefficients) or len(nodes) != len(slopes) or any(s <= 0 for s in slopes):
        raise ValueError("each node needs one coefficient and one positive slope")
    weights = defaultdict(F)
    for node, slope, coefficient in zip(nodes, slopes, coefficients):
        weights[node, slope] += coefficient
    rows = [(x, slope, a) for (x, slope), a in sorted(weights.items()) if a]
    # The legacy input validator needs one node even when the scheduled series is empty.
    rows = rows or [(F(-1, 2), F(1), F(0))]
    exact_order = spec.get("exact_order", False)
    if type(exact_order) is not bool:
        raise ValueError("exact_order must be Boolean")
    output = dict(
        target=target_record(spec["target"]), nodes=[str(x) for x, _, _ in rows],
        coefficients=[str(a) for _, _, a in rows], slopes=[str(s) for _, s, _ in rows],
        moment=toolbox.integer(spec.get("moment", 0), "moment order", 0, 16), exact_order=exact_order,
        b=toolbox.integer(spec.get("b", 2), "radix", 2),
        N=toolbox.integer(spec.get("N", 1), "clock", 1),
        max_cutoff=toolbox.integer(spec.get("max_cutoff", 512), "maximum cutoff", 1, toolbox.LOG_IDENTITY_LIMIT),
        window_cap=toolbox.integer(spec.get("window_cap", 64), "window cap", 0, 2048),
    )
    band_points = sorted(set(toolbox.rational_vector(spec.get("zero_bands", []))))
    if any(t <= 0 or any(s // t > output["max_cutoff"] for _, s, _ in rows) for t in band_points):
        raise ValueError("band test points must be positive with finite cutoffs within max_cutoff")
    output["zero_bands"] = list(map(str, band_points))
    if "shift" in spec:
        output["shift"] = toolbox.integer(spec["shift"], "shift")
    return output


def observation_window(prefix, enclosure, radix, cap):
    """Count consecutive certified matching radix digits after the integer point."""
    lo, hi = enclosure
    if not (lo // 1 == prefix // 1 == hi // 1):
        return 0
    left, right = 0, cap + 1
    while right - left > 1:
        width = (left + right) // 2
        scale = radix**width
        if lo * scale // 1 == prefix * scale // 1 == hi * scale // 1:
            left = width
        else:
            right = width
    return left


def metric(unit, direction, lo, hi=None):
    return {"unit": unit, "direction": direction, "bounds": [lo, lo if hi is None else hi]}


def set_metric(unit, items):
    return {"unit": unit, "direction": "max", "members": sorted(items)}


def prime_cancellations(nodes, weights, result, base):
    """Compare the actual reduced prefix with the exact termwise lcm bound."""
    rows = [(x, a, k) for x, a, k in zip(nodes, weights, result["cutoffs"]) if a and k]
    if sum(k for _, _, k in rows) > 4096:
        return {"status": "unsupported", "reason": "prefix layer replay exceeds 4096 exact summands"}
    dyadic = base == 2 and all(not (x.denominator & (x.denominator-1)) for x, _, _ in rows)
    outer_height = max((toolbox.depth(x.denominator, 2) * k for x, _, k in rows), default=0)
    endpoint, earlier_depth = F(0), 0
    schedule_denominator = 1
    for x, a, cutoff in rows:
        power = -a
        for j in range(1, cutoff + 1):
            power *= -x
            term = power / j
            schedule_denominator = lcm(schedule_denominator, term.denominator)
            if dyadic:
                if j == cutoff and toolbox.depth(x.denominator, 2) * j == outer_height:
                    endpoint += term
                else:
                    earlier_depth = max(earlier_depth, toolbox.depth(term.denominator, 2))
    bound = toolbox.coprime_part(schedule_denominator, base)
    reduced = toolbox.coprime_part(result["prefix"].denominator, base)
    removed = bound // reduced
    pool = set().union(*(toolbox.factor(x.denominator) for x in nodes),
                       *(toolbox.factor(a.denominator) for a in weights))
    pool.update(p for j in range(2, max(result["cutoffs"], default=0) + 1) for p in toolbox.factor(j))
    record = {"status": "verified", "termwise_off_radix_lcm": bound,
              "cancelled_prime_depths": {p: toolbox.depth(removed, p) for p in sorted(pool) if removed % p == 0}}
    if dyadic:
        endpoint_depth = toolbox.depth(endpoint.denominator, 2)
        attained = endpoint_depth if endpoint_depth > earlier_depth else None
        if attained is not None and attained != result["unshifted_radix_depth"]:
            raise AssertionError("strict dyadic endpoint depth differs from reduced prefix depth")
        record["dyadic_depth"] = dict(geometric_endpoint=outer_height, endpoint_depth=endpoint_depth,
                                      other_terms_depth_upper=earlier_depth, attained_depth=attained)
    return record


def log_check(spec):
    spec = log_parameters(spec)
    nodes, weights = (tuple(map(F, spec[key])) for key in ("nodes", "coefficients"))
    active = toolbox.active_nodes(nodes, weights)
    target = toolbox.exponent_vector(spec["target"])
    observed = toolbox.prime_log_vector(active, target)
    if observed != target:
        raise Rejected("target prime-exponent equations failed")
    moment_count = max(len(active), spec["moment"] + 1)
    moments = [sum((a * x**j for x, a in active), F(0)) for j in range(1, moment_count + 1)]
    order = next((j for j, value in enumerate(moments) if value), None)
    requested = spec["moment"]
    if (spec["exact_order"] and order != requested) or (order is not None and order < requested):
        raise Rejected("moment cancellation failed")
    slope_values = list(map(F, spec["slopes"]))
    band_tests = []
    for t in map(F, spec["zero_bands"]):
        value = sum((a * toolbox.logarithm_prefix(x, s // t) for x, a, s in zip(nodes, weights, slope_values)), F(0))
        if value:
            raise Rejected("submitted zero-band point has a nonzero rational prefix")
        band_tests.append([t, value])
    kernel_spec = {k: v for k, v in spec.items() if k not in {"moment", "exact_order", "window_cap", "zero_bands"}}
    result = toolbox.multicutoff(kernel_spec, keep_finite=True)
    b, shift = spec["b"], result["shift"]
    shifted = result["shifted_prefix"]
    lo, hi = result["signed_error_enclosure"]
    scale = b**shift
    prefix = result["prefix"]
    # Refine the finite signed remainder using an independent target enclosure.
    if target:
        target_lo, target_hi = target_enclosure(tuple(sorted(target.items())), 128)
        lo, hi = max(lo, target_lo - prefix), min(hi, target_hi - prefix)
    absolute_lo = min(abs(lo), abs(hi)) if lo * hi > 0 else F(0)
    absolute_hi = max(abs(lo), abs(hi))
    window = observation_window(shifted, (shifted + lo * scale, shifted + hi * scale), b, spec["window_cap"])
    depth = result["shifted_radix_depth"]
    usable_window = max(0, window - depth)
    unshifted_depth = result["unshifted_radix_depth"]
    full_precision = [toolbox.precision_bits(absolute_hi),
                      toolbox.precision_bits(absolute_lo) if absolute_lo else None]
    q0 = toolbox.coprime_part(prefix.denominator, b)
    primary = prefix.denominator // q0
    # BA-127 uses a full radix power in the reduced denominator and P >= 1.
    overhang = None
    if absolute_lo > F(1, b**unshifted_depth):
        overhang = True
    elif absolute_hi <= F(1, b**unshifted_depth):
        overhang = False
    pre_clearing = dict(
        unshifted_radix_depth=unshifted_depth,
        exact_radix_power=primary == b**unshifted_depth,
        numerator=prefix.numerator,
        primary_residue=(prefix.numerator * pow(q0, -1, primary)) % primary,
        off_radix_residue=(prefix.numerator * pow(primary, -1, q0)) % q0,
        precision_before_clearing=overhang,
        masking_certified=bool(overhang and primary == b**unshifted_depth and absolute_hi <= F(1, b)),
    )
    cancellations = prime_cancellations(nodes, weights, result, b)
    if "dyadic_depth" in cancellations:
        cancellations["dyadic_depth"]["clock_parity"] = spec["N"] % 2
    templates = toolbox.template_verdicts(None, active)
    template_matches = ["rational-prefix", "analytic-tail"]
    if result["rho"] is not None:
        template_matches.append("prime-band")
    if result["precision_shifted_depth_per_bit_limsup_enclosure"] is not None:
        template_matches.append("local-depth")
    finite = dict(
        profile=f"finite/radix={b}/shift={shift}/window-cap={spec['window_cap']}",
        evidence="Finite certificate", normalization="one reduced shifted prefix",
        objectives={
            "off_radix_log": metric("nats", "min", *toolbox.odd_log_enclosure(result["off_radix_denominator"])),
            "shifted_denominator_log": metric("nats", "min", *toolbox.odd_log_enclosure(shifted.denominator)),
            "radix_depth": metric("radix digits", "min", result["shifted_radix_depth"]),
            "absolute_approximation_error": metric("absolute error", "min", absolute_lo, absolute_hi),
            "matched_window": metric("radix digits, capped", "max", window),
            "usable_post_clearing_window": metric("radix digits, capped", "max", usable_window),
            "node_height": metric("max reduced numerator or denominator", "min",
                                  max((x.denominator for x, a in zip(nodes, weights) if a), default=0)),
            "pre_clearing_overhang": metric("certified flag, unresolved in [0,1]", "min",
                                           *([0, 1] if overhang is None else [int(overhang)] * 2)),
            "template_compatibility": set_metric("template", template_matches),

            "numerator_height": metric("bits", "min", abs(shifted.numerator).bit_length()),
            "coefficient_height": metric("max height of reduced numerator or denominator", "min",
                                         max((max(abs(a.numerator), a.denominator) for a in weights if a), default=0)),
            "support": metric("scheduled nodes", "min", len(result["rows"])),
        })
    q = result["off_radix_denominator"]
    finite["objectives"]["off_radix_log"]["order_key"] = q
    finite["objectives"]["shifted_denominator_log"]["order_key"] = shifted.denominator
    prime_pool = set().union(*(toolbox.factor(x.denominator) for x in nodes),
                             *(toolbox.factor(a.denominator) for a in weights))
    prime_pool.update(p for j in range(2, max(result["cutoffs"], default=0) + 1) for p in toolbox.factor(j))
    retained = {p: toolbox.depth(q, p) for p in prime_pool if q % p == 0}
    if prod(p**e for p, e in retained.items()) != q:
        raise AssertionError("retained prime depths do not reconstruct denominator")
    finite["objectives"]["retained_prime_powers"] = set_metric(
        "certified prime power", [p**k for p, e in retained.items() for k in range(1, e + 1)])
    finite["objectives"]["retained_prime_count"] = metric("distinct off-radix primes", "min", len(retained))
    # Reuse the exact order checker. A hard factorization can leave only bounds.
    period_reason = None
    try:
        period = toolbox.binary_period(q, prime_pool, base=b)
        period_bounds = [period, period]
    except toolbox.SearchLimit as error:
        period = None
        period_bounds = [1, q]
        period_reason = str(error)
    finite["objectives"]["orbit_period"] = metric("radix shifts after clearing", "min", *period_bounds)
    profiles = [finite]
    theorem_ids = []
    missing = ["a distributional theorem for the complete logarithm"]
    if result["rho"] is not None:
        theorem_ids.append("GF-235")
        scope = "full-off-radix" if result["full_off_radix_rate_established"] else "good-primes"
        excluded = result["excluded_good_primes"] if scope == "good-primes" else []
        profiles.append(dict(
            profile=f"asymptotic/{scope}/radix={b}/excluded={excluded}/native-clock",
            evidence="Lean-supported paper proof", normalization="per native schedule step",
            objectives={"denominator_rate": metric("nats per native step, exact limit", "min", result["rho"])}))
        rate = result["good_rate_nats_per_bit"]
        if rate is not None:
            actual = result["actual_precision_slope_established"]
            definition = "actual precision, enclosed" if actual else "certified upper bound"
            profiles.append(dict(
                profile=f"asymptotic/{scope}/radix={b}/excluded={excluded}/precision/{definition}",
                evidence="Lean-supported paper proof", normalization="per bit of actual approximation precision",
                objectives={"denominator_rate": metric(f"nats per bit, {definition}", "min",
                                                        *(rate if actual else [rate[1], rate[1]]))}))
    else:
        missing.append(result["terminal_band_reason"])
    if not result["actual_precision_slope_established"]:
        missing.append("noncancelling leading real remainder")
    depth_enclosure = result["precision_shifted_depth_per_bit_limsup_enclosure"]
    if b == 2 and depth_enclosure is None and result["rows"]:
        missing.append("matching reduced binary depth lower bound")
    if period_reason is not None:
        missing.append(period_reason)
    if result["exceptional_node_primes"]:
        missing.append("local rates at off-radix node primes")
    if b == 2 and result["precision_shifted_depth_per_bit_upper"] is not None:
        depth_upper = result["precision_shifted_depth_per_bit_upper"]
        definition = "limsup enclosure" if depth_enclosure is not None else "certified upper bound"
        depth_metrics = depth_enclosure or [depth_upper, depth_upper]
        depth_objective = metric(f"binary digits per bit, {definition}", "min", *depth_metrics)
        profiles.append(dict(
            profile=f"asymptotic/binary-depth/{definition}",
            evidence="Lean-supported paper proof", normalization="precision-matched binary shift",
            objectives={"radix_depth_rate": depth_objective}))
        rate = result["full_odd_rate_nats_per_bit"]
        if rate is not None:
            # The off-radix term has a limit when the precision slope is certified.
            # Otherwise the total only has a proved upper bound.
            ln2_lo, ln2_hi = toolbox.log_near_one(2, 16)
            exact = depth_enclosure is not None and result["actual_precision_slope_established"]
            kind = "limsup enclosure" if exact else "certified upper bound"
            bound = rate[1] + depth_metrics[1] * ln2_hi
            lower = rate[0] + depth_metrics[0] * ln2_lo if exact else bound
            objectives = {
                "total_denominator_rate": metric(f"nats per bit, {kind}", "min", lower, bound),
                "radix_depth_rate": depth_objective,
                "off_radix_rate": metric("nats per bit", "min", *rate),
                "coefficient_height": finite["objectives"]["coefficient_height"],
                "support": finite["objectives"]["support"],
            }
            # Distinct metric definitions get distinct scopes even if a bound equals a limit.
            rate_kind = "limit enclosure" if result["actual_precision_slope_established"] else "upper bound"
            profiles.append(dict(
                profile=f"asymptotic/binary-joint/total={kind}/depth={definition}/odd={rate_kind}",
                evidence="Lean-supported paper proof", normalization="precision-matched binary shift",
                objectives=objectives))
            if exact:
                profiles.append(dict(
                    profile=f"combined/{finite['profile']}/precision-matched-binary-rates",
                    evidence="Lean-supported paper proof",
                    normalization="common finite shift and cap with asymptotic rates per bit",
                    objectives={**finite["objectives"], **objectives}))
    return dict(status="exact_identity_verified", finite_status="exact_finite_arithmetic_result",
                asymptotic_status="asymptotic_result_certified" if theorem_ids else "unsupported_operation",
                mathematical_evidence="Finite certificate", parameters=spec, moments=moments,
                vanishing_order=order, target_prime_exponents=observed, finite_window=window,
                retained_off_radix_primes=retained, orbit_period=period, orbit_period_bounds=period_bounds,
                zero_band_tests=band_tests, profiles=profiles,
                theorem_ids=theorem_ids,
                verified_hypotheses=["target prime-exponent equations", "requested moments",
                                     "fixed rational Taylor nodes and positive rational cutoff slopes"],
                missing_hypotheses=missing, template_checks=templates, pre_clearing=pre_clearing,
                actual_precision_bits=full_precision, refined_signed_error_enclosure=[lo, hi],
                usable_post_clearing_window=usable_window,
                retained_prime_cancellations=cancellations,
                **{key: result[key] for key in (
                    "rows", "cutoffs", "shift", "prefix", "shifted_prefix", "signed_error_enclosure",
                    "precision_bits", "odd_denominator", "off_radix_denominator", "exceptional_node_primes",
                    "full_odd_prefix_denominator", "exceptional_coefficient_primes", "excluded_good_primes",
                    "precision_slope_bits", "actual_precision_slope_established",
                    "radix_prime_depth_slopes_upper", "radix_depth_endpoint_sums",
                    "precision_shifted_depth_per_bit_limsup", "precision_shifted_depth_per_bit_upper",
                    "precision_shifted_depth_per_bit_limsup_enclosure",
                    "rho", "terminal_nonzero_through", "cells",
                )})


def digit_parameters(spec):
    toolbox.fields(spec, "b series widths stride offset requested_order discrepancy", required="series")
    b = toolbox.integer(spec.get("b", 2), "radix", 2)
    rows = []
    if isinstance(spec["series"], (list, tuple)) and len(spec["series"]) > 2:
        raise Unsupported("the quadratic law covers at most two series")
    for row in toolbox.array(spec["series"], "series", 1, 2):
        toolbox.qseries_parameters(row)
        d = toolbox.integer(row.get("d", 1), "denominator", 1, 4096)
        multiplier = toolbox.integer(row.get("multiplier", 1), "multiplier", -10**9, 10**9)
        if not multiplier:
            raise ValueError("multiplier must be nonzero")
        common = gcd(d, multiplier)
        d //= common
        if gcd(b, d) != 1:
            raise Unsupported("reduced denominator is not coprime to the radix")
        rows.append(dict(row, d=d, multiplier=multiplier // common,
                         derivative=row.get("derivative", 0), dilation=row.get("dilation", 1),
                         q_sign=row.get("q_sign", 1)))
    return dict(b=b, series=rows, widths=spec.get("widths", [1] * len(rows)),
                stride=spec.get("stride", 1), offset=spec.get("offset", 0),
                requested_order=spec.get("requested_order", 1), discrepancy=spec.get("discrepancy", True))


def digit_check(spec):
    spec = digit_parameters(spec)
    result = toolbox.qseries_automaton(spec)
    complete_clock = spec["stride"] == 1
    for row in result["marginals"]:
        row["simple_normality"] = (row["order"] >= 1) if complete_clock else None
        row["sampled_single_digit_uniform"] = row["order"] >= 1
        row["finite_state_dimension"] = 0
        row["finite_state_strong_dimension"] = 0
    paired = len(spec["series"]) == 2
    return dict(
        **result, asymptotic_status="asymptotic_result_certified", parameters=spec,
        theorem_ids=["GF-255", "GF-257"] if paired else ["GF-255"],
        verified_hypotheses=["one or two quadratic supports with growing gaps",
                             "radix-compatible specialization and reduced coprime denominators",
                             "exact oriented site weights summing to one"],
        missing_hypotheses=[], exceptional_primes=[],
        clock_scope="all starts" if complete_clock else "specified start-position progression",
        joint_scope="coordinate word laws" if paired else None,
    )


def field_product(left, right, radicand):
    a, b = left
    c, d = right
    return a * c + radicand * b * d, a * d + b * c


def field_power(z, n, radicand):
    if n < 0:
        a, b = z
        norm = a*a - radicand*b*b
        z, n = (a / norm, -b / norm), -n
    value = F(1), F(0)
    while n:
        if n % 2:
            value = field_product(value, z, radicand)
        z = field_product(z, z, radicand)
        n //= 2
    return value


def unit_ratio(x):
    return ((1 - x*x) / (1 + x*x), 2*x / (1 + x*x))


@lru_cache(maxsize=4096)
def atan_interval(x, terms):
    if abs(x) > 1:
        lo, hi = atan_interval(F(1), terms)
        a, b = atan_interval(1 / abs(x), terms)
        reflected = (2 * lo - b, 2 * hi - a)
        return reflected if x > 0 else (-reflected[1], -reflected[0])
    # Contract the endpoint with arctan(1) = arctan(1/2) + arctan(1/3).
    if abs(x) == 1:
        left, right = (atan_interval(t, terms) for t in (F(1, 2), F(1, 3)))
        result = [a + b for a, b in zip(left, right)]
        return tuple(result) if x > 0 else (-result[1], -result[0])
    s, power = F(0), x
    for j in range(terms):
        s += power / (2*j + 1)
        power *= -x*x
    return tuple(sorted((s, s + power / (2*terms + 1))))


def gaussian_parameters(spec):
    toolbox.fields(spec, "target nodes coefficients cutoff", required="target nodes coefficients")
    argument = {"pi": F(1), "pi/4": F(1)}.get(spec["target"]) if isinstance(spec["target"], str) else None
    weight = 4 if spec["target"] == "pi" else 1
    if argument is None:
        argument = toolbox.rational(spec["target"])
    nodes, coefficients = map(toolbox.rational_vector, (spec["nodes"], spec["coefficients"]))
    if len(nodes) != len(coefficients) or len(nodes) > 16:
        raise ValueError("use at most sixteen arctangent nodes with one coefficient each")
    terms = defaultdict(F)
    for x, a in zip(nodes, coefficients):
        if x:
            terms[abs(x)] += a if x > 0 else -a
    rows = [(x, a) for x, a in sorted(terms.items()) if a]
    parameters = dict(target=spec["target"] if spec["target"] in ("pi", "pi/4") else str(argument),
                      nodes=[str(x) for x, _ in rows], coefficients=[str(a) for _, a in rows])
    if "cutoff" in spec:
        parameters["cutoff"] = toolbox.integer(spec["cutoff"], "arctangent terms per node", 1, 512)
        if any(x >= 1 for x, _ in rows):
            raise Unsupported("finite Taylor costs require arctangent nodes of modulus below one")
    return parameters, argument, weight, rows


def gaussian_check(spec):
    spec, argument, weight, rows = gaussian_parameters(spec)
    differences = defaultdict(F, rows)
    differences[abs(argument)] -= weight if argument >= 0 else -weight
    denominator = lcm(*(a.denominator for a in differences.values()))
    exponents = [(x, int(a * denominator)) for x, a in sorted(differences.items()) if a and x]
    if sum(abs(e) for _, e in exponents) > 4096:
        raise toolbox.SearchLimit("Gaussian cleared exponent budget exceeded")
    product = F(1), F(0)
    for x, e in exponents:
        product = field_product(product, field_power(unit_ratio(x), e, -1), -1)
    if product != (1, 0):
        raise Rejected("Gaussian rational unit product differs from one")
    for terms in (8, 32, 128):
        low = high = F(0)
        for x, e in exponents:
            a, b = sorted(e * bound for bound in atan_interval(x, terms))
            low += a
            high += b
        # A cleared angle with unit product one is a multiple of pi, and pi > 3.
        if -3 < low <= high < 3:
            break
        if low > 0 or high < 0:
            raise Rejected("exact Gaussian agreement is on a nonzero angle branch")
    else:
        raise toolbox.SearchLimit("angle enclosure cannot resolve the branch")
    finite_cost = None
    if "cutoff" in spec:
        cutoff = spec["cutoff"]
        prefix = error_lo = error_hi = F(0)
        for x, a in rows:
            endpoints = atan_interval(x, cutoff)
            value = endpoints[cutoff % 2]
            prefix += a * value
            lower, upper = sorted(a * (endpoint-value) for endpoint in endpoints)
            error_lo += lower
            error_hi += upper
        finite_cost = dict(evidence="Finite certificate", cutoff_schedule=[cutoff] * len(rows),
                           prefix=prefix, reduced_denominator=prefix.denominator,
                           shifted_radix_depth=toolbox.depth(prefix.denominator, 2), radix=2, shift=0,
                           signed_error_enclosure=[error_lo, error_hi],
                           guaranteed_precision_bits=toolbox.precision_bits(max(abs(error_lo), abs(error_hi))))
    return dict(status="exact_identity_verified", mathematical_evidence="Finite certificate",
                parameters=spec, finite_arithmetic=finite_cost,
                cleared_denominator=denominator, cleared_exponents=exponents,
                gaussian_unit_product=product, cleared_angle_enclosure=[low, high],
                theorem_ids=[], verified_hypotheses=["Gaussian unit product one", "cleared principal angle in (-3,3)"],
                missing_hypotheses=["denominator growth and digit-law theorems"], exceptional_primes=[])


# Each item denotes weight * sum_{m odd} ratio^((m-1)/2)/m.
NATIVE = {
    "BC-24": (-3, ((F(2, 3), F(-1, 3)),)),
    "BC-25": (2, ((F(1, 2), F(1, 2)),)),
    "BC-26": (3, ((F(1, 2), F(3, 4)),)),
}
BANDED = {
    "BC-24": ((F(14, 3), F(-1, 12)), (F(4), F(-3, 49)), (F(-26, 3), F(-1, 3))),
    "BC-25": ((F(7, 2), F(1, 2)), (F(-3, 2), F(1, 8)), (F(-2), F(2, 9))),
}


def quadratic_parameters(spec):
    toolbox.fields(spec, "target form cutoff prime_bound", required="target")
    if spec["target"] not in NATIVE:
        raise Unsupported("quadratic L-value is outside the registered corpus")
    form = spec.get("form", "native")
    if form not in {"native", "banded"} or (form == "banded" and spec["target"] not in BANDED):
        raise Unsupported("quadratic transformation is outside the registered corpus")
    return dict(target=spec["target"], form=form,
                cutoff=toolbox.integer(spec.get("cutoff", 27), "native cutoff", 1, 1024),
                prime_bound=toolbox.integer(spec.get("prime_bound", 199), "prime bound", 2, 1000))


def quadratic_check(spec):
    spec = quadratic_parameters(spec)
    target = spec["target"]
    radicand, native = NATIVE[target]
    banded = spec["form"] == "banded"
    source_rows = BANDED[target] if banded else native
    exact_relation = None
    extra = []
    if banded:
        # The branch parameters express the tangent/atanh addition formulas in GF-251.
        if target == "BC-24":
            a, c = F(1, 6), F(1, 7)
            expected = F(1, 3)
        else:
            a, c = F(1, 4), F(1, 3)
            expected = F(1, 2)
        numerator, denominator = a + c, 1 + radicand * a * c
        if denominator <= 0 or numerator / denominator != expected or max(abs(a), abs(c), abs(expected))**2 * abs(radicand) >= 1:
            raise AssertionError("quadratic addition or branch check failed")
        split, remainder = (source_rows[:2], source_rows[2]) if target == "BC-24" else (source_rows[1:], source_rows[0])
        if ([r for _, r in split] != [a*a*radicand, c*c*radicand]
                or not remainder[1] == native[0][1] == expected*expected*radicand):
            raise AssertionError("quadratic geometric ratios do not match field parameters")
        # The normalized inverse functions carry a factor a, c or expected.
        weights = split[0][0]/a, split[1][0]/c, remainder[0]/expected
        if weights[0] != weights[1] or weights[0] + weights[2] != native[0][0]/expected:
            raise AssertionError("quadratic field weights do not recover the native coefficient")
        exact_relation = dict(parameters=[a, c, expected], radicand=radicand,
                              addition_parameters=[numerator, denominator], normalized_weights=weights)
        extra = ["positive addition denominator and principal inverse function branch"]
    k = spec["cutoff"]
    tail = sum(abs(w) * abs(r)**((k+1)//2) / ((2*((k+1)//2)+1) * (1-abs(r)))
               for w, r in source_rows)

    def term(m):
        return sum(w * r**((m-1)//2) / m for w, r in source_rows)
    value = sum(term(m) for m in range(1, k+1, 2))
    exceptions = sorted({p for w, r in source_rows for v in (w, r) for p in toolbox.factor(v.denominator)})
    replay = 0
    if banded:
        if sum(w for w, _ in source_rows) or not set(exceptions) <= {2, 3, 7}:
            raise AssertionError("quadratic prime-band normalization or exceptional set changed")
        exceptions = [2, 3, 7]
        for p in range(5, spec["prime_bound"] + 1, 2):
            if p in exceptions or toolbox.factor(p) != {p: 1}:
                continue
            sign = 1 if pow(radicand, (p-1)//2, p) == 1 else -1
            residue = contraction = F(0)
            for m in range(1, min(12, p), 2):
                residue += p * term(p*m)
                contraction += term(m)
                difference = residue - sign * contraction
                if not difference.denominator % p or difference.numerator % p or (contraction == 0) != (m == 1):
                    raise AssertionError("quadratic finite prime-band replay failed")
                replay += 1
    return dict(status="exact_identity_verified", finite_status="exact_finite_arithmetic_result",
                parameters=spec, mathematical_evidence="Paper proof", finite_evidence="Finite certificate",
                normalized_series=source_rows, quadratic_addition=exact_relation, cutoff_schedule=[k],
                prefix=value, target_enclosure=[value-tail, value+tail], exceptional_primes=exceptions,
                theorem_ids=["GF-251"] if banded else [],
                asymptotic_status="asymptotic_result_certified" if banded else "unsupported_operation",
                off_exceptional_rate_nats_per_native_index=F(1, 3) if banded else None,
                finite_congruences_replayed=replay,
                verified_hypotheses=["registered native inverse-function expansion", *extra],
                missing_hypotheses=["digit-law theorem"], source="notes/phase41/w3-cross-track-exploitation-astra.md")


def log_identity_check(spec):
    wrapped = phase42_result("log-identity", spec)
    sample = wrapped["witness"].get("sample")
    if wrapped["status"] != "exact_identity_verified" or sample is None:
        return wrapped
    nodes, slopes, coefficients = zip(*(row for row in spec["rows"] if toolbox.rational(row[0])))
    # Keep the Phase 42 certificate and the shared engine objective definitions.
    wrapped["canonical_target"] = target_record([[spec["target"], 1]])
    try:
        evaluation = log_check(dict(target=[[spec["target"], 1]], nodes=list(nodes), slopes=list(slopes),
                                    coefficients=list(coefficients), N=sample["iterations"], shift=sample["shift"],
                                    max_cutoff=toolbox.LOG_IDENTITY_LIMIT))
    except toolbox.SearchLimit as error:
        wrapped["missing_hypotheses"].append(f"Supplemental engine replay (max_cutoff={toolbox.LOG_IDENTITY_LIMIT}): {error}")
        return wrapped
    wrapped.update({key: evaluation[key] for key in (
        "profiles", "pre_clearing", "actual_precision_bits", "usable_post_clearing_window",
        "retained_prime_cancellations", "retained_off_radix_primes", "template_checks", "cells",
    )})
    return wrapped


def log_chamber(spec):
    toolbox.fields(spec, "target short long chamber", required="target short long chamber")
    chamber = toolbox.integer(spec["chamber"], "chamber index", 1, 64)
    short, long = ([(toolbox.rational(x), toolbox.rational(a))
                    for x, a in (toolbox.array(row, "node and weight", 2, 2) for row in
                                 toolbox.array(spec[group], group, 1, 64))]
                   for group in ("short", "long"))
    if any(not 0 < abs(x) < 1 or not a or x.denominator & (x.denominator-1) for x, a in short + long):
        raise ValueError("chamber nodes must be nonzero dyadic contractions with nonzero weights")
    short, long = (toolbox.active_nodes(*zip(*group)) for group in (short, long))
    if not short or not long:
        raise Rejected("both chamber groups must retain a nonzero weight after combining duplicate nodes")
    target = toolbox.exponent_vector(spec["target"])
    if not target:
        raise Rejected("the chamber target logarithm must be nonzero")
    if toolbox.prime_log_vector(short + long, target) != target:
        raise Rejected("target prime-exponent equations failed")
    moments = [sum(a*x**j for x, a in long) for j in range(1, chamber+1)]
    if any(moments):
        raise Rejected("the long group fails the chamber moment constraints")
    # The rational constraints guarantee at least one bit per normalized step.
    def cutoff_bound(group):
        bounds = []
        for x, _ in group:
            lower = toolbox.log_precision_enclosure(abs(x))[0]
            if lower <= 0:
                raise toolbox.SearchLimit("contraction precision enclosure did not separate from zero")
            bounds.append(1 / lower)
        return max(bounds)

    minimum_long = cutoff_bound(long)
    short_cutoff = max(cutoff_bound(short), minimum_long / (chamber+1))
    long_cutoff = max(minimum_long, chamber*short_cutoff)
    depth = max(s*(x.denominator.bit_length()-1)
                for group, s in ((short, short_cutoff), (long, long_cutoff)) for x, _ in group)
    return dict(status="exact_identity_verified", mathematical_evidence="Finite certificate",
                parameters=spec, theorem_ids=["GF-265"], verified_hypotheses=[
                    "target prime exponents", "two-group vanishing moments", "certified rational contraction bounds",
                ], missing_hypotheses=[], long_group_moments=moments, short_cutoff=short_cutoff, long_cutoff=long_cutoff,
                clearing_depth_upper=depth, chamber_scope="closed chamber with certified rational constraints")


def quadratic_log(spec):
    toolbox.fields(spec, "target radicand nodes coefficients cutoff", required="target radicand nodes coefficients")
    d = toolbox.integer(spec["radicand"], "radicand", 2, 100_000)
    if isqrt(d)**2 == d:
        raise ValueError("quadratic radicand must be nonsquare")
    target = tuple(map(toolbox.rational, toolbox.array(spec["target"], "field target coefficients", 2, 2)))
    a, b = target
    if not (a >= 0 and b >= 0 and any(target) or a > 0 > b and a*a > d*b*b
            or b > 0 > a and d*b*b > a*a):
        raise ValueError("real logarithm requires a positive field target")
    nodes = toolbox.rational_vector(toolbox.array(spec["nodes"], "quadratic log nodes", 1, 64))
    coefficients = toolbox.rational_vector(toolbox.array(spec["coefficients"], "weights", len(nodes), len(nodes)))
    cutoff = toolbox.integer(spec.get("cutoff", 16), "cutoff", 1, 512)
    if any(d*x*x >= 1 for x in nodes):
        return candidate(spec, "contracting quadratic Taylor nodes with radicand times node squared below one")
    exponent = lcm(*(w.denominator for w in coefficients))
    weights = [int(w*exponent) for w in coefficients]
    if exponent + sum(map(abs, weights)) > 4096:
        raise toolbox.SearchLimit("quadratic logarithm cleared exponent budget exceeded")
    product = (F(1), F(0))
    for x, w in zip(nodes, weights):
        product = field_product(product, field_power((F(1), x), w, d), d)
    if product != field_power(target, exponent, d):
        raise Rejected("cleared positive quadratic-field products differ")
    prefix = [F(0), F(0)]
    tail = F(0)
    for x, w in zip(nodes, coefficients):
        power = (F(1), F(0))
        for j in range(1, cutoff+1):
            power = field_product(power, (F(0), -x), d)
            prefix = [v - w*t/j for v, t in zip(prefix, power)]
        # For r = |x sqrt(d)|, r <= (1+r^2)/2 < 1.
        radius = (1 + d*x*x) / 2
        tail += abs(w)*radius**(cutoff+1)/((cutoff+1)*(1-radius))
    return dict(status="exact_identity_verified", parameters=dict(spec, cutoff=cutoff),
                mathematical_evidence="Finite certificate", theorem_ids=[], verified_hypotheses=[
                    "positive quadratic-field factors", "equal exact products after clearing exponents",
                ], missing_hypotheses=["intrinsic digit law and asymptotic denominator rate"],
                cleared_exponent=exponent, cleared_product=product, prefix=prefix, absolute_tail_bound=tail)


def gaussian_log(spec):
    toolbox.fields(spec, "target nodes coefficients", required="target nodes coefficients")

    def point(values):
        real, imag = map(toolbox.rational, toolbox.array(values, "Gaussian rational point", 2, 2))
        if real <= 0:
            raise Unsupported("principal logarithm branch for points outside the open right half-plane")
        return real, imag

    nodes = list(map(point, toolbox.array(spec["nodes"], "Gaussian log nodes", 1, 16)))
    target = point(spec["target"])
    weights = toolbox.rational_vector(toolbox.array(spec["coefficients"], "weights", len(nodes), len(nodes)))
    arguments = [[a*a+b*b, w] for (a, b), w in zip(nodes, weights)]
    arguments.append([target[0]**2+target[1]**2, -1])
    if toolbox.exponent_vector(arguments):
        raise Rejected("logarithms of the squared moduli differ")
    angle = gaussian_check(dict(target=str(target[1]/target[0]), nodes=[str(b/a) for a, b in nodes],
                                coefficients=list(map(str, weights))))
    return dict(status="exact_identity_verified", parameters=spec, mathematical_evidence="Finite certificate",
                theorem_ids=[], verified_hypotheses=["zero prime valuations of the squared modulus ratio",
                                                   "principal arctangent identity"],
                missing_hypotheses=["intrinsic digit law and asymptotic denominator rate"], angle=angle)


CHECKERS = {
    **{action: partial(phase42_result, action) for action in PHASE42_SCOPE},
    **{action: checker for action, (checker, _, _) in PHASE43_ADAPTERS.items()},
    **{action: checker for action, (checker, _) in PHASE44_ADAPTERS.items()},
    **{action: checker for action, (checker, _) in PHASE45_ADAPTERS.items()},
    **{action: checker for action, (checker, _) in PHASE46_ADAPTERS.items()},
    LOG: log_check, DIGITS: digit_check, GAUSSIAN: gaussian_check, QUADRATIC: quadratic_check,
    "log-identity": log_identity_check, "log-chamber": log_chamber, "stern-clock": stern_clock,
    "bbp-polylog": bbp_polylog, "quadratic-log": quadratic_log, "gaussian-log": gaussian_log,
}
