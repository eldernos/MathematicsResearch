"""Finite domains and deterministic work units for the adapter registry."""

from bisect import bisect_right, bisect_left
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, prod

import representation_synthesis as toolbox

from . import math_adapters as math
from .discovery import MAX_THETA_HALF_PERIOD, euler_parameters, mixed_degree_parameters, phi_parameters
from .log_nullspace import chamber_schedules, exclusion_witness
from .verifier import certify, digest, encode

MAX_INDEX = 2**63 - 1


class CertificateLimit(toolbox.SearchLimit):
    """A certificate would exhaust the current output allowance."""


class DeferredLimit(toolbox.SearchLimit):
    """Return deferred candidate records in bounded chunks."""


class VisitLimit(toolbox.SearchLimit):
    """The work unit exceeded its cumulative coefficient visit budget."""


UNEVALUATED = "incomplete candidate evaluation:"


def failure_record(rank, adapter, spec, label, error, *, counted=True):
    resources = getattr(error, "required_resources", {})
    if isinstance(error, CertificateLimit):
        message, size, budget = error.args
        resources = dict(required_certificate_bytes=size, configured_certificate_budget_bytes=budget,
                         minimum_exclusive_certificate_budget_bytes=size + 1)
    else:
        message = str(error) or type(error).__name__
        if not resources:
            resources = {"constraint": message}
    return dict(rank=rank, adapter=adapter, input_json=spec, label=label, failure_reason=message,
                error_type=type(error).__name__, required_resource_json=resources,
                stats_key=f"{UNEVALUATED} {message}" if counted else None)


def evaluate_candidate(mode, adapter, spec, source):
    try:
        if mode == "gaussian" and not gaussian_prefilter(spec):
            raise math.Rejected("modular Gaussian product obstruction")
        certificate = certify(adapter, spec, source)
    except math.Rejected as error:
        return f"mathematical rejection: {error}", None, None
    except math.Unsupported as error:
        return f"unsupported operation: {error}", None, None
    except (toolbox.SearchLimit, MemoryError) as error:
        return f"{UNEVALUATED} {str(error) or type(error).__name__}", None, error
    except ValueError as error:
        if mode not in {"digit", "grid"}:
            raise
        return f"invalid {mode} parameters: {error}", None, None
    status = certificate["result"]["status"]
    if status == "mathematical_rejection":
        return "mathematical rejection: exact checker witness", None, None
    outcome = "candidates with missing hypotheses" if status == "candidate_missing_hypothesis" else "verified"
    return outcome, certificate, None


def retry_candidate(record, source, byte_limit, max_half_period):
    adapter, original, label = (record[key] for key in ("adapter", "input_json", "label"))
    spec = dict(original)
    if adapter == "phi-undilated-order":
        cap = max_half_period or record["required_resource_json"].get("configured_max_half_period")
        if cap is not None:
            spec["max_half_period"] = cap
    outcome, certificate, error = evaluate_candidate("verify", adapter, spec, source)
    if certificate is not None:
        size = len(encode(certificate).encode("utf-8"))
        if size >= byte_limit:
            error = CertificateLimit("certificate output exceeds this work unit's byte budget", size, byte_limit)
    if error is not None:
        failure = failure_record(record["sub_rank"], adapter, original, label, error,
                                 counted=record["stats_key"] is not None)
        return None, [], failure
    return outcome, [(certificate, label)] if certificate is not None else [], None


def theorem_prune(adapter, spec, order):
    """Only exclude branches with a witnessed failure of the requested property."""
    if order < 2:
        return None
    if adapter == "phi-undilated-order":
        d, _, _ = phi_parameters(spec)
        core = d >> toolbox.depth(d, 2)
        valuation = toolbox.depth(toolbox.radix_order(2, core), 2)
        if order > max(1, 2 * valuation - 1):
            return ("GF-272" if valuation < 2 else "GF-290",), "Paper proof"
        if order >= 3 and d <= 1_000_000:
            return ("GF-290",), "Finite certificate"
    elif adapter == "euler-poly-operator":
        base, d, *_ = euler_parameters(spec)
        if base == 2 and d == 5:
            return ("GF-290", "BA-139"), "Paper proof"
    elif adapter == "mixed-degree-word-law":
        base, d, _, _, _, head, streams = mixed_degree_parameters(spec)
        # The GF-289 algorithm gives zero mass to 01 when every modular head vanishes.
        if base == 2 and d % 2 and head % d == 0 and all(c % d == 0 for _, coeff, _ in streams for c in coeff):
            return ("GF-289",), "Paper proof"
    return None


def object_grid(axes):
    if not isinstance(axes, dict):
        raise ValueError("grid axes must be an object")
    return {key: toolbox.array(values, f"values of {key}", 1, 4096) for key, values in sorted(axes.items())}


def grid_size(axes):
    return prod(map(len, axes.values()))


def grid_item(axes, index):
    values = {}
    for name, choices in reversed(tuple(axes.items())):
        index, digit = divmod(index, len(choices))
        values[name] = choices[digit]
    return values


def combination_at(length, size, index):
    """Unrank an increasing combination in lexicographic order."""
    indices = []
    start = 0
    for remaining in range(size, 0, -1):
        for i in range(start, length - remaining + 1):
            count = comb(length - i - 1, remaining - 1)
            if index < count:
                indices.append(i)
                start = i + 1
                break
            index -= count
    return tuple(indices)


def alphabet(spec):
    toolbox.fields(spec, "nodes generate")
    values = set(toolbox.rational_vector(spec.get("nodes", [])))
    if "generate" in spec:
        rule = spec["generate"]
        toolbox.fields(rule, "max_denominator max_numerator denominator_primes argument_primes",
                       required="max_denominator max_numerator")
        high = toolbox.integer(rule["max_denominator"], "maximum denominator", 2, 4096)
        numerator = toolbox.integer(rule["max_numerator"], "maximum absolute numerator", 1, 4096)
        divisor_primes = {toolbox.prime_key(p) for p in rule["denominator_primes"]} \
            if "denominator_primes" in rule else None
        argument_primes = {toolbox.prime_key(p) for p in rule["argument_primes"]} \
            if "argument_primes" in rule else None
        for d in range(2, high + 1):
            if divisor_primes is not None and toolbox.factor(d).keys() - divisor_primes:
                continue
            bound = min(d - 1, numerator)
            for a in range(-bound, bound + 1):
                if not a or gcd(a, d) != 1:
                    continue
                if argument_primes is None or not (toolbox.factor(d+a).keys() - argument_primes):
                    values.add(F(a, d))
                if len(values) > 4096:
                    raise ValueError("candidate alphabet exceeds 4096 nodes")
    if not values or len(values) > 4096 or any(not 0 < abs(x) < 1 for x in values):
        raise ValueError("alphabet must have 1 to 4096 distinct nodes with 0 < |x| < 1")
    return sorted(values)


def coefficient_grid(spec):
    if isinstance(spec, dict):
        toolbox.fields(spec, "max_numerator max_denominator", required="max_numerator max_denominator")
        n = toolbox.integer(spec["max_numerator"], "coefficient numerator bound", 1, 128)
        d = toolbox.integer(spec["max_denominator"], "coefficient denominator bound", 1, 128)
        values = {F(a, b) for a in range(-n, n + 1) if a for b in range(1, d + 1)}
    else:
        values = set(toolbox.rational_vector(toolbox.array(spec, "coefficient grid", 1, 4096)))
    values.discard(F(0))
    if not values:
        raise ValueError("the coefficient grid requires a nonzero value")
    return sorted(values)


def bounded_solutions(matrix, pivots, columns, rhs_index, grid, stats, visit, root, after, spans):
    """Enumerate free variables and prune branches with infeasible pivot intervals."""
    rows = matrix[:len(pivots)]
    free = sorted(set(range(columns)) - set(pivots))
    low, high = grid[0], grid[-1]
    terms = [[sorted((-row[j]*low, -row[j]*high)) for j in free] for row in rows]
    end = [[(F(0), F(0)) for _ in range(len(free) + 1)] for _ in rows]
    for bounds, row_terms in zip(end, terms):
        for i in range(len(free) - 1, -1, -1):
            bounds[i] = tuple(a + b for a, b in zip(bounds[i+1], row_terms[i]))
    vector = [F(0)] * columns
    grid_set = set(grid)

    def recurse(k, rhs, rank):
        if rank + spans[k] - 1 <= after:
            return
        if rank > after:
            visit()
            for value, offsets in zip(rhs, end):
                lo, hi = offsets[k]
                if bisect_left(grid, value + lo) == bisect_right(grid, value + hi):
                    stats["pruned coefficient subtrees"] += 1
                    return
        if k == len(free):
            if all(value in grid_set for value in rhs):
                for i, value in zip(pivots, rhs):
                    vector[i] = value
                yield rank, tuple(vector)
            return
        j = free[k]
        span = spans[k+1]
        first = max(0, (after - rank) // span)
        for i in range(first, len(grid)):
            value = grid[i]
            vector[j] = value
            yield from recurse(k+1, [v - row[j]*value for v, row in zip(rhs, rows)], rank + 1 + i*span)

    yield from recurse(0, [row[rhs_index] for row in rows], root)


class Domain:
    def __init__(self, spec):
        toolbox.fields(spec, "mode priority bounds enumeration_mode minimum_normality_order", required="mode bounds")
        self.spec = spec
        self.priority = toolbox.integer(spec.get("priority", 0), "priority", -100_000)
        self.mode = spec["mode"]
        self.enumeration_mode = spec.get("enumeration_mode", "exhaustive")
        if self.enumeration_mode not in {"exhaustive", "separated_cached", "nullspace_cached"}:
            raise ValueError("enumeration_mode requires exhaustive, separated_cached or nullspace_cached")
        if self.enumeration_mode == "nullspace_cached" and self.mode != "log":
            raise ValueError("nullspace_cached requires log mode")
        self.minimum_normality_order = toolbox.integer(spec.get("minimum_normality_order", 0),
                                                       "minimum normality order", 0, 12)
        self.identity_cache = {}
        self.cached_support_size = None
        bounds = spec["bounds"]
        if self.mode == "log":
            self.prepare_log(bounds)
        elif self.mode == "digit":
            self.prepare_digit(bounds)
        elif self.mode == "gaussian":
            self.prepare_gaussian(bounds)
        elif self.mode == "grid":
            toolbox.fields(bounds, "adapter axes fixed", required="adapter axes")
            self.adapter = bounds["adapter"]
            if self.adapter not in math.CHECKERS:
                raise ValueError("grid requires an implemented adapter")
            self.axes = object_grid(bounds["axes"])
            self.fixed = bounds.get("fixed", {})
            if not isinstance(self.fixed, dict) or self.axes.keys() & self.fixed.keys():
                raise ValueError("grid constant inputs and variable axes must have distinct keys")
            self.count = grid_size(self.axes)
        elif self.mode == "verify":
            self.presets = toolbox.array(bounds, "certification inputs", 1, 4096)
            for row in self.presets:
                toolbox.fields(row, "adapter input label", required="adapter input")
                if "label" in row and not isinstance(row["label"], str):
                    raise ValueError("replay labels must be strings")
            self.count = len(self.presets)
        else:
            raise ValueError("use mode log, digit, gaussian, grid or verify")
        if self.count > MAX_INDEX:
            raise ValueError("work-unit count exceeds the SQLite integer range")

    def prepare_log(self, bounds):
        toolbox.fields(bounds, "alphabet targets support orders exact_order coefficients slopes schedules zero_bands evaluation schedule_groups",
                       required="alphabet targets support coefficients")
        self.nodes = alphabet(bounds["alphabet"])
        targets = toolbox.array(bounds["targets"], "targets", 1, 64)
        canonical_targets = [math.target_record(t) for t in targets]
        self.targets = list({digest(t): t for t in canonical_targets}.values())
        lo, hi = toolbox.array(bounds["support"], "inclusive support range", 2, 2)
        lo = toolbox.integer(lo, "minimum support", int(self.enumeration_mode == "nullspace_cached"), min(64, len(self.nodes)))
        hi = toolbox.integer(hi, "maximum support", lo, min(64, len(self.nodes)))
        self.orders = sorted({toolbox.integer(order, "moment order", 0, 16)
                              for order in toolbox.array(bounds.get("orders", [0]), "orders", 1, 17)})
        self.exact_order = bounds.get("exact_order", False)
        if type(self.exact_order) is not bool:
            raise ValueError("exact_order must be Boolean")
        self.grid = coefficient_grid(bounds["coefficients"])
        self.slopes = sorted(set(toolbox.rational_vector(bounds.get("slopes", [1]))))
        schedules = bounds.get("schedules", {})
        toolbox.fields(schedules, " ".join(map(str, range(lo, hi+1))), label="explicit schedules")
        self.schedules = {size: self.read_schedules(values, size) for size, values in schedules.items()}
        self.evaluation = bounds.get("evaluation", {})
        toolbox.fields(self.evaluation, "b N shift max_cutoff window_cap")
        math.log_parameters(dict(target={}, nodes=["-1/2"], coefficients=[0], slopes=[1], **self.evaluation))
        self.zero_bands = sorted(set(toolbox.rational_vector(bounds.get("zero_bands", []))))
        cap = self.evaluation.get("max_cutoff", 512)
        if any(s <= 0 for s in self.slopes) or any(t <= 0 for t in self.zero_bands):
            raise ValueError("slopes and band test points must be positive")
        if any(s // t > cap for s in self.slopes for t in self.zero_bands):
            raise ValueError("zero-band constraint cutoff exceeds max_cutoff")
        targets = [toolbox.exponent_vector(t) for t in self.targets]
        self.primes, self.valuations = toolbox.log_system(self.nodes, set().union(*targets))
        self.target_rhs = [[t.get(p, 0) for t in targets] for p in self.primes]
        if self.enumeration_mode == "nullspace_cached":
            positions = {p: i for i, p in enumerate(self.primes)}
            self.target_masks = [sum(1 << positions[p] for p in t) for t in targets]
            self.node_masks = [sum(1 << i for i, row in enumerate(self.valuations) if row[j])
                               for j in range(len(self.nodes))]
        groups = bounds.get("schedule_groups", {})
        if groups and self.enumeration_mode != "nullspace_cached":
            raise ValueError("schedule_groups requires nullspace_cached")
        toolbox.fields(groups, " ".join(map(str, range(lo, hi+1))), label="schedule groups")
        self.entries = []
        self.count = 0
        for size in range(lo, hi+1):
            schedules = {(s,) * size for s in self.slopes} | self.schedules.get(str(size), set())
            if str(size) in groups:
                schedules.update(chamber_schedules(groups[str(size)], size, self.evaluation.get("N", 1), self.zero_bands, cap))
            for schedule in sorted(schedules):
                if any(s <= 0 for s in schedule) or any(s // t > cap for s in schedule for t in self.zero_bands):
                    raise ValueError("explicit slopes must be positive and band cutoffs within max_cutoff")
                end = self.count + comb(len(self.nodes), size) * len(self.orders)
                self.entries.append((self.count, end, size, schedule))
                self.count = end
        if not self.count:
            raise ValueError("the support domain requires at least one cutoff schedule")
        self.starts = [start for start, _, _, _ in self.entries]

    @staticmethod
    def read_schedules(values, size):
        size = int(size)
        if not 0 <= size <= 64:
            raise ValueError("schedule support size is outside [0,64]")
        return {tuple(toolbox.rational_vector(toolbox.array(row, "cutoff schedule", size, size)))
                for row in toolbox.array(values, "cutoff schedules", 1, 4096)}

    def prepare_digit(self, bounds):
        toolbox.fields(bounds, "radices left right evaluation", required="radices left")
        self.radices = toolbox.array(bounds["radices"], "radices", 1, 4096)
        for b in self.radices:
            toolbox.integer(b, "radix", 2)
        self.left = object_grid(bounds["left"])
        self.right = object_grid(bounds["right"]) if "right" in bounds else None
        for axes in [self.left] + ([] if self.right is None else [self.right]):
            toolbox.fields(axes, "family d dilation derivative multiplier q_sign curvature branches", required="family")
        self.evaluation = bounds.get("evaluation", {})
        toolbox.fields(self.evaluation, "widths stride offset requested_order discrepancy")
        self.right_count = grid_size(self.right) if self.right is not None else 1
        self.count = len(self.radices) * grid_size(self.left) * self.right_count

    def prepare_gaussian(self, bounds):
        toolbox.fields(bounds, "targets nodes support coefficient_bound", required="targets nodes support coefficient_bound")
        self.targets = toolbox.array(bounds["targets"], "targets", 1, 64)
        self.nodes = sorted({abs(x) for x in toolbox.rational_vector(bounds["nodes"]) if x})
        self.size = toolbox.integer(bounds["support"], "Gaussian support bound", 1, min(len(self.nodes), 16))
        self.weight = toolbox.integer(bounds["coefficient_bound"], "weight bound", 1, 32)
        # Index each assignment directly, so even rejected modular candidates checkpoint.
        self.starts = [0]
        for k in range(1, self.size + 1):
            self.starts.append(self.starts[-1] + comb(len(self.nodes), k) * (2*self.weight)**k)
        self.count = self.starts[-1] * len(self.targets)

    def identity_system(self, nodes, columns, order):
        zero = [0] * len(self.targets)
        matrix = [[row[c] for c in columns] + rhs for row, rhs in zip(self.valuations, self.target_rhs)
                  if any(row[c] for c in columns) or any(rhs)]
        matrix.extend([x**j for x in nodes] + zero for j in range(1, order + 1))
        return matrix

    def cached_identity(self, nodes, columns, order):
        if len(nodes) != self.cached_support_size:
            self.identity_cache.clear()
            self.cached_support_size = len(nodes)
        key = columns, order
        entry = self.identity_cache.get(key)
        if entry is None:
            entry = toolbox.reduced_rows(self.identity_system(nodes, columns, order), len(nodes))
            # Retain a shared prefix across schedule blocks, even when a support
            # family is far larger than the cache.
            if len(self.identity_cache) < 256:
                self.identity_cache[key] = entry
        return entry

    def log_candidates(self, index, stats, visit, after):
        start, _, size, slopes = self.entries[bisect_right(self.starts, index) - 1]
        support_index, order_index = divmod(index - start, len(self.orders))
        order = self.orders[order_index]
        if 0 < size <= order:
            stats["Vandermonde support exclusions"] += 1
            return
        columns = combination_at(len(self.nodes), size, support_index)
        nodes = tuple(self.nodes[c] for c in columns)
        nullspace = self.enumeration_mode == "nullspace_cached"
        # Reserve one deterministic rank per target for its linear exclusion.
        if nullspace:
            mask = 0
            for column in columns:
                mask |= self.node_masks[column]
            missing_primes = [bool(wanted & ~mask) for wanted in self.target_masks]
            for i, missing in enumerate(missing_primes):
                if missing and i+1 > after:
                    stats["prime support exclusions"] += 1
                    yield self.log_exclusion(i+1, i, nodes, slopes, order)
            if all(missing_primes):
                return
        bands = [[toolbox.logarithm_prefix(x, s // t) for x, s in zip(nodes, slopes)] + [0] * len(self.targets)
                 for t in self.zero_bands]
        if self.enumeration_mode != "exhaustive":
            reduced, pivots = self.cached_identity(nodes, columns, order)
            if bands:
                reduced, pivots = toolbox.reduced_rows([*reduced, *bands], size)
        else:
            reduced, pivots = toolbox.reduced_rows(self.identity_system(nodes, columns, order) + bands, size)
        next_moment = [x**(order+1) for x in nodes]
        spans = [1]
        for _ in range(size - len(pivots)):
            spans.append(1 + len(self.grid)*spans[-1])
        spans.reverse()
        first_rank = len(self.targets) if nullspace else 0
        for i in range(max(0, (after-first_rank) // spans[0]), len(self.targets)):
            if nullspace and missing_primes[i]:
                continue
            target = self.targets[i]
            k = size + i
            root = first_rank + 1 + i*spans[0]
            if any(row[k] for row in reduced[len(pivots):]):
                stats["inconsistent exact systems"] += 1
                if nullspace and root > after:
                    yield self.log_exclusion(root, i, nodes, slopes, order)
                continue
            for rank, coefficients in bounded_solutions(
                    reduced, pivots, size, k, self.grid, stats, visit, root, after, spans):
                if self.exact_order and not sum(x*a for x, a in zip(next_moment, coefficients)):
                    stats["higher moment vanishes"] += 1
                    continue
                yield rank, math.LOG, dict(
                    target=target, nodes=list(map(str, nodes)) or ["-1/2"],
                    coefficients=list(map(str, coefficients)) or [0], slopes=list(map(str, slopes)) or [1],
                    moment=order, exact_order=self.exact_order, zero_bands=list(map(str, self.zero_bands)),
                    **self.evaluation), None

    def log_exclusion(self, rank, index, nodes, slopes, order):
        spec = dict(target=self.targets[index], nodes=list(map(str, nodes)), slopes=list(map(str, slopes)),
                    moment=order, zero_bands=list(map(str, self.zero_bands)))
        return rank, "log-system-exclusion", dict(spec, dual=exclusion_witness(spec)), None

    def digit_candidate(self, index):
        choice, right_index = divmod(index, self.right_count)
        b_index, left_index = divmod(choice, grid_size(self.left))
        series = [grid_item(self.left, left_index)]
        if self.right is not None:
            series.append(grid_item(self.right, right_index))
        return math.DIGITS, dict(b=self.radices[b_index], series=series, **self.evaluation), None

    def gaussian_candidate(self, index):
        index, target_index = divmod(index, len(self.targets))
        size = bisect_right(self.starts, index)
        n = 2*self.weight
        support_index, local = divmod(index - self.starts[size-1], n**size)
        positions = combination_at(len(self.nodes), size, support_index)
        weights = tuple(range(-self.weight, 0)) + tuple(range(1, self.weight + 1))
        coefficients = []
        for _ in range(size):
            local, digit = divmod(local, n)
            coefficients.append(weights[digit])
        return math.GAUSSIAN, dict(target=self.targets[target_index], nodes=[str(self.nodes[i]) for i in positions],
                                    coefficients=coefficients), None

    def evaluate(self, index, source, visit_limit, byte_limit):
        stats, results, _, _, _ = self.evaluate_chunk(index, source, visit_limit, byte_limit)
        return stats, results

    def evaluate_chunk(self, index, source, visit_limit, byte_limit, after=0, visited=0, subdivide=False,
                       only_rank=None, record_deferred=False, max_half_period=None):
        """Return a prefix ending at an exact preorder rank, or the entire remaining unit."""
        stats, enumeration, results = Counter(), Counter(), {}
        consumed = 0
        deferred = []
        committed_rank, committed_visits = after, visited

        def visit():
            nonlocal visited
            visited += 1
            if visited > visit_limit:
                raise VisitLimit("coefficient tree visit budget exceeded for this work unit")

        if self.mode == "log":
            candidates = self.log_candidates(index, enumeration, visit, after)
        elif self.mode == "digit":
            candidates = ((1, *self.digit_candidate(index)),)
        elif self.mode == "gaussian":
            candidates = ((1, *self.gaussian_candidate(index)),)
        elif self.mode == "grid":
            candidates = ((1, self.adapter, dict(self.fixed, **grid_item(self.axes, index)), None),)
        else:
            row = self.presets[index]
            candidates = ((1, row["adapter"], row["input"], row.get("label")),)
        for rank, adapter, spec, label in candidates:
            if only_rank is not None and rank != only_rank:
                raise ValueError("recorded evaluation rank no longer identifies a candidate")
            if record_deferred and len(deferred) >= 256:
                if subdivide:
                    return stats, list(results.values()), committed_rank, committed_visits, deferred
                raise DeferredLimit("candidate evaluation receipts require a smaller batch")
            evaluated = spec
            if adapter == "phi-undilated-order" and max_half_period is not None:
                evaluated = dict(spec, max_half_period=max_half_period)
            try:
                pruning = theorem_prune(adapter, evaluated, self.minimum_normality_order)
            except ValueError:
                # Route malformed grid inputs through the checker for their validation outcome.
                pruning = None
            if pruning:
                outcome = "pruned_by_theorem"
                ids, evidence = pruning
                stats.update(f"pruned_by_theorem:{key}" for key in ids)
                stats[f"pruned_evidence:{evidence}"] += 1
            else:
                outcome, certificate, error = evaluate_candidate(self.mode, adapter, evaluated, source)
                if error is not None and record_deferred:
                    deferred.append(failure_record(rank, adapter, spec, label, error))
                if certificate is not None:
                    size = len(encode(certificate).encode("utf-8"))
                    if consumed + size >= byte_limit:
                        if subdivide and committed_rank > after:
                            return stats, list(results.values()), committed_rank, committed_visits, deferred
                        error = CertificateLimit("certificate output exceeds this work unit's byte budget", size, byte_limit)
                        error.unit = index
                        error.candidate = failure_record(rank, adapter, spec, label, error, counted=False)
                        raise error
                    consumed += size
                    results[certificate["id"]] = (certificate, label)
            stats.update(enumeration)
            enumeration.clear()
            stats["generated"] += 1
            stats[outcome] += 1
            committed_rank, committed_visits = rank, visited
            if only_rank is not None:
                return stats, list(results.values()), 0, 0, deferred
        if only_rank is not None:
            raise ValueError("recorded evaluation rank is outside its work unit")
        stats.update(enumeration)
        return stats, list(results.values()), 0, 0, deferred


def gaussian_prefilter(spec):
    """Reject a nonidentity modulo 1,000,003 when all unit denominators are invertible."""
    _, target, weight, rows = math.gaussian_parameters(spec)
    p = 1_000_003
    result = (1, 0)
    for x, e in [*rows, (target, -weight)]:
        a, b = x.numerator, x.denominator
        norm = (a*a + b*b) % p
        if not norm:
            return True
        inverse = pow(norm, -1, p)
        z = ((b*b - a*a) * inverse % p, 2*a*b*inverse % p)
        exponent = int(e)
        if exponent < 0:
            z, exponent = (z[0], -z[1]), -exponent
        while exponent:
            if exponent % 2:
                result = tuple(t % p for t in math.field_product(result, z, -1))
            z = tuple(t % p for t in math.field_product(z, z, -1))
            exponent //= 2
    return result == (1, 0)
