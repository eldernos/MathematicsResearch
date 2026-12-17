"""Finite check of the six-trit graph inequality of Phase 73 (version 1).

Standard library only, integers only. Reads graph_certificate.json (beside
this file unless a path is given) and verifies, for each of the 729 edges of
the order-six ternary graph and each of the two half cells of its angular
cell, a nonnegativity certificate for the excess polynomial

    f(c) = P(c) + 225[d=1] + 18 alt(d,e,f) c - 18 alt(e,f,g) T3(c)
           - 7[(d,e,f) not good] - (h(dst) - h(src))/10,

where c = cos(2 pi t) runs over the cosine enclosure of the half cell. See
Results.md in this directory for the statement and its use. The checks are:

  1. the 1093 rational cosine enclosures obey the three inverse branches of
     the triple-angle map c -> 4c^3 - 3c, with closed endpoints;
  2. the 243 potential values (tenths) lie in [-190, 0];
  3. in each half cell, a candidate decomposition
     10 f(X) - y = Q(X)^2 sum_i z_i (D X - L)^i (U - D X)^(n-i)
     with Q in {1, X, 4X^2-2X-1}, y >= 0 and all z_i >= 0 holds as a
     polynomial identity. It is evaluated at 19 integers, enough for
     degree 18.

The script rejects floats, duplicate keys, unexpected fields and oversize
input. Run with `python3 -I -B graph_check.py` (also with -O); the output
is one line of canonical JSON.
"""
import ast
import hashlib
import json
import sys
from pathlib import Path


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def scalar(x, lo, hi):
    require(type(x) is int and lo <= x <= hi, "integer outside domain")


def array(x, size):
    require(type(x) is list and len(x) == size, "wrong list length")


def validate_arcs(levels, D):
    array(levels,7)
    for depth in range(7):
        array(levels[depth],3**depth)
        for s, pair in enumerate(levels[depth]):
            array(pair,2)
            l,u = pair
            scalar(l,-D,D)
            scalar(u,-D,D)
            require(l < u, "empty cosine interval")
            if depth == 0:
                require(l == -D and u == D, "base arc")
                continue
            m = len(levels[depth-1])
            if s < m:
                require(D <= 2*l, "positive branch")
                child = s
            elif s < 2*m:
                require(-D <= 2*l and 2*u <= D, "central branch")
                child = 2*m-s-1
            else:
                require(2*u <= -D, "negative branch")
                child = s-2*m
            a,b = levels[depth-1][child]
            left = l*(4*l*l-3*D*D)
            right = u*(4*u*u-3*D*D)
            if m <= s < 2*m:
                require(right <= a*D*D and b*D*D <= left, "central inversion")
            else:
                require(left <= a*D*D and b*D*D <= right, "outer inversion")


def H(u,v):
    # H(u/v)*v^6, computed by the trigonometric identities of Phase73Graph.
    t2 = 2*u*u - v*v
    t3 = u*(4*u*u - 3*v*v)
    t4 = 2*t2*t2 - v**4
    t5 = 2*t3*t2 - u*v**4
    t6 = 2*t3*t3 - v**6
    return 36*u*v**5 + 11*t2*v**4 + 2*t3*v**3 + 5*t4*v**2 + 4*t5*v + 2*t6


def value(digits, delta, u, v):
    # 10*v^18*excess(u/v). Heights in input tenths.
    t = u*(4*u*u - 3*v*v)
    second = 2*u*u - v*v
    raw = (128*u*v - 52*second - 45*v*v)*v**16 + H(t,v**3) - H(u,v)*v**12
    if digits[0] == 1:
        raw += 225*v**18
    if digits[:3] not in {(0,0,2),(0,2,2),(2,2,0),(2,0,0),(1,1,1)}:
        raw -= 7*v**18
    if digits[:3] in {(0,2,0),(2,0,2)}:
        raw += 18*u*v**17
    if digits[1:4] in {(0,2,0),(2,0,2)}:
        raw -= 18*t*v**15
    return 10*raw - delta*v**18


def interpolate(samples):
    # Newton forward differences at 0,...,18 in the falling factorial basis.
    out = [0]*19
    basis = [1]
    scale = 1
    for j in range(19):
        a,b = divmod(samples[0],scale)
        require(b == 0, "nonintegral power coefficient")
        for i, coeff in enumerate(basis):
            out[i] += a*coeff
        samples = [y-x for x,y in zip(samples,samples[1:])]
        basis = [z-j*y for z,y in zip([0]+basis,basis+[0])]
        scale *= j+1
    return out


def candidate(digits, delta, L, U, D):
    # Set x = (L+U*w)/(D*(1+w)). First try Q=1. In the exceptional
    # cells extract Q^2 and keep the nonnegative constant separately.
    samples = [(L+U*j,D*(1+j)) for j in range(19)]
    values = [value(digits,delta,A,B) for A,B in samples]
    coeff = interpolate(values)
    if min(coeff) >= 0:
        return 0,0,coeff
    require(delta <= 0, "square remainder would be negative")
    for deg in (2,1):
        vals = []
        # Sample at w = 2,...,20 to avoid the exact zero at w=1.
        for j in range(2,21):
            A,B = L+U*j,D*(1+j)
            val = value(digits,delta,A,B)
            q = A if deg == 1 else 4*A*A-2*A*B-B*B
            if not q:
                break
            c,r = divmod(val+delta*B**18,q*q)
            if r:
                break
            vals.append(c)
        if len(vals) == 19:
            # Translate the interpolant from w-2 to w.
            coeff = []
            for c in reversed(interpolate(vals)):
                coeff = [a-2*b for a,b in zip([c]+coeff,coeff+[0])]
            if min(coeff) >= 0 and not any(coeff[19-2*deg:]):
                return deg,-delta,coeff[:19-2*deg]
    raise ValueError("factor or sign failed for "+str(digits))


def check_identity(digits,delta,L,U,D,proof):
    deg,y,z = proof
    scalar(deg,0,2)
    require(type(y) is int and y >= 0, "negative remainder")
    n = 18-2*deg
    array(z,n+1)
    require(all(type(a) is int and a >= 0 for a in z), "negative coefficient")
    # f = y/10 + Q^2 * sum_i z[i]/(10*(U-L)^n) * (X-L/D)^i * (U/D-X)^(n-i).
    # Independent of the procedure for obtaining z, enforce the full identity.
    for x in range(19):
        q = (1,x,4*x*x-2*x-1)[deg]
        lhs = (value(digits,delta,x,1)-y)*(D*(U-L))**n
        rhs = q*q*sum(c*(D*x-L)**i*(U-D*x)**(n-i) for i,c in enumerate(z))
        require(lhs == rhs, "polynomial identity failed")


def verify(witness):
    require(type(witness) is dict and set(witness) == {"version","denominator","arcs","heights10"},
            "unexpected input fields")
    scalar(witness["version"],1,1)
    D = witness["denominator"]
    scalar(D,2,1<<32)
    h = witness["heights10"]
    array(h,243)
    for v in h:
        scalar(v,-190,0)
    arcs = witness["arcs"]
    validate_arcs(arcs,D)
    counts = [0,0,0]
    exceptional = []
    for word in range(729):
        digits = tuple((word//3**j)%3 for j in (5,4,3,2,1,0))
        d,e,f,g,p,q = digits
        src = ((((d*3+e)*3+f)*3+g)*3+p)
        dst = ((((e*3+f)*3+g)*3+p)*3+q)
        require(src*3+q == word and dst == word%243, "edge coding")
        delta = h[dst]-h[src]
        for r in (2*word,2*word+1):
            L,U = arcs[6][r if r < 729 else 1457-r]
            proof = candidate(digits,delta,L,U,D)
            check_identity(digits,delta,L,U,D,proof)
            counts[proof[0]] += 1
            if proof[0]:
                exceptional.append([word,r,proof[0]])
    digest = hashlib.sha256(",".join(map(str,h)).encode("ascii")).hexdigest()
    return {"edges":729,"halves":sum(counts),"degree_counts":counts,"exceptions":exceptional,
            "arcs":1093,"height_min10":min(h),"height_max10":max(h),"height_digest":digest,
            "identity_checks":19*sum(counts),"status":"certified"}


def reject_constant(_):
    raise ValueError("noninteger JSON number")


def unique_object(pairs):
    obj = dict(pairs)
    require(len(pairs) == len(obj), "duplicate key")
    return obj


def read_witness(path):
    require(path.stat().st_size <= 65536, "oversized certificate")
    return json.loads(path.read_text("ascii"),parse_float=reject_constant,
                      parse_constant=reject_constant,object_pairs_hook=unique_object)


def audit_source(path):
    for elem in ast.walk(ast.parse(path.read_text("utf8"))):
        require(not isinstance(elem,(ast.Assert,ast.Div)), "disallowed syntax")
        if isinstance(elem,ast.Constant):
            require(type(elem.value) not in (float,complex), "inexact literal")


if __name__ == "__main__":
    audit_source(Path(__file__))
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("graph_certificate.json")
    print(json.dumps(verify(read_witness(path)),sort_keys=True,separators=(",",":")))
