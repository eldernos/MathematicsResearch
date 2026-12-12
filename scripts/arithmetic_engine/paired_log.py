"""Finite common-translation tests for paired ln 2 representations."""

import json
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import floor, gcd, isqrt, prod
from pathlib import Path

from phase43_intrinsic_transfer_sol import ell, linear_legendre, log_sample

from . import phase54_checkpoints as checkpoints

JOB = "P54-Paired-Log"
ALPHABETS = tuple(combinations(range(4), 2))
CONTROLS = ("2/5", "BA-243")
CARD = "ab002c1ff828ab8dde82308836ee186616c604c14383e77578f032f492837c7e"
CARD_OFFSET = Fraction(440082329556020601, 687428691868783865)


def power_part(n, prime):
    part = 1
    while n % prime == 0:
        n //= prime
        part *= prime
    return part


@cache
def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def residue(value, p):
    if value.denominator % p == 0:
        raise ValueError(f"residue at {p} requires integrality")
    return value.numerator * pow(value.denominator, -1, p) % p


@cache
def heads_at(q, n):
    return (-ell(Fraction(-1, 9), q) - 2 * ell(Fraction(-2, 27), q) + 4 * ell(Fraction(1, 9), q),
            linear_legendre(1, 2, n))


@cache
def bounds(terms):
    return log_sample("Taylor", terms)[1:]


def control_word(control, start, count):
    word = 0
    for position in range(start, start + count):
        pair = (position + 1) // 2
        swap = control == "BA-243" and isqrt(pair)**2 == pair
        digit = 1 if bool(position % 2) != swap else 2
        word = 4 * word + digit
    return word


def margin(head, lo, hi, shift, offset=0):
    scaled = (head + offset) * (1 << shift)
    phase = scaled * 16 % 1
    distance = min(phase, 1 - phase) / 16
    error = max(abs(head - lo), abs(head - hi)) * (1 << shift)
    return distance - error, floor(distance * (1 << 32))


def lattice(heads, q, n, anchored):
    common = gcd(*(head.denominator for head in heads))
    two_part = power_part(common, 2)
    free = common // two_part
    anchors = []
    factors = {}
    for p in range(3, q + 1, 2):
        if free % p or not prime(p):
            continue
        part = power_part(free, p)
        scaled_l = p * heads[0]
        if anchored and p >= 5 and p*p > max(q, n) and scaled_l.denominator % p != 0:
            if part != p:
                raise ValueError("L_q integrality conflicts with a higher common pole")
            anchors.append({"head": "L_q", "prime": p, "residue": residue(scaled_l, p),
                            "S_n_denominator_valuation": _valuation(heads[1].denominator, p)})
            free //= p
        else:
            factors[p] = part
    if free != prod(factors.values()):
        raise ValueError("the free part of the common denominator was not factored")
    return free, two_part, anchors, factors


def _valuation(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def forbidden(heads, modulus, factors):
    return {p: {(-residue(head * part, p) * (modulus // part)) % p
                for head in heads if power_part(head.denominator, p) == part}
            for p, part in factors.items()}


def elementary(values, degree):
    terms = [1] + [0] * degree
    for value in values:
        for j in range(degree, 0, -1):
            terms[j] += terms[j - 1] * value
    return terms


def sieve_bound(modulus, span, classes):
    """Bonferroni lower bound for admissible points in every cylinder."""
    length = modulus // (1 << span)
    densities = elementary((Fraction(len(rs), p) for p, rs in classes.items()), 5)
    counts = elementary((len(rs) for rs in classes.values()), 5)
    # In an intersection, CRT gives one class per choice of forbidden residues.
    # Its count in a consecutive interval differs from density times length
    # by less than one. Truncating at odd order gives a lower bound.
    density_count = floor(length * sum((-1)**j * v for j, v in enumerate(densities)))
    error = sum(counts[1:])
    lower = density_count - error - 1
    return {"interval_length": length, "order": 5, "density_count_floor": density_count,
            "crt_error_bound": error, "nonzero_admissible_lower": max(0, lower),
            "constructible": lower > 0}


def ceil_div(n, d):
    return -(-n // d)


class EvaluationBudget(Exception):
    pass


class Window:
    def __init__(self, lo, hi, shift, digits, modulus, classes, budget):
        self.limit = 4**digits
        self.modulus = modulus
        self.digits = digits
        self.classes = classes
        self.budget = budget
        self.work = 0
        self.inverse = pow(2, -shift, modulus) if modulus > 1 else 0
        scale = modulus * self.limit * (1 << shift)
        low, high = floor(lo * scale), floor(hi * scale)
        if low != high:
            raise ValueError("ln 2 enclosure does not determine this phase lattice")
        self.phase = low % (modulus * self.limit)

    def tick(self):
        if self.work >= self.budget:
            raise EvaluationBudget
        self.work += 1

    def ranges(self, prefix, depth):
        size = 4**depth
        target_phase = self.phase // (self.limit // size)
        for word in (prefix, prefix + size):
            start = max(0, ceil_div(word * self.modulus - target_phase, size))
            end = min(self.modulus, ceil_div((word + 1) * self.modulus - target_phase, size))
            if start < end:
                yield range(start, end)

    def admissible(self, phase):
        c = phase * self.inverse % self.modulus
        return c if c and all(c % p not in rs for p, rs in self.classes.items()) else 0

    def alphabet(self, digits, proof):
        pending = [(0, 0)]
        count, witness = 0, None
        try:
            while pending:
                depth, prefix = pending.pop()
                self.tick()
                ranges = tuple(self.ranges(prefix, depth))
                if not ranges:
                    continue
                if depth < self.digits:
                    pending.extend((depth + 1, 4 * prefix + d) for d in reversed(digits))
                    continue
                for interval in ranges:
                    for phase in interval:
                        self.tick()
                        if c := self.admissible(phase):
                            count += 1
                            if witness is None:
                                witness = proof(c, prefix)
            exhaustive = True
        except EvaluationBudget:
            exhaustive = False
        return {"alphabet": list(digits), "exhaustive": exhaustive, "count_lower": count, "witness": witness}

    def control(self, control, start, proof):
        word = control_word(control, start, self.digits)
        try:
            for interval in self.ranges(word, self.digits):
                for phase in interval:
                    self.tick()
                    if c := self.admissible(phase):
                        return {"realized": True, "witness": proof(c, word)}
        except EvaluationBudget:
            return {"realized": None, "witness": None}
        return {"realized": False, "witness": None}


def extract(lo, hi, shift, bits):
    scale = 1 << (shift + bits)
    a, b = floor(lo * scale), floor(hi * scale)
    if a != b:
        raise ValueError("ambiguous literal digit cylinder")
    return a % (1 << bits)


def witness(heads, anchors, lo, hi, shift, bits, delta, expected):
    if extract(lo + delta, hi + delta, shift, bits) != expected:
        raise ValueError("translated word does not replay")
    if any((head + delta).denominator != head.denominator for head in heads):
        raise ValueError("translation cancels a denominator factor")
    for anchor in anchors:
        p = anchor["prime"]
        if residue(p * (heads[0] + delta), p) != anchor["residue"]:
            raise ValueError("translation changes an L_q anchor")
    return {"offset": str(delta), "word": expected}


def pair(spec):
    q, n = spec["q"], spec["n"]
    if type(q) is not int or q not in (9, 27, 81, 243, 729) or n not in (q - 1, q, q + 1, 2*q):
        raise ValueError("use q=9,27,81,243,729 with n=q-1,q,q+1,2q")
    budget = spec["budget"]
    if type(budget) is not int or not 0 <= budget <= 10**7 or type(spec["anchored"]) is not bool:
        raise ValueError("budget must be an integer from 0 to 10000000 and anchored must be Boolean")
    p = next(i for i in range(q + 1, 2*q) if prime(i))
    first = max((q + 1) // 2, (p + 1) // 2)
    last = min((3*q - 5) // 2, p - 1)
    shift, digits = 2 * first, last - first + 2
    span = 2 * digits
    heads = heads_at(q, n)
    modulus, two_part, anchors, factors = lattice(heads, q, n, spec["anchored"])
    if (1 << shift) % two_part != 0:
        raise ValueError("a common dyadic factor remains after the first shift")
    lo, hi = bounds(max(525, 6*n + 64, shift + span + modulus.bit_length() + 64))
    classes = forbidden(heads, modulus, factors)
    window = Window(lo, hi, shift, digits, modulus, classes, budget)

    def proof(c, word):
        return witness(heads, anchors, lo, hi, shift, span, Fraction(c, modulus), word)

    controls = {name: window.control(name, first + 1, proof) for name in CONTROLS}
    alphabet_rows = [window.alphabet(alphabet, proof) for alphabet in ALPHABETS]
    for name, upper in (("2/5", Fraction(2, 5)), ("BA-243", Fraction(2, 3) - Fraction(1, 16))):
        controls[name]["literal_below_S_n"] = upper < heads[1]
    shift_margins = [{name: str(margin(head, lo, hi, 2*s)[0])
                      for name, head in zip(("L_q", "S_n"), heads)} for s in range(first, last + 1)]
    heads_certified = heads[1] < lo <= hi < heads[0] and all(
        Fraction(value) > 0 for row in shift_margins for value in row.values()
    )
    steering = sieve_bound(modulus, span, classes)
    kappa = span - modulus.bit_length()
    exhaustive = all(row["exhaustive"] for row in alphabet_rows)
    complete = exhaustive and all(row["realized"] is not None for row in controls.values())
    if (steering["constructible"] or any(row["count_lower"] for row in alphabet_rows)
            or any(row["realized"] is True for row in controls.values()) or (not anchors and kappa <= 0)):
        decision = "REJECT"
    elif (kappa >= 8 and anchors and exhaustive and heads_certified and all(
            row["realized"] is False and row["literal_below_S_n"] for row in controls.values())):
        decision = "PROMOTE"
    else:
        decision = "UNDECIDED"
    result = {"decision": decision, "complete": complete, "work": window.work, "q": q, "n": n, "p": p,
              "window": [first, last], "span_bits": span, "kappa": kappa, "free_modulus": modulus,
              "heads": [str(head) for head in heads], "anchors": anchors, "steering": steering,
              "alphabets": alphabet_rows, "controls": controls, "heads_certified": heads_certified,
              "shift_margins": shift_margins, "budget_exhausted": not complete}
    if q == 27 and n == 26 and not spec["anchored"]:
        delta = Fraction(2, 9784775)
        word = extract(lo + delta, hi + delta, shift, span)
        result["margin_counterexample"] = {
            **witness(heads, anchors, lo, hi, shift, span, delta, word),
            "before_word_count": len(words(lo, hi, shift, 4, digits - 1, 2)),
            "after_word_count": len(words(lo + delta, hi + delta, shift, 4, digits - 1, 2)),
            "L_q_first_distance32": [margin(heads[0], lo, hi, shift, offset)[1] for offset in (0, delta)]}
    return result


def words(lo, hi, start, width, count, step=1):
    return {extract(lo, hi, start + step*i, width) for i in range(count)}


def card():
    from .discovery import legendre_window

    base = legendre_window({"target": "ln 2", "n": 18})
    head = base["approximation"]
    lo, hi = base["target_enclosure"]
    clearing, width = base["clearing_shift"], base["word_width"]
    count = base["distinct_word_count"]
    before = words(lo, hi, clearing, width, count)
    after = words(lo + CARD_OFFSET, hi + CARD_OFFSET, clearing, width, count)
    proxy = extract(lo + CARD_OFFSET, hi + CARD_OFFSET, 2, 90)
    proof = witness((head,), (), lo, hi, 2, 90, CARD_OFFSET, proxy)
    digits = "".join(str(proxy >> bit & 3) for bit in range(88, -1, -2))
    if (set(digits) != {"1", "2"} or before != set(base["words_from_clearing"])
            or len(before) != len(after) or before & after):
        raise ValueError("former top card countermodel drift")
    return {"decision": "REJECT", "complete": True, "card": CARD, "n": 18,
            "stock_margin": base["precision_floor"] - clearing, "clearing_shift": clearing,
            "word_width": width, "original_distinct_word_count": len(before),
            "translated_distinct_word_count": len(after), "word_set_intersection_count": len(before & after),
            "original_word_set": sorted(before), "translated_word_set": sorted(after),
            "base4_proxy_digits_2_through_46": digits, "witness": proof}


def evaluate(spec):
    if spec == {"kind": "card", "id": CARD}:
        return card()
    if set(spec) == {"kind", "q", "n", "anchored", "budget"} and spec["kind"] == "pair":
        return pair(spec)
    raise ValueError("unsupported paired-log evaluation")


def run_metadata(manifest):
    return {"job": JOB, "manifest_sha256": checkpoints.digest(manifest),
            "scorer_sha256": checkpoints.digest(Path(__file__)),
            "checkpoints_sha256": checkpoints.digest(Path(checkpoints.__file__))}


def manifest_inputs(manifest):
    spec = json.loads(manifest.read_bytes())
    if (set(spec) != {"job", "evaluations"} or spec["job"] != JOB
            or not isinstance(spec["evaluations"], list) or not 1 <= len(spec["evaluations"]) <= 128):
        raise ValueError("invalid paired-log manifest")
    return spec["evaluations"]


def verify(packet, manifest):
    metadata = run_metadata(manifest)
    stages = packet["stages"]
    specs = manifest_inputs(manifest)
    if (any(packet["run"].get(k) != v for k, v in metadata.items())
            or packet["run"]["total"] != len(specs)
            or not 1 <= len(stages) == packet["run"]["cursor"] <= len(specs)):
        raise ValueError("paired-log receipt inputs or cursor do not match")
    for stage, spec in zip(stages, specs):
        expected = {"spec": spec, "result": evaluate(spec)}
        if checkpoints.encode(stage) != checkpoints.encode(expected):
            raise ValueError(f"paired-log receipt does not replay: {spec}")
    return {"verified": len(stages), "decisions": [stage["result"]["decision"] for stage in stages]}


def add_cli(command):
    actions = command.add_subparsers(dest="paired_action", required=True)
    run = actions.add_parser("run")
    run.add_argument("manifest", type=Path)
    run.add_argument("job_dir", type=Path)
    run.add_argument("--batches", type=int, required=True)
    for action in ("status", "export", "snapshot"):
        parser = actions.add_parser(action)
        parser.add_argument("job_dir", type=Path)
        if action == "snapshot":
            parser.add_argument("target", type=Path)
    replay = actions.add_parser("replay")
    replay.add_argument("manifest", type=Path)
    replay.add_argument("packet", type=Path)


def dispatch(args, output):
    action = args.paired_action
    if action == "run":
        checkpoints.run(args.job_dir, run_metadata(args.manifest), manifest_inputs(args.manifest), args.batches,
                        lambda s, db: {"spec": s, "result": evaluate(s)},
                        lambda row: {"spec": row["spec"], **{key: row["result"][key]
                                     for key in ("decision", "complete")}}, 64)
    elif action == "status":
        output(checkpoints.read_status(args.job_dir, full=True))
    elif action == "snapshot":
        output(checkpoints.snapshot(args.job_dir, args.target))
    elif action == "export":
        output(checkpoints.export(args.job_dir))
    else:
        output(verify(json.loads(args.packet.read_bytes()), args.manifest))
    return 0
