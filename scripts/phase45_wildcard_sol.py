"""Exact finite checks for the Phase 45 Markov and Bernoulli digit laws."""

import ast
from collections import Counter
from fractions import Fraction as Q
from itertools import accumulate
from math import lcm
from pathlib import Path


def require(condition, message="Exact replay check failed."):
    if not condition:
        raise AssertionError(message)


def law(base, memory, rows, stationary, depth):
    """Cylinder masses in lexicographic order for depth at least memory."""
    require(depth >= memory)
    masses = list(stationary)
    for _ in range(memory, depth):
        masses = [mass * p for i, mass in enumerate(masses)
                  for p in rows[i % len(rows)]]
    return masses


def graph_floor(base, rows):
    """Check a multiplicative potential and exclude deterministic cycles."""
    size = len(rows)
    edges = [(s, (base * s + d) % size, base * p)
             for s, row in enumerate(rows) for d, p in enumerate(row) if p]
    potential = [Q(1)] * size
    for _ in range(size - 1):
        revised = potential.copy()
        for state, target, factor in edges:
            revised[target] = min(revised[target], potential[state] * factor)
        potential = revised
    require(all(potential[target] <= potential[state] * factor for state, target, factor in edges))
    deterministic = {s: target for s, target, factor in edges if factor == base}
    for state in deterministic:
        seen = set()
        while state in deterministic:
            require(state not in seen)
            seen.add(state)
            state = deterministic[state]
    return min(potential)


def support_endpoint(base, rows, state, largest):
    choose = max if largest else min
    seen = {}
    value, place = Q(0), Q(1)
    while state not in seen:
        seen[state] = value, place
        digit = choose(d for d, p in enumerate(rows[state]) if p)
        place *= Q(1, base)
        value += place * digit
        state = (base * state + digit) % len(rows)
    old_value, old_place = seen[state]
    return old_value + Q(value - old_value, 1 - Q(place, old_place))


def policy_values(graph, policy):
    values = {}
    for start in graph:
        path, index = [], {}
        node = start
        while node is not None and node not in values and node not in index:
            index[node] = len(path)
            path.append(node)
            node = graph[node][policy[node]][2]
        if node in index:
            total, weight = Q(0), Q(1)
            for member in path[index[node]:]:
                reward, discount, _ = graph[member][policy[member]]
                total += weight * reward
                weight *= discount
            require(weight < 1)
            values[node] = Q(total, 1 - weight)
        for member in reversed(path):
            if member not in values:
                reward, discount, successor = graph[member][policy[member]]
                values[member] = reward + discount * values.get(successor, 0)
    return values


def extremum(base, memory, rows, stationary, largest):
    scale = Q(1, base ** memory)
    cutoff = graph_floor(base, rows) * Q(1, base)
    choose = max if largest else min
    graph = {}
    pending = [(state, Q(scale, mass)) for state, mass in enumerate(stationary) if mass]
    while pending:
        node = pending.pop()
        if node in graph:
            continue
        state, slope = node
        if slope <= cutoff:
            point = support_endpoint(base, rows, state, largest)
            graph[node] = [(Q(int(largest)) - slope * point, Q(0), None)]
            continue
        actions = []
        for digit, (p, lower) in enumerate(zip(rows[state], accumulate(rows[state], initial=Q(0)))):
            reward = lower - slope * Q(digit, base)
            if p:
                successor = (base * state + digit) % len(rows), Q(slope, base * p)
                pending.append(successor)
            else:
                successor = None
                reward -= slope * Q(int(not largest), base)
            actions.append((reward, p, successor))
        graph[node] = actions

    policy = dict.fromkeys(graph, 0)
    while True:
        values = policy_values(graph, policy)
        revised = policy.copy()
        for node, actions in graph.items():
            scores = [reward + discount * values.get(successor, 0)
                      for reward, discount, successor in actions]
            best = choose(scores)
            if best != values[node]:
                revised[node] = scores.index(best)
        if policy == revised:
            break
        policy = revised

    outcomes = []
    for state, (mass, lower) in enumerate(zip(stationary, accumulate(stationary, initial=Q(0)))):
        intercept = lower - state * scale
        if mass:
            outcomes.append(intercept + mass * values[(state, Q(scale, mass))])
        else:
            outcomes.append(intercept - int(not largest) * scale)
    return choose(outcomes)


def conditional_cdf(base, rows, state, x):
    """Direct CDF evaluation at a rational argument via its repeated remainder."""
    value, weight = Q(0), Q(1)
    seen = {}
    while weight and 0 < x < 1:
        node = state, x
        if node in seen:
            old_value, old_weight = seen[node]
            return old_value + Q(value - old_value, 1 - Q(weight, old_weight))
        seen[node] = value, weight
        digit = (base * x) // 1
        value += weight * sum(rows[state][:digit])
        weight *= rows[state][digit]
        x = base * x - digit
        state = (base * state + digit) % len(rows)
    return value + weight * int(x == 1)


def stationary_cdf_error(base, rows, stationary, x):
    if x == 1:
        return Q(0)
    state = (len(rows) * x) // 1
    return (sum(stationary[:state]) - x
            + stationary[state] * conditional_cdf(base, rows, state, x * len(rows) - state))


def check_stationarity(base, rows, stationary):
    incoming = [Q(0)] * len(rows)
    for state, row in enumerate(rows):
        require(sum(row) == 1 and min(row) >= 0)
        for digit, p in enumerate(row):
            incoming[(base * state + digit) % len(rows)] += stationary[state] * p
    require(sum(stationary) == 1 and incoming == stationary)


def grid_cdf(masses):
    return list(accumulate(masses, initial=Q(0)))


def check_grid_extrema(cdf, low, high):
    size = len(cdf) - 1
    values = [mass - Q(i, size) for i, mass in enumerate(cdf)]
    require(min(values) - Q(1, size) <= low <= min(values))
    require(max(values) <= high <= max(values) + Q(1, size))


def check_euler_stage(base, depth, masses):
    """Build the proof's mixed-law Euler period and recount cyclic words."""
    common = lcm(*(mass.denominator for mass in masses))
    uniform_mix = Q(1, 2 ** depth)
    vertices = base ** (depth - 1)
    edges = [[] for _ in range(vertices)]
    expected = {}
    for word, mass in enumerate(masses):
        count = (1 << depth) * vertices * base * common * (
            (1 - uniform_mix) * mass + uniform_mix * Q(1, len(masses)))
        require(count.denominator == 1 and count > 0)
        expected[word] = int(count)
        edges[word // base].extend([word] * int(count))
    stack, reversed_edges = [(0, None)], []
    while stack:
        state, incoming = stack[-1]
        if edges[state]:
            edge = edges[state].pop()
            stack.append((edge % vertices, edge))
        else:
            stack.pop()
            if incoming is not None:
                reversed_edges.append(incoming)
    digits = [edge % base for edge in reversed(reversed_edges)]
    observed = Counter()
    for start in range(len(digits)):
        word = 0
        for offset in range(depth):
            word = base * word + digits[(start + offset) % len(digits)]
        observed[word] += 1
    require(observed == expected)


def check_markov_examples():
    cases = [(2, k) for k in range(2, 7)] + [(3, 2), (3, 3), (4, 2)]
    for base, memory in cases:
        count = base ** memory
        rows = [tuple([Q(1, base)] * base)] * count
        for digit in range(base):
            emitted = 1 - digit if digit < 2 else digit
            rows[digit * (count // base)] = tuple(Q(int(d == emitted)) for d in range(base))
        stationary = [Q(1, count)] * count
        check_stationarity(base, rows, stationary)
        require(law(base, memory, rows, stationary, memory + 1)[0] == 0)
        high = (1 - Q(2, base ** 2)) * Q(1, count)
        last = base - 1
        low_state = 0 if base == 2 else last * (count // base)
        least_tail = Q(1, 2 * count - 1) if base == 2 else Q(last, count - 1)
        low = -(last + least_tail) * Q(1, base * count)
        hi_x = (Q(count, base) + Q(2, base ** 2)) * Q(1, count)
        lo_x = (low_state + (last + least_tail) * Q(1, base)) * Q(1, count)
        require(stationary_cdf_error(base, rows, stationary, hi_x) == high)
        require(stationary_cdf_error(base, rows, stationary, lo_x) == low)
        require(extremum(base, memory, rows, stationary, True) == high)
        require(extremum(base, memory, rows, stationary, False) == low)
        check_grid_extrema(grid_cdf(law(base, memory, rows, stationary, memory + 3)), low, high)
        if (base, memory) == (2, 2):
            require(high - low == Q(15, 56))
            check_euler_stage(base, 3, law(base, memory, rows, stationary, 3))
        print(f"base {base}, order {memory}: discrepancy {high - low}")

    rows = [(Q(0), Q(1)), (Q(1, 3), Q(2, 3)), (Q(1), Q(0)), (Q(1, 2), Q(1, 2))]
    stationary = [Q(weight, 13) for weight in (3, 3, 3, 4)]
    check_stationarity(2, rows, stationary)
    require(graph_floor(2, rows) == Q(2, 3))
    low = extremum(2, 2, rows, stationary, False)
    high = extremum(2, 2, rows, stationary, True)
    require(low == stationary_cdf_error(2, rows, stationary, Q(1, 7)) == -Q(1, 7))
    require(high == stationary_cdf_error(2, rows, stationary, Q(5, 8)) == Q(7, 104))
    require(high - low == Q(153, 728))
    check_grid_extrema(grid_cdf(law(2, 2, rows, stationary, 11)), low, high)
    print(f"subcritical edge 01 to 10: extrema {low} and {high}, discrepancy {high - low}")


def bernoulli_prefix(p, depth, slope=Q(1)):
    probabilities = p, 1 - p
    threshold = 4 * probabilities[0] * probabilities[1]
    digits, mass, lower = [], Q(1), Q(0)
    for _ in range(depth):
        digit = int(slope < threshold)
        digits.append(digit)
        if digit:
            lower += mass * p
        mass *= probabilities[digit]
        slope = Q(slope, 2 * probabilities[digit])
    return digits, lower, mass, slope


def check_bernoulli():
    depth = 11
    size = 2 ** depth
    for p in (Q(2, 3), Q(3, 4), Q(4, 5)):
        q = 1 - p
        threshold = 4 * p * q
        cdf = grid_cdf([p ** (depth - word.bit_count()) * q ** word.bit_count()
                        for word in range(size)])
        for slope in (threshold * Q(1, 2), threshold * 2):
            values = [mass - slope * Q(i, size) for i, mass in enumerate(cdf)]
            branch_maxima = max(values[:size // 2 + 1]), max(values[size // 2:])
            preferred = int(slope < threshold)
            require(branch_maxima[preferred] > branch_maxima[1 - preferred] + slope * Q(1, size))
        for tail in (Q(0), Q(1, 8), Q(2, 3), Q(1)):
            left, right = (1 + tail) * Q(1, 4), (2 + tail) * Q(1, 4)
            cdf_left = conditional_cdf(2, [(p, q)], 0, left)
            cdf_right = conditional_cdf(2, [(p, q)], 0, right)
            require(cdf_right - cdf_left == threshold * (right - left))

        digits, lower, mass, slope = bernoulli_prefix(p, 100)
        index = 0
        for digit in digits:
            index = 2 * index + digit
        prefix_x = Q(index, 2 ** len(digits))
        require(conditional_cdf(2, [(p, q)], 0, prefix_x) == lower)
        require(mass * slope == Q(1, 2 ** len(digits)))
        require(Q(threshold, 2 * p) < slope < Q(threshold, 2 * q))
        width = Q(1, 2 ** len(digits))
        hi = lower + mass - prefix_x
        lo = max(lower - prefix_x, hi - width)
        grid_high = max(value - Q(i, size) for i, value in enumerate(cdf))
        require(grid_high <= hi and lo <= grid_high + Q(1, size))
        places = 10 ** 12
        left = (lo * places) // 1
        right = -((-hi * places) // 1)
        require(right == left + 1)
        print(f"binary Bernoulli p={p}: discrepancy in [{left}/{places}, {right}/{places}]")


def audit_arithmetic():
    for node in ast.walk(ast.parse(Path(__file__).read_text(encoding="utf-8"))):
        require(not isinstance(node, ast.Div), "Use explicit Fraction division.")
        if isinstance(node, ast.Constant):
            require(isinstance(node.value, (int, str, type(None))), "Inexact literal.")
        if isinstance(node, ast.Name):
            require(node.id not in {"float", "complex", "eval", "exec"}, "Inexact operation.")


if __name__ == "__main__":
    audit_arithmetic()
    check_markov_examples()
    check_bernoulli()
    print("Phase 45 wildcard finite checks passed.")
