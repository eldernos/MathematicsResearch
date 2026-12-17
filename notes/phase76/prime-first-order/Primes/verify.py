"""Verify the printed policies without any optimization or prime samples."""
from fractions import Fraction as Q

C = Q(109739369, 1234567900)
B = Q(22726942660879097315533750, 89999999999999999999999991)
U = (1, 3, 7, 9)


def check(test):
    if not test:
        raise ArithmeticError("certificate failure")


def verify(policy, edges, edge_count, start, target):
    graph = {z: edges(z) for z in policy}
    check(sum(map(len, graph.values())) == edge_count)
    for z, options in graph.items():
        check(policy[z] in options)
        check(all(w is None or w in graph for _, w in options.values()))
    chosen = {z: graph[z][d] for z, d in policy.items()}
    value = {None: Q(0)}
    for z in graph:
        path = []
        while z not in value and z not in path:
            path.append(z)
            z = chosen[z][1]
        if z not in value:
            cycle = path[path.index(z):]
            r = sum(chosen[u][0] / 10**i for i, u in enumerate(cycle))
            value[z] = r / (1 - Q(1, 10**len(cycle)))
        for u in reversed(path):
            r, w = chosen[u]
            value[u] = r + value[w] / 10
    for z, options in graph.items():
        r, w = chosen[z]
        check(value[z] == r + value[w] / 10)
        check(value[z] == max(g + value[v] / 10 for g, v in options.values()))
    check(value[start] == target)
    print(len(graph), "states,", edge_count, "edges, value", value[start])


def zero_edges(i):
    alpha = C + Q(i, 10)
    out = {}
    if alpha > -Q(1, 10):
        out[0] = (Q(0), i - 9)
    if alpha < Q(9, 10):
        for d in ([9] if alpha <= -Q(1, 10) else range(1, 10)):
            out[d] = ((1 - (alpha + Q(1, 10))*d) / 10, i + 1)
    return out


def decade_edges(sign, state):
    s, t = state
    out = {}
    digits = [9] if s >= 100 else [0] if s <= -100 else range(10)
    for d in digits:
        r = sign * (Q(sum(u < d for u in U), 4) - Q(d, 10))
        r += Q(s*d, 90) + Q(t*max(d-1, 0), 18)
        a = s - 9*sign + (5*t if d else 0)
        b = 5*sign if d in U else 0
        if sign == 1 and a <= -100 and b == 0:
            out[d] = (r, None)
        elif sign == 1 and a >= 100 and b == 5:
            out[d] = (r + (Q(a, 9) + Q(5, 2))/10, None)
        else:
            out[d] = (r, (a, b))
    return out


def row(t, first, *pairs):
    result = {}
    for end, digit in pairs:
        check(first <= end)
        result.update({(s, t): digit for s in range(first, end+1)})
        first = end+1
    return result


zeros = {i: 9 if i <= -2 else 1 if i <= 7 else 0 for i in range(-10, 11)}
plus = {(-9, 2): 4,
        **row(0, -99, (-3, 0), (1, 4), (115, 9)),
        **row(5, -108, (-23, 0), (99, 9))}
minus = {(9, -2): 7,
         **row(0, -115, (-6, 0), (-2, 1), (2, 7), (108, 9)),
         **row(-5, -115, (6, 0), (23, 1), (27, 7), (117, 9))}
check((len(zeros), len(plus), len(minus)) == (21, 424, 458))
verify(zeros, zero_edges, 111, 0, C)
verify(plus, lambda z: decade_edges(1, z), 4015, (-9, 2), Q(1, 30))
verify(minus, lambda z: decade_edges(-1, z), 4049, (9, -2), B)
check(Q(1, 5)-C == Q(137174211, 1234567900) == Q(1, 9)-Q(1, 11111111100))
check(Q(1, 30)+B == Q(257269426608790973155337497, 899999999999999999999999910))
check(Q(1, 90)+Q(1, 36)+Q(1, 40)-Q(3, 100) == Q(61, 1800))
print("All Bellman equalities, endpoint fractions and word example verified.")
