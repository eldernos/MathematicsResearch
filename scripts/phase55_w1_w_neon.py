#!/usr/bin/env python3
"""Phase 55 Lane W1-W (Protected Independent Wildcard) exact zero-float verifier.

Verifies:
  Audit 0: Embedded zero-float AST audit (no float/complex, no ast.Div, no ast.Pow,
           no built-in pow, no assert; exact nonnegative-exponent int_pow/mod_pow).
  Audit 1: Theorem 1 -- Base-3 additive full-alphabet & positive-density dichotomy:
           (a) arity-2 carry-free difference-set obstruction for all real shifts;
           (b) exact minimal arity-3 irrational triple (x, x+1/5, x+2/5) (60-state
               automaton, all 27 omit triples: 10 empty, 17 surviving with 20 isolated
               period-4 cycles of den | 80, 8 transient vertex occurrences, and no
               cycle-to-cycle paths in the full allowed graph; minimality against
               m=4 intra-SCC branching & x=1/2);
           (c) exact minimum prime p=7 for all-real prefix positive linear density on
               the 126-state automaton (graph-automorphism generators F_{1,0}, F_{0,1};
               exact unweighted sums >= 1/2 sharp at x=1/4 and 4-tuple >= 1/6 sharp
               at x=19/28; exact non-uniform LP-dual prefix minimax constants 1/8 for
               p=7 across all 78 orbits covering 2,187 patterns and 1/18 for (0..3)/7
               across all 81 patterns, with strictly bin-interior primal witnesses and
               R1-W-Sol's reversed-quantifier template checks).
  Audit 2: Theorem 2 -- Universal all-weights quadratic Fourier obstruction on BA-251:
           12-orbit T_3-invariant probability measure mu** (42 distinct support points,
           weight denominator 100) with D(mu**) = 83159/242000 > 1/3, exact
           12*E(mu**) = 41814431/858000000 < Phi_3(19) = 21/361 (checked by both
           Bernoulli B_2 and piecewise quadratic integration), exact zero-float
           Machin/Taylor certification max_{1<=h<=22} |hat{mu**}(h)|^2 < 51/1000
           < 1/18 < 1/16 < 1/11 (blocking all nonzero nonnegative quadratic Fourier
           weights on 1<=h<=p-1 for every open prime p in {17, 19, 23}, while noting
           |hat{mu**}(125840)| = 1), plus 1-block convexity identity checks.
  Audit 3: Theorem 3 -- Exact resolution of C_17^{(A_2)} = 1/2 via the universal
           odd-cycle pigeonhole mechanism (two 544-state integer potentials of spans 2
           and 4 giving the sharp 3/17 transition sandwich N/2 - 1 <= T_2(y) + T_2(y+3/17)
           <= 3N/2 + 2; plus 2-potential compression of C_7^{(A_2)} = 1/3), exact
           universal L^1 pair contrast law |A_j(y)| + |A_j(y+r)| <= 1 + span/N
           (r in {1/3, 1/5, 3/17} for A_1; unique odd m <= 21 shifts r in {1/15, 7/15}
           for A_2 with sign spans (4,4,4,3), max span 4), and E(2^k) transfer arithmetic.
  Audit 4: Theorem 4 -- Universal base-4 additive pair (x, x+1/9) (and (x, x+2/9)):
           108-state automaton across all 36 pairs of 2-digit subsets (14 empty, 22
           surviving with 22 isolated period-3 cycles of den | 63, 6 transient vertex
           occurrences, and no cycle-to-cycle paths in the full allowed graph; plus
           preperiodic witness 17/84 -> 51/63), exact odd-denominator minimality m=9
           (intra-SCC branching counterexamples across all 58 coprime shifts at
           m in {3, 5, 7, 11, 13, 15, 17}), and periodic base-4 expansions of 1/9, 2/9.
"""

import ast
from fractions import Fraction
from itertools import combinations, product
from math import gcd
from pathlib import Path
import sys


ALLOWED_IMPORTS = {"ast", "fractions", "itertools", "math", "pathlib", "sys"}
CHECK_COUNT = 0


def check(cond, msg):
    global CHECK_COUNT
    if not cond:
        raise RuntimeError("CHECK FAILED: " + msg)
    CHECK_COUNT += 1


def int_pow(base, exp):
    """Exact nonnegative-exponent integer power."""
    if not (
        isinstance(base, int)
        and isinstance(exp, int)
        and not isinstance(base, bool)
        and not isinstance(exp, bool)
        and exp >= 0
    ):
        raise RuntimeError("int_pow requires int base and nonnegative int exp")
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        e >>= 1
        if e > 0:
            b *= b
    return res


def frac_pow(base, exp):
    """Exact nonnegative-exponent Fraction power."""
    if not (isinstance(base, Fraction) and isinstance(exp, int) and not isinstance(exp, bool) and exp >= 0):
        raise RuntimeError("frac_pow requires Fraction base and nonnegative int exp")
    return Fraction(int_pow(base.numerator, exp), int_pow(base.denominator, exp))


def mod_pow(base, exp, mod):
    """Exact nonnegative-exponent modular power."""
    if not (
        isinstance(base, int)
        and isinstance(exp, int)
        and isinstance(mod, int)
        and not isinstance(base, bool)
        and not isinstance(exp, bool)
        and not isinstance(mod, bool)
        and exp >= 0
        and mod >= 1
    ):
        raise RuntimeError("mod_pow requires int args with exp >= 0 and mod >= 1")
    res = 1 % mod
    b = base % mod
    e = exp
    while e > 0:
        if e & 1:
            res = (res * b) % mod
        e >>= 1
        if e > 0:
            b = (b * b) % mod
    return res


def audit_zero_float_self():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(__file__))
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Assert):
            raise RuntimeError("AST violation: assert statement forbidden")
        if isinstance(node, ast.Div):
            raise RuntimeError("AST violation: ast.Div forbidden")
        if isinstance(node, ast.Pow):
            raise RuntimeError("AST violation: ast.Pow forbidden")
        if isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise RuntimeError("AST violation: inexact numeric literal forbidden")
        if isinstance(node, ast.Name):
            if node.id in ("float", "complex", "pow"):
                raise RuntimeError("AST violation: forbidden name " + node.id)
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in ALLOWED_IMPORTS:
                    raise RuntimeError("AST violation: unapproved import " + alias.name)
        if isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in ALLOWED_IMPORTS:
                raise RuntimeError("AST violation: unapproved import from " + str(node.module))
    check(node_count > 100, "AST node count sanity")
    return node_count


def frac_mod1(x):
    return x - (x.numerator // x.denominator)


def mult_order(b, m):
    check(gcd(b, m) == 1 and m >= 2, "coprime modulus for mult_order")
    t = 1
    cur = b % m
    while cur != 1:
        cur = (cur * b) % m
        t += 1
    return t


def periodic_orbit(x, b):
    seen = {}
    pts = []
    cur = frac_mod1(x)
    while cur not in seen:
        seen[cur] = len(pts)
        pts.append(cur)
        cur = frac_mod1(cur * b)
    return pts[seen[cur]:]


def extreme_discrepancy_seq(pts):
    n = len(pts)
    check(n >= 1, "nonempty sequence")
    spts = sorted(pts)
    lo = Fraction(0)
    hi = Fraction(0)
    for i, u in enumerate(spts):
        v1 = Fraction(i, n) - u
        v2 = Fraction(i + 1, n) - u
        if v1 < lo:
            lo = v1
        if v2 > hi:
            hi = v2
    return hi - lo


def extreme_discrepancy_weighted(pts_weights):
    agg = {}
    tot = Fraction(0)
    for u, w in pts_weights:
        u1 = frac_mod1(u)
        agg[u1] = agg.get(u1, Fraction(0)) + w
        tot += w
    check(tot == Fraction(1), "measure total mass == 1")
    items = sorted(agg.items())
    cum = Fraction(0)
    lo = Fraction(0)
    hi = Fraction(0)
    for u, w in items:
        v1 = cum - u
        cum += w
        v2 = cum - u
        if v1 < lo:
            lo = v1
        if v2 > hi:
            hi = v2
    return hi - lo


def bellman_ford_potential(N, edges, edge_weights):
    """Find nonnegative integer potential phi with edge_weights[e] <= phi[u] - phi[v]."""
    dist = [0] * N
    for _ in range(N):
        changed = False
        for (u, v), w in zip(edges, edge_weights):
            cand = dist[u] - w
            if cand < dist[v]:
                dist[v] = cand
                changed = True
        if not changed:
            mn = min(dist)
            phi = [d - mn for d in dist]
            for (u, v), w in zip(edges, edge_weights):
                check(w <= phi[u] - phi[v], "coboundary edge inequality")
            return phi
    raise RuntimeError("Bellman-Ford detected positive cycle")


def bellman_ford_detect_positive_cycle(N, edges, edge_weights):
    """Return True if a strictly positive cycle exists, False otherwise."""
    dist = [0] * N
    for _ in range(N):
        changed = False
        for (u, v), w in zip(edges, edge_weights):
            cand = dist[u] - w
            if cand < dist[v]:
                dist[v] = cand
                changed = True
        if not changed:
            return False
    return True


def build_base_b_digit_automaton(b, m):
    T = mult_order(b, m)
    B = b * m
    powb = [mod_pow(b, ph, m) for ph in range(T)]
    N = B * T
    dig = []
    edges = []
    for ph in range(T):
        phn = (ph + 1) % T
        for j in range(B):
            u = ph * B + j
            row = [((j + b * ((powb[ph] * k) % m)) % B) // m for k in range(m)]
            dig.append(tuple(row))
            for e in range(b):
                edges.append((u, phn * B + ((b * j + e) % B)))
    return T, B, powb, N, dig, edges


def build_full_allowed_subgraph(N, b, T, B, good):
    """Build (nodes, out_map) for the full induced subgraph on allowed vertices (no pruning)."""
    nodes = [u for u in range(N) if good[u]]
    out_map = {}
    for u in nodes:
        ph = u // B
        j = u % B
        nbase = ((ph + 1) % T) * B
        bj = b * j
        out_map[u] = [nbase + ((bj + e) % B) for e in range(b) if good[nbase + ((bj + e) % B)]]
    return nodes, out_map


def compute_sccs(nodes, out_map):
    """Iterative Kosaraju strongly connected components on subgraph (nodes, out_map)."""
    node_set = set(nodes)
    rev_map = {u: [] for u in nodes}
    for u in nodes:
        for v in out_map[u]:
            if v in node_set:
                rev_map[v].append(u)
    visited = set()
    order = []
    for start in nodes:
        if start in visited:
            continue
        stack = [(start, 0)]
        visited.add(start)
        while stack:
            u, idx = stack[-1]
            nbrs = out_map[u]
            if idx < len(nbrs):
                stack[-1] = (u, idx + 1)
                v = nbrs[idx]
                if v in node_set and v not in visited:
                    visited.add(v)
                    stack.append((v, 0))
            else:
                stack.pop()
                order.append(u)
    visited2 = set()
    sccs = []
    for start in reversed(order):
        if start in visited2:
            continue
        comp = []
        stack2 = [start]
        visited2.add(start)
        while stack2:
            u = stack2.pop()
            comp.append(u)
            for v in rev_map[u]:
                if v not in visited2:
                    visited2.add(v)
                    stack2.append(v)
        sccs.append(comp)
    return sccs


def has_intra_scc_branching(nodes, out_map):
    """Return (True, comp_size) iff some SCC contains a vertex with >= 2 distinct targets inside that SCC."""
    sccs = compute_sccs(nodes, out_map)
    for comp in sccs:
        comp_set = set(comp)
        for u in comp:
            intra_targets = {v for v in out_map[u] if v in comp_set}
            if len(intra_targets) >= 2:
                return True, len(comp)
    return False, 0


def verify_isolated_simple_cycles_full_graph(N, b, T, B, good, expected_cycle_len, label):
    """Certify the full allowed subgraph and pruned subgraph structure needed for finite-stretch shadowing.

    Verifies:
      1. Every nontrivial SCC in the FULL allowed subgraph is a simple directed cycle of length expected_cycle_len;
      2. Every cyclic vertex survives out-degree pruning;
      3. No directed path in the FULL allowed subgraph connects two distinct cycles (condensation DAG isolation);
      4. Every surviving vertex in the pruned subgraph has out-degree exactly 1.
    Returns (ordered_cycles, transient_surviving_count).
    """
    full_nodes, full_out = build_full_allowed_subgraph(N, b, T, B, good)
    surv_nodes, surv_out = prune_surviving_subgraph(N, b, T, B, good)
    surv_set = set(surv_nodes)
    full_sccs = compute_sccs(full_nodes, full_out)

    cyclic_sccs = []
    for comp in full_sccs:
        if len(comp) >= 2 or (len(comp) == 1 and comp[0] in full_out[comp[0]]):
            cyclic_sccs.append(comp)

    if not surv_nodes:
        check(len(cyclic_sccs) == 0, label + " empty surviving implies acyclic full allowed graph")
        return [], 0

    check(len(cyclic_sccs) >= 1, label + " nonempty surviving implies >= 1 cyclic SCC")
    for u in surv_nodes:
        check(len(surv_out[u]) == 1, label + " surviving vertex out-degree == 1")

    vertex_to_cyc = {}
    ordered_cycles = []
    for c_idx, comp in enumerate(cyclic_sccs):
        comp_set = set(comp)
        check(len(comp) == expected_cycle_len, label + " cyclic SCC has expected cycle length")
        in_deg = {u: 0 for u in comp}
        for u in comp:
            check(u in surv_set, label + " cyclic vertex survives pruning")
            intra_out = [v for v in full_out[u] if v in comp_set]
            check(len(intra_out) == 1, label + " cyclic SCC intra out-degree == 1 (simple cycle)")
            in_deg[intra_out[0]] += 1
            vertex_to_cyc[u] = c_idx
        check(all(deg == 1 for deg in in_deg.values()), label + " cyclic SCC intra in-degree == 1 (simple cycle)")
        # Reconstruct canonical cycle ordering starting at phase 0
        start_u = next(u for u in comp if u // B == 0)
        cyc_ord = [start_u]
        cur = next(v for v in full_out[start_u] if v in comp_set)
        while cur != start_u:
            cyc_ord.append(cur)
            cur = next(v for v in full_out[cur] if v in comp_set)
        check(len(cyc_ord) == expected_cycle_len, label + " simple cycle traversal visits all vertices")
        ordered_cycles.append(cyc_ord)

    # Verify NO directed path in the FULL allowed subgraph connects two distinct cyclic SCCs
    for c_idx, comp in enumerate(cyclic_sccs):
        seen_reach = set(comp)
        stack = list(comp)
        while stack:
            u = stack.pop()
            for v in full_out[u]:
                if v in vertex_to_cyc:
                    check(vertex_to_cyc[v] == c_idx, label + " no path connects distinct cycles in full graph")
                if v not in seen_reach:
                    seen_reach.add(v)
                    stack.append(v)

    cyclic_vertex_count = sum(len(c) for c in cyclic_sccs)
    transient_count = len(surv_nodes) - cyclic_vertex_count
    check(transient_count >= 0, label + " nonnegative transient surviving vertex count")
    return ordered_cycles, transient_count


def prune_surviving_subgraph(N, b, T, B, good):
    """Iteratively prune vertices with out-degree 0 in the implicit base-b automaton."""
    alive = list(good)
    changed = True
    while changed:
        changed = False
        for ph in range(T):
            base = ph * B
            nbase = ((ph + 1) % T) * B
            for j in range(B):
                u = base + j
                if not alive[u]:
                    continue
                bj = b * j
                has_out = False
                for e in range(b):
                    if alive[nbase + ((bj + e) % B)]:
                        has_out = True
                        break
                if not has_out:
                    alive[u] = False
                    changed = True
    nodes = [u for u in range(N) if alive[u]]
    out_map = {}
    for u in nodes:
        ph = u // B
        j = u % B
        nbase = ((ph + 1) % T) * B
        bj = b * j
        out_map[u] = [nbase + ((bj + e) % B) for e in range(b) if alive[nbase + ((bj + e) % B)]]
    return nodes, out_map


# Compact non-uniform dual weight overrides for Theorem 1(3) (Base-3 p=7 minimax 1/8 & 4-tuple 1/18)
BASE3_P7_MINIMAX_OVERRIDES = {
    (0, 0, 0, 0, 1, 1, 2): (0, 1, 1, 1, 1, 0, 0),
    (0, 0, 0, 0, 1, 2, 2): (0, 1, 1, 0, 0, 1, 1),
    (0, 0, 0, 0, 2, 1, 2): (1, 2, 2, 0, 1, 0, 1),
    (0, 0, 0, 2, 1, 2, 2): (1, 2, 1, 1, 0, 1, 1),
    (0, 0, 1, 0, 1, 1, 1): (1, 1, 0, 1, 0, 0, 1),
    (0, 0, 1, 0, 1, 1, 2): (0, 0, 3, 0, 2, 1, 2),
    (0, 0, 1, 0, 1, 2, 2): (1, 2, 2, 0, 2, 2, 1),
    (0, 0, 1, 0, 2, 2, 2): (1, 1, 0, 1, 1, 2, 1),
    (0, 0, 1, 1, 1, 2, 1): (4, 3, 0, 1, 0, 3, 1),
    (0, 0, 1, 2, 1, 2, 2): (1, 2, 2, 0, 2, 2, 1),
    (0, 0, 1, 2, 2, 2, 2): (0, 1, 0, 0, 1, 1, 1),
    (0, 0, 2, 2, 1, 2, 2): (1, 1, 2, 1, 0, 0, 2),
    (0, 1, 1, 1, 2, 1, 2): (3, 1, 1, 1, 4, 0, 3),
    (0, 1, 1, 2, 1, 2, 2): (1, 1, 1, 0, 1, 0, 0),
    (0, 1, 1, 2, 2, 2, 2): (0, 0, 1, 1, 1, 1, 0),
    (1, 1, 1, 2, 1, 2, 2): (1, 0, 0, 1, 0, 1, 1),
}

BASE3_QUAD7_MINIMAX_OVERRIDES = {
    (0, 0, 1, 0): (3, 1, 3, 1),
    (0, 0, 2, 1): (1, 1, 1, 2),
    (0, 1, 0, 0): (1, 3, 1, 3),
    (0, 1, 0, 1): (2, 1, 0, 1),
    (0, 1, 1, 1): (2, 1, 0, 1),
    (0, 1, 2, 1): (2, 1, 0, 1),
    (0, 2, 2, 1): (0, 1, 1, 1),
    (1, 0, 0, 2): (1, 1, 1, 0),
    (1, 0, 1, 0): (1, 0, 1, 2),
    (1, 0, 1, 1): (1, 2, 1, 1),
    (1, 0, 1, 2): (1, 0, 1, 2),
    (1, 0, 2, 2): (2, 1, 1, 1),
    (1, 1, 0, 1): (1, 1, 2, 0),
    (1, 1, 1, 0): (1, 0, 1, 2),
    (1, 1, 1, 2): (1, 1, 1, 2),
    (1, 1, 2, 1): (1, 1, 2, 1),
    (1, 2, 0, 0): (2, 1, 1, 1),
    (1, 2, 1, 0): (1, 0, 1, 2),
    (1, 2, 1, 1): (1, 2, 0, 1),
    (1, 2, 1, 2): (1, 0, 1, 2),
    (1, 2, 2, 0): (1, 1, 1, 0),
    (2, 0, 0, 1): (0, 1, 1, 1),
    (2, 1, 0, 1): (1, 1, 0, 1),
    (2, 1, 1, 1): (2, 1, 1, 0),
    (2, 1, 2, 1): (1, 1, 0, 1),
    (2, 1, 2, 2): (1, 3, 1, 3),
    (2, 2, 0, 1): (1, 1, 1, 2),
    (2, 2, 1, 2): (3, 1, 3, 1),
}


def base3_orbit_digit_freqs(x):
    cyc = periodic_orbit(x, 3)
    cnt = [0, 0, 0]
    for u in cyc:
        d = (3 * u.numerator) // u.denominator
        cnt[d] += 1
    return [Fraction(c, len(cyc)) for c in cnt]


def run_audit_1():
    """Theorem 1: Base-3 additive full-alphabet & positive-density dichotomy."""
    start = CHECK_COUNT

    # 1a. Arity-2 carry-free difference-set obstruction:
    # Case 1: {1,2} - {0,1} = {0,1,2} with multiplicities (1, 2, 1)
    # Case 2: {0,2} - {0,2} contains {0, 2} with multiplicities (2, 1) at (0, 2)
    mult_c1 = {0: 0, 1: 0, 2: 0}
    for a in (1, 2):
        for b in (0, 1):
            mult_c1[a - b] += 1
    check(mult_c1 == {0: 1, 1: 2, 2: 1}, "Case 1 difference-set multiplicities")
    mult_c2 = {0: 0, 2: 0}
    for a in (0, 2):
        for b in (0, 2):
            if a - b in mult_c2:
                mult_c2[a - b] += 1
    check(mult_c2 == {0: 2, 2: 1}, "Case 2 difference-set multiplicities")

    # Concrete finite-prefix Case 1 carry-free verification on representative base-3 shifts
    # (r=1/2, 1/5, 1/7, 1/17 all contain digit '1' in their base-3 expansions)
    for r in (Fraction(1, 2), Fraction(1, 5), Fraction(1, 7), Fraction(1, 17)):
        cur = r
        r_digs = []
        for _ in range(18):
            cur = cur * 3
            d = cur.numerator // cur.denominator
            r_digs.append(d)
            cur = cur - d
        check(1 in r_digs, "shift has base-3 digit 1")
        # Construct two distinct carry-free pairs (u, v) in {1,2}^18 x {0,1}^18 with u - v = r_trunc
        r_trunc = Fraction(0)
        for i, d in enumerate(r_digs):
            r_trunc += Fraction(d, int_pow(3, i + 1))
        for choice_bit in (0, 1):
            u_val = Fraction(0)
            v_val = Fraction(0)
            for i, d in enumerate(r_digs):
                if d == 0:
                    a, b_d = 1, 1
                elif d == 2:
                    a, b_d = 2, 0
                else:
                    a, b_d = (1, 0) if choice_bit == 0 else (2, 1)
                check(a in (1, 2) and b_d in (0, 1) and a - b_d == d, "carry-free Case 1 step")
                u_val += Fraction(a, int_pow(3, i + 1))
                v_val += Fraction(b_d, int_pow(3, i + 1))
            check(u_val - v_val == r_trunc, "exact carry-free reconstruction u - v = r_trunc")

    # 1b. Exact minimal arity-3 irrational triple (x, x+1/5, x+2/5) on 60-state base-3 automaton
    T5, B5, pow3_5, N5, dig5, _ = build_base_b_digit_automaton(3, 5)
    check(T5 == 4 and B5 == 15 and N5 == 60, "Base-3 m=5 automaton dimensions")
    for shifts in ((0, 1, 2), (0, 1, 3), (0, 1, 4)):
        empty_cnt = 0
        rat_cnt = 0
        total_cycles = 0
        total_transient = 0
        for omit in product(range(3), repeat=3):
            good = [all(dig5[u][shifts[i]] != omit[i] for i in range(3)) for u in range(N5)]
            ordered_cycles, trans_cnt = verify_isolated_simple_cycles_full_graph(
                N5, 3, T5, B5, good, 4, f"m=5 shifts={shifts} omit={omit}"
            )
            if not ordered_cycles:
                empty_cnt += 1
            else:
                rat_cnt += 1
                total_cycles += len(ordered_cycles)
                total_transient += trans_cnt
                for cyc in ordered_cycles:
                    num = 0
                    for st in cyc:
                        num = num * 3 + dig5[st][0]
                    rat = Fraction(num, int_pow(3, len(cyc)) - 1)
                    check(80 % rat.denominator == 0, f"m=5 cycle rational {rat} has den | 80")
                    for i, s_idx in enumerate(shifts):
                        fs = base3_orbit_digit_freqs(rat + Fraction(s_idx, 5))
                        check(fs[omit[i]] == Fraction(0), "m=5 cycle rational omits digit")
        check(
            empty_cnt == 10 and rat_cnt == 17 and total_cycles == 20 and total_transient == 8,
            f"Base-3 {shifts}/5 exact 10 empty / 17 surviving / 20 period-4 cycles / 8 transient occurrences",
        )

    # Verify rational x = 1/2 fails across all 5 translates at m = 5
    check(base3_orbit_digit_freqs(Fraction(1, 2)) == [Fraction(0), Fraction(1), Fraction(0)], "1/2 = 0.overline(1)_3")
    for k in range(1, 5):
        fs = base3_orbit_digit_freqs(Fraction(1, 2) + Fraction(k, 5))
        check(fs[1] == Fraction(0), f"1/2 + {k}/5 omits base-3 digit 1")

    # Verify minimality: at m = 4, triple (0, 1, 2)/4 has intra-SCC branching (all 6 live states in one SCC)
    T4, B4, _, N4, dig4, _ = build_base_b_digit_automaton(3, 4)
    check(T4 == 2 and B4 == 12 and N4 == 24, "Base-3 m=4 automaton dimensions")
    good4 = [all(dig4[u][k] != k for k in range(3)) for u in range(N4)]
    nodes4, out4 = prune_surviving_subgraph(N4, 3, T4, B4, good4)
    check(len(nodes4) == 6, "Base-3 m=4 (0,1,2) surviving subgraph has 6 states")
    branch4, scc_sz4 = has_intra_scc_branching(nodes4, out4)
    check(branch4 and scc_sz4 == 6, "Base-3 m=4 (0,1,2) has recurrent intra-SCC branching in 6-state SCC")

    # 1c. Base-3 p = 7 all-real positive-density theorem on 126-state automaton
    T7, B7, pow3_7, N7, dig7, edges7 = build_base_b_digit_automaton(3, 7)
    check(T7 == 6 and B7 == 21 and N7 == 126 and len(edges7) == 378, "Base-3 p=7 automaton dimensions")

    # Verify exact graph-automorphism generators F_{s,t}(p,j) = (p+t mod 6, j + 3*3^p*s mod 21)
    for s_gen, t_gen in ((1, 0), (0, 1)):
        a_gen = pow3_7[t_gen % T7]
        for ph in range(T7):
            phn = (ph + 1) % T7
            for j in range(B7):
                u = ph * B7 + j
                fu = ((ph + t_gen) % T7) * B7 + ((j + 3 * pow3_7[ph] * s_gen) % B7)
                for e_sel in (0, 1, 2):
                    vj = (3 * j + e_sel) % B7
                    fv = ((phn + t_gen) % T7) * B7 + ((vj + 3 * pow3_7[phn] * s_gen) % B7)
                    check(edges7[3 * fu + e_sel] == (fu, fv), f"Base-3 p=7 F_({s_gen},{t_gen}) edge preservation")
                check(
                    dig7[fu] == tuple(dig7[u][(a_gen * k + s_gen) % 7] for k in range(7)),
                    f"Base-3 p=7 F_({s_gen},{t_gen}) digit equivariance",
                )

    # Build canonical shift+times-3 orbits covering all 3^7 = 2,187 omit patterns
    seen7 = set()
    orbits7 = []
    covered7 = set()
    for omit in product(range(3), repeat=7):
        forms = set()
        for sh in range(7):
            c1 = tuple(omit[(k + sh) % 7] for k in range(7))
            for p3 in pow3_7:
                forms.add(tuple(c1[(p3 * k) % 7] for k in range(7)))
        canon = min(forms)
        if canon not in seen7:
            seen7.add(canon)
            orbits7.append(canon)
            covered7.update(forms)
    check(len(orbits7) == 78, "Base-3 p=7 exact 78 canonical omit orbits")
    check(len(covered7) == int_pow(3, 7), "Base-3 p=7 full 2,187 pattern coverage")

    # Unweighted sum >= 1/2 - 3/(2N) across all 78 orbits (exact span = 3)
    max_sp_unw7 = 0
    coboundary_edges = 0
    for omit in orbits7:
        ew = [1 - 2 * sum(1 for k in range(7) if dig7[u][k] == omit[k]) for u, _ in edges7]
        phi = bellman_ford_potential(N7, edges7, ew)
        coboundary_edges += len(edges7)
        if max(phi) > max_sp_unw7:
            max_sp_unw7 = max(phi)
    check(max_sp_unw7 == 3, "Base-3 p=7 unweighted sum >= 1/2 exact span = 3")
    # Sharpness of unweighted sum 1/2 at x = 1/4
    f_q4 = [min(base3_orbit_digit_freqs(Fraction(1, 4) + Fraction(k, 7))) for k in range(7)]
    check(
        f_q4 == [Fraction(0), Fraction(1, 6), Fraction(1, 6), Fraction(0), Fraction(1, 6), Fraction(0), Fraction(0)],
        "x=1/4 base-3 min digit freqs on k/7",
    )
    check(sum(f_q4) == Fraction(1, 2), "x=1/4 attains unweighted sum 1/2")

    # Exact weighted LP-dual minimax 1/8 across all 78 orbits (16 overrides, max O(1/N) err = 11/24)
    max_err7 = Fraction(0)
    for omit in orbits7:
        W = BASE3_P7_MINIMAX_OVERRIDES.get(omit, (1, 1, 1, 1, 1, 1, 1))
        check(len(W) == 7 and all(w >= 0 for w in W) and sum(W) > 0, "valid p=7 dual weights")
        S = sum(W)
        ew = [S - 8 * sum(W[k] for k in range(7) if dig7[u][k] == omit[k]) for u, _ in edges7]
        phi = bellman_ford_potential(N7, edges7, ew)
        coboundary_edges += len(edges7)
        err = Fraction(max(phi), 8 * S)
        if err > max_err7:
            max_err7 = err
    check(max_err7 == Fraction(11, 24), "Base-3 p=7 minimax 1/8 exact O(1/N) error = 11/24")

    # Direct R/Z verification of 5-orbit strictly bin-interior primal sharpness witness for 1/8
    mix7 = [
        (Fraction(11, 28), Fraction(7, 16)),
        (Fraction(145, 364), Fraction(1, 16)),
        (Fraction(295, 728), Fraction(3, 16)),
        (Fraction(38309, 75920), Fraction(4, 16)),
        (Fraction(29, 56), Fraction(1, 16)),
    ]
    check(sum(w for _, w in mix7) == Fraction(1), "p=7 primal mixture weights sum to 1")
    for xr, _ in mix7:
        orb = periodic_orbit(xr, 3)
        check(12 % len(orb) == 0, "p=7 primal orbit period divides 12")
        for u in orb:
            check((u * 21).denominator != 1, "p=7 primal orbit strictly interior to 21-bin partition")
    for k in range(7):
        fs_k = [sum(w * base3_orbit_digit_freqs(xr + Fraction(k, 7))[d] for xr, w in mix7) for d in range(3)]
        check(min(fs_k) == Fraction(1, 8), f"p=7 primal witness exact min digit freq = 1/8 at k={k}")

    # 4-tuple (0,1,2,3)/7: unweighted sum >= 1/6 - 7/(6N) and weighted minimax 1/18 (err = 7/18)
    max_sp_unw4 = 0
    max_err4 = Fraction(0)
    for omit in product(range(3), repeat=4):
        ew_u = [1 - 6 * sum(1 for k in range(4) if dig7[u][k] == omit[k]) for u, _ in edges7]
        phi_u = bellman_ford_potential(N7, edges7, ew_u)
        coboundary_edges += len(edges7)
        if max(phi_u) > max_sp_unw4:
            max_sp_unw4 = max(phi_u)

        W4 = BASE3_QUAD7_MINIMAX_OVERRIDES.get(omit, (1, 1, 1, 1))
        check(len(W4) == 4 and all(w >= 0 for w in W4) and sum(W4) > 0, "valid quad-7 dual weights")
        S4 = sum(W4)
        ew_w = [S4 - 18 * sum(W4[k] for k in range(4) if dig7[u][k] == omit[k]) for u, _ in edges7]
        phi_w = bellman_ford_potential(N7, edges7, ew_w)
        coboundary_edges += len(edges7)
        err4 = Fraction(max(phi_w), 18 * S4)
        if err4 > max_err4:
            max_err4 = err4
    check(max_sp_unw4 == 7, "Base-3 (0..3)/7 unweighted sum >= 1/6 exact span = 7")
    check(max_err4 == Fraction(7, 18), "Base-3 (0..3)/7 minimax 1/18 exact O(1/N) error = 7/18")
    # Sharpness of unweighted 4-tuple sum 1/6 at x = 19/28 (= 1/4 + 3/7)
    f_q4_shift = [min(base3_orbit_digit_freqs(Fraction(19, 28) + Fraction(k, 7))) for k in range(4)]
    check(sum(f_q4_shift) == Fraction(1, 6), "x=19/28 attains 4-tuple unweighted sum 1/6")
    # Direct R/Z verification of 3-orbit equal-weight primal witness for 1/18
    mix4 = [
        (Fraction(317, 364), Fraction(1, 3)),
        (Fraction(7, 8), Fraction(1, 3)),
        (Fraction(80, 91), Fraction(1, 3)),
    ]
    for xr, _ in mix4:
        orb = periodic_orbit(xr, 3)
        check(6 % len(orb) == 0, "quad-7 primal orbit period divides 6")
        for u in orb:
            check((u * 21).denominator != 1, "quad-7 primal orbit strictly interior to 21-bin partition")
    for k in range(4):
        fs_k = [sum(w * base3_orbit_digit_freqs(xr + Fraction(k, 7))[d] for xr, w in mix4) for d in range(3)]
        check(min(fs_k) == Fraction(1, 18), f"quad-7 primal witness exact min digit freq = 1/18 at k={k}")

    # Verify R1-W-Sol's reversed-quantifier counterexample templates a_i = {1/2 - i/7} (0 <= i < 7)
    for i_tpl in range(7):
        a_i = frac_mod1(Fraction(1, 2) - Fraction(i_tpl, 7))
        orb_a = periodic_orbit(a_i, 3)
        check(6 % len(orb_a) == 0, f"template a_{i_tpl} period divides 6")
        for u in orb_a:
            # 21*u is a half-integer, so exact distance to nearest 1/21 grid point is 1/42
            scaled = u * 21
            check(scaled.denominator == 2, f"template a_{i_tpl} has exact 1/42 bin margin")
        check(frac_mod1(a_i + Fraction(i_tpl, 7)) == Fraction(1, 2), f"a_{i_tpl} + {i_tpl}/7 == 1/2 (mod 1)")

    return CHECK_COUNT - start, coboundary_edges


def arctan_inv_interval(q, n_terms):
    """Exact rational interval [lo, hi] containing arctan(1/q) for integer q >= 2 via alternating series."""
    check(q >= 2 and n_terms >= 2 and n_terms % 2 == 0, "valid alternating arctan parameters")
    # Sum_{j=0}^{n-1} (-1)^j / ((2j+1) * q^{2j+1})
    # Even n_terms: partial sum S_{n-1} (ending on negative term) < arctan(1/q) < S_n (ending on positive term)
    s = Fraction(0)
    q2 = q * q
    qpow = q
    for j in range(n_terms):
        term = Fraction(1, (2 * j + 1) * qpow)
        if j % 2 == 0:
            s += term
        else:
            s -= term
        qpow *= q2
    lo = s
    hi = s + Fraction(1, (2 * n_terms + 1) * qpow)
    check(lo < hi, "arctan interval ordering")
    return lo, hi


def interval_mul(a, b):
    prods = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return min(prods), max(prods)


def interval_add(a, b):
    return a[0] + b[0], a[1] + b[1]


def interval_sub(a, b):
    return a[0] - b[1], a[1] - b[0]


def interval_sq(a):
    if a[0] >= 0:
        return a[0] * a[0], a[1] * a[1]
    if a[1] <= 0:
        return a[1] * a[1], a[0] * a[0]
    m = max(-a[0], a[1])
    return Fraction(0), m * m


def cos_sin_unit_interval(t_frac, pi_iv, k_terms=5):
    """Exact rational intervals for (cos(2*pi*t), sin(2*pi*t)) for Fraction t in [0, 1).

    Reduces 2*pi*t into [0, pi/4] by exact octant symmetries so |theta| <= pi/4 < 1,
    then uses exact alternating Taylor bounds (k_terms pairs => degree 4*k_terms).
    """
    t = frac_mod1(t_frac)
    # Determine octant oct in {0..7} so t = oct/8 + rem with rem in [0, 1/8)
    # Better: map into [0, 1/4], then reflect across 1/8 if needed!
    # First quadrant q_idx in {0, 1, 2, 3}: t = q_idx/4 + r with r in [0, 1/4)
    q_idx = (4 * t.numerator) // t.denominator
    r = t - Fraction(q_idx, 4)
    # If r > 1/8, use complementary angle s = 1/4 - r in [0, 1/8) and swap (cos, sin)
    swapped = False
    if r > Fraction(1, 8):
        r = Fraction(1, 4) - r
        swapped = True
    # Now r in [0, 1/8], theta = 2*pi*r in [0, pi/4] < 4/5 < 1!
    th_lo = 2 * r * pi_iv[0]
    th_hi = 2 * r * pi_iv[1]
    check(Fraction(0) <= th_lo and th_hi < Fraction(4, 5), "reduced angle in [0, 4/5)")
    # Since cos is strictly decreasing on [0, 4/5] and sin is strictly increasing on [0, 4/5]:
    # cos(th) in [cos_lower(th_hi), cos_upper(th_lo)], sin(th) in [sin_lower(th_lo), sin_upper(th_hi)].
    # Alternating series for cos(x) (0 <= x < 1):
    #   S_{2m-1}(x) <= cos(x) <= S_{2m}(x) where S_M(x) = sum_{j=0}^M (-1)^j x^{2j} / (2j)!
    # Alternating series for sin(x) (0 <= x < 1):
    #   T_{2m-1}(x) <= sin(x) <= T_{2m}(x) where T_M(x) = sum_{j=0}^M (-1)^j x^{2j+1} / (2j+1)!
    def eval_cos_bounds(x):
        s = Fraction(0)
        x2 = x * x
        xpow = Fraction(1)
        fact = 1
        lo_val = Fraction(0)
        hi_val = Fraction(1)
        for j in range(2 * k_terms + 1):
            term = xpow * Fraction(1, fact)
            if j % 2 == 0:
                s += term
                if j == 2 * k_terms:
                    hi_val = s
            else:
                s -= term
                if j == 2 * k_terms - 1:
                    lo_val = s
            xpow *= x2
            fact *= (2 * j + 1) * (2 * j + 2)
        return lo_val, hi_val

    def eval_sin_bounds(x):
        s = Fraction(0)
        x2 = x * x
        xpow = x
        fact = 1
        lo_val = Fraction(0)
        hi_val = x
        for j in range(2 * k_terms + 1):
            term = xpow * Fraction(1, fact)
            if j % 2 == 0:
                s += term
                if j == 2 * k_terms:
                    hi_val = s
            else:
                s -= term
                if j == 2 * k_terms - 1:
                    lo_val = s
            xpow *= x2
            fact *= (2 * j + 2) * (2 * j + 3)
        return lo_val, hi_val

    c_lo, _ = eval_cos_bounds(th_hi)
    _, c_hi = eval_cos_bounds(th_lo)
    s_lo, _ = eval_sin_bounds(th_lo)
    _, s_hi = eval_sin_bounds(th_hi)
    if swapped:
        c_iv, s_iv = (s_lo, s_hi), (c_lo, c_hi)
    else:
        c_iv, s_iv = (c_lo, c_hi), (s_lo, s_hi)

    # Apply quadrant rotation by q_idx * pi/2:
    # q=0: (c, s); q=1: (-s, c); q=2: (-c, -s); q=3: (s, -c)
    if q_idx == 0:
        return c_iv, s_iv
    if q_idx == 1:
        return (-s_iv[1], -s_iv[0]), c_iv
    if q_idx == 2:
        return (-c_iv[1], -c_iv[0]), (-s_iv[1], -s_iv[0])
    return s_iv, (-c_iv[1], -c_iv[0])


def run_audit_2():
    """Theorem 2: Universal all-weights quadratic Fourier obstruction on BA-251."""
    start = CHECK_COUNT

    # 2a. Exact zero-float Machin enclosure of pi: pi/4 = 4*arctan(1/5) - arctan(1/239)
    a5_lo, a5_hi = arctan_inv_interval(5, 10)
    a239_lo, a239_hi = arctan_inv_interval(239, 4)
    pi_lo = 16 * a5_lo - 4 * a239_hi
    pi_hi = 16 * a5_hi - 4 * a239_lo
    check(Fraction(314159265, 100000000) < pi_lo and pi_hi < Fraction(314159266, 100000000),
          "exact zero-float Machin pi enclosure accurate to 8+ digits")
    check(pi_hi - pi_lo < Fraction(1, int_pow(10, 12)), "Machin pi width < 10^-12")
    pi_iv = (pi_lo, pi_hi)

    # 2b. Construct the 12-orbit T_3-invariant barrier measure mu** (weight denominator 100)
    w_spec = [
        (Fraction(1, 2), 16),
        (Fraction(1, 8), 2),
        (Fraction(1, 4), 1),
        (Fraction(5, 26), 14),
        (Fraction(4, 13), 7),
        (Fraction(7, 13), 9),
        (Fraction(17, 80), 3),
        (Fraction(11, 20), 6),
        (Fraction(25, 242), 6),
        (Fraction(34, 121), 5),
        (Fraction(40, 121), 6),
        (Fraction(161, 242), 25),
    ]
    tot = sum(w for _, w in w_spec)
    check(tot == 100 and len(w_spec) == 12, "mu** has 12 orbits with integer weights summing to 100")

    pts = {}
    for rep, wi in w_spec:
        orb = periodic_orbit(rep, 3)
        check(len(orb) <= 5, "each barrier orbit has period <= 5")
        for u in orb:
            pts[u] = pts.get(u, Fraction(0)) + Fraction(wi, tot * len(orb))

    # Exact support size (42 distinct points) and point-by-point T_3-invariance: (T_3)_* mu** == mu**
    check(len(pts) == 42, "mu** has exactly 42 distinct support points")
    lcm_den = 1
    for u in pts:
        lcm_den = (lcm_den * u.denominator) // gcd(lcm_den, u.denominator)
    check(lcm_den == 125840, "LCM of mu** support denominators == 125840")
    check(
        gcd(lcm_den, 17) == 1 and gcd(lcm_den, 19) == 1 and gcd(lcm_den, 23) == 1,
        "125840 is coprime to 17, 19, 23 (so |hat{mu**}(125840)| = 1 at a p-coprime mode)",
    )
    check(all(frac_mod1(lcm_den * u) == Fraction(0) for u in pts), "125840*u is integer for every support point")
    push = {}
    for u, w in pts.items():
        v = frac_mod1(3 * u)
        push[v] = push.get(v, Fraction(0)) + w
    check(push == pts, "exact T_3-invariance (T_3)_* mu** == mu**")

    # Exact extreme discrepancy D(mu**) = 83159/242000 > 1/3
    items = sorted(pts.items())
    d_mu = extreme_discrepancy_weighted(items)
    check(d_mu == Fraction(83159, 242000) and d_mu > Fraction(1, 3), "D(mu**) = 83159/242000 > 1/3")

    # Exact 12 * E(mu**) cross-checked by BOTH Bernoulli B_2 and direct piecewise integration
    e12_b2 = Fraction(0)
    for u, wu in items:
        for v, wv in items:
            t = frac_mod1(u - v)
            e12_b2 += 6 * wu * wv * (t * t - t + Fraction(1, 6))

    cum = Fraction(0)
    int_R = Fraction(0)
    int_R2 = Fraction(0)
    u0 = items[0][0]
    if u0 > 0:
        int_R += Fraction(1, 2) * (-u0) * u0
        int_R2 += Fraction(1, 3) * (u0 * u0) * u0
    for idx, (u, w) in enumerate(items):
        cum += w
        nxt = items[idx + 1][0] if idx + 1 < len(items) else Fraction(1)
        a_v = cum - u
        b_v = cum - nxt
        L = nxt - u
        int_R += Fraction(1, 2) * (a_v + b_v) * L
        int_R2 += Fraction(1, 3) * (a_v * a_v + a_v * b_v + b_v * b_v) * L
    e12_direct = 12 * (int_R2 - int_R * int_R)
    check(e12_direct == e12_b2, "direct piecewise integral matches Bernoulli B_2 for 12*E(mu**)")
    check(e12_b2 == Fraction(41814431, 858000000), "exact 12*E(mu**) == 41814431/858000000")
    check(e12_b2 < Fraction(21, 361), "12*E(mu**) < Phi_3(19) = 21/361")
    check(e12_b2 < Fraction(19, 289), "12*E(mu**) < Phi_3(17) = 19/289")
    check(e12_b2 < Fraction(539, 5819), "12*E(mu**) < Phi_3(23) = 539/5819")

    # 2c. Exact zero-float certification of max_{1 <= h <= 22} |hat{mu**}(h)|^2 < 51/1000 < 1/18!
    # Use a 2-step cache on distinct fractional parts {h * u} to keep runtime fast.
    trig_cache = {}
    max_upper = Fraction(0)
    for h in range(1, 23):
        re_lo = Fraction(0)
        re_hi = Fraction(0)
        im_lo = Fraction(0)
        im_hi = Fraction(0)
        for u, w in items:
            t = frac_mod1(h * u)
            if t not in trig_cache:
                trig_cache[t] = cos_sin_unit_interval(t, pi_iv, k_terms=4)
            c_iv, s_iv = trig_cache[t]
            re_lo += w * c_iv[0]
            re_hi += w * c_iv[1]
            im_lo += w * s_iv[0]
            im_hi += w * s_iv[1]
        sq_re = interval_sq((re_lo, re_hi))
        sq_im = interval_sq((im_lo, im_hi))
        norm2_hi = sq_re[1] + sq_im[1]
        check(norm2_hi < Fraction(51, 1000), f"|hat(mu**)({h})|^2 < 51/1000")
        check(norm2_hi < Fraction(1, 18), f"|hat(mu**)({h})|^2 < 1/18")
        check(norm2_hi < Fraction(1, 16), f"|hat(mu**)({h})|^2 < 1/16")
        check(norm2_hi < Fraction(1, 11), f"|hat(mu**)({h})|^2 < 1/11")
        if norm2_hi > max_upper:
            max_upper = norm2_hi
    check(max_upper < Fraction(51, 1000), "global max over 1<=h<=22 strictly < 51/1000")

    # 2d. Verify 1-block convexity identity D_{MT}(x+k/p; b) <= (1/M) sum_m D(sigma_k(u_m))
    # on concrete base-3 orbits for p = 17 (T = 16) and p = 19 (T = 18)
    for p, T_p in ((17, 16), (19, 18)):
        for x in (Fraction(1, 4), Fraction(1, 5), Fraction(2, 7)):
            M_blk = 3
            N_tot = M_blk * T_p
            lhs_sum = Fraction(0)
            rhs_sum = Fraction(0)
            for k in range(p):
                full_pts = []
                cur_full = frac_mod1(x + Fraction(k, p))
                for _ in range(N_tot):
                    full_pts.append(cur_full)
                    cur_full = frac_mod1(3 * cur_full)
                d_full = extreme_discrepancy_seq(full_pts)
                lhs_sum += d_full
                blk_avg = Fraction(0)
                for m_idx in range(M_blk):
                    u_m = frac_mod1(x * int_pow(3, m_idx * T_p))
                    blk_pts = []
                    cur_b = frac_mod1(u_m + Fraction(k, p))
                    for _ in range(T_p):
                        blk_pts.append(cur_b)
                        cur_b = frac_mod1(3 * cur_b)
                    blk_avg += extreme_discrepancy_seq(blk_pts)
                blk_avg = blk_avg * Fraction(1, M_blk)
                check(d_full <= blk_avg, f"1-block convexity at p={p}, x={x}, k={k}")
                rhs_sum += blk_avg
            check(lhs_sum * Fraction(1, p) <= rhs_sum * Fraction(1, p), "averaged 1-block convexity")

    return CHECK_COUNT - start


def build_binary_contrast_automaton(m, kind):
    T = mult_order(2, m)
    mult = 2 if kind == "A1" else 4
    B = mult * m
    pow2 = [mod_pow(2, p, m) for p in range(T)]
    N = B * T
    sig = []
    edges = []
    for p in range(T):
        pn = (p + 1) % T
        for j in range(B):
            u = p * B + j
            row = []
            for k in range(m):
                shift = (pow2[p] * k) % m
                pos = (j + mult * shift) % B
                if kind == "A1":
                    row.append(1 if pos < m else -1)
                else:
                    row.append(1 if (pos < m or pos >= 3 * m) else -1)
            sig.append(tuple(row))
            edges.append((u, pn * B + ((2 * j) % B)))
            edges.append((u, pn * B + ((2 * j + 1) % B)))
    return T, B, pow2, N, sig, edges


def contrast_orbit(x, kind):
    cyc = periodic_orbit(x, 2)
    s = 0
    for u in cyc:
        if kind == "A1":
            s += 1 if u < Fraction(1, 2) else -1
        else:
            s += 1 if (u < Fraction(1, 4) or u >= Fraction(3, 4)) else -1
    return Fraction(s, len(cyc))


def run_audit_3():
    """Theorem 3: Exact C_17^{(A_2)} = 1/2 via odd-cycle pigeonhole & L^1 pair contrast law."""
    start = CHECK_COUNT
    coboundary_edges = 0

    # 3a. Exact C_17^{(A_2)} = 1/2 via JUST TWO 544-state integer potentials (k = 3, spans 2 and 4)
    T17, B17, _, N17, sig17, edges17 = build_binary_contrast_automaton(17, "A2")
    check(T17 == 8 and B17 == 68 and N17 == 544 and len(edges17) == 1088, "m=17 A2 automaton dimensions")
    check(gcd(3, 17) == 1 and 17 % 2 == 1, "odd-cycle pigeonhole hypothesis gcd(3,17)=1, 17 odd")

    # sgn = +1: A_2(N; y) + A_2(N; y + 3/17) <= 1 + 2/N
    ew_17_p = [(sig17[u][0] + sig17[u][3]) - 1 for u, _ in edges17]
    phi_17_p = bellman_ford_potential(N17, edges17, ew_17_p)
    coboundary_edges += len(edges17)
    check(max(phi_17_p) == 2, "m=17 k=3 A2 upper coboundary exact span = 2")

    # sgn = -1: -(A_2(N; y) + A_2(N; y + 3/17)) <= 1 + 4/N
    ew_17_m = [-(sig17[u][0] + sig17[u][3]) - 1 for u, _ in edges17]
    phi_17_m = bellman_ford_potential(N17, edges17, ew_17_m)
    coboundary_edges += len(edges17)
    check(max(phi_17_m) == 4, "m=17 k=3 A2 lower coboundary exact span = 4")

    # Sharpness of both endpoints of -1 <= A_2(y) + A_2(y+3/17) <= +1
    # Equivalently N/2 - 1 <= T_2(N+1; y) + T_2(N+1; y+3/17) <= 3N/2 + 2
    check(contrast_orbit(Fraction(1, 17), "A2") + contrast_orbit(Fraction(4, 17), "A2") == Fraction(1),
          "3/17 A2 upper sharpness at y=1/17")
    check(contrast_orbit(Fraction(1, 3), "A2") + contrast_orbit(Fraction(1, 3) + Fraction(3, 17), "A2") == Fraction(-1),
          "3/17 A2 lower sharpness at y=1/3")
    # Matching lower bound at x = 0: min_{0<=k<17} |A_2(k/17)| = 1/2
    a2_17_vals = [abs(contrast_orbit(Fraction(k, 17), "A2")) for k in range(17)]
    check(min(a2_17_vals) == Fraction(1, 2), "exact lower bound C_17^(A2) >= 1/2 at x=0")

    # 2-potential odd-cycle compression of C_7^{(A_2)} = 1/3 on 84-state automaton
    T7, B7, _, N7, sig7, edges7 = build_binary_contrast_automaton(7, "A2")
    check(T7 == 3 and B7 == 28 and N7 == 84, "m=7 A2 automaton dimensions")
    for sgn in (1, -1):
        ew_7 = [3 * sgn * (sig7[u][0] + sig7[u][1]) - 2 for u, _ in edges7]
        phi_7 = bellman_ford_potential(N7, edges7, ew_7)
        coboundary_edges += len(edges7)
        check(max(phi_7) == 12, f"m=7 k=1 A2 2-potential odd-cycle compression span = 12 (sgn={sgn})")

    # 3b. Universal L^1 pair contrast law: |A_j(N; y)| + |A_j(N; y + r)| <= 1 + span/N
    # A_1 shifts: r = 1/3 (span 2), r = 1/5 (span 3), r = 3/17 (span 3)
    for m, k, exp_span in ((3, 1, 2), (5, 1, 3), (17, 3, 3)):
        _, _, _, N_m, sig_m, edges_m = build_binary_contrast_automaton(m, "A1")
        max_sp = 0
        for s1, s2 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            ew = [s1 * sig_m[u][0] + s2 * sig_m[u][k] - 1 for u, _ in edges_m]
            phi = bellman_ford_potential(N_m, edges_m, ew)
            coboundary_edges += len(edges_m)
            if max(phi) > max_sp:
                max_sp = max(phi)
        check(max_sp == exp_span, f"A1 L^1 pair law r={k}/{m} exact span = {exp_span}")
        check(abs(contrast_orbit(Fraction(0), "A1")) + abs(contrast_orbit(Fraction(k, m), "A1")) == Fraction(1),
              f"A1 L^1 pair law r={k}/{m} sharp at y=0")

    # A_2 shifts: r = 1/15 and r = 7/15 (per-sign spans (4, 4, 4, 3) in order (++, +-, -+, --); max span 4)
    T15, B15, pow2_15, N15, sig15, edges15 = build_binary_contrast_automaton(15, "A2")
    check(T15 == 4 and B15 == 60 and N15 == 240, "m=15 A2 automaton dimensions")
    for k in (1, 7):
        spans_k = []
        for s1, s2 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            ew = [s1 * sig15[u][0] + s2 * sig15[u][k] - 1 for u, _ in edges15]
            phi = bellman_ford_potential(N15, edges15, ew)
            coboundary_edges += len(edges15)
            spans_k.append(max(phi))
        check(tuple(spans_k) == (4, 4, 4, 3), f"A2 L^1 pair law r={k}/15 exact sign spans = (4, 4, 4, 3)")
        check(max(spans_k) == 4, f"A2 L^1 pair law r={k}/15 max span = 4")
        check(contrast_orbit(Fraction(0), "A2") == Fraction(1) and contrast_orbit(Fraction(k, 15), "A2") == Fraction(0),
              f"A2 L^1 pair law r={k}/15 sharp at y=0")
        check(
            contrast_orbit(Fraction(1, 3), "A2") == Fraction(-1)
            and contrast_orbit(Fraction(1, 3) + Fraction(k, 15), "A2") == Fraction(0),
            f"A2 L^1 pair law r={k}/15 sharp at y=1/3",
        )

    # Uniqueness of r in {1/15, 7/15} (mod doubling) among all odd m <= 21 for A_2 L^1 pair law <= 1
    for m in (3, 5, 7, 9, 11, 13, 17, 19, 21):
        _, _, pow2_m, N_m, sig_m, edges_m = build_binary_contrast_automaton(m, "A2")
        tested = set()
        for k in range(1, m):
            if gcd(k, m) != 1:
                continue
            orb = min((k * p2) % m for p2 in pow2_m)
            if orb in tested:
                continue
            tested.add(orb)
            has_pos_cycle = False
            for s1, s2 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                ew = [s1 * sig_m[u][0] + s2 * sig_m[u][k] - 1 for u, _ in edges_m]
                if bellman_ford_detect_positive_cycle(N_m, edges_m, ew):
                    has_pos_cycle = True
                    break
            check(has_pos_cycle, f"A2 odd m={m} coprime k={k} fails L^1 pair bound <= 1")

    # 3c. Classical-constant E(2^k) transfer arithmetic (using GF-36: f_1 <= 29/(20k) => A_2 >= 1 - 29/(5k))
    # E(2^k) + j/7 order-2 nonnormal when 1 - 29/(5k) > 2/3 <=> 5k > 87 <=> k >= 18
    check(Fraction(1) - Fraction(29, 5 * 17) < Fraction(2, 3), "E(2^17) below 2/3 threshold")
    check(Fraction(1) - Fraction(29, 5 * 18) > Fraction(2, 3), "E(2^18) exceeds 2/3 threshold => E(2^k)+j/7 nonnormal")
    # E(2^k) + k'/15 nontrivial |A_2| <= 29/(5k) < 1 for k >= 6
    check(Fraction(29, 5 * 5) > Fraction(1) and Fraction(29, 5 * 6) < Fraction(1), "E(2^k)+k'/15 nontrivial for k>=6")

    return CHECK_COUNT - start, coboundary_edges


def run_audit_4():
    """Theorem 4: Universal base-4 additive pair (x, x+1/9) & exact odd minimality."""
    start = CHECK_COUNT

    # 4a. Exhaustive verification of 108-state base-4 automaton for (x, x+1/9) and (x, x+2/9)
    T9, B9, _, N9, dig9, _ = build_base_b_digit_automaton(4, 9)
    check(T9 == 3 and B9 == 36 and N9 == 108, "Base-4 m=9 automaton dimensions")
    allowed4 = list(combinations(range(4), 2))
    check(len(allowed4) == 6, "6 two-digit subsets of {0,1,2,3}")

    for k_shift in (1, 2):
        empty_cnt = 0
        rat_cnt = 0
        total_cycles = 0
        total_transient = 0
        for c0, c1 in product(allowed4, repeat=2):
            s0 = set(c0)
            s1 = set(c1)
            good = [(dig9[u][0] in s0 and dig9[u][k_shift] in s1) for u in range(N9)]
            ordered_cycles, trans_cnt = verify_isolated_simple_cycles_full_graph(
                N9, 4, T9, B9, good, 3, f"Base-4 (x, x+{k_shift}/9) ({c0},{c1})"
            )
            if not ordered_cycles:
                empty_cnt += 1
            else:
                rat_cnt += 1
                total_cycles += len(ordered_cycles)
                total_transient += trans_cnt
                for cyc in ordered_cycles:
                    num = 0
                    for st in cyc:
                        num = num * 4 + dig9[st][0]
                    rat = Fraction(num, int_pow(4, len(cyc)) - 1)
                    check(63 % rat.denominator == 0, f"Base-4 m=9 cycle rational {rat} has den | 63")
                    orb0 = periodic_orbit(rat, 4)
                    orb1 = periodic_orbit(rat + Fraction(k_shift, 9), 4)
                    check(all(((4 * u.numerator) // u.denominator) in s0 for u in orb0), "cycle x digits in s0")
                    check(all(((4 * u.numerator) // u.denominator) in s1 for u in orb1), "cycle x+k/9 digits in s1")
        check(
            empty_cnt == 14 and rat_cnt == 22 and total_cycles == 22 and total_transient == 6,
            f"Base-4 (x, x+{k_shift}/9) exact 14 empty / 22 surviving / 22 period-3 cycles / 6 transient occurrences",
        )

    # Verify R1-W-Sol's preperiodic transient example x = 17/84 for shift 1/9 (den 84 does not divide 63,
    # yet x stays in {0, 3} and x + 1/9 stays in {0, 1} from digit 1 onward, entering 51/63 after 1 base-4 step)
    x_pre = Fraction(17, 84)
    check(63 % x_pre.denominator != 0, "17/84 denominator does not divide 63")
    check(frac_mod1(4 * x_pre) == Fraction(51, 63), "4*(17/84) mod 1 == 51/63")
    cur0 = x_pre
    cur1 = frac_mod1(x_pre + Fraction(1, 9))
    for _ in range(10):
        d0 = (4 * cur0.numerator) // cur0.denominator
        d1 = (4 * cur1.numerator) // cur1.denominator
        check(d0 in (0, 3) and d1 in (0, 1), "17/84 and 17/84+1/9 stay in {0,3} and {0,1} from digit 1")
        cur0 = frac_mod1(4 * cur0)
        cur1 = frac_mod1(4 * cur1)

    # 4b. Exact odd-denominator minimality m = 9 (intra-SCC branching across ALL 58 coprime shifts at
    # m in {3, 5, 7, 11, 13, 15, 17})
    total_coprime_shifts = 0
    for m in (3, 5, 7, 11, 13, 15, 17):
        Tm, Bm, _, Nm, digm, _ = build_base_b_digit_automaton(4, m)
        for k in range(1, m):
            if gcd(k, m) != 1:
                continue
            total_coprime_shifts += 1
            found_branching = False
            for c0, c1 in product(allowed4, repeat=2):
                s0 = set(c0)
                s1 = set(c1)
                good = [(digm[u][0] in s0 and digm[u][k] in s1) for u in range(Nm)]
                nodes, out_map = prune_surviving_subgraph(Nm, 4, Tm, Bm, good)
                if nodes:
                    has_br, _ = has_intra_scc_branching(nodes, out_map)
                    if has_br:
                        found_branching = True
                        break
            check(found_branching, f"Base-4 odd m={m} coprime k={k} admits recurrent intra-SCC branching")
    check(total_coprime_shifts == 58, "tested all 58 coprime shifts across m in {3,5,7,11,13,15,17}")

    # 4c. Verify exact base-4 expansion of 1/9 = 0.overline(013)_4 and 2/9 = 0.overline(032)_4
    orb_1_9 = periodic_orbit(Fraction(1, 9), 4)
    digs_1_9 = [(4 * u.numerator) // u.denominator for u in orb_1_9]
    check(digs_1_9 == [0, 1, 3], "1/9 = 0.overline(013)_4 uses 3 base-4 digits")
    orb_2_9 = periodic_orbit(Fraction(2, 9), 4)
    digs_2_9 = [(4 * u.numerator) // u.denominator for u in orb_2_9]
    check(digs_2_9 == [0, 3, 2], "2/9 = 0.overline(032)_4 uses 3 base-4 digits")

    return CHECK_COUNT - start


def main():
    ast_nodes = audit_zero_float_self()
    c1, ce1 = run_audit_1()
    c2 = run_audit_2()
    c3, ce3 = run_audit_3()
    c4 = run_audit_4()

    lines = [
        "Phase 55 W1-W (Wildcard) Exact Zero-Float Verifier",
        "Audit 0 (Embedded AST): PASS (nodes=" + str(ast_nodes) + ", violations=0)",
        (
            "Audit 1 (Thm 1 Base-3 Additive Dichotomy & p=7 Prefix Minimax): PASS (checks="
            + str(c1)
            + ", coboundary_edges="
            + str(ce1)
            + ")"
        ),
        "Audit 2 (Thm 2 BA-251 All-Weights Quadratic Fourier Barrier): PASS (checks=" + str(c2) + ")",
        (
            "Audit 3 (Thm 3 Exact C_17^(A2)=1/2 & L^1 Pair Contrast Law): PASS (checks="
            + str(c3)
            + ", coboundary_edges="
            + str(ce3)
            + ")"
        ),
        "Audit 4 (Thm 4 Base-4 Additive Pair (x, x+1/9) & Minimality): PASS (checks=" + str(c4) + ")",
        "KEY CERTIFICATES:",
        "  Base-3 arity-2: every real r admits 2^{aleph_0} irrationals with both x and x+r omitting a base-3 digit",
        "  Base-3 arity-3: (x, x+1/5, x+2/5) forces all 3 digits i.o. for all irrationals (m=5 minimal; 20 cycles den|80, 8 trans, DAG-isolated)",
        "  Base-3 p=7: exact min prime for all-real prefix minimax; sum>=1/2-3/(2N) (sharp x=1/4), inf_x liminf_N max_k min_d = 1/8 (4-tuple=1/18)",
        "  BA-251 barrier: 12-orbit 42-pt T_3-inv mu** has D=83159/242000>1/3, 12*E=41814431/858000000<21/361, max_{1<=h<=22}|hat|^2<51/1000",
        "  Binary A2/A1: C_17^(A2)=1/2 via 2 potentials (spans 2,4) + odd-cycle pigeonhole; |A2(y)|+|A2(y+1/15)|<=1+4/N (spans 4,4,4,3)",
        "  Base-4 pair: (x, x+1/9) forces >=3 base-4 digits i.o. for all irrationals (m=9 minimal; 22 cycles den|63, 6 trans, DAG-isolated)",
        "TOTAL EXACT CHECKS: " + str(CHECK_COUNT) + " (0 failures)",
    ]
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))
    sys.stdout.buffer.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
