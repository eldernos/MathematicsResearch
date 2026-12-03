"""Arithmetic balance grammars grounded in the Track A and B proofs."""

from fractions import Fraction as F
from collections import Counter
from math import gcd

import phase44_arithmetic_balance_sol as balance
import representation_synthesis as exact

from .phase44 import number, result


def rationals(values, label, lo=1, hi=4096):
    return exact.rational_vector(exact.array(values, label, lo, hi))


def ln2_balance(length):
    flags, bits, uncertain = [], [], []
    prefix, symbols, states = F(0), [], []
    for n in range(length + 1):
        delta = F(1, n + 1)
        state = balance.frac(prefix)
        complement = balance.frac(-prefix - delta)
        lo, hi = balance.taylor_bracket(n, length + 16)
        vlo, vhi = balance.taylor_bracket(n, length + 16, complement=True)
        floors = tuple(a//1 if a//1 == b//1 else None for a, b in
                       ((state + lo, state + hi), (complement + vlo, complement + vhi),
                        (2*(state + lo), 2*(state + hi))))
        c, other, bit = floors
        z = int(state > 1 - delta)
        if None in floors:
            uncertain.append(n)
        elif c + other != z:
            raise ArithmeticError("rational joint wrap test disagrees with the tail enclosure")
        flags.append([c, other, z])
        bits.append(None if bit is None else bit % 2)
        states.append(state)
        symbols.append((2*state + delta)//1)
        prefix = 2*prefix + delta
    decoded = balance.decode_wraps(symbols[1:])
    for n in range(1, length):
        c, successor = flags[n][0], flags[n+1][0]
        if None not in (c, successor, bits[n]) and symbols[n] != bits[n] + 2*c - successor:
            raise ArithmeticError("Taylor carry recurrence disagrees with the tail enclosure")
    if any(actual is not None and decoded_value is not None and actual != decoded_value
           for (actual, _, _), decoded_value in zip(flags[1:], decoded)):
        raise ArithmeticError("Taylor carry-run decoding disagrees with the positive wraps")
    low = bits[:length].count(1)
    return dict(digits=bits[:length], ones=[low, low + bits[:length].count(None)],
                wrap_flags=flags[1:], unresolved_times=uncertain, rational_states=states[1:],
                known_positive_wraps=sum(c == 1 for c, _, _ in flags[1:]),
                known_negative_wraps=sum(c == 1 for _, c, _ in flags[1:]),
                joint_threshold_hits=sum(z for _, _, z in flags[1:]), carry_symbols=symbols[1:], decoded_wraps=decoded)


def arithmetic_balance(spec):
    exact.fields(spec, "kind value base digit length groups modulus numerator offset n prime packets complement_packets windows eta states",
                 required="kind")
    kind = spec["kind"]
    missing = []
    conditions = []
    paper = False
    if kind == "modular-reflection":
        exact.fields(spec, "kind numerator modulus offset", required="numerator modulus offset")
        modulus = number(spec, "modulus", 3, 10**12)
        a, h = number(spec, "numerator", 1, modulus - 1), number(spec, "offset", 1, 10**12)
        if modulus % 2 == 0 or pow(2, h, modulus) != modulus - 1:
            raise ValueError("the submitted half-turn does not negate residues modulo the odd modulus")
        witness = dict(value=F(a, modulus), period_multiple=2*h, digit_frequencies=[F(1, 2)]*2,
                       modular_power=modulus-1, normality_order_lower_bound=1)
        conditions = ["certified_digit_state_symmetry", "exact_local_digit_law", "verified_lower_order_uniformity"]
        claim = "equal binary digit frequencies for the specified periodic rational"
        paper = True
    elif kind == "ln2-taylor":
        exact.fields(spec, "kind length", required="length")
        witness = ln2_balance(number(spec, "length", 1, 512))
        conditions = ["exact_classical_target_identity", "verified_first_order_carry_identity"]
        if not witness["unresolved_times"]:
            conditions += ["valid_actual_precision", "exact_local_digit_law"]
        if any(d is not None for d in witness["digits"]):
            conditions += ["useful_observation_window"]
        claim = "finite Taylor digit and carry bounds for ln 2"
        missing = ["all-scale control of the centered rational state sum and positive wrap duration"]
    elif kind == "reflection-obstruction":
        exact.fields(spec, "kind n prime offset", required="n prime offset")
        n, h = number(spec, "n", 1, 10**12), number(spec, "offset", 1, 40)
        p = number(spec, "prime", 2, 10**12)
        exact.prime_key(p)
        if not n < 2*p or not p <= n or p <= 4+5*2**h:
            raise ValueError("prime does not satisfy the Taylor obstruction hypotheses")
        extra = 2*p <= n+h
        witness = dict(n=n, offset=h, prime=p, includes_second_multiple=extra,
                       cleared_residue=pow(2, n-p, p)*(4+(5 if extra else 4)*2**h) % p)
        claim = "the two specified Taylor states cannot be exact reflections"
    elif kind == "wrap-pair":
        exact.fields(spec, "kind states", required="states")
        r, s, t, v = rationals(spec["states"], "two rational states and two tails", 4, 4)
        if not 0 <= r < 1 or not 0 <= s < 1:
            raise ValueError("wrap states must lie in [0, 1)")
        try:
            plus, minus = balance.wrap_pair(r, s, t, v)
        except AssertionError as error:
            raise ValueError(f"invalid joint wrap witness: {error}") from error
        witness = dict(wraps=[plus, minus], threshold=r > 1-t-v, threshold_equality=r == 1-t-v)
        conditions = ["verified_first_order_carry_identity"]
        claim = "exact joint wrap identity for the submitted rational state and tails"
    elif kind == "packet-budget":
        exact.fields(spec, "kind value length packets complement_packets", required="value length packets complement_packets")
        denominator = 2**number(spec, "length", 1, 4096)
        value = exact.rational(spec["value"])
        if not 0 < value < 1 or (denominator*value).denominator == 1:
            raise ValueError("packet budgets require a non-boundary value in (0, 1)")
        sides = []
        for key, x in (("packets", value), ("complement_packets", 1 - value)):
            packets = [exact.integer(v, "packet", 0, denominator-1) for v in exact.array(spec[key], key, 1, 4096)]
            total, raw, carries = balance.packet_mass(packets)
            if total != (x*denominator)//1:
                raise ValueError(f"{key} do not sum to the independently computed prefix floor")
            sides.append(dict(prefix=total, raw_weight=raw, carry_count=carries, net_weight=raw-carries))
        witness = dict(value=sides[0], complement=sides[1], ones=sides[0]["net_weight"])
        conditions = ["verified_first_order_carry_identity", "exact_local_digit_law"]
        claim = "two independent packet budgets for a binary prefix"
    elif kind == "local-model":
        exact.fields(spec, "kind value base digit length windows eta", required="value base digit length windows eta")
        value = exact.rational(spec["value"])
        base, length = number(spec, "base", 2, 32), number(spec, "length", 1, 4096)
        digit = number(spec, "digit", 0, base-1)
        eta = exact.rational(spec["eta"])
        if not 0 < eta <= F(1, 2):
            raise ValueError("boundary radius must lie in (0, 1/2]")
        windows, covered = [], set()
        for row in exact.array(spec["windows"], "model windows", 1, length):
            start, size, model = exact.array(row, "model window", 3, 3)
            start = exact.integer(start, "window start", 0, length-1)
            size = exact.integer(size, "window length", 1, length-start)
            indices = set(range(start, start+size))
            if covered & indices:
                raise ValueError("model windows overlap")
            covered.update(indices)
            windows.append((start, size, exact.rational(model)))
        lo, hi, count, mismatch, signed, distance = balance.check_local_witness(value, length, base, digit, windows, eta)
        witness = dict(count_bounds=[lo, hi], count=count, covered=len(covered), uncovered=length-len(covered),
                       mismatches=mismatch, signed_error=signed, total_circle_error=distance)
        conditions = ["exact_local_digit_law", "useful_observation_window"]
        claim = "finite boundary-aware transfer of model digit counts"
    elif kind == "state-groups":
        exact.fields(spec, "kind value length groups", required="value length groups")
        length = number(spec, "length", 1, 4096)
        states, digits = balance.orbit(exact.rational(spec["value"]), 2, length+1)
        covered, errors = set(), []
        for group in exact.array(spec["groups"], "state groups", 1, length):
            indices = [exact.integer(i, "group index", 0, length-1) for i in exact.array(group, "group", 1, length)]
            if len(indices) != len(set(indices)) or covered.intersection(indices):
                raise ValueError("state groups must be pairwise disjoint")
            covered.update(indices)
            errors.append(abs(sum(states[i] for i in indices) - F(len(indices), 2)))
        bound = (sum(errors) + F(length-len(covered), 2) + abs(states[0]-states[length]))/length
        witness = dict(excess_bound=bound, centered_group_errors=errors, unmatched=length-len(covered),
                       ones=sum(digits[:length]))
        conditions = ["exact_local_digit_law"]
        claim = "finite binary first-order bound from disjoint rational state groups"
    elif kind == "factorial-pair-family":
        exact.fields(spec, "kind", required="kind")
        witness = dict(family="1/3 + sum of distinct 4^(-j!)", digit_frequencies=[F(1, 2)]*2,
                       exact_normality_order=1, zero_frequency_words=["00", "11"], absent_words=["000", "111"])
        conditions = ["verified_first_order_carry_identity", "exact_local_digit_law",
                      "verified_lower_order_uniformity", "parameterized_uniformity_certificate"]
        claim = "exact binary order one for the factorial pair construction"
        paper = True
    elif kind == "square-packet-family":
        exact.fields(spec, "kind", required="kind")
        witness = dict(family="base-8 packets with coefficient 3 at squares and 1 elsewhere",
                       digit_frequencies=[F(2, 3), F(1, 3)], exact_normality_order=0)
        conditions = ["verified_first_order_carry_identity", "exact_local_digit_law"]
        claim = "exact binary one-frequency 1/3 for the square-index packet construction"
        paper = True
    else:
        raise ValueError("unknown arithmetic balance grammar")
    classification = {key: witness[key] for key in ("exact_normality_order", "normality_order_lower") if key in witness}
    return result(spec, "arithmetic-balance", witness, [claim], missing=missing, conclusions=[claim],
                  paper=paper, conditions=conditions, **classification)


def strip(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return n, e


def smooth(n, primes):
    for p in primes:
        n, _ = strip(n, p)
    return n == 1


def in_shell(n, p, a, b):
    power = 1
    while a*p*power <= n:
        power *= p
    return a*power <= n < b*power


def predicate(spec, depth=0):
    if depth > 16:
        raise ValueError("predicate nesting exceeds 16")
    exact.fields(spec, "kind coord value modulus residues primes prime low high values children exponents", required="kind")
    kind = spec["kind"]
    if kind in {"and", "or", "not"}:
        exact.fields(spec, "kind children", required="children")
        children = [predicate(p, depth+1) for p in exact.array(spec["children"], "predicates", 1, 32)]
        if kind == "not":
            if len(children) != 1:
                raise ValueError("not requires exactly one predicate")
            return lambda atom: not children[0](atom)
        reducer = all if kind == "and" else any
        return lambda atom: reducer(child(atom) for child in children)
    if kind == "else":
        exact.fields(spec, "kind", required="kind")
        return lambda atom: True
    if kind == "tag":
        exact.fields(spec, "kind value", required="value")
        if not isinstance(spec["value"], str):
            raise ValueError("source tag predicate requires a string")
        return lambda atom: atom["tag"] == spec["value"]
    if kind == "pair-order":
        exact.fields(spec, "kind value", required="value")
        value = spec["value"]
        if value not in {-1, 0, 1} or type(value) is not int:
            raise ValueError("pair order requires -1, 0 or 1")
        return lambda atom: atom.get("pair_order") == value
    coord = spec.get("coord", "seed")
    if coord not in {"index", "seed", "layer", "left_seed", "right_seed", "left_layer", "right_layer"} or (
            coord.endswith("layer") and kind in {"smooth", "valuation", "shell", "template"}):
        raise ValueError("invalid predicate coordinate")
    if kind == "eq":
        check = exact.integer(spec["value"], "predicate value", 0)
        test = lambda n: n == check
    elif kind == "congruence":
        modulus = number(spec, "modulus", 1, 65536)
        residues = {exact.integer(r, "residue", 0, modulus-1) for r in spec["residues"]}
        test = lambda n: n % modulus in residues
    elif kind == "smooth":
        primes = [exact.prime_key(p) for p in spec["primes"]]
        test = lambda n: smooth(n, primes)
    elif kind == "valuation":
        p = exact.prime_key(spec["prime"])
        values = {exact.integer(v, "valuation", 0) for v in spec["values"]}
        test = lambda n: strip(n, p)[1] in values
    elif kind == "shell":
        p = exact.prime_key(spec["prime"])
        lo, hi = map(exact.rational, (spec["low"], spec["high"]))
        if not 0 < lo < hi < lo*p:
            raise ValueError("shell must satisfy 0 < low < high < prime * low")
        test = lambda n: in_shell(n, p, lo, hi)
    elif kind == "template":
        p = exact.prime_key(spec["prime"])
        seeds = [strip(exact.integer(e, "template exponent", 1, 100_000), p)[0]
                 for e in exact.array(spec["exponents"], "template exponents", 1, 32)]
        primes = [exact.prime_key(q) for q in exact.array(spec.get("primes", []), "coprimality primes", 0, 32)]
        lo, hi = map(exact.rational, (spec.get("low", 1), spec.get("high", "21/20")))
        if len(seeds) != len(set(seeds)) or not 0 < lo < hi < p*lo:
            raise ValueError("template requires distinct normalized seeds and valid multiplier shells")

        def test(n):
            return any(n % seed == 0 and all((n//seed) % q for q in primes)
                       and in_shell(n//seed, p, lo, hi) for seed in seeds)
    else:
        raise ValueError("unknown family predicate")
    return lambda atom: coord in atom and test(atom[coord])


def scalar_lanes(spec):
    tag = spec["source"]
    if tag == "binary-ln2":
        return [(tag, 1, F(1, 2), 1, 0, 1, 1)]
    if tag == "ternary-ln2":
        return [(tag, 2, F(1, 3), 2, 1, 1, 1)]
    if tag == "binary-ln3":
        return [(tag, 2, F(1, 2), 2, 1, 1, 1)]
    if tag == "polylog":
        z = exact.rational(spec["argument"])
        if not 0 < abs(z) < 1:
            raise ValueError("native polylog source requires 0 < |argument| < 1")
        return [(tag, 1, z, 1, 0, 1, number(spec, "order", 1, 16, 1))]
    if tag == "bc24":
        return [(tag, F(2, 3), F(-1, 3), 2, 1, 2, 1)]
    if tag == "bc26":
        return [(tag, F(2, 3), F(1, 3), 2, 1, 2, 1)]
    if tag == "bbp-pi":
        return [(f"r{r}", c, F(1, 16), 8, r, 8, 1) for r, c in ((1, 4), (4, -2), (5, -1), (6, -1))]
    if tag == "lane-union":
        lanes, tags = [], set()
        for lane in exact.array(spec.get("lanes", []), "native lanes", 1, 32):
            exact.fields(lane, "tag coefficient argument modulus residue order", required="tag coefficient argument modulus residue")
            name = lane["tag"]
            if not isinstance(name, str) or not name or name in tags:
                raise ValueError("native lane tags must be unique nonempty strings")
            tags.add(name)
            modulus = number(lane, "modulus", 1, 65536)
            residue = number(lane, "residue", 0, modulus-1)
            q = exact.rational(lane["argument"])
            if not 0 < abs(q) < 1:
                raise ValueError("native lane factor must satisfy 0 < |argument| < 1")
            lanes.append((name, exact.rational(lane["coefficient"]), q, modulus, residue,
                          modulus, number(lane, "order", 1, 16, 1)))
        return lanes
    raise ValueError("unknown native source template")


def native_atoms(spec, axis, cutoff):
    def coordinates(n, tag):
        seed, layer = strip(n, axis)
        if seed*axis**layer != n or seed % axis == 0:
            raise ArithmeticError("native ray inverse failed")
        return dict(index=n, seed=seed, layer=layer, tag=tag)

    if spec["source"] == "lambert":
        q = exact.rational(spec["argument"])
        if not 0 < abs(q) < 1:
            raise ValueError("Lambert source requires 0 < |argument| < 1")
        power = number(spec, "order", 0, 16, 0)
        for a in range(1, cutoff+1):
            for b in range(1, cutoff//a+1):
                n = a*b
                atom = coordinates(n, "lambert")
                left, j = strip(a, axis)
                right, k = strip(b, axis)
                yield dict(atom, left_seed=left, right_seed=right, left_layer=j, right_layer=k,
                           pair_order=int(a > b)-int(a < b)), a**power*q**n
        return
    for tag, c, q, modulus, residue, stride, power in scalar_lanes(spec):
        for n in range(residue or modulus, cutoff+1, modulus):
            yield coordinates(n, tag), c*q**(n//stride)/n**power


def packet_certificate(spec, axis, source):
    exact.fields(spec, "exponents coefficients layer scale", required="exponents")
    exponents = [exact.integer(e, "normalized exponent", 1, 1024)
                 for e in exact.array(spec["exponents"], "packet exponents", 1, 32)]
    coeff = rationals(spec.get("coefficients", [1]*len(exponents)), "packet coefficients", len(exponents), len(exponents))
    scale = number(spec, "scale", 1, 128, 1)
    layer = number(spec, "layer", 0, 5, 0)
    template = [strip(e, axis) for e in exponents]
    if (source != "binary-ln2" or axis != 3 or gcd(scale, 6) != 1 or not all(coeff)
            or len({m for m, _ in template}) != len(exponents) or max(exponents) >= 3*min(exponents)):
        raise ValueError("packet is incompatible with the binary staggered reset template")
    diagonal = sum(a*F((-1)**e, e) for e, a in zip(exponents, coeff))
    if diagonal or any(a.denominator % 3 == 0 for a in coeff):
        raise ValueError("packet fails the signed reciprocal identity or coefficient integrality")
    cutoff = scale*max(exponents)*3**layer
    if cutoff > 20000:
        raise exact.SearchLimit("packet prefix exceeds 20000 native indices")
    startup, prefix = F(0), F(0)
    for (m, offset), a in zip(template, coeff):
        for j in range(offset + layer + 1):
            n = scale*m*3**j
            term = a*F(1, n*2**n)
            prefix += term
            if j < offset:
                startup += term
    if startup.denominator % 3 == 0 or prefix.denominator % 3 == 0:
        raise ValueError("packet fails protected-prime integrality")
    return dict(template=template, scale=scale, diagonal=diagonal, startup=startup, prefix=prefix,
                protected_prime=3, reset_interval=[cutoff, scale*min(exponents)*3**(layer+1)],
                reduced_denominator_residue=prefix.denominator % 3)


def collective_carry(carry):
    exact.fields(carry, "anchor summands length bins seam_delta", required="anchor summands length")
    anchor = exact.rational(carry["anchor"])
    others = rationals(carry["summands"], "carry summands", 1, 64)
    length = number(carry, "length", 1, 512)
    bins = number(carry, "bins", 1, 64, 8)
    delta = exact.rational(carry.get("seam_delta", "1/8"))
    if not 0 < delta < F(1, 2):
        raise ValueError("seam radius must lie in (0, 1/2)")
    total = anchor + sum(others)
    corrections, carries, phases, seam = [], [], Counter(), F(0)
    thresholds = [[0, 0, 0] for _ in range(bins)]
    for n in range(length+1):
        u = balance.frac(2**n*anchor)
        v = tuple(balance.frac(2**n*y) for y in others)
        z = sum(v)
        c = (u+z)//1
        w = balance.frac(2**n*total)
        e = z-c
        if w != u+e:
            raise ArithmeticError("collective carry decomposition failed")
        corrections.append(e)
        carries.append(c)
        if n < length:
            phases[(u, *v, w)] += 1
            rho = balance.frac(z)
            bin_index = (rho*bins)//1
            counts = thresholds[bin_index]
            counts[0] += 1
            counts[1] += u >= 1-F(bin_index, bins)
            counts[2] += u >= 1-F(bin_index+1, bins)
            if w < delta:
                seam -= (delta-w)/(2*delta)
            elif w > 1-delta:
                seam += (delta-(1-w))/(2*delta)
    excess = sum(balance.orbit(total, 2, length)[1]) - sum(balance.orbit(anchor, 2, length)[1])
    if excess != sum(corrections[:-1])+corrections[0]-corrections[-1]:
        raise ArithmeticError("collective carry telescope failed")
    unpaired = sum(max(0, count-phases[tuple(balance.frac(-x) for x in state)]) for state, count in phases.items())
    seam_hits = [sum(count for state, count in phases.items() if state[index] == 0) for index in (0, -1)]
    if not unpaired and 2*sum(corrections[:-1]) != seam_hits[0]-seam_hits[1]:
        raise ArithmeticError("reflected collective carry seam identity failed")
    return dict(carries=carries, corrections=corrections, change_in_ones=excess,
                reflected_states_unpaired=unpaired, zero_phase_hits=seam_hits,
                signed_output_seam_mean=seam/length, seam_delta=delta,
                threshold_bins=[dict(bin=[F(i, bins), F(i+1, bins)], count=count,
                                     lower_count=lo, upper_count=hi,
                                     endpoint_errors=[F(lo)-F(i*count, bins), F(hi)-F((i+1)*count, bins)])
                                for i, (count, lo, hi) in enumerate(thresholds)])


def finite_family(spec):
    exact.fields(spec, "source cutoff axis split families argument order packet carry lanes", required="source cutoff axis families")
    axis = exact.prime_key(spec["axis"])
    limit = number(spec, "cutoff", 1, 4096)
    if "lanes" in spec and spec["source"] != "lane-union":
        raise ValueError("custom tagged lanes require the lane-union source")
    if spec["source"] == "bbp-pi" and gcd(axis, 8) != 1:
        raise ValueError("BBP native lanes require an axis coprime to their lane modulus")
    mode = spec.get("split", "disjoint")
    if mode not in {"disjoint", "first-match", "weighted"}:
        raise ValueError("unknown family split")
    rows = exact.array(spec["families"], "families", 1, 64)
    labels, tests, weights = [], [], []
    for row in rows:
        exact.fields(row, "id test weight", required="id test")
        label = row["id"]
        if not isinstance(label, str) or not label or label in labels:
            raise ValueError("family IDs must be unique nonempty strings")
        labels.append(label)
        tests.append(predicate(row["test"]))
        weights.append(exact.rational(row.get("weight", 1)))
    if mode == "first-match" and rows[-1]["test"]["kind"] != "else":
        raise ValueError("first-match requires a final else predicate")
    counts, totals, native = [0]*len(rows), [F(0)]*len(rows), F(0)
    covered = overlap = 0
    for atom, term in native_atoms(spec, axis, limit):
        covered += 1
        active = [i for i, test in enumerate(tests) if test(atom)]
        overlap += len(active) > 1
        if not active or (mode == "disjoint" and len(active) != 1):
            raise ValueError(f"uncovered or overlapping native atom {atom}")
        if mode == "first-match":
            active = active[:1]
        if sum(weights[i] for i in active) != 1:
            raise ValueError(f"rational weight identity fails at native atom {atom}")
        native += term
        for i in active:
            counts[i] += 1
            totals[i] += weights[i]*term
    if sum(totals) != native:
        raise ArithmeticError("weighted family sums failed to reconstruct the native sum")
    witness = dict(native_sum=native, covered_atoms=covered, overlapping_predicate_matches=overlap,
                   disjoint_effective_allocation=mode != "weighted" or not overlap,
                   families=[dict(id=label, terms=count, sum=total) for label, count, total in zip(labels, counts, totals)])
    conclusions = ["exact finite native coverage and coefficient identity"]
    conditions = (["exact_classical_target_identity"] if spec["source"] in {
        "binary-ln2", "ternary-ln2", "binary-ln3", "bc24", "bc26", "bbp-pi"} else [])
    obligations = ["aggregate carry/threshold balance or a summation theorem identifying the infinite aggregate law"]
    if mode != "first-match" or any(w != 1 for w in weights):
        obligations.append("quantified coverage, ownership and weight identity outside the checked cutoff")
    if spec["source"] == "bbp-pi":
        witness["target_identity_evidence"] = "External input"
    if "packet" in spec:
        witness["packet"] = packet_certificate(spec["packet"], axis, spec["source"])
        conclusions.append("protected-prime integrality on the checked staggered packet interval")
    if "carry" in spec:
        witness["carry"] = collective_carry(spec["carry"])
        conclusions.append("finite collective carry telescope for the submitted rational summands")
        conditions.append("verified_first_order_carry_identity")
    return result(spec, "finite-family", witness, conclusions, missing=obligations,
                  conclusions=conclusions, conditions=conditions)
