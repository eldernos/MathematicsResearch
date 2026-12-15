"""First TV crossings. Exact integer quadrature, with a residual after one jump."""
import ast
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as F
from math import isqrt

Q = 10**15
K = 1000
M = 3**99


def require(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def audit():
    for node in ast.walk(ast.parse(Path(__file__).read_bytes())):
        require(not isinstance(node, (ast.Assert, ast.Div)), "forbidden operation")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            require(isinstance(node.right, ast.Constant)
                    and type(node.right.value) is int and node.right.value >= 0, "exponent")
        if isinstance(node, ast.Attribute):
            require(node.attr in {"walk", "parse", "read_bytes", "Assert", "Div", "BinOp",
                                  "Pow", "Constant", "Name", "Attribute", "id", "attr", "op",
                                  "right", "value", "get", "items", "values", "setdefault",
                                  "encode", "hexdigest"}, "attribute")
        if isinstance(node, ast.Constant):
            require(type(node.value) in (str, int, bool, type(None)), "literal")
        if isinstance(node, ast.Name):
            require(node.id not in ("float", "complex", "eval", "exec", "getattr", "compile", "__import__"), "constructor")


def marks():
    # At larger primes take only valuations zero and one.
    cut = 4000
    weights = {1: Q}
    for p in range(2, cut + 1):
        if any(p % d == 0 for d in range(2, isqrt(p)+1)):
            continue
        factor = {}
        power = 1
        for a in range(1, 42):
            power *= p
            if power > p*Q:
                break
            odd = a // (a & -a)
            factor[odd] = factor.get(odd, 0) + Q*(p-1)//power
        nxt = {}
        for x, wx in weights.items():
            for y, wy in factor.items():
                if x*y <= 127:
                    nxt[x*y] = nxt.get(x*y, 0) + wx*wy//Q
        weights = nxt
    weights = {x: v*(cut-1)//cut for x, v in weights.items() if v >= 10**5}
    require(9995*Q < 10000*sum(weights.values()) <= 10000*Q, "mark mass")
    require(weights[1]*100 > Q*67 and weights[3]*100 > Q*14, "local factors")
    return weights


def sweep(n, guard, weights):
    # Return norms of the grid, one marked shift and grid + h times one shift.
    t = n+guard
    D = 3 << t
    W = 3*M << guard
    b = sum(weights.values())
    events = {0:[0,0], D:[0,0]}

    def add(lane, right, weight):
        whole, rem = divmod(W, D)
        end = right % D
        start = (end-rem) % D
        events[0][lane] += (whole + int(start > end))*weight
        events.setdefault(start, [0,0])[lane] += weight
        events.setdefault(end, [0,0])[lane] -= weight

    for root in (1 << t, 2 << t):
        add(0, root, 1)
        for i in range(1, t+1):
            for a, count in weights.items():
                add(1, root + ((3*M*a) << (t-i)), count)

    h0 = h1 = x = check0 = check1 = pure = single = pair = 0
    for y, (c0,c1) in sorted(events.items()):
        length = y-x
        v0 = D*h0-2*W
        v1 = D*h1-2*W*b*t
        pure += length*max(0,v0)
        single += length*max(0,v1)
        pair += length*max(0,K*Q*v0+v1)
        check0 += length*v0
        check1 += length*v1
        h0 += c0
        h1 += c1
        x = y
    require(check0 == check1 == 0, "area")
    base = 2*W*D
    G = F(pure,base)
    r = min(W%D,(-W)%D)
    require(G == F(r*(max(0,D-3*r)+max(0,2*D-3*r)),3*D*W), "grid norm")
    require(single <= b*t*pure, "mixture contraction")
    return G, F(single,base*t*Q), F(pair,base*K*Q)


def bound(n, g, weights):
    h = F(n+g,K)
    theta = term = F(1)
    for i in range(1,16):
        term *= -h*F(1,i)
        theta += term
    upper = theta-term
    G, one, center = sweep(n,g,weights)
    deficit = F(Q-sum(weights.values()),Q)
    two = 1-theta*(1+h)
    require(0 < theta < upper <= 1 and 0 <= two <= 1, "Taylor")
    error = upper*h*deficit*G + two*(one+deficit*G) + F(1,2*M)
    return max(0, theta*center-error-F(4,K << g)), min(1, upper*center+error)


def main():
    audit()
    weights = marks()
    print("mass",sum(weights.values()),Q,"marks",len(weights))
    intervals = {}
    for n in range(154,164):
        lo,hi = bound(n,5,weights)
        require(0 <= lo <= hi <= 1, "order")
        intervals[n] = lo,hi
        print(n,lo*10**8//1,-(-hi*10**8//1))
    # Pin exact rational endpoints, so even a lost mesh cost changes the fixture.
    payload = str(sorted(weights.items())) + str(list(intervals.values()))
    require(sha256(payload.encode("ascii")).hexdigest() ==
            "9ac477a9058ab8245881bdbe3365b09e7bd70ea5e3e7cf9cbc2e017632c7261c",
            "exact endpoint fixture")
    for n in range(157,163):
        require(intervals[n][1] < intervals[n+1][0], "step")
    for level,n in [(10,158),(25,159),(50,160),(70,161),(80,163)]:
        require(intervals[n-1][1] < F(level,100) < intervals[n][0], "crossing")
        print("first above",level,n)


if __name__ == "__main__":
    main()
