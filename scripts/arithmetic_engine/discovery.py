"""Exact adapters for the Phase 42 synthesis and distribution theorems."""

from collections import Counter
from fractions import Fraction as F
from math import gcd

import representation_synthesis as toolbox


PHASE42_SCOPE = {
    "log-identity": "Dyadic identities, parity tail constants and prime-band rates",
    "log-pareto": "Interval Pareto comparison of dyadic representations of one target",
    "log-dual": "Full dyadic alphabet or supplied rational equality system",
    "dyadic-packet": "Finite reduced denominators and two-term dyadic criteria",
    "quadratic-word-law": "Algebraic word laws for sums on quadratic clocks",
    "coupled-recoding": "Coupled signed prices, finite packets and tagged constructions",
    "stern-residues": "Stern partial-sum residue densities",
    "kempner-mahler": "Residue cycles, word-frequency extrema and discrepancy polygons",
}


def candidate(spec, reason, **arithmetic):
    return dict(status="candidate_missing_hypothesis", mathematical_evidence="Open",
                parameters=spec, theorem_ids=[], verified_hypotheses=[],
                missing_hypotheses=[reason], **arithmetic)


def exact_order(law, base, width):
    """Find the first failed width, or give a lower bound from the checked widths."""
    for size in range(1, width + 1):
        scale = base**size
        prefix = Counter()
        block = base**(width - size)
        for word, components in law.items():
            for radical, coefficient in components.items():
                prefix[word // block, radical] += coefficient
        nonzero = {key: value for key, value in prefix.items() if value}
        if len(nonzero) != scale or any(radical != 1 or value != F(1, scale)
                                        for (_, radical), value in nonzero.items()):
            return size - 1, size - 1
    return None, width


def phase42_result(action, spec):
    if action == "log-pareto":
        if toolbox.rational(spec["left"]["target"]) != toolbox.rational(spec["right"]["target"]):
            raise ValueError("Pareto comparison requires one common logarithm target")
    if action == "kempner-mahler":
        base = toolbox.integer(spec["base"], "base", 2)
        d = toolbox.integer(spec["d"], "denominator", 1, 4096)
        if gcd(base, d) != 1:
            return candidate(spec, "the denominator must be coprime to the radix for the residue-cycle theorem")
    witness = toolbox.PHASE42_OPERATIONS[action](spec)
    if witness["status"] != "verified" and action != "dyadic-packet":
        if action == "log-dual" and witness["status"] == "no_exclusion":
            return candidate(spec, "a rational left-null functional pairing to one with the target", witness=witness)
        return dict(status="mathematical_rejection", mathematical_evidence="Finite certificate",
                    parameters=spec, theorem_ids=[], verified_hypotheses=[], missing_hypotheses=[], witness=witness)
    theorem = {
        "quadratic-word-law": "GF-272", "stern-residues": "GF-277", "kempner-mahler": "GF-278",
    }.get(action)
    status = "asymptotic_result_certified" if theorem else "exact_finite_arithmetic_result"
    missing = []
    profile = {}
    if action == "log-identity":
        status = "exact_identity_verified"
        if witness["rate_status"] == "verified":
            theorem = "GF-265"
            profile["asymptotic_status"] = "asymptotic_result_certified"
        else:
            missing.append(witness["reason"])
        missing.append("distributional transfer for the complete logarithm")
    elif action == "coupled-recoding" and spec.get("mode") == "tagged":
        theorem = "GF-274"
        profile["asymptotic_status"] = "asymptotic_result_certified"
    elif action == "quadratic-word-law":
        scope = "all starts" if spec.get("stride", 1) == 1 else "specified start-position progression"
        exact, lower = exact_order(witness["frequencies"], spec["base"], spec["width"])
        profile.update(clock_scope=scope, exact_word_uniformity_order=exact, word_uniformity_order_lower=lower)
    elif action == "kempner-mahler":
        profile["exact_normality_order"] = witness["exact_normality_order"]
    return dict(status=status, parameters=spec, mathematical_evidence=witness["evidence"],
                theorem_ids=[theorem] if theorem else [], verified_hypotheses=[PHASE42_SCOPE[action]],
                missing_hypotheses=missing, witness=witness, **profile)


def stern_clock(spec):
    toolbox.fields(spec, "base d clocks width dilation", required="base d clocks")
    base = toolbox.integer(spec["base"], "base", 2)
    d = toolbox.integer(spec["d"], "denominator", 2, 1024)
    width = toolbox.integer(spec.get("width", 1), "word width", 1, 256)
    clocks = sorted(tuple(toolbox.array(row, "degree and amplitude", 2, 2))
                    for row in toolbox.array(spec["clocks"], "Stern clocks", 1, 8))
    degrees = [toolbox.integer(k, "degree", 2, 1000) for k, _ in clocks]
    for _, amplitude in clocks:
        toolbox.integer(amplitude, "amplitude", -10**9, 10**9)
    if gcd(base, d) != 1:
        return candidate(spec, "a denominator coprime to the radix for the Stern site transfer")
    order = toolbox.radix_order(base, d)
    dilation = toolbox.integer(spec.get("dilation", order), "clock dilation", 1)
    if dilation % order:
        return candidate(spec, "the joint residue law of Stern partial sums twisted by nontrivial radix powers")
    if any(a <= 0 for _, a in clocks) or len(set(degrees)) != len(degrees):
        return candidate(spec, "positive coefficients and distinct clock degrees for the independent-height theorem")
    parameters = dict(base=base, d=d, width=width, dilation=dilation, clocks=clocks)
    densities = toolbox.stern_residues({"modulus": d})["frequencies"]
    heads = {0: F(1)}
    if len(clocks) * d*d > 2_000_000:
        raise toolbox.SearchLimit("Stern convolution exceeds 2000000 pairs")
    for _, a in clocks:
        next_heads = Counter()
        for head, weight in heads.items():
            for r, mass in enumerate(densities):
                if mass:
                    next_heads[(head + a*r) % d] += weight * mass
        heads = next_heads
    rotations = [pow(base, j, d) for j in range(order)]
    sites = [F(0)] * d
    for r, mass in heads.items():
        for unit in rotations:
            sites[r*unit % d] += mass / order
    scale = base**width
    words = Counter()
    for r, mass in enumerate(sites):
        if mass:
            words[scale*r // d] += mass
    maximum = 0
    scale = base
    while scale <= d:
        counts = Counter()
        for r, mass in enumerate(sites):
            if mass:
                counts[scale*r // d] += mass
        if len(counts) != scale or any(mass != F(1, scale) for mass in counts.values()):
            break
        maximum += 1
        scale *= base
    excess = toolbox.centered_prefixes(sites)
    return dict(status="asymptotic_result_certified", mathematical_evidence="Paper proof",
                parameters=parameters, theorem_ids=["GF-277"],
                verified_hypotheses=["coprime denominator", "positive amplitudes", "distinct degrees at least two",
                                     "clock dilation divisible by the radix order"],
                missing_hypotheses=[], radix_order=order, frequencies=words, site_law=sites,
                exact_normality_order=maximum, discrepancy=F(1, d) + max(excess) - min(excess))


def bbp_polylog(spec):
    toolbox.fields(spec, "family target order cutoff left right argument form", required="family")
    cutoff = toolbox.integer(spec.get("cutoff", 8), "cutoff", 1, 512)
    order = toolbox.integer(spec.get("order", 1), "order", 1, 20)
    family = spec["family"]
    if family == "hexadecimal":
        toolbox.fields(spec, "family target order cutoff left right", required="left right target")
        proof = toolbox.rewrite(dict(rule="bbp_slots", left=spec["left"], right=spec["right"], order=order))
        if proof["special_value_equality"] is None:
            return candidate(spec, proof["failed_hypothesis"], witness=proof)
        if not proof["special_value_equality"]:
            return dict(status="mathematical_rejection", mathematical_evidence="Paper proof",
                        parameters=spec, verified_hypotheses=["first-order hexadecimal slot kernel"],
                        theorem_ids=[], missing_hypotheses=[], witness=proof)
        if spec["target"] == "pi" and (order != 1 or list(map(F, spec["right"])) != [4, 0, 0, -2, -1, -1, 0, 0]):
            return candidate(spec, "the reference vector must be the order-one BBP formula for pi")
        if spec["target"] not in ("pi", "right-slot-value"):
            return candidate(spec, "a certified identity identifying the supplied reference slots with this named target")
        weights = toolbox.rational_vector(spec["left"])
        prefix = sum(F(1, 16**n) * sum(a / (8*n+j)**order for j, a in enumerate(weights, 1))
                     for n in range(cutoff))
        tail = F(16, 15 * 16**cutoff) * sum(abs(a) / (8*cutoff+j)**order for j, a in enumerate(weights, 1))
        parameters = dict(spec, order=order, cutoff=cutoff)
    elif family == "polylog":
        toolbox.fields(spec, "family argument order cutoff form", required="argument")
        x = toolbox.rational(spec["argument"])
        if abs(x) >= 1:
            return candidate(spec, "absolute convergence of the native power series at the supplied argument")
        form = spec.get("form", "native")
        if form not in ("native", "duplication"):
            return candidate(spec, "a convergent value identity linking the submitted form to the native polylogarithm")
        rows = [(F(1), x)] if form == "native" else [(F(1, 2**(order-1)), x*x), (F(-1), -x)]
        prefix = sum(a * sum(z**n / n**order for n in range(1, cutoff+1)) for a, z in rows)
        tail = sum(abs(a) * abs(z)**(cutoff+1) / ((cutoff+1)**order * (1-abs(z))) for a, z in rows)
        proof = {"identity": "termwise equality by even/odd splitting" if form == "duplication" else "native series",
                 "series": rows}
        parameters = dict(family=family, argument=str(x), order=order, cutoff=cutoff, form=form)
    else:
        return candidate(spec, "a registered absolutely convergent BBP or polylogarithm template")
    return dict(status="exact_identity_verified", mathematical_evidence="Paper proof", parameters=parameters,
                theorem_ids=[], verified_hypotheses=["absolutely convergent registered series and exact value identity"],
                missing_hypotheses=["intrinsic digit law for the value"], finite_evidence="Finite certificate",
                prefix=prefix, target_enclosure=[prefix-tail, prefix+tail], witness=proof)
