"""Phase 71 D. Integer verification. Run python3 -I -B [-O] euler.py."""
import sys
from fractions import Fraction as Rat
from math import factorial, gcd

mutation = sys.argv[1:] or ["none"]


def check(ok, tag):
    if not ok:
        print("FAIL", tag)
        sys.exit(1)


def rows(K):
    p, q, n, t = [1, 3], [1, 1], [0, 0], 1
    for k in range(1, K+1):
        p.append((4*k+2)*p[k]+p[k-1])
        q.append((4*k+2)*q[k]+q[k-1])
        j = n[-1]
        while t*3 <= q[-1]:
            j, t = j+1, t*3
        n.append(j)
    return p, q, n


def taylor(N, p, q):
    # M! times sum through 1/M!, then enclose remaining tail by 1/(M M!).
    M = 4500
    a, b = 1, 1
    for j in range(1, M+1):
        a, b = j*a+1, j*b
    check(b == factorial(M), "factorial")
    lo, den = M*a, M*b
    if mutation == ["series"]:
        lo += den
    # K=2000 even. Nested Padé intervals then contain the Taylor interval.
    check(p[-2]*den < lo*q[-2] and (lo+1)*q[-1] < p[-1]*den, "Taylor bracket")
    W = 3**N
    digits = {}
    for h in [1, 2, 4]:  # h*e/2
        low = (h*W*lo)//(2*den)
        high = (h*W*(lo+1)-1)//(2*den)
        check(low == high, "Taylor endpoints")
        # nearest-integer decisions also require the half-cell at the final cut
        nearest = (h*W*lo+den)//(2*den)
        check(nearest == (h*W*(lo+1)+den-1)//(2*den), "round endpoint")
        trits = [0]*(N+1)
        for i in range(N, 0, -1):
            low, trits[i] = divmod(low, 3)
        digits[h] = (trits, nearest)
    return digits


def test_rows():
    K = 2000
    p, q, n = rows(K)
    N = n[K]+1
    check(N == 14541, "last place")
    digits = taylor(N, p, q)
    counts = {h: [0]*3 for h in digits}
    lifted, wrong, seen, increments = 0, 0, set(), set()
    example = None
    for k in range(2, K+1):
        P, Q, V = p[k], q[k], q[k-1]
        sign = 1 if k % 2 else -1
        T = 3**n[k]
        check(P*V-p[k-1]*Q == 2*sign, "determinant")
        check(P%2 and Q%2 and Q%3 == (1,1,1,2,2,2)[k%6], "units")
        check(gcd(V, Q) == 1 and T < Q < 3*T and 12*T < q[k+1], "scale")
        delta = n[k+1]-n[k]
        check(delta >= 2, "increments")
        increments.add(delta)
        check(2*3**n[k+1]*p[k+1]*Q-3**delta*2*T*P*q[k+1] ==
              -4*sign*3**n[k+1], "neighbor")
        for h in digits:
            hit = 3*((h*T*P)%(2*Q))//(2*Q)
            check(hit == digits[h][0][n[k]+1], ("Taylor digit", h, k))
            counts[h][hit] += 1
        r = (4*sign*T*pow(V,-1,Q))%Q
        if mutation == ["sign"]:
            r = (-r)%Q
        check(r == 2*T*P%Q and 0 < r < Q, "inverse")
        for j in range(min(4,n[k])+1):
            R = (r*pow(3**j,-1,Q))%Q
            lift, rem = divmod(3**j*R-r,Q)
            check(rem == 0 and 0 <= lift < 3**j, "lift range")
            check(R == (2*(T//3**j)*P)%Q and 3*R%Q, "unit endpoints")
            hit = (3*R)//Q
            naive = 3*r//(3**j*Q)
            if naive != hit:
                wrong += 1
                if example is None and hit == 1:
                    example = (k,j,Q,r,R,lift)
            check((naive if mutation == ["lift"] else hit) ==
                  digits[4][0][n[k]-j+1], "lifted digit")
            if k >= 61:
                idx = n[k]-j+1
                check(idx not in seen, "disjoint depths")
                seen.add(idx)
                lifted += hit == 1
        if k == 300:
            check(counts[4] == [98,101,100], "300 rows")
    check(counts == {1:[642,692,665],2:[647,670,682],4:[671,655,673]}, "referee")
    check(wrong > 0 and example is not None, "naive division undetected")
    print("PASS Taylor bracket and inverse k=2..2000, h*e/2 counts", counts)
    print("PASS increments", sorted(increments), "distinct k>=61,d<=4",len(seen),
          "middle",lifted,"wrong naive trits",wrong,"example",example)
    for h in [1,2]:
        trits, A = digits[h]
        other = digits[2*h][0]
        events = [0]*(N+1)
        # Reverse balanced expansion of the independently rounded last prefix.
        for i in range(N,0,-1):
            old = (A+1)//3
            c = A-3*old
            A = old
            events[i] = (trits[i] == 1)+(other[i] == 1)
            if mutation == ["count"] and i == 5:
                events[i] += 1
            check(events[i] == abs(c), "balanced event")
        total = 0
        for i in range(1,N+1):
            total += events[i]
            check((i == 2 and total == 1) or (i != 2 and i < 2**total), "prefix")
        print("PASS balanced events and all prefixes through",N,"h",h,"events",total)


def controls():
    # Integer inequalities for the 01 and 02 run models, exact positions.
    for r in range(5,100):
        N = 2**r-1
        for hits in [N.bit_length(), (N+1).bit_length()-1]:
            check(2**(2*hits) < N**3, "false coefficient 3/2")
    # Cross the third via a nonintegral row error, as in Phase 70.
    p,q,n = rows(7)
    eps_upper = 2*3**n[4]*(Rat(p[4],q[4])-Rat(p[6],q[6]))
    check(eps_upper < -Rat(1,3**11), "nonintegral crossing")
    check(4*3**n[4]*3 < q[4]*q[5], "crossing stays above lower third")
    # Verify each trit over all small cells away from endpoints.
    for q0 in range(5,150,2):
        if q0%3 == 0:
            continue
        for a in range(1,q0):
            middle = (3*a//q0 == 1) + (3*((2*a)%q0)//q0 == 1)
            check(middle == (6*min(a,q0-a)>q0), "cell test")
    print("PASS 01/02 coefficient controls, nonintegral crossing, rational cells")


def constants():
    # Weighted box volume and transport, checked also by explicit finite sums.
    u, H, alpha = Rat(24,7), Rat(69,4), Rat(1,32)
    if mutation == ["weight"]:
        H = 17
    check(u*H-u*u/2 > 3*H+Rat(3,2), "volume")
    check(1-(u-3)-(H+1)*alpha == Rat(1,896), "error slack")
    check(u+(H-u)*alpha < 4, "height")
    for L in (28,56,112,280,560):
        D = int(u*L)
        h = int(H*L)
        box = sum(h-i for i in range(D+1))
        images = 3*sum(h+j for j in range(1,L+1))
        check(box-images == L**2*(u*H-u*u/2-3*H-Rat(3,2)) +
              L*(H-u/2-Rat(3,2)), "independent sums")
    print("PASS weighted exponents volume",u*H-u*u/2-3*H-Rat(3,2),
          "error slack",Rat(1,896),"height",u+(H-u)*alpha)


if __name__ == "__main__":
    check(mutation in [[s] for s in ("none","series","sign","lift","count","weight")],
          "arguments")
    test_rows()
    controls()
    constants()
    print("PASS Euler D")
